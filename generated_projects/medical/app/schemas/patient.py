from datetime import date
from pydantic import BaseModel, EmailStr
from typing import Optional

class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    gender: str
    address: str
    phone_number: str
    email: EmailStr
    insurance_provider: Optional[str] = None
    insurance_id: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    address: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    insurance_provider: Optional[str] = None
    insurance_id: Optional[str] = None

class Patient(PatientBase):
    id: int

    class Config:
        orm_mode = True