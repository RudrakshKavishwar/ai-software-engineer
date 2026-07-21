from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

class AppointmentStatus(str, Enum):
    SCHEDULED = "SCHEDULED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    NO_SHOW = "NO_SHOW"

class AppointmentBase(BaseModel):
    patient_id: int = Field(..., description="ID of the patient")
    doctor_id: int = Field(..., description="ID of the doctor")
    appointment_date: datetime = Field(..., description="Date and time of the appointment")
    status: AppointmentStatus = Field(default=AppointmentStatus.SCHEDULED, description="Status of the appointment")
    notes: Optional[str] = Field(None, description="Additional notes about the appointment")

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    status: Optional[AppointmentStatus] = Field(None, description="Updated status of the appointment")
    notes: Optional[str] = Field(None, description="Updated notes about the appointment")

class Appointment(AppointmentBase):
    id: int = Field(..., description="ID of the appointment")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        orm_mode = True