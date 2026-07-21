from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class PasswordBase(BaseModel):
    website: str
    username: str
    password: str
    notes: Optional[str] = None

class PasswordCreate(PasswordBase):
    pass

class PasswordUpdate(BaseModel):
    website: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    notes: Optional[str] = None

class Password(PasswordBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None