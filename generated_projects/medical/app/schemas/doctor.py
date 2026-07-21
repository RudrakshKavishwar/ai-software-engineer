from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class DoctorSpecialty(str, Enum):
    CARDIOLOGY = "Cardiology"
    DERMATOLOGY = "Dermatology"
    NEUROLOGY = "Neurology"
    PEDIATRICS = "Pediatrics"
    ORTHOPEDICS = "Orthopedics"
    GENERAL = "General"

class DoctorBase(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    specialty: DoctorSpecialty
    license_number: str
    is_active: bool = True

class DoctorCreate(DoctorBase):
    pass

class DoctorUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    specialty: Optional[DoctorSpecialty] = None
    license_number: Optional[str] = None
    is_active: Optional[bool] = None

class Doctor(DoctorBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True