# Chess Engine

A command-line chess engine written in Python.

## Project Structure

### Core

Contains the main components of the chess engine.

#### `piece.py`
**Class:** `Piece`

Represents an individual chess piece.

| Attribute / Method | Description |
|---|---|
| `color` | Color of the piece (`white` or `black`). |
| `type` | Type of piece (`king`, `queen`, `rook`, `bishop`, `knight` or `pawn`). |
| `get_symbol()` | Returns the piece's character representation. |

#### `board.py`
**Class:** `Board`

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
| `castle()` | Castles the specified king to the specified side. |

#### `move.py`
**Class:** `Move`

Represents an individual move

| Attribute / Method | Description |
|---|---|
| `from_row` | Origin row.|
| `from_col`| Origin column.|
| `to_row`| Destination row.|
| `to_col`| Destination column. |
| `__eq__()` | Compares two Move objects to see if they are equal. |

#### `rules.py`
**Class:** `Rules`

Validates chess moves according to each piece's movement rules.

| Attribute / Method | Description |
|---|---|
| `validate_move()` | Checks whether a move is valid. |
| `is_check()` | Checks if the specified king is under check. |
| `is_checkmate()` | Checks if the specified king is under checkmate. |
| `is_stalemate()` | Check if the specified king is under stalemate. |