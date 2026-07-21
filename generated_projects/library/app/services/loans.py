from datetime import datetime, timedelta
from typing import List, Optional

from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models.loans import Loan
from app.db.models.books import Book
from app.db.models.users import User
from app.schemas.loans import LoanCreate, LoanUpdate, LoanOut


class LoanService:
    @staticmethod
    def get_loan(db: Session, loan_id: int) -> Optional[Loan]:
        return db.query(Loan).filter(Loan.id == loan_id).first()

    @staticmethod
    def get_loans(db: Session, skip: int = 0, limit: int = 100) -> List[Loan]:
        return db.query(Loan).offset(skip).limit(limit).all()

    @staticmethod
    def create_loan(db: Session, loan_in: LoanCreate) -> Loan:
        book = db.query(Book).filter(Book.id == loan_in.book_id).first()
        if not book or not book.available:
            raise ValueError("Book not available for loan")

        user = db.query(User).filter(User.id == loan_in.user_id).first()
        if not user:
            raise ValueError("User not found")

        due_date = datetime.utcnow() + timedelta(days=settings.LOAN_PERIOD_DAYS)
        
        db_loan = Loan(
            book_id=loan_in.book_id,
            user_id=loan_in.user_id,
            loan_date=datetime.utcnow(),
            due_date=due_date,
            returned=False
        )
        
        book.available = False
        db.add(db_loan)
        db.commit()
        db.refresh(db_loan)
        return db_loan

    @staticmethod
    def update_loan(db: Session, loan_id: int, loan_in: LoanUpdate) -> Optional[Loan]:
        db_loan = db.query(Loan).filter(Loan.id == loan_id).first()
        if not db_loan:
            return None

        if loan_in.returned and not db_loan.returned:
            book = db.query(Book).filter(Book.id == db_loan.book_id).first()
            if book:
                book.available = True
            db_loan.return_date = datetime.utcnow()

        for field, value in loan_in.dict(exclude_unset=True).items():
            setattr(db_loan, field, value)

        db.commit()
        db.refresh(db_loan)
        return db_loan

    @staticmethod
    def delete_loan(db: Session, loan_id: int) -> bool:
        db_loan = db.query(Loan).filter(Loan.id == loan_id).first()
        if not db_loan:
            return False

        if not db_loan.returned:
            book = db.query(Book).filter(Book.id == db_loan.book_id).first()
            if book:
                book.available = True

        db.delete(db_loan)
        db.commit()
        return True

    @staticmethod
    def get_user_loans(db: Session, user_id: int) -> List[Loan]:
        return db.query(Loan).filter(Loan.user_id == user_id).all()

    @staticmethod
    def get_book_loans(db: Session, book_id: int) -> List[Loan]:
        return db.query(Loan).filter(Loan.book_id == book_id).all()