from players.player import Player
from core.move import Move

ROWS = ("1", "2", "3", "4", "5", "6", "7", "8")
COLS = ("a", "b", "c", "d", "e", "f", "g", "h")

class HumanPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)

    def get_move(self) -> Move:
        pass

    def _parse_move(self, uci_move: str) -> Move:
        if not isinstance(uci_move, str):
            raise TypeError("Move must be a string")
        if len(uci_move) != 4:
            raise ValueError("Move has to be of length 4")
        if uci_move[0] not in COLS or uci_move[1] not in ROWS or uci_move[2] not in COLS or uci_move[3] not in ROWS:
            raise ValueError("Move has to be of type a1a1, letters ranging from a-h and numbers from 1-8")

        from_col = uci_move[0]
        from_row = uci_move[1]
        to_col = uci_move[2]
        to_row = uci_move[3]

        from_row = 7 - ROWS.index(from_row)
        to_row = 7 - ROWS.index(to_row)
        from_col = COLS.index(from_col)
        to_col = COLS.index(to_col)

        return Move(from_row, from_col, to_row, to_col)