from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.garbage_model import Garbage
from app.schemas.garbage_schema import GarbageCreate, GarbageUpdate, GarbageResponse
from app.db.database import get_db

class GarbageService:
    def __init__(self, db_session: Session):
        self.db = db_session

    def create_garbage(self, garbage_data: GarbageCreate) -> GarbageResponse:
        new_garbage = Garbage(**garbage_data.dict())
        self.db.add(new_garbage)
        self.db.commit()
        self.db.refresh(new_garbage)
        return GarbageResponse.from_orm(new_garbage)

    def get_garbage(self, garbage_id: int) -> GarbageResponse:
        garbage = self.db.query(Garbage).filter(Garbage.id == garbage_id).first()
        if not garbage:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Garbage not found"
            )
        return GarbageResponse.from_orm(garbage)

    def get_all_garbage(self) -> List[GarbageResponse]:
        garbage_list = self.db.query(Garbage).all()
        return [GarbageResponse.from_orm(garbage) for garbage in garbage_list]

    def update_garbage(self, garbage_id: int, garbage_data: GarbageUpdate) -> GarbageResponse:
        garbage = self.db.query(Garbage).filter(Garbage.id == garbage_id).first()
        if not garbage:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Garbage not found"
            )

        update_data = garbage_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(garbage, field, value)

        self.db.commit()
        self.db.refresh(garbage)
        return GarbageResponse.from_orm(garbage)

    def delete_garbage(self, garbage_id: int) -> None:
        garbage = self.db.query(Garbage).filter(Garbage.id == garbage_id).first()
        if not garbage:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Garbage not found"
            )
        self.db.delete(garbage)
        self.db.commit()

def get_garbage_service():
    return GarbageService(next(get_db()))