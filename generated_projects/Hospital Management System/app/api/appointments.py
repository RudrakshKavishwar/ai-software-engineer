from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentSchema
from app.services.appointment_service import (
    create_appointment,
    get_appointment,
    get_appointments,
    update_appointment,
    delete_appointment,
)

router = APIRouter(prefix="/api/appointments", tags=["appointments"])

@router.post("/", response_model=AppointmentSchema)
def create_new_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    try:
        return create_appointment(db=db, appointment=appointment)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[AppointmentSchema])
def read_appointments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    appointments = get_appointments(db, skip=skip, limit=limit)
    return appointments

@router.get("/{appointment_id}", response_model=AppointmentSchema)
def read_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = get_appointment(db, appointment_id=appointment_id)
    if appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment

@router.put("/{appointment_id}", response_model=AppointmentSchema)
def update_existing_appointment(
    appointment_id: int, appointment: AppointmentCreate, db: Session = Depends(get_db)
):
    db_appointment = get_appointment(db, appointment_id=appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return update_appointment(db=db, appointment_id=appointment_id, appointment=appointment)

@router.delete("/{appointment_id}", response_model=AppointmentSchema)
def delete_existing_appointment(appointment_id: int, db: Session = Depends(get_db)):
    db_appointment = get_appointment(db, appointment_id=appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return delete_appointment(db=db, appointment_id=appointment_id)