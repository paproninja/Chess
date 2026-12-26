from core.piece import Piece
from core.move import Move

PIECE_ORDER = ("rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook")


def validate_coordinates(row: int, col: int):
    if isinstance(row, bool) or isinstance(col, bool):
        raise TypeError("Row and Col must be integers")
    if not (isinstance(row, int) and isinstance(col, int)):
        raise TypeError("Row and Col must be integers")
    if not (0 <= row < 8 and 0 <= col < 8):
        raise ValueError("Row and Col must be values included in the next interval: [0,7]")


class Board:
    def __init__(self) -> None:
        self.last_move = None
        self.can_white_castle_kingside = True
        self.can_white_castle_queenside = True
        self.can_black_castle_kingside = True
        self.can_black_castle_queenside = True

        self.board = [[None for _ in range(8)] for _ in range(8)]
        self._initialize_board()

    def __repr__(self) -> str:
        return str(self.board)

    def _initialize_board(self) -> None:
        def main_row(row, color):
            for col in range(8):
                self.set_piece(row, col, Piece(color=color, type=PIECE_ORDER[col]))
        def pawn_row(row, color):
            for col in range(8):
                self.set_piece(row, col, Piece(color=color, type="pawn"))

        # main rows
        main_row(0, "black")
        main_row(7, "white")

        # pawns
        pawn_row(1, "black")
        pawn_row(6, "white")

    def get_piece(self, row: int, col: int) -> Piece | None:
        validate_coordinates(row, col)
        return self.board[row][col]

    def set_piece(self, row: int, col: int, piece: Piece) -> None:
        validate_coordinates(row, col)
        if not isinstance(piece, Piece):
            raise TypeError("Piece must be Piece object")

        self.board[row][col] = piece

    def remove_piece(self, row: int, col: int) -> Piece | None:
        validate_coordinates(row, col)
        piece = self.board[row][col]
        self.board[row][col] = None
        return piece

    def move_piece(self, move: Move) -> Piece | None:
        if not isinstance(move, Move):
            raise TypeError("Move must be of type core.move.Move")

        validate_coordinates(move.from_row, move.from_col)
        validate_coordinates(move.to_row, move.to_col)
        from_piece = self.get_piece(move.from_row, move.from_col)

        if from_piece is None:
            raise ValueError("There has to be a piece to be able to move it")

        # Castle
        if from_piece.type == "king" and move.from_row == move.to_row and abs(move.to_col - move.from_col) == 2:
            side = "queen" if move.to_col < move.from_col else "king"
            self._castle(from_piece.color, side)
            return None

        # En passant
        en_passant = (
                from_piece.type == "pawn"
                and abs(move.to_col - move.from_col) == 1
                and move.to_row - move.from_row == (-1 if from_piece.color == "white" else 1)
                and self.get_piece(move.to_row, move.to_col) is None
                and self.last_move is not None
                and self.last_move.to_row == move.from_row
                and self.last_move.to_col == move.to_col
                and abs(self.last_move.to_row - self.last_move.from_row) == 2
        )

        if en_passant:
            captured_piece = self.remove_piece(move.from_row, move.to_col)
        else:
            captured_piece = self.get_piece(move.to_row, move.to_col)

        # Update castling rights
        if from_piece.type == "king":
            if from_piece.color == "white":
                self.can_white_castle_kingside = False
                self.can_white_castle_queenside = False
            else:
                self.can_black_castle_kingside = False
                self.can_black_castle_queenside = False

        elif from_piece.type == "rook":
            if from_piece.color == "white" and move.from_row == 7:
                if move.from_col == 0:
                    self.can_white_castle_queenside = False
                elif move.from_col == 7:
                    self.can_white_castle_kingside = False
            elif from_piece.color == "black" and move.from_row == 0:
                if move.from_col == 0:
                    self.can_black_castle_queenside = False
                elif move.from_col == 7:
                    self.can_black_castle_kingside = False

        if captured_piece is not None and captured_piece.type == "rook":
            if captured_piece.color == "white" and move.to_row == 7:
                if move.to_col == 0:
                    self.can_white_castle_queenside = False
                elif move.to_col == 7:
                    self.can_white_castle_kingside = False
            elif captured_piece.color == "black" and move.to_row == 0:
                if move.to_col == 0:
                    self.can_black_castle_queenside = False
                elif move.to_col == 7:
                    self.can_black_castle_kingside = False

        # Move logic
        self.set_piece(move.to_row, move.to_col, from_piece)
        self.remove_piece(move.from_row, move.from_col)

        self.last_move = move

        return captured_piece

    def _castle(self, color: str, side: str) -> None:
        if not isinstance(color, str):
            raise TypeError("Color must be a string")
        if color not in ("white", "black"):
            raise ValueError("Color must be either white or black")
        if not isinstance(side, str):
            raise TypeError("Side must be a string")
        if side not in ("queen", "king"):
            raise ValueError("Side must be either queen or king")

        if color == "white":
            self.can_white_castle_kingside = False
            self.can_white_castle_queenside = False
            if side == "queen":
                king_move = Move(7, 4, 7, 2)
                rook_move = Move(7, 0, 7, 3)
            elif side == "king":
                king_move = Move(7, 4, 7, 6)
                rook_move = Move(7, 7, 7, 5)

        elif color == "black":
            self.can_black_castle_kingside = False
            self.can_black_castle_queenside = False
            if side == "queen":
                king_move = Move(0, 4, 0, 2)
                rook_move = Move(0, 0, 0, 3)
            elif side == "king":
                king_move = Move(0, 4, 0, 6)
                rook_move = Move(0, 7, 0, 5)

        king = self.remove_piece(king_move.from_row, king_move.from_col)
        rook = self.remove_piece(rook_move.from_row, rook_move.from_col)
        if king is not None and rook is not None:
            self.set_piece(king_move.to_row, king_move.to_col, king)
            self.set_piece(rook_move.to_row, rook_move.to_col, rook)
        else:
            raise ValueError("Pieces missing on the board for castling")

        self.last_move = king_move

    def promote_pawn(self, row: int, col: int, new_type: str) -> Piece:
        validate_coordinates(row, col)
        if not isinstance(new_type, str):
            raise TypeError("New type must be a string")
        if new_type not in ("queen", "rook", "knight", "bishop"):
            raise ValueError("New piece must be one of the following: queen, rook, knight or bishop")
        piece = self.get_piece(row, col)
        if piece is None or piece.type != "pawn":
            raise ValueError("There isn't a pawn at the position")
        if (piece.color == "white" and row != 0) or (piece.color == "black" and row != 7):
            raise ValueError("Promotion can only be done in the corresponding row")

        new_piece = Piece(piece.color, new_type)

        self.set_piece(row, col, new_piece)
        return new_piece