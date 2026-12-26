from core.piece import Piece
from core.board import Board
from core.move import Move
from core.rules import Rules

PIECE_VALUES = {
            "pawn": 1,
            "knight": 3,
            "bishop": 3,
            "rook": 5,
            "queen": 9
        }

class Game:
    def __init__(self, game_type: str):
        if not isinstance(game_type, str):
            raise TypeError("Game type must be a string")
        if game_type not in ("pvp", "pve"):
            raise ValueError("Game type must be either pvp or pve")

        self.board = Board()
        self.rules = Rules()
        self.game_type = game_type
        self.game_state = "playing"
        self.winner = None
        self.current_turn = "white"
        self.white_material = 39
        self.black_material = 39
        self.white_captures: list[str] = []
        self.black_captures: list[str] = []

    def make_move(self, move: Move, promotion: str = "queen") -> bool:
        """
        After validating inputs:
        1: Make sure the piece moved matches the current turn color
        2: Validate the move. If it isn't valid, return False
        3: If it is valid, execute it, register capture if there is and switch turn
        4: If it is a promotion, promote the pawn
        5: Update game state
        """

        if not isinstance(move, Move):
            raise TypeError("Move must be of type core.move.Move")
        if not isinstance(promotion, str):
            raise TypeError("Promotion must be a string")
        if promotion not in ("queen", "rook", "knight", "bishop"):
            raise ValueError("Promoted piece must be one of the following: queen, rook, knight, bishop")

        if self.game_state == "ended":
            return False

        # 1
        piece = self.board.get_piece(move.from_row, move.from_col)
        if piece is None or piece.color != self.current_turn:
            return False

        # 2
        if not self.rules.validate_move(self.board, move):
            return False

        # 3
        captured_piece = self.board.move_piece(move)
        if captured_piece is not None:
            self._register_capture(captured_piece)

        # 4
        if piece.type == "pawn" and move.to_row in (0, 7):
            self.board.promote_pawn(move.to_row, move.to_col, promotion)
            if piece.color == "white":
                self.white_material += PIECE_VALUES[promotion] - PIECE_VALUES["pawn"]
            if piece.color == "black":
                self.black_material += PIECE_VALUES[promotion] - PIECE_VALUES["pawn"]

        # 5
        self._switch_turn()
        self._update_game_state()
        return True

    def _register_capture(self, piece: Piece) -> None:
        if not isinstance(piece, Piece):
            raise TypeError("Piece must be of type core.piece.Piece")

        if piece.type not in PIECE_VALUES:
            raise ValueError("Piece type must be one of the following: pawn, knight, bishop, rook, queen")

        if piece.color == "white":
            self.black_captures.append(piece.type)
            self.white_material -= PIECE_VALUES[piece.type]
        elif piece.color == "black":
            self.white_captures.append(piece.type)
            self.black_material -= PIECE_VALUES[piece.type]

    def _update_game_state(self) -> None:
        self.game_state, self.winner = self.rules.get_game_status(self.board)

    def _switch_turn(self) -> None:
        if self.current_turn == "white":
            self.current_turn = "black"
        elif self.current_turn == "black":
            self.current_turn = "white"
        else:
            raise ValueError("Turn must be either white or black")