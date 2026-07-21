import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientUpdate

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

@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_patient(test_db):
    patient_data = {
        "first_name": "John",
        "last_name": "Doe",
        "date_of_birth": "1990-01-01",
        "gender": "male",
        "address": "123 Main St",
        "phone_number": "1234567890",
        "email": "john.doe@example.com"
    }
    response = client.post("/patients/", json=patient_data)
    assert response.status_code == 200
    data = response.json()
    assert data["first_name"] == patient_data["first_name"]
    assert data["last_name"] == patient_data["last_name"]
    assert "id" in data

def test_read_patient(test_db):
    patient_data = {
        "first_name": "Jane",
        "last_name": "Smith",
        "date_of_birth": "1985-05-15",
        "gender": "female",
        "address": "456 Oak Ave",
        "phone_number": "9876543210",
        "email": "jane.smith@example.com"
    }
    response = client.post("/patients/", json=patient_data)
    patient_id = response.json()["id"]

    response = client.get(f"/patients/{patient_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == patient_id
    assert data["first_name"] == patient_data["first_name"]

def test_update_patient(test_db):
    patient_data = {
        "first_name": "Original",
        "last_name": "Name",
        "date_of_birth": "1975-03-20",
        "gender": "male",
        "address": "789 Pine Rd",
        "phone_number": "5551234567",
        "email": "original.name@example.com"
    }
    response = client.post("/patients/", json=patient_data)
    patient_id = response.json()["id"]

    update_data = {
        "first_name": "Updated",
        "last_name": "Name",
        "email": "updated.name@example.com"
    }
    response = client.put(f"/patients/{patient_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["first_name"] == update_data["first_name"]
    assert data["email"] == update_data["email"]

def test_delete_patient(test_db):
    patient_data = {
        "first_name": "Temp",
        "last_name": "Patient",
        "date_of_birth": "2000-12-31",
        "gender": "other",
        "address": "101 Elm St",
        "phone_number": "9998887777",
        "email": "temp.patient@example.com"
    }
    response = client.post("/patients/", json=patient_data)
    patient_id = response.json()["id"]

    response = client.delete(f"/patients/{patient_id}")
    assert response.status_code == 200

    response = client.get(f"/patients/{patient_id}")
    assert response.status_code == 404

def test_list_patients(test_db):
    patients = [
        {
            "first_name": "Patient1",
            "last_name": "Last1",
            "date_of_birth": "1991-01-01",
            "gender": "male",
            "address": "111 First St",
            "phone_number": "1111111111",
            "email": "patient1@example.com"
        },
        {
            "first_name": "Patient2",
            "last_name": "Last2",
            "date_of_birth": "1992-02-02",
            "gender": "female",
            "address": "222 Second St",
            "phone_number": "2222222222",
            "email": "patient2@example.com"
        }
    ]
    for patient in patients:
        client.post("/patients/", json=patient)

    response = client.get("/patients/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["first_name"] in [p["first_name"] for p in patients]
    assert data[1]["first_name"] in [p["first_name"] for p in patients]