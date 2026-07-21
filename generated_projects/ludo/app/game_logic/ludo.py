import random
from typing import List, Dict, Optional
from enum import Enum
from datetime import datetime
from app.models.game import Game
from app.models.player import Player
from app.schemas.game import GameCreate, GameState

class PieceColor(Enum):
    RED = "red"
    GREEN = "green"
    BLUE = "blue"
    YELLOW = "yellow"

class PieceStatus(Enum):
    HOME = "home"
    PLAYING = "playing"
    FINISHED = "finished"

class LudoGame:
    def __init__(self, game_data: GameCreate):
        self.game_id = game_data.game_id
        self.players = game_data.players
        self.board_size = 52  # Standard Ludo board
        self.safe_spots = [0, 8, 13, 21, 26, 34, 39, 47]  # Star positions
        self.pieces_per_player = 4
        self.state = GameState.WAITING
        self.current_player = None
        self.dice_roll = None
        self.board = self._initialize_board()

    def _initialize_board(self) -> Dict[str, List[Dict]]:
        board = {}
        for player in self.players:
            board[player.color.value] = [
                {"id": i, "position": -1, "status": PieceStatus.HOME.value}
                for i in range(self.pieces_per_player)
            ]
        return board

    def start_game(self) -> None:
        if len(self.players) < 2:
            raise ValueError("Minimum 2 players required to start")
        self.state = GameState.PLAYING
        self.current_player = random.choice(self.players)
        return {"message": f"Game started with {len(self.players)} players"}

    def roll_dice(self, player_id: int) -> int:
        if self.state != GameState.PLAYING:
            raise ValueError("Game is not in playing state")
        if player_id != self.current_player.id:
            raise ValueError("Not your turn")

        self.dice_roll = random.randint(1, 6)
        return self.dice_roll

    def move_piece(self, player_id: int, piece_id: int) -> Dict:
        if self.dice_roll is None:
            raise ValueError("Roll the dice first")
        if player_id != self.current_player.id:
            raise ValueError("Not your turn")

        player_color = next(p.color for p in self.players if p.id == player_id)
        piece = self.board[player_color][piece_id]

        if piece["status"] == PieceStatus.HOME.value:
            if self.dice_roll == 6:
                piece["status"] = PieceStatus.PLAYING.value
                piece["position"] = 0
            else:
                raise ValueError("Need a 6 to move piece from home")
        else:
            new_position = piece["position"] + self.dice_roll
            if new_position >= self.board_size:
                piece["status"] = PieceStatus.FINISHED.value
            else:
                piece["position"] = new_position
                self._handle_collision(player_color, piece_id, new_position)

        self.dice_roll = None
        self._switch_player()
        return {"new_position": piece["position"], "status": piece["status"]}

    def _handle_collision(self, player_color: str, piece_id: int, position: int) -> None:
        if position in self.safe_spots:
            return

        for color, pieces in self.board.items():
            if color == player_color:
                continue
            for idx, piece in enumerate(pieces):
                if piece["position"] == position and piece["status"] == PieceStatus.PLAYING.value:
                    self.board[color][idx]["position"] = -1
                    self.board[color][idx]["status"] = PieceStatus.HOME.value
                    break

    def _switch_player(self) -> None:
        if self.dice_roll != 6:
            current_idx = self.players.index(self.current_player)
            next_idx = (current_idx + 1) % len(self.players)
            self.current_player = self.players[next_idx]

    def get_game_state(self) -> Dict:
        return {
            "game_id": self.game_id,
            "state": self.state,
            "current_player": self.current_player.id,
            "board": self.board,
            "last_dice_roll": self.dice_roll
        }