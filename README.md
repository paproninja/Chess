# Chess Engine

A command-line chess engine written in Python.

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
| `game_type` | Game type (`pvp` or `pve`). |
| `game_state` | State of the game (`playing` or `ended`). |
| `winner` | Winner (`None`, `white` or `black`). |
| `current_turn` | Whose turn is it (`white` or `black`).|
| `white_material` | Material still in the board. |
| `black_material` | Material still in the board. |
| `white_captures` | All pieces captured by white. |
| `black_captures` | All pieces captured by black. |
| `make_move()` | Validates and executes a move. It automatically updates the attributes.|

#### `players.player.Player`

Base class for all players. Stores the player's color.

#### `players.human_player.HumanPlayer`

Inherits from `players.player.Player`. Represents a human player.

#### `players.bot_player_BotPlayer`

Inherits from `players.player.Player`. Represents a bot.