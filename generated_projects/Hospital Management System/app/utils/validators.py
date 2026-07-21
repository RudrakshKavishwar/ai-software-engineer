from datetime import datetime
from typing import Optional
import re
from pydantic import ValidationError
from fastapi import HTTPException, status

from app.schemas.patient import PatientCreate
from app.schemas.doctor import DoctorCreate
from app.schemas.appointment import AppointmentCreate


def validate_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )
    return True

def validate_phone(phone: str) -> bool:
    pattern = r"^\+?\d{10,15}$"
    if not re.match(pattern, phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phone number must be 10-15 digits"
        )
    return True

def validate_date_format(date_str: str) -> datetime:
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Date must be in YYYY-MM-DD format"
        )

def validate_time_format(time_str: str) -> bool:
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Time must be in HH:MM format"
        )

def validate_patient_data(patient_data: PatientCreate) -> bool:
    try:
        validate_email(patient_data.email)
        if patient_data.phone:
            validate_phone(patient_data.phone)
        return True
    except ValidationError:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid patient data"
        )

def validate_doctor_data(doctor_data: DoctorCreate) -> bool:
    try:
        validate_email(doctor_data.email)
        validate_phone(doctor_data.phone)
        return True
    except ValidationError:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid doctor data"
        )

def validate_appointment_data(appointment_data: AppointmentCreate) -> bool:
    try:
        validate_date_format(appointment_data.appointment_date)
        validate_time_format(appointment_data.appointment_time)
        return True
    except ValidationError:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid appointment data"
        )