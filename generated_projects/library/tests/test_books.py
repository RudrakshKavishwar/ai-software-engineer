import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings
from app.main import app
from app.schemas.books import BookCreate, BookUpdate
from app.services.books import create_book, get_book, update_book, delete_book
from app.db.models.books import Book
from app.db.session import SessionLocal

client = TestClient(app)

@pytest.fixture(scope="module")
def db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_book(db: Session):
    book_data = {"title": "Test Book", "author": "Test Author", "isbn": "1234567890", "quantity": 5}
    book = create_book(db, BookCreate(**book_data))
    assert book.title == book_data["title"]
    assert book.author == book_data["author"]
    assert book.isbn == book_data["isbn"]
    assert book.quantity == book_data["quantity"]

def test_get_book(db: Session):
    book_data = {"title": "Test Book 2", "author": "Test Author 2", "isbn": "0987654321", "quantity": 3}
    book = create_book(db, BookCreate(**book_data))
    retrieved_book = get_book(db, book.id)
    assert retrieved_book.id == book.id
    assert retrieved_book.title == book_data["title"]

def test_update_book(db: Session):
    book_data = {"title": "Original Title", "author": "Original Author", "isbn": "1111111111", "quantity": 1}
    book = create_book(db, BookCreate(**book_data))
    
    update_data = {"title": "Updated Title", "quantity": 10}
    updated_book = update_book(db, book.id, BookUpdate(**update_data))
    
    assert updated_book.title == update_data["title"]
    assert updated_book.quantity == update_data["quantity"]
    assert updated_book.author == book_data["author"]  # Should remain unchanged

def test_delete_book(db: Session):
    book_data = {"title": "To Delete", "author": "Delete Author", "isbn": "2222222222", "quantity": 2}
    book = create_book(db, BookCreate(**book_data))
    
    deleted_book = delete_book(db, book.id)
    assert deleted_book.id == book.id
    
    retrieved_book = get_book(db, book.id)
    assert retrieved_book is None

def test_api_create_book():
    book_data = {"title": "API Test Book", "author": "API Author", "isbn": "3333333333", "quantity": 7}
    response = client.post(f"{settings.API_V1_STR}/books/", json=book_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == book_data["title"]
    assert "id" in data

def test_api_get_book():
    # First create a book to retrieve
    book_data = {"title": "API Get Book", "author": "API Get Author", "isbn": "4444444444", "quantity": 4}
    create_response = client.post(f"{settings.API_V1_STR}/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    response = client.get(f"{settings.API_V1_STR}/books/{book_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == book_id
    assert data["title"] == book_data["title"]

def test_api_update_book():
    # First create a book to update
    book_data = {"title": "Before Update", "author": "Before Author", "isbn": "5555555555", "quantity": 1}
    create_response = client.post(f"{settings.API_V1_STR}/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    update_data = {"title": "After Update", "quantity": 5}
    response = client.put(f"{settings.API_V1_STR}/books/{book_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["quantity"] == update_data["quantity"]

def test_api_delete_book():
    # First create a book to delete
    book_data = {"title": "To Delete", "author": "Delete Author", "isbn": "6666666666", "quantity": 2}
    create_response = client.post(f"{settings.API_V1_STR}/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    response = client.delete(f"{settings.API_V1_STR}/books/{book_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == book_id
    
    # Verify it's deleted
    get_response = client.get(f"{settings.API_V1_STR}/books/{book_id}")
    assert get_response.status_code == 404