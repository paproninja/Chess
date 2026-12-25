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

        return validator(board, move, from_piece)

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
        is_path_clear = self._is_path_clear(board, move)

        delta_row = move.to_row - move.from_row
        delta_col = move.to_col - move.from_col

        is_valid_straight = delta_col == 0 and delta_row == 1*direction_mult and piece_in_destination is None
        is_valid_double_straight = delta_col == 0 and delta_row == 2*direction_mult and move.from_row == starting_row and piece_in_destination is None and is_path_clear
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
        is_path_clear = self._is_path_clear(board, move)
        return is_valid and is_path_clear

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
        This means that the change in x must be the same as y, and also different than 0.
        Condition 2: path is clear. _is_path_clear()
        """

        is_valid = abs(move.from_col - move.to_col) == abs(move.from_row - move.to_row) != 0
        is_path_clear = self._is_path_clear(board, move)
        return is_valid and is_path_clear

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
        The king can move 1 tile in any direction. Path must be clear. We won't check for checks yet
        Condition: max(abs(from_x-to_x), abs(from_y-to_y)) == 1
        """

        is_valid = max(abs(move.from_col - move.to_col), abs(move.from_row - move.to_row)) == 1
        return is_valid