from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas.medical_record import MedicalRecordCreate, MedicalRecord
from app.models.medical_record import MedicalRecord as MedicalRecordModel
from app.database import get_db

router = APIRouter(
    prefix="/medical-records",
    tags=["medical_records"]
)

@router.post("/", response_model=MedicalRecord)
def create_medical_record(medical_record: MedicalRecordCreate, db: Session = Depends(get_db)):
    db_medical_record = MedicalRecordModel(**medical_record.dict())
    db.add(db_medical_record)
    db.commit()
    db.refresh(db_medical_record)
    return db_medical_record

@router.get("/", response_model=List[MedicalRecord])
def read_medical_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    medical_records = db.query(MedicalRecordModel).offset(skip).limit(limit).all()
    return medical_records

@router.get("/{medical_record_id}", response_model=MedicalRecord)
def read_medical_record(medical_record_id: int, db: Session = Depends(get_db)):
    medical_record = db.query(MedicalRecordModel).filter(MedicalRecordModel.id == medical_record_id).first()
    if medical_record is None:
        raise HTTPException(status_code=404, detail="Medical record not found")
    return medical_record

@router.put("/{medical_record_id}", response_model=MedicalRecord)
def update_medical_record(medical_record_id: int, medical_record: MedicalRecordCreate, db: Session = Depends(get_db)):
    db_medical_record = db.query(MedicalRecordModel).filter(MedicalRecordModel.id == medical_record_id).first()
    if db_medical_record is None:
        raise HTTPException(status_code=404, detail="Medical record not found")
    
    for key, value in medical_record.dict().items():
        setattr(db_medical_record, key, value)
    
    db.commit()
    db.refresh(db_medical_record)
    return db_medical_record

@router.delete("/{medical_record_id}")
def delete_medical_record(medical_record_id: int, db: Session = Depends(get_db)):
    medical_record = db.query(MedicalRecordModel).filter(MedicalRecordModel.id == medical_record_id).first()
    if medical_record is None:
        raise HTTPException(status_code=404, detail="Medical record not found")
    
    db.delete(medical_record)
    db.commit()
    return {"message": "Medical record deleted successfully"}