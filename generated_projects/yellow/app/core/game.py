import random
from typing import List, Tuple, Optional
from enum import Enum, auto

class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

class GameState(Enum):
    READY = auto()
    RUNNING = auto()
    PAUSED = auto()
    GAME_OVER = auto()

class SnakeGame:
    def __init__(self, width: int = 20, height: int = 20):
        self.width = width
        self.height = height
        self.reset_game()

    def reset_game(self) -> None:
        self.snake: List[Tuple[int, int]] = [(self.width // 2, self.height // 2)]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.food = self._generate_food()
        self.score = 0
        self.state = GameState.READY

    def _generate_food(self) -> Tuple[int, int]:
        while True:
            food = (random.randint(0, self.width - 1), random.randint(0, self.height - 1))
            if food not in self.snake:
                return food

    def start_game(self) -> None:
        if self.state == GameState.READY or self.state == GameState.GAME_OVER:
            self.reset_game()
            self.state = GameState.RUNNING

    def pause_game(self) -> None:
        if self.state == GameState.RUNNING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.RUNNING

    def change_direction(self, new_direction: Direction) -> None:
        if (
            (new_direction == Direction.UP and self.direction != Direction.DOWN) or
            (new_direction == Direction.DOWN and self.direction != Direction.UP) or
            (new_direction == Direction.LEFT and self.direction != Direction.RIGHT) or
            (new_direction == Direction.RIGHT and self.direction != Direction.LEFT)
        ):
            self.next_direction = new_direction

    def update(self) -> None:
        if self.state != GameState.RUNNING:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        if self.direction == Direction.UP:
            head_y -= 1
        elif self.direction == Direction.DOWN:
            head_y += 1
        elif self.direction == Direction.LEFT:
            head_x -= 1
        elif self.direction == Direction.RIGHT:
            head_x += 1

        # Check wall collision
        if head_x < 0 or head_x >= self.width or head_y < 0 or head_y >= self.height:
            self.state = GameState.GAME_OVER
            return

        # Check self collision
        if (head_x, head_y) in self.snake[:-1]:
            self.state = GameState.GAME_OVER
            return

        new_head = (head_x, head_y)
        self.snake.insert(0, new_head)

        # Check food collision
        if new_head == self.food:
            self.score += 1
            self.food = self._generate_food()
        else:
            self.snake.pop()

    def get_game_state(self) -> dict:
        return {
            "snake": self.snake,
            "food": self.food,
            "score": self.score,
            "state": self.state.name,
            "width": self.width,
            "height": self.height
        }