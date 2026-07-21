from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class GroceryBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    price: float = Field(..., gt=0)
    quantity: int = Field(..., ge=0)
    category: str = Field(..., max_length=50)

class GroceryCreate(GroceryBase):
    pass

class GroceryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, ge=0)
    category: Optional[str] = Field(None, max_length=50)

class Grocery(GroceryBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True