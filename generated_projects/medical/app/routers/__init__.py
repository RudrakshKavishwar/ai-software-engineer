from fastapi import APIRouter
from app.routers import patient, doctor, appointment, medical_record

router = APIRouter()

router.include_router(patient.router, prefix="/patients", tags=["patients"])
router.include_router(doctor.router, prefix="/doctors", tags=["doctors"])
router.include_router(appointment.router, prefix="/appointments", tags=["appointments"])
router.include_router(medical_record.router, prefix="/medical-records", tags=["medical-records"])