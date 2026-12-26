from players.player import Player

class HumanPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)