from core.piece import Piece

PIECE_ORDER = ("rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook")

def _validate_coordinates(row: int, col: int):
    if isinstance(row, bool) or isinstance(col, bool):
        raise TypeError("Row and Col must be integers")
    if not (isinstance(row, int) and isinstance(col, int)):
        raise TypeError("Row and Col must be integers")
    if not (0 <= row < 8 and 0 <= col < 8):
        raise ValueError("Row and Col must be values included in the next interval: [0,7]")

class Board:
    def __init__(self) -> None:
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

    def get_piece(self, row: int, col: int) -> Piece | None:
        _validate_coordinates(row, col)
        return self.board[row][col]

    def set_piece(self, row: int, col: int, piece: Piece) -> None:
        _validate_coordinates(row, col)
        if not isinstance(piece, Piece):
            raise TypeError("Piece must be Piece object")

        self.board[row][col] = piece

    def remove_piece(self, row: int, col: int) -> Piece | None:
        _validate_coordinates(row, col)
        piece = self.board[row][col]
        self.board[row][col] = None
        return piece