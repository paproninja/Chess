from core.board import Board
from core.move import Move
from core.game import Game
from players.player import Player
from players.human_player import HumanPlayer
from players.bot_player import BotPlayer

ROWS = ("1", "2", "3", "4", "5", "6", "7", "8")
COLS = ("a", "b", "c", "d", "e", "f", "g", "h")

SET_BOLD = "\033[1m"
SET_UNDERLINE = "\033[4m"
SET_NORMAL = "\033[0m"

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