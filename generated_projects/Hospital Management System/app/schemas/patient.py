from datetime import date
from pydantic import BaseModel
from typing import Optional

class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    address: str
    phone_number: str
    email: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    address: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[str] = None

class Patient(PatientBase):
    id: int

    class Config:
        orm_mode = True