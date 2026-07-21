from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate, Appointment as AppointmentSchema
from app.database.database import get_db

def create_appointment(db: Session, appointment: AppointmentCreate) -> AppointmentSchema:
    db_appointment = Appointment(**appointment.dict())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def get_appointment(db: Session, appointment_id: int) -> Optional[AppointmentSchema]:
    return db.query(Appointment).filter(Appointment.id == appointment_id).first()

def get_appointments(db: Session, skip: int = 0, limit: int = 100) -> List[AppointmentSchema]:
    return db.query(Appointment).offset(skip).limit(limit).all()

def get_appointments_by_patient(db: Session, patient_id: int) -> List[AppointmentSchema]:
    return db.query(Appointment).filter(Appointment.patient_id == patient_id).all()

def get_appointments_by_doctor(db: Session, doctor_id: int) -> List[AppointmentSchema]:
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()

def update_appointment(db: Session, appointment_id: int, appointment: AppointmentUpdate) -> Optional[AppointmentSchema]:
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if db_appointment:
        for key, value in appointment.dict().items():
            setattr(db_appointment, key, value)
        db.commit()
        db.refresh(db_appointment)
    return db_appointment

def delete_appointment(db: Session, appointment_id: int) -> bool:
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if db_appointment:
        db.delete(db_appointment)
        db.commit()
        return True
    return False

def check_appointment_availability(db: Session, doctor_id: int, date_time: datetime) -> bool:
    existing_appointment = db.query(Appointment).filter(Appointment.doctor_id == doctor_id, Appointment.date_time == date_time).first()
    return existing_appointment is None