from typing import Optional
from pydantic import BaseModel, UUID4
from datetime import datetime

class PlayerBase(BaseModel):
    name: str
    color: str

class PlayerCreate(PlayerBase):
    pass

class PlayerUpdate(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None

class PlayerInDBBase(PlayerBase):
    id: UUID4
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Player(PlayerInDBBase):
    pass

class PlayerInDB(PlayerInDBBase):
    pass