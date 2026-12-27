from players.player import Player

class BotPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)

    def get_move(self) -> Move:
        raise NotImplementedError