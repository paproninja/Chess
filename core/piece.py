SYMBOLS = {
    "white": {
        "king": "K",
        "queen": "Q",
        "rook": "R",
        "bishop": "B",
        "knight": "N",
        "pawn": "P"
    },
    "black": {
        "king": "k",
        "queen": "q",
        "rook": "r",
        "bishop": "b",
        "knight": "n",
        "pawn": "p"
    }
}

class Piece:
    def __init__(self, color: str, type: str) -> None:
        if not isinstance(color, str):
            raise TypeError("Piece color must be a string")
        if not isinstance(type, str):
            raise TypeError("Piece type must be a string")

        if color not in ("white", "black"):
            raise ValueError("Piece color must be one of the following: white, black")
        if type not in ("king", "queen", "rook", "bishop", "knight", "pawn"):
            raise ValueError("Piece type must be one of the following: king, queen, rook, bishop, knight, pawn")

        self.color = color
        self.type = type

    def __repr__(self) -> str:
        return f"Piece: {self.color} | {self.type}"

    def get_symbol(self) -> str:
        return SYMBOLS[self.color][self.type]