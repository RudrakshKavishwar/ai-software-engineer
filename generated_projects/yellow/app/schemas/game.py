from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class Direction(str, Enum):
    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"

class GameCreate(BaseModel):
    width: int
    height: int
    initial_snake_length: int = 3

class GameState(BaseModel):
    id: int
    width: int
    height: int
    score: int
    snake_positions: list[tuple[int, int]]
    food_position: tuple[int, int]
    is_over: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class MoveInput(BaseModel):
    direction: Direction

class GameScore(BaseModel):
    id: int
    score: int
    created_at: datetime

    class Config:
        orm_mode = True

class GameList(BaseModel):
    games: list[GameScore]
    count: int