import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.doctor import Doctor
from app.schemas.doctor import DoctorCreate, DoctorUpdate
from app.database.database import SessionLocal

client = TestClient(app)

@pytest.fixture(scope="module")
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_doctor(db_session):
    doctor_data = {
        "name": "Dr. John Doe",
        "specialization": "Cardiology",
        "contact_number": "1234567890"
    }
    doctor = DoctorCreate(**doctor_data)
    response = client.post("/doctors/", json=doctor.dict())
    assert response.status_code == 200
    assert response.json()["name"] == doctor.name
    assert response.json()["specialization"] == doctor.specialization

def test_get_doctor(db_session):
    doctor_data = {
        "name": "Dr. Jane Smith",
        "specialization": "Neurology",
        "contact_number": "0987654321"
    }
    doctor = DoctorCreate(**doctor_data)
    create_response = client.post("/doctors/", json=doctor.dict())
    doctor_id = create_response.json()["id"]

    response = client.get(f"/doctors/{doctor_id}")
    assert response.status_code == 200
    assert response.json()["name"] == doctor.name
    assert response.json()["specialization"] == doctor.specialization

def test_update_doctor(db_session):
    doctor_data = {
        "name": "Dr. Emily Davis",
        "specialization": "Pediatrics",
        "contact_number": "1122334455"
    }
    doctor = DoctorCreate(**doctor_data)
    create_response = client.post("/doctors/", json=doctor.dict())
    doctor_id = create_response.json()["id"]

    update_data = {
        "name": "Dr. Emily Davis Updated",
        "specialization": "Pediatrics",
        "contact_number": "1122334455"
    }
    update_doctor = DoctorUpdate(**update_data)
    response = client.put(f"/doctors/{doctor_id}", json=update_doctor.dict())
    assert response.status_code == 200
    assert response.json()["name"] == update_doctor.name

def test_delete_doctor(db_session):
    doctor_data = {
        "name": "Dr. Michael Brown",
        "specialization": "Orthopedics",
        "contact_number": "5566778899"
    }
    doctor = DoctorCreate(**doctor_data)
    create_response = client.post("/doctors/", json=doctor.dict())
    doctor_id = create_response.json()["id"]

    response = client.delete(f"/doctors/{doctor_id}")
    assert response.status_code == 200
    assert response.json()["id"] == doctor_id

    get_response = client.get(f"/doctors/{doctor_id}")
    assert get_response.status_code == 404