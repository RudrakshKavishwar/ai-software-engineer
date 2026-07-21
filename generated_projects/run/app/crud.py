from typing import List, Optional
from sqlalchemy.orm import Session
from datetime import date

from app import models, schemas


def create_steps(db: Session, steps: schemas.StepsCreate) -> models.Steps:
    db_steps = models.Steps(**steps.dict())
    db.add(db_steps)
    db.commit()
    db.refresh(db_steps)
    return db_steps


def get_steps(db: Session, steps_id: int) -> Optional[models.Steps]:
    return db.query(models.Steps).filter(models.Steps.id == steps_id).first()


def get_steps_by_date(db: Session, steps_date: date) -> Optional[models.Steps]:
    return db.query(models.Steps).filter(models.Steps.date == steps_date).first()


def get_all_steps(db: Session, skip: int = 0, limit: int = 100) -> List[models.Steps]:
    return db.query(models.Steps).offset(skip).limit(limit).all()


def update_steps(db: Session, steps_id: int, steps: schemas.StepsUpdate) -> Optional[models.Steps]:
    db_steps = get_steps(db, steps_id)
    if db_steps:
        for field, value in steps.dict(exclude_unset=True).items():
            setattr(db_steps, field, value)
        db.commit()
        db.refresh(db_steps)
    return db_steps


def delete_steps(db: Session, steps_id: int) -> bool:
    db_steps = get_steps(db, steps_id)
    if db_steps:
        db.delete(db_steps)
        db.commit()
        return True
    return False