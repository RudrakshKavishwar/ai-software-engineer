from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.patient import PatientCreate, PatientUpdate, Patient
from app.services.patient_service import PatientService

router = APIRouter(prefix="/patients", tags=["patients"])

@router.post("/", response_model=Patient)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    return PatientService.create_patient(db, patient)

@router.get("/", response_model=list[Patient])
def get_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return PatientService.get_patients(db, skip, limit)

@router.get("/{patient_id}", response_model=Patient)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = PatientService.get_patient(db, patient_id)
    if patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient

@router.put("/{patient_id}", response_model=Patient)
def update_patient(patient_id: int, patient: PatientUpdate, db: Session = Depends(get_db)):
    updated_patient = PatientService.update_patient(db, patient_id, patient)
    if updated_patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    return updated_patient

@router.delete("/{patient_id}")
def delete_patient(patient_id: int, db: Session = Depends(get_db)):
    if PatientService.delete_patient(db, patient_id):
        return {"message": "Patient deleted"}
    raise HTTPException(status_code=404, detail="Patient not found")