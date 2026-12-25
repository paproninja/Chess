from core.piece import Piece
from core.move import Move

PIECE_ORDER = ("rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook")

class Board:
    def __init__(self) -> None:
        self.last_move = None
        self.board = [[None for i in range(8)] for j in range(8)]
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

    def validate_coordinates(self, row: int, col: int):
        if isinstance(row, bool) or isinstance(col, bool):
            raise TypeError("Row and Col must be integers")
        if not (isinstance(row, int) and isinstance(col, int)):
            raise TypeError("Row and Col must be integers")
        if not (0 <= row < 8 and 0 <= col < 8):
            raise ValueError("Row and Col must be values included in the next interval: [0,7]")

    def get_piece(self, row: int, col: int) -> Piece | None:
        self.validate_coordinates(row, col)
        return self.board[row][col]

    def set_piece(self, row: int, col: int, piece: Piece) -> None:
        self.validate_coordinates(row, col)
        if not isinstance(piece, Piece):
            raise TypeError("Piece must be Piece object")

        self.board[row][col] = piece

    def remove_piece(self, row: int, col: int) -> Piece | None:
        self.validate_coordinates(row, col)
        piece = self.board[row][col]
        self.board[row][col] = None
        return piece

    def move_piece(self, move: Move, en_passant: bool = False) -> Piece:
        if not isinstance(move, Move):
            raise TypeError("Move must be of type core.move.Move")

        self.validate_coordinates(move.from_row, move.from_col)
        self.validate_coordinates(move.to_row, move.to_col)
        piece = self.get_piece(move.from_row, move.from_col)

        if piece is None:
            raise ValueError("There has to be a piece to be able to move it")

        if en_passant:
            self.remove_piece(move.from_row, move.to_col)

        self.set_piece(move.to_row, move.to_col, piece)
        self.remove_piece(move.from_row, move.from_col)

        self.last_move = move

        return piece

    def promote_pawn(self, row: int, col: int, new_type: str) -> Piece:
        self.validate_coordinates(row, col)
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