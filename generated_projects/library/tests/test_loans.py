import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.main import app
from app.db.models.loans import Loan
from app.db.models.books import Book
from app.db.models.users import User
from app.schemas.loans import LoanCreate, LoanUpdate
from app.services.loans import create_loan, update_loan, delete_loan, get_loan
from app.db.session import SessionLocal
from app.utils.dependencies import get_db

client = TestClient(app)

@pytest.fixture(scope="module")
def db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def test_book(db: Session):
    book = Book(title="Test Book", author="Test Author", isbn="1234567890", published_date=datetime.now())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

@pytest.fixture
def test_user(db: Session):
    user = User(username="testuser", email="test@example.com", hashed_password="hashedpassword")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@pytest.fixture
def test_loan(db: Session, test_book: Book, test_user: User):
    loan = Loan(book_id=test_book.id, user_id=test_user.id, loan_date=datetime.now(), due_date=datetime.now() + timedelta(days=14))
    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan

def test_create_loan(db: Session, test_book: Book, test_user: User):
    loan_data = LoanCreate(book_id=test_book.id, user_id=test_user.id)
    loan = create_loan(db, loan_data)
    assert loan.book_id == test_book.id
    assert loan.user_id == test_user.id
    assert loan.loan_date is not None
    assert loan.due_date is not None

def test_get_loan(db: Session, test_loan: Loan):
    loan = get_loan(db, test_loan.id)
    assert loan.id == test_loan.id
    assert loan.book_id == test_loan.book_id
    assert loan.user_id == test_loan.user_id

def test_update_loan(db: Session, test_loan: Loan):
    update_data = LoanUpdate(returned=True)
    updated_loan = update_loan(db, test_loan.id, update_data)
    assert updated_loan.returned == True

def test_delete_loan(db: Session, test_loan: Loan):
    delete_loan(db, test_loan.id)
    loan = get_loan(db, test_loan.id)
    assert loan is None

def test_create_loan_api(db: Session, test_book: Book, test_user: User):
    loan_data = {"book_id": test_book.id, "user_id": test_user.id}
    response = client.post("/api/v1/loans/", json=loan_data)
    assert response.status_code == 200
    assert response.json()["book_id"] == test_book.id
    assert response.json()["user_id"] == test_user.id

def test_get_loan_api(db: Session, test_loan: Loan):
    response = client.get(f"/api/v1/loans/{test_loan.id}")
    assert response.status_code == 200
    assert response.json()["id"] == test_loan.id

def test_update_loan_api(db: Session, test_loan: Loan):
    update_data = {"returned": True}
    response = client.put(f"/api/v1/loans/{test_loan.id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["returned"] == True

def test_delete_loan_api(db: Session, test_loan: Loan):
    response = client.delete(f"/api/v1/loans/{test_loan.id}")
    assert response.status_code == 200
    response = client.get(f"/api/v1/loans/{test_loan.id}")
    assert response.status_code == 404