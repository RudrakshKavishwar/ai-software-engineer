from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SnakeGameCreate(BaseModel):
    player_name: str
    grid_size: int
    initial_length: int

class SnakeGameUpdate(BaseModel):
    score: int
    game_over: bool

class SnakeGameResponse(BaseModel):
    id: int
    player_name: str
    grid_size: int
    initial_length: int
    score: int
    game_over: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class SnakeGameScoreUpdate(BaseModel):
    score: int

class SnakeGameGameOver(BaseModel):
    game_over: bool = True