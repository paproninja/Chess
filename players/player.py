from core.move import Move

class Player:
    def __init__(self, color: str):
        if not isinstance(color, str):
            raise TypeError("The color must be a string")
        if color not in ("white", "black"):
            raise ValueError("The color must be either white or black")

        self.color = color

    def get_move(self) -> Move:
        raise NotImplementedError