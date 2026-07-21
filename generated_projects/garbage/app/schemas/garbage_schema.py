from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class GarbageCreate(BaseModel):
    type: str = Field(..., max_length=100, description="Type of garbage")
    weight: float = Field(..., gt=0, description="Weight of garbage in kg")
    location: str = Field(..., max_length=255, description="Location where garbage was collected")
    collected_at: datetime = Field(default_factory=datetime.utcnow, description="Timestamp of collection")

class GarbageUpdate(BaseModel):
    type: Optional[str] = Field(None, max_length=100, description="Type of garbage")
    weight: Optional[float] = Field(None, gt=0, description="Weight of garbage in kg")
    location: Optional[str] = Field(None, max_length=255, description="Location where garbage was collected")

class GarbageOut(GarbageCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True