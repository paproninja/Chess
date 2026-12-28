# Chess Engine

A command-line chess engine written in Python. You can play as both colors or play against a bot (Not implemented yet).

## How to play

Execute `python3 main.py` in the project root.
The moves are entered as pure coordinates. Example: `e4e5`

## Project Structure

### Core

Contains the main components of the chess engine.

#### `core.piece.Piece`

Represents an individual chess piece.

| Attribute / Method | Description |
|---|---|
| `color` | Color of the piece (`white` or `black`). |
| `type` | Type of piece (`king`, `queen`, `rook`, `bishop`, `knight` or `pawn`). |
| `get_symbol()` | Returns the piece's character representation. |

#### `core.board.Board`

Represents the chessboard and its current position.

| Attribute / Method | Description |
|---|---|
| `board` | 8×8 matrix containing the pieces. |
| `last_move` | Last move registered by `move_piece()` |
| `can_white_castle_kingside` | Castling rights. |
| `can_white_castle_queenside` | Castling rights. |
| `can_black_castle_kingside` | Castling rights. |
| `can_black_castle_queenside` | Castling rights |
| `get_piece()` | Returns the piece at a given position. |
| `set_piece()` | Places a piece on the board. |
| `remove_piece()` | Removes and returns a piece. |
| `move_piece()` | Moves a piece. |
| `promote_pawn()` | Promotes a pawn to the specified type. |

#### `core.move.Move`

Represents an individual move

| Attribute / Method | Description |
|---|---|
| `from_row` | Origin row.|
| `from_col`| Origin column.|
| `to_row`| Destination row.|
| `to_col`| Destination column. |
| `__eq__()` | Compares two Move objects to see if they are equal. |

#### `core.rules.Rules`

Validates chess moves according to each piece's movement rules.

| Attribute / Method | Description |
|---|---|
| `validate_move()` | Checks whether a move is valid. |
| `is_check()` | Checks if the specified king is under check. |
| `get_game_status() | Returns `game_state` and `winner` info. |


#### `core.game.Game`

It controls the entire game.

| Attribute / Method | Description |
|--- |--- |
| `board` | Board object. |
| `rules` | Rules object. |
| `game_state` | State of the game (`playing` or `ended`). |
| `winner` | Winner (`None`, `white` or `black`). |
| `current_turn` | Whose turn is it (`white` or `black`).|
| `white_material` | Material still in the board. |
| `black_material` | Material still in the board. |
| `white_captures` | All pieces captured by white. |
| `black_captures` | All pieces captured by black. |
| `make_move()` | Validates and executes a move. It automatically updates the attributes.|

### Players

#### `players.player.Player`

Base class for all players. Stores the player's color.

#### `players.human_player.HumanPlayer`

Inherits from `players.player.Player`. Represents a human player.

| Attribute / Method | Description |
|--- |--- |
| `get_move() `| Asks for a move in console in UCI notation, parses it and returns it. |

#### `players.bot_player.BotPlayer`

Inherits from `players.player.Player`. Represents a bot.

| Attribute / Method | Description |
|--- |--- |
| `get_move() `| Gets a move through an algorithm and returns it. (Not implemented yet) |

### main.py

Serves as the communication medium from the terminal to the game. Manages the menu and creates the players and game.

## In the works
- SAN notation. Choosing between notations.
- Bot
- Show captured pieces and material