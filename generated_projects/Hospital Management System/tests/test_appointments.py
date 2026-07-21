import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.appointment import Appointment
from app.services.appointment_service import AppointmentService
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate
from app.database.database import SessionLocal
from app.utils.auth import get_current_user
from tests.conftest import override_get_current_user

app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

@pytest.fixture
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_appointment():
    appointment_data = {
        "patient_id": 1,
        "doctor_id": 1,
        "appointment_date": "2023-01-01T10:00:00",
        "status": "scheduled"
    }
    response = client.post("/appointments/", json=appointment_data)
    assert response.status_code == 200
    data = response.json()
    assert data["patient_id"] == appointment_data["patient_id"]
    assert data["doctor_id"] == appointment_data["doctor_id"]
    assert data["status"] == appointment_data["status"]

def test_get_appointment():
    appointment = AppointmentService.create_appointment(AppointmentCreate(
        patient_id=1,
        doctor_id=1,
        appointment_date="2023-01-01T10:00:00",
        status="scheduled"
    ), db=db_session)
    response = client.get(f"/appointments/{appointment.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == appointment.id

def test_update_appointment():
    appointment = AppointmentService.create_appointment(AppointmentCreate(
        patient_id=1,
        doctor_id=1,
        appointment_date="2023-01-01T10:00:00",
        status="scheduled"
    ), db=db_session)
    update_data = {
        "status": "completed"
    }
    response = client.put(f"/appointments/{appointment.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == update_data["status"]

def test_delete_appointment():
    appointment = AppointmentService.create_appointment(AppointmentCreate(
        patient_id=1,
        doctor_id=1,
        appointment_date="2023-01-01T10:00:00",
        status="scheduled"
    ), db=db_session)
    response = client.delete(f"/appointments/{appointment.id}")
    assert response.status_code == 200
    db = db_session()
    deleted_appointment = db.query(Appointment).filter(Appointment.id == appointment.id).first()
    assert deleted_appointment is None

def test_list_appointments():
    AppointmentService.create_appointment(AppointmentCreate(
        patient_id=1,
        doctor_id=1,
        appointment_date="2023-01-01T10:00:00",
        status="scheduled"
    ), db=db_session)
    AppointmentService.create_appointment(AppointmentCreate(
        patient_id=2,
        doctor_id=2,
        appointment_date="2023-01-02T10:00:00",
        status="scheduled"
    ), db=db_session)
    response = client.get("/appointments/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2