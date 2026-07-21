from fastapi import FastAPI
from .config import settings
from .database import engine
from .models import patient, doctor, appointment, medical_record
from .routers import patient as patient_router, doctor as doctor_router, appointment as appointment_router, medical_record as medical_record_router

app = FastAPI(title="Medical Management System", version="1.0.0")

app.include_router(patient_router.router)
app.include_router(doctor_router.router)
app.include_router(appointment_router.router)
app.include_router(medical_record_router.router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(patient.Base.metadata.create_all)
        await conn.run_sync(doctor.Base.metadata.create_all)
        await conn.run_sync(appointment.Base.metadata.create_all)
        await conn.run_sync(medical_record.Base.metadata.create_all)