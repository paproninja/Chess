from players.player import Player
from core.move import Move

class BotPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)

    def get_move(self) -> Move:
        raise NotImplementedError