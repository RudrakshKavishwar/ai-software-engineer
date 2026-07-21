from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine, Base
from app.api.patients import router as patients_router
from app.api.doctors import router as doctors_router
from app.api.appointments import router as appointments_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hospital Management System API",
    description="API for managing hospital patients, doctors and appointments",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(patients_router, prefix="/api/patients", tags=["Patients"])
app.include_router(doctors_router, prefix="/api/doctors", tags=["Doctors"])
app.include_router(appointments_router, prefix="/api/appointments", tags=["Appointments"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Hospital Management System API"}