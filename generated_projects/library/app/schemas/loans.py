from datetime import datetime
from typing import Optional
from pydantic import BaseModel, UUID4
from .books import BookOut
from .users import UserOut


class LoanBase(BaseModel):
    book_id: UUID4
    user_id: UUID4
    loan_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None


class LoanCreate(LoanBase):
    pass


class LoanUpdate(BaseModel):
    return_date: Optional[datetime] = None


class LoanOut(LoanBase):
    id: UUID4
    book: BookOut
    user: UserOut

    class Config:
        from_attributes = True