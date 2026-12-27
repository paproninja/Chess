from core.board import Board
from core.move import Move
from players.player import Player

ROWS = ("1", "2", "3", "4", "5", "6", "7", "8")
COLS = ("a", "b", "c", "d", "e", "f", "g", "h")

def parse_move(uci_move: str) -> Move:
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

def render_board(board: Board) -> None:
    light_square = "\033[47m"
    dark_square = "\033[100m"
    white_piece = "\033[97m"
    black_piece = "\033[30m"
    reset = "\033[0m"

    print("    ┌" + "──────┬" * 7 + "──────┐")

    for row in range(8):
        line = f" {8 - row}  │"

        for col in range(8):
            piece = board.get_piece(row, col)
            square = light_square if (row + col) % 2 == 0 else dark_square

            if piece is None:
                line += f"{square}      {reset}│"
            else:
                color = white_piece if piece.color == "white" else black_piece
                symbol = piece.get_symbol().replace("\ufe0f", "").replace("\ufe0e", "")
                line += f"{square}{color}  {symbol}\ufe0e   {reset}│"

        print(line)
        print(
            "    ├" + "──────┼" * 7 + "──────┤"
            if row < 7
            else "    └" + "──────┴" * 7 + "──────┘"
        )

    print("     " + " ".join(f"{col:^6}" for col in COLS))

if __name__ == "__main__":
    pass
    # TODO: Loop: interface, type of game, create the players, the game, and loop asking for movements, validating them.