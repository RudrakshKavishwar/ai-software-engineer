from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import DailySteps
from app.schemas import DailyStepsCreate, DailyStepsResponse

router = APIRouter(prefix="/steps", tags=["steps"])

@router.post("/", response_model=DailyStepsResponse)
def create_daily_steps(steps: DailyStepsCreate, db: Session = Depends(get_db)):
    db_steps = DailySteps(**steps.dict())
    db.add(db_steps)
    db.commit()
    db.refresh(db_steps)
    return db_steps

@router.get("/{user_id}", response_model=DailyStepsResponse)
def get_daily_steps(user_id: int, db: Session = Depends(get_db)):
    db_steps = db.query(DailySteps).filter(DailySteps.user_id == user_id).first()
    if db_steps is None:
        raise HTTPException(status_code=404, detail="Steps not found")
    return db_steps

@router.put("/{user_id}", response_model=DailyStepsResponse)
def update_daily_steps(user_id: int, steps: DailyStepsCreate, db: Session = Depends(get_db)):
    db_steps = db.query(DailySteps).filter(DailySteps.user_id == user_id).first()
    if db_steps is None:
        raise HTTPException(status_code=404, detail="Steps not found")
    for key, value in steps.dict().items():
        setattr(db_steps, key, value)
    db.commit()
    db.refresh(db_steps)
    return db_steps

@router.delete("/{user_id}")
def delete_daily_steps(user_id: int, db: Session = Depends(get_db)):
    db_steps = db.query(DailySteps).filter(DailySteps.user_id == user_id).first()
    if db_steps is None:
        raise HTTPException(status_code=404, detail="Steps not found")
    db.delete(db_steps)
    db.commit()
    return {"message": "Steps deleted"}