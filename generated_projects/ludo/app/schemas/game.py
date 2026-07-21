from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, UUID4
from enum import Enum

class GameStatus(str, Enum):
    WAITING = "WAITING"
    STARTED = "STARTED"
    COMPLETED = "COMPLETED"

class GameBase(BaseModel):
    name: str
    max_players: int = 4
    status: GameStatus = GameStatus.WAITING

class GameCreate(GameBase):
    pass

class GameUpdate(BaseModel):
    name: Optional[str] = None
    max_players: Optional[int] = None
    status: Optional[GameStatus] = None

class Game(GameBase):
    id: UUID4
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class GameWithPlayers(Game):
    players: List['Player']  # noqa: F821

    class Config:
        orm_mode = True