from sqlalchemy.orm import Session

from app.models.grocery import Grocery
from app.schemas.grocery import GroceryCreate, GroceryUpdate

def get_grocery(db: Session, grocery_id: int):
    return db.query(Grocery).filter(Grocery.id == grocery_id).first()

def get_groceries(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Grocery).offset(skip).limit(limit).all()

def create_grocery(db: Session, grocery: GroceryCreate):
    db_grocery = Grocery(**grocery.dict())
    db.add(db_grocery)
    db.commit()
    db.refresh(db_grocery)
    return db_grocery

def update_grocery(db: Session, grocery_id: int, grocery: GroceryUpdate):
    db_grocery = get_grocery(db, grocery_id)
    if db_grocery:
        update_data = grocery.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_grocery, key, value)
        db.commit()
        db.refresh(db_grocery)
    return db_grocery

def delete_grocery(db: Session, grocery_id: int):
    db_grocery = get_grocery(db, grocery_id)
    if db_grocery:
        db.delete(db_grocery)
        db.commit()
    return db_grocery