from core.board import Board
from core.game import Game
from players.player import Player
from players.human_player import HumanPlayer
from players.bot_player import BotPlayer

ROWS = ("1", "2", "3", "4", "5", "6", "7", "8")
COLS = ("a", "b", "c", "d", "e", "f", "g", "h")

SET_BOLD = "\033[1m"
SET_UNDERLINE = "\033[4m"
SET_NORMAL = "\033[0m"
BREAK = "\n"

def render_board(game: Game) -> None:
    light_square = "\033[47m"
    dark_square = "\033[100m"
    white_piece = "\033[97m"
    black_piece = "\033[30m"
    reset = "\033[0m"

    board = Board()
    board.board = [row.copy() for row in game.board.board]

    turn = game.current_turn
    if turn == "black":
        board.board = [row[::-1] for row in board.board[::-1]]

    print(BREAK + SET_BOLD + "------------------------" + SET_NORMAL + BREAK)

    print("    ┌" + "──────┬" * 7 + "──────┐")

    for row in range(8):
        row_number = 8 - row if turn == "white" else row + 1
        line = f" {row_number}  │"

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

    columns = COLS if turn == "white" else COLS[::-1]
    print("     " + " ".join(f"{col:^6}" for col in columns))

    print(BREAK + SET_BOLD + "------------------------" + SET_NORMAL + BREAK)

def take_input(inputs: tuple[str, ...]) -> int:
    if not isinstance(inputs, tuple):
        raise TypeError("Inputs must be a tuple")
    if len(inputs) == 0:
        raise ValueError("Inputs is empty")

    print(BREAK + SET_BOLD + "------------------------" + SET_NORMAL + BREAK)

    for i in range(len(inputs)):
        print(SET_BOLD + str(i+1) + SET_NORMAL + " " + inputs[i])

    while True:
        user_input = input("> ")
        try:
            user_input = int(user_input)
        except ValueError:
            continue
        else:
            if 1 <= user_input <= len(inputs):
                return user_input - 1

def game_loop(white_player: Player, black_player: Player, game: Game) -> None:
    if not isinstance(white_player, Player) or not isinstance(black_player, Player):
        raise TypeError("Players must be of type players.player.Player or derivates")
    if not isinstance(game, Game):
        raise TypeError("Game must be of type core.game.Game")

    while True: # Whole game
        if game.current_turn == "white":
            current_player = white_player
        elif game.current_turn == "black":
            current_player = black_player
        else:
            raise ValueError("Turn must be either white or black")

        render_board(game)

        while True: # Turn
            move = current_player.get_move()

            if game.make_move(move):
                break

if __name__ == "__main__":
    print(SET_BOLD + SET_UNDERLINE + "Chess" + SET_NORMAL)

    while True:
        option = take_input(("Play a game", "Info", "Quit"))
        if option == 1:
            print("The moves are entered as pure coordinates. Example: e4e5")
            print("SAN notation is being worked on.")
            continue
        elif option == 2:
            break

        # option == 0
        option = take_input(("Player vs Player", "Player vs Bot (Not implemented yet)"))
        if option == 0:
            white_player = HumanPlayer("white")
            black_player = HumanPlayer("black")
            game = Game()
            
            game_loop(white_player, black_player, game)

        elif option == 1:
            option = take_input(("Play as white", "Play as black"))
            if option == 0:
                white_player = HumanPlayer("white")
                black_player = BotPlayer("black")
            elif option == 1:
                white_player = BotPlayer("white")
                black_player = HumanPlayer("black")

            game = Game()

            print("Not Implemented yet")