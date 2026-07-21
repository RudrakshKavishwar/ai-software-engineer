from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.db.models.books import Book
from app.schemas.books import BookCreate, BookUpdate, BookInDB

def get_book(db: Session, book_id: int) -> Optional[BookInDB]:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return BookInDB.from_orm(db_book)

def get_books(db: Session, skip: int = 0, limit: int = 100) -> List[BookInDB]:
    db_books = db.query(Book).offset(skip).limit(limit).all()
    return [BookInDB.from_orm(db_book) for db_book in db_books]

def create_book(db: Session, book: BookCreate) -> BookInDB:
    db_book = Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return BookInDB.from_orm(db_book)

def update_book(db: Session, book_id: int, book: BookUpdate) -> Optional[BookInDB]:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    update_data = book.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_book, field, value)
    db.commit()
    db.refresh(db_book)
    return BookInDB.from_orm(db_book)

def delete_book(db: Session, book_id: int) -> None:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    db.delete(db_book)
    db.commit()