from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class StepBase(BaseModel):
    date: date
    steps: int = Field(..., gt=0, description="Number of steps must be positive")


class StepCreate(StepBase):
    pass


class StepUpdate(BaseModel):
    steps: Optional[int] = Field(None, gt=0, description="Number of steps must be positive")


class Step(StepBase):
    id: int

    class Config:
        orm_mode = True