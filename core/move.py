from core import board

class Move:
    def __init__(self, from_row: int, from_col: int, to_row: int, to_col: int) -> None:
        board.validate_coordinates(from_row, from_col)
        board.validate_coordinates(to_row, to_col)

        self.from_row = from_row
        self.from_col = from_col
        self.to_row = to_row
        self.to_col = to_col

    def __repr__(self) -> str:
        return f"Move from ({self.from_row}, {self.from_col}) to ({self.to_row}, {self.to_col})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Move):
            return NotImplemented

        from_is_equal = (self.from_row, self.from_col) == (other.from_row, other.from_col)
        to_is_equal = (self.to_row, self.to_col) == (other.to_row, other.to_col)
        return from_is_equal and to_is_equal