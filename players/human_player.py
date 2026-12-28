from players.player import Player
from core.move import Move

ROWS = ("1", "2", "3", "4", "5", "6", "7", "8")
COLS = ("a", "b", "c", "d", "e", "f", "g", "h")

class HumanPlayer(Player):
    def __init__(self, color: str):
        super().__init__(color)

    def get_move(self) -> Move:
        could_parse = False

        while not could_parse:
            user_input = input("Enter your move > ")
            could_parse, move = self._parse_move(user_input)

        return move

    def _parse_move(self, uci_move: str) -> tuple[bool, Move | None]:
        if not isinstance(uci_move, str):
            raise TypeError("Move must be a string")
        if len(uci_move) != 4:
            return False, None
        if uci_move[0] not in COLS or uci_move[1] not in ROWS or uci_move[2] not in COLS or uci_move[3] not in ROWS:
            return False, None

        from_col = uci_move[0]
        from_row = uci_move[1]
        to_col = uci_move[2]
        to_row = uci_move[3]

        from_row = 7 - ROWS.index(from_row)
        to_row = 7 - ROWS.index(to_row)
        from_col = COLS.index(from_col)
        to_col = COLS.index(to_col)

        return True, Move(from_row, from_col, to_row, to_col)