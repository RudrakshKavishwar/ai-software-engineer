from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.models.garbage_model import Garbage
from app.schemas.garbage_schema import GarbageCreate, GarbageResponse
from app.services.garbage_service import (
    create_garbage,
    get_garbage,
    get_all_garbage,
    update_garbage,
    delete_garbage
)

router = APIRouter()

@router.post("/", response_model=GarbageResponse)
def create_garbage_route(garbage: GarbageCreate, db: Session = Depends(get_db)):
    return create_garbage(db=db, garbage=garbage)

@router.get("/{garbage_id}", response_model=GarbageResponse)
def read_garbage_route(garbage_id: int, db: Session = Depends(get_db)):
    db_garbage = get_garbage(db, garbage_id=garbage_id)
    if db_garbage is None:
        raise HTTPException(status_code=404, detail="Garbage not found")
    return db_garbage

@router.get("/", response_model=List[GarbageResponse])
def read_all_garbage_route(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_garbage(db, skip=skip, limit=limit)

@router.put("/{garbage_id}", response_model=GarbageResponse)
def update_garbage_route(garbage_id: int, garbage: GarbageCreate, db: Session = Depends(get_db)):
    db_garbage = update_garbage(db, garbage_id=garbage_id, garbage=garbage)
    if db_garbage is None:
        raise HTTPException(status_code=404, detail="Garbage not found")
    return db_garbage

@router.delete("/{garbage_id}", response_model=GarbageResponse)
def delete_garbage_route(garbage_id: int, db: Session = Depends(get_db)):
    db_garbage = delete_garbage(db, garbage_id=garbage_id)
    if db_garbage is None:
        raise HTTPException(status_code=404, detail="Garbage not found")
    return db_garbage