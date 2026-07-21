from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class TodoBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="The title of the todo item")
    description: Optional[str] = Field(None, description="Detailed description of the todo item")
    is_completed: bool = Field(default=False, description="Status showing whether the todo item is completed")


class TodoCreate(TodoBase):
    pass


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255, description="The title of the todo item")
    description: Optional[str] = Field(None, description="Detailed description of the todo item")
    is_completed: Optional[bool] = Field(None, description="Status showing whether the todo item is completed")


class Todo(TodoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)