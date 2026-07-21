from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from sqlalchemy import Column, String, DateTime, Integer, func
from sqlalchemy.orm import declarative_base

from app.db.database import Base

class GarbageModel(Base):
    __tablename__ = "garbage"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    weight = Column(String, nullable=False)
    location = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

class GarbageCreate(BaseModel):
    name: str
    type: str
    weight: str
    location: str

class GarbageUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    weight: Optional[str] = None
    location: Optional[str] = None

class GarbageResponse(BaseModel):
    id: int
    name: str
    type: str
    weight: str
    location: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True