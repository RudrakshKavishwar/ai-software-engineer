from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import engine
from app.models import patient, doctor, appointment, medical_record
from app.routers import patient as patient_router
from app.routers import doctor as doctor_router
from app.routers import appointment as appointment_router
from app.routers import medical_record as medical_record_router

patient.Base.metadata.create_all(bind=engine)
doctor.Base.metadata.create_all(bind=engine)
appointment.Base.metadata.create_all(bind=engine)
medical_record.Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(patient_router.router, prefix="/patients", tags=["patients"])
app.include_router(doctor_router.router, prefix="/doctors", tags=["doctors"])
app.include_router(appointment_router.router, prefix="/appointments", tags=["appointments"])
app.include_router(medical_record_router.router, prefix="/medical-records", tags=["medical-records"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Medical Management System"}