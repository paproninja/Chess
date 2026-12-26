from core.piece import Piece
from core.board import Board
from core.move import Move

class Rules:
    def _is_path_clear(self, board: Board, move: Move) -> bool:
        delta_row = move.to_row - move.from_row
        delta_col = move.to_col - move.from_col
        distance = max(abs(delta_row), abs(delta_col))

        step_row = delta_row // abs(delta_row) if delta_row != 0 else 0
        step_col = delta_col // abs(delta_col) if delta_col != 0 else 0

        for i in range(1, distance):
            piece = board.get_piece(
                move.from_row + i * step_row,
                move.from_col + i * step_col
            )
            if piece is not None:
                return False

        return True

    def _is_en_passant(self, board: Board, move: Move, piece: Piece) -> bool:
        last_piece = None

        if isinstance(board.last_move, Move):
            last_piece = board.get_piece(
                board.last_move.to_row,
                board.last_move.to_col
            )

        return (
            # Diagonal move in correct direction
            abs(move.to_col - move.from_col) == 1
            and move.to_row - move.from_row == (-1 if piece.color == "white" else 1)
            # Empty destination
            and board.get_piece(move.to_row, move.to_col) is None
            # Last move landed on same column as active move and same row as starting row of the active move
            and isinstance(board.last_move, Move)
            and board.last_move.to_row == move.from_row
            and board.last_move.to_col == move.to_col
            # That last move is 2 tile straight move from the starting row of the opponent pawns
            and abs(board.last_move.from_row - board.last_move.to_row) == 2
            and board.last_move.from_row == (1 if piece.color == "white" else 6)
            # last moved piece is an opponent pawn
            and last_piece is not None
            and last_piece.type == "pawn"
            and last_piece.color != piece.color
        )

    def validate_move(self, board: Board, move: Move) -> bool:
        if not isinstance(board, Board):
            raise TypeError("Board must be of type core.board.Board")
        if not isinstance(move, Move):
            raise TypeError("Move must be of type core.move.Move")

        validators = {
            "pawn": self._validate_pawn_move,
            "rook": self._validate_rook_move,
            "knight": self._validate_knight_move,
            "bishop": self._validate_bishop_move,
            "queen": self._validate_queen_move,
            "king": self._validate_king_move
        }

        from_row, from_col = move.from_row, move.from_col
        from_piece = board.get_piece(from_row, from_col)
        to_row, to_col = move.to_row, move.to_col
        to_piece = board.get_piece(to_row, to_col)

        if from_piece is None:
            return False

        if to_piece is not None and from_piece.color == to_piece.color:
            return False

        validator = validators.get(from_piece.type)
        if validator is None:
            raise ValueError(f"Unknown piece type {from_piece.type}")

        if validator(board, move, from_piece):
            simulated_board = Board()
            simulated_board.board = [row.copy() for row in board.board]
            simulated_board.move_piece(move, self._is_en_passant(board, move, from_piece))
            if self.is_check(simulated_board, from_piece.color):
                return False
            else:
                return True
        else:
            return False

    def _validate_pawn_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        The pawn can only move forward 1 tile, if the tile is empty.
        It can move 2 if the path is clear, and it's the pawn first move.
        It can capture diagonally if there's a piece in the destination.

        White condition 1: (to_x - from_x) == 0 and (to_y - from_y) == -1 and not piece_in_destination
        White condition 2: (to_x - from_x) == 0 and (to_y - from_y) == -2 and path_clear and from_y == 6 and not piece_in_destination
        White condition 3: abs(to_x - from_x) == 1 and (to_y - from_y) == -1 and piece_in_destination
        White final condition: 1 or 2 or 3 or en passant

        Black condition 1: (to_x - from_x) == 0 and (to_y - from_y) == 1 and not piece_in_destination
        Black condition 2: (to_x - from_x) == 0 and (to_y - from_y) == 2 and path_clear and from_y == 1 and not piece_in_destination
        Black condition 3: abs(to_x - from_x) == 1 and (to_y - from_y) == 1 and piece_in_destination
        Black final condition: 1 or 2 or 3 or en passant
        """

        direction_mult = 0
        starting_row = 0

        if piece.color == "white":
            direction_mult = -1
            starting_row = 6
        elif piece.color == "black":
            direction_mult = 1
            starting_row = 1

        piece_in_destination = board.get_piece(move.to_row, move.to_col)

        delta_row = move.to_row - move.from_row
        delta_col = move.to_col - move.from_col

        is_valid_straight = delta_col == 0 and delta_row == 1*direction_mult and piece_in_destination is None
        is_valid_double_straight = (
                delta_col == 0
                and delta_row == 2 * direction_mult
                and move.from_row == starting_row
                and piece_in_destination is None
                and self._is_path_clear(board, move)
        )
        is_valid_capture = abs(delta_col) == 1 and delta_row == 1*direction_mult and piece_in_destination is not None
        is_valid_en_passant = self._is_en_passant(board, move, piece)

        is_valid = is_valid_straight or is_valid_double_straight or is_valid_capture or is_valid_en_passant
        return is_valid

    def _validate_rook_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        The rook must move in straight lines. The path must be clear
        Condition 1: (from_x == to_x) != (from_y == to_y)
        This means that the column XOR the row stays the same after the movement, only one of them not both.
        Condition 2: path is clear. _is_path_clear()
        """

        is_valid = (move.from_col == move.to_col) != (move.from_row == move.to_row)

        if not is_valid:
            return False

        return self._is_path_clear(board, move)

    def _validate_knight_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        Since the knight can skip pieces, we only need to validate the distance moved.
        Condition: (abs(from_x-to_x), abs(from_y-to_y)) in [(1,2), (2,1)]
        This means, the move vector of the rook is either 2 tiles in x and 1 in y or 1 tile in x and 2 in y.
        """

        delta_row = abs(move.from_row - move.to_row)
        delta_col = abs(move.from_col - move.to_col)

        is_valid = (delta_row, delta_col) in [(1, 2), (2, 1)]
        return is_valid

    def _validate_bishop_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        The bishop must move in diagonal lines. The path must be clear
        Condition 1: abs(from_x-to_x) == abs(from_y-to_y) =! 0
        This means that the change in x must be the same as y, and also different from 0.
        Condition 2: path is clear. _is_path_clear()
        """

        is_valid = abs(move.from_col - move.to_col) == abs(move.from_row - move.to_row) != 0

        if not is_valid:
            return False

        return self._is_path_clear(board, move)

    def _validate_queen_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        The queen combines the rook and bishop movement, we can put both and OR them. The path must be clear
        Condition: validate_rook or validate_bishop
        """

        is_valid_rook = self._validate_rook_move(board, move, piece)
        is_valid_bishop = self._validate_bishop_move(board, move, piece)

        return is_valid_rook or is_valid_bishop

    def _validate_king_move(self, board: Board, move: Move, piece: Piece) -> bool:
        """
        The king can move 1 tile in any direction. Path must be clear. We have to check for castling as well
        Condition 1: abs(from_x-to_x) == 2 and abs(from_y-to_y) == 0 and can_castle_side
        Condition 2: max(abs(from_x-to_x), abs(from_y-to_y)) == 1
        """

        # Condition 1
        delta_row = move.to_row - move.from_row
        delta_col = move.to_col - move.from_col
        castle_movement = abs(delta_col) == 2 and abs(delta_row) == 0

        if castle_movement:
            if piece.color == "white":
                if delta_col < 0:
                    return board.can_white_castle_queenside and self._can_castle(board, "white", "queen")
                else:
                    return board.can_white_castle_kingside and self._can_castle(board, "white", "king")

            elif piece.color == "black":
                if delta_col < 0:
                    return board.can_black_castle_queenside and self._can_castle(board, "black", "queen")
                else:
                    return board.can_black_castle_kingside and self._can_castle(board, "black", "king")

            return False

        # Condition 2
        is_valid = max(abs(delta_col), abs(delta_row)) == 1
        return is_valid

    def _can_castle(self, board: Board, color: str, side: str) -> bool:
        def confirm_piece(board: Board, row: int, col: int, color: str, type: str) -> bool:
            piece = board.get_piece(row, col)
            if piece is not None and piece.color == color and piece.type == type:
                return True
            else:
                return False

        def path_clear(board: Board, color: str, side: str) -> bool:
            if color == "white":
                if side == "queen":
                    b1 = board.get_piece(7, 1) is None
                    c1 = board.get_piece(7, 2) is None
                    d1 = board.get_piece(7, 3) is None
                    return b1 and c1 and d1

                elif side == "king":
                    f1 = board.get_piece(7, 5) is None
                    g1 = board.get_piece(7, 6) is None
                    return f1 and g1

            elif color == "black":
                if side == "queen":
                    b8 = board.get_piece(0, 1) is None
                    c8 = board.get_piece(0, 2) is None
                    d8 = board.get_piece(0, 3) is None
                    return b8 and c8 and d8

                elif side == "king":
                    f8 = board.get_piece(0, 5) is None
                    g8 = board.get_piece(0, 6) is None
                    return f8 and g8

            return False

        def path_safe(board: Board, color: str, side: str) -> bool:
            simulated_board = Board()
            simulated_board.board = [row.copy() for row in board.board]

            if color == "white":
                row = 7
            elif color == "black":
                row = 0
            else:
                raise ValueError("Color must be either white or black")

            col = 4

            if side == "queen":
                delta = -1
            elif side == "king":
                delta = 1
            else:
                raise ValueError("Side must be either queen or king")

            for _ in range(3):
                if self.is_check(simulated_board, color):
                    return False

                simulated_board.move_piece(Move(row, col, row, col + delta))
                col += delta

            return True


        if color == "white":
            if not confirm_piece(board, 7, 4, "white", "king"):
                return False

            if side == "queen":
                if not confirm_piece(board, 7, 0, "white", "rook"):
                    return False
            elif side == "king":
                if not confirm_piece(board, 7, 7, "white", "rook"):
                    return False

        elif color == "black":
            if not confirm_piece(board, 0, 4, "black", "king"):
                return False

            if side == "queen":
                if not confirm_piece(board, 0, 0, "black", "rook"):
                    return False
            elif side == "king":
                if not confirm_piece(board, 0, 7, "black", "rook"):
                    return False

        return path_clear(board, color, side) and path_safe(board, color, side)

    def is_check(self, board: Board, color: str) -> bool:
        if not isinstance(board, Board):
            raise TypeError("Board must be of type core.board.Board")
        if not isinstance(color, str):
            raise TypeError("Color must be a string")
        if color not in ("white", "black"):
            raise ValueError("Color must be either white or black")

        king_row = None
        king_col = None

        for row in range(8):
            for col in range(8):
                piece = board.get_piece(row, col)
                if piece is not None and piece.type == "king" and piece.color == color:
                    king_row = row
                    king_col = col
                    break

            if king_row is not None or king_col is not None:
                break

        if king_row is None or king_col is None:
            raise ValueError("There is no king with the specified color in the board")

        is_check = (
            self._is_in_line_check(board, king_row, king_col, color)
            or self._is_in_knight_check(board, king_row, king_col, color)
            or self._is_in_pawn_check(board, king_row, king_col, color)
            or self._is_in_king_check(board, king_row, king_col, color)
        )

        if is_check:
            return True
        else:
            return False

    def _is_in_line_check(self, board: Board, king_row: int, king_col: int, color: str) -> bool:
        def traverse(directions: tuple[tuple[int, int], ...], pieces: tuple[str, ...]) -> bool:
            """
            We cicle through the directions, and for each one, we advance until we find a piece.
            If that piece is an opponent's, and it can check in that direction, we return True.
            """

            for delta_row, delta_col in directions:
                row = king_row + delta_row
                col = king_col + delta_col

                while 0 <= row < 8 and 0 <= col < 8:
                    piece = board.get_piece(row, col)

                    if piece is not None:
                        if piece.color != color and piece.type in pieces:
                            return True
                        break

                    row += delta_row
                    col += delta_col

            return False

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        pieces = ("rook", "queen")
        if traverse(directions, pieces):
            return True

        directions = ((1, 1), (1, -1), (-1, 1), (-1, -1))
        pieces = ("bishop", "queen")
        if traverse(directions, pieces):
            return True

        return False

    def _is_in_knight_check(self, board: Board, king_row: int, king_col: int, color: str) -> bool:
        """
        We cicle through the directions that a knight could check the king,
        validate the resultant coordinate, and check if it is an opponent knight.
        """
        directions = ((1, 2), (-1, 2), (1, -2), (-1, -2), (2, 1), (-2, 1), (2, -1), (-2, -1))
        for delta_row, delta_col in directions:
            row = king_row + delta_row
            col = king_col + delta_col
            if not (0 <= row < 8 and 0 <= col < 8):
                continue

            piece = board.get_piece(row, col)
            if piece is not None and piece.color != color and piece.type == "knight":
                return True

        return False


    def _is_in_pawn_check(self, board: Board, king_row: int, king_col: int, color: str) -> bool:
        if color == "white":
            directions = ((-1, 1), (-1, -1))
        else:
            directions = ((1, 1), (1, -1))

        for delta_row, delta_col in directions:
            row = king_row + delta_row
            col = king_col + delta_col
            if not (0 <= row < 8 and 0 <= col < 8):
                continue

            piece = board.get_piece(row, col)
            if piece is not None and piece.color != color and piece.type == "pawn":
                return True

        return False

    def _is_in_king_check(self, board: Board, king_row: int, king_col: int, color: str) -> bool:
        directions = ((1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1))

        for delta_row, delta_col in directions:
            row = king_row + delta_row
            col = king_col + delta_col
            if not (0 <= row < 8 and 0 <= col < 8):
                continue

            piece = board.get_piece(row, col)
            if piece is not None and piece.color != color and piece.type == "king":
                return True

        return False

    def is_checkmate(self, board: Board, color: str) -> bool:
        if not isinstance(board, Board):
            raise TypeError("Board must be of type core.board.Board")
        if not isinstance(color, str):
            raise TypeError("Color must be a string")
        if color not in ("white", "black"):
            raise ValueError("Color must be either white or black")

        if not self.is_check(board, color):
            return False

        if self._has_legal_moves(board, color):
            return False
        else:
            return True

    def is_stalemate(self, board: Board, color: str) -> bool:
        if not isinstance(board, Board):
            raise TypeError("Board must be of type core.board.Board")
        if not isinstance(color, str):
            raise TypeError("Color must be a string")
        if color not in ("white", "black"):
            raise ValueError("Color must be either white or black")

        if self.is_check(board, color):
            return False

        if self._has_legal_moves(board, color):
            return False
        else:
            return True

    def _has_legal_moves(self, board: Board, color: str) -> bool:
        """
        1: Find all pieces of the specified color.
        2: For each piece, build a Move object to every possible destination,
           ignoring the tile the active piece is sitting on, own pieces and the opponent king.
        3: Validate the move, if it returns False, discard that move.
        4: If it returns True, recreate the move in a copy of the board.
        5: If the king is not in check after the simulated move, return True.
        6: If no legal move is found, return False.
        """

        # 1
        same_color_pieces = []

        for row in range(8):
            for col in range(8):
                piece = board.get_piece(row, col)
                if piece is not None and piece.color == color:
                    same_color_pieces.append((row, col))

        # 2
        for p in same_color_pieces:
            for row in range(8):
                for col in range(8):
                    piece = board.get_piece(row, col)
                    if (row, col) == p:
                        continue

                    if piece is not None and piece.color == color:
                        continue

                    if piece is not None and piece.type == "king":
                        continue

                    move = Move(p[0], p[1], row, col)

                    # 3
                    if not self.validate_move(board, move):
                        continue

                    # 4
                    moving_piece = board.get_piece(p[0], p[1])
                    en_passant = self._is_en_passant(board, move, moving_piece)

                    simulated_board = Board()
                    simulated_board.board = [row.copy() for row in board.board]
                    simulated_board.last_move = board.last_move

                    simulated_board.move_piece(move, en_passant)

                    # 5
                    if not self.is_check(simulated_board, color):
                        return True

        # 6
        return False