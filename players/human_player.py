from players.player import Player
from core.move import Move

class HumanPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)

    def get_move(self) -> Move:
        pass