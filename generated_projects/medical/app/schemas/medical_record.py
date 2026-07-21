from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum

class MedicalRecordType(str, Enum):
    DIAGNOSIS = "diagnosis"
    TREATMENT = "treatment"
    TEST_RESULT = "test_result"
    PRESCRIPTION = "prescription"
    NOTE = "note"

class MedicalRecordBase(BaseModel):
    patient_id: int
    doctor_id: int
    record_type: MedicalRecordType
    description: str
    date: datetime = Field(default_factory=datetime.now)
    notes: Optional[str] = None

class MedicalRecordCreate(MedicalRecordBase):
    pass

class MedicalRecordUpdate(BaseModel):
    description: Optional[str] = None
    notes: Optional[str] = None

class MedicalRecord(MedicalRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True