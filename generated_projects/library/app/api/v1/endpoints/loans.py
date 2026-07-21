from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.config import get_db
from app.schemas.loans import LoanCreate, LoanUpdate, LoanOut
from app.services.loans import create_loan, get_loan, get_loans, update_loan, delete_loan

router = APIRouter()

@router.post("/", response_model=LoanOut)
def create_new_loan(loan: LoanCreate, db: Session = Depends(get_db)):
    return create_loan(db=db, loan=loan)

@router.get("/{loan_id}", response_model=LoanOut)
def read_loan(loan_id: int, db: Session = Depends(get_db)):
    db_loan = get_loan(db, loan_id=loan_id)
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    return db_loan

@router.get("/", response_model=List[LoanOut])
def read_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    loans = get_loans(db, skip=skip, limit=limit)
    return loans

@router.put("/{loan_id}", response_model=LoanOut)
def update_existing_loan(loan_id: int, loan: LoanUpdate, db: Session = Depends(get_db)):
    db_loan = update_loan(db, loan_id=loan_id, loan=loan)
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    return db_loan

@router.delete("/{loan_id}", response_model=LoanOut)
def delete_existing_loan(loan_id: int, db: Session = Depends(get_db)):
    db_loan = delete_loan(db, loan_id=loan_id)
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    return db_loan