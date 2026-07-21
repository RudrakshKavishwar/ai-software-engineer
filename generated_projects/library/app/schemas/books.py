from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class BookBase(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    isbn: str = Field(..., max_length=13)
    publication_date: date
    genre: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    author: Optional[str] = Field(None, max_length=255)
    isbn: Optional[str] = Field(None, max_length=13)
    publication_date: Optional[date]
    genre: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)

class BookInDB(BookBase):
    id: int

    class Config:
        orm_mode = True

class Book(BookInDB):
    pass