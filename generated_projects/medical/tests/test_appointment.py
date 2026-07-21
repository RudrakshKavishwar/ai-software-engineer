import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate
from app.utils.dependencies import get_current_user
from tests.conftest import override_get_current_user

app.dependency_overrides[get_current_user] = override_get_current_user

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_create_appointment():
    appointment_data = {
        "patient_id": 1,
        "doctor_id": 1,
        "appointment_date": "2023-12-31T10:00:00",
        "status": "scheduled",
        "notes": "Initial consultation"
    }
    response = client.post("/appointments/", json=appointment_data)
    assert response.status_code == 201
    data = response.json()
    assert data["patient_id"] == appointment_data["patient_id"]
    assert data["doctor_id"] == appointment_data["doctor_id"]
    assert "id" in data

def test_read_appointment():
    response = client.get("/appointments/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "patient_id" in data
    assert "doctor_id" in data

def test_read_appointments():
    response = client.get("/appointments/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_appointment():
    appointment_update = {
        "status": "completed",
        "notes": "Follow-up required"
    }
    response = client.put("/appointments/1", json=appointment_update)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == appointment_update["status"]
    assert data["notes"] == appointment_update["notes"]

def test_delete_appointment():
    response = client.delete("/appointments/1")
    assert response.status_code == 204
    response = client.get("/appointments/1")
    assert response.status_code == 404