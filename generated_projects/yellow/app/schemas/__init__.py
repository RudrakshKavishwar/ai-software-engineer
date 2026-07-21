from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class GameBase(BaseModel):
    id: int
    player_name: str
    score: int
    created_at: datetime

class GameCreate(GameBase):
    pass

class GameUpdate(BaseModel):
    player_name: Optional[str] = None
    score: Optional[int] = None

class Game(GameBase):
    class Config:
        orm_mode = True