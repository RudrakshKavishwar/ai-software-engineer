from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from enum import Enum

class GroceryStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class GroceryBase(BaseModel):
    name: str
    quantity: int
    status: GroceryStatus = GroceryStatus.ACTIVE

class GroceryCreate(GroceryBase):
    pass

class GroceryUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[int] = None
    status: Optional[GroceryStatus] = None

class Grocery(GroceryBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class GroceryList(BaseModel):
    items: List[Grocery]
    total: int