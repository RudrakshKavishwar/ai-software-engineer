import random
from typing import List, Tuple

from app.game.models import GameState

def generate_food_position(game_state: GameState) -> Tuple[int, int]:
    max_x = game_state.grid_size - 1
    max_y = game_state.grid_size - 1
    while True:
        food_x = random.randint(0, max_x)
        food_y = random.randint(0, max_y)
        if (food_x, food_y) not in game_state.snake:
            return (food_x, food_y)

def is_collision(position: Tuple[int, int], snake: List[Tuple[int, int]]) -> bool:
    return position in snake

def move_snake(direction: str, snake: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    head_x, head_y = snake[0]
    if direction == "UP":
        new_head = (head_x, head_y - 1)
    elif direction == "DOWN":
        new_head = (head_x, head_y + 1)
    elif direction == "LEFT":
        new_head = (head_x - 1, head_y)
    elif direction == "RIGHT":
        new_head = (head_x + 1, head_y)
    else:
        raise ValueError("Invalid direction")
    return [new_head] + snake[:-1]

def grow_snake(direction: str, snake: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    tail_x, tail_y = snake[-1]
    if direction == "UP":
        new_tail = (tail_x, tail_y + 1)
    elif direction == "DOWN":
        new_tail = (tail_x, tail_y - 1)
    elif direction == "LEFT":
        new_tail = (tail_x + 1, tail_y)
    elif direction == "RIGHT":
        new_tail = (tail_x - 1, tail_y)
    else:
        raise ValueError("Invalid direction")
    return snake + [new_tail]