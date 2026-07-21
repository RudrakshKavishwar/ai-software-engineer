from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.models.base import get_db
from app.models.grocery import Grocery
from app.schemas.grocery import GroceryCreate, GroceryUpdate, GroceryResponse

router = APIRouter()

@router.post("/", response_model=GroceryResponse)
def create_grocery(grocery: GroceryCreate, db: Session = Depends(get_db)):
    db_grocery = Grocery(**grocery.dict())
    db.add(db_grocery)
    db.commit()
    db.refresh(db_grocery)
    return db_grocery

@router.get("/", response_model=List[GroceryResponse])
def read_groceries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Grocery).offset(skip).limit(limit).all()

@router.get("/{grocery_id}", response_model=GroceryResponse)
def read_grocery(grocery_id: int, db: Session = Depends(get_db)):
    db_grocery = db.query(Grocery).filter(Grocery.id == grocery_id).first()
    if db_grocery is None:
        raise HTTPException(status_code=404, detail="Grocery not found")
    return db_grocery

@router.put("/{grocery_id}", response_model=GroceryResponse)
def update_grocery(grocery_id: int, grocery: GroceryUpdate, db: Session = Depends(get_db)):
    db_grocery = db.query(Grocery).filter(Grocery.id == grocery_id).first()
    if db_grocery is None:
        raise HTTPException(status_code=404, detail="Grocery not found")
    
    for field, value in grocery.dict(exclude_unset=True).items():
        setattr(db_grocery, field, value)
    
    db.commit()
    db.refresh(db_grocery)
    return db_grocery

@router.delete("/{grocery_id}", response_model=GroceryResponse)
def delete_grocery(grocery_id: int, db: Session = Depends(get_db)):
    db_grocery = db.query(Grocery).filter(Grocery.id == grocery_id).first()
    if db_grocery is None:
        raise HTTPException(status_code=404, detail="Grocery not found")
    
    db.delete(db_grocery)
    db.commit()
    return db_grocery