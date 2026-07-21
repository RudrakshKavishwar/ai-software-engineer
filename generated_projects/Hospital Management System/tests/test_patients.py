import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.database import get_db
from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientUpdate
from app.services.patient_service import PatientService
from tests.conftest import override_get_db

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

@pytest.fixture
def test_patient_data():
    return {
        "name": "John Doe",
        "age": 30,
        "gender": "Male",
        "address": "123 Main St",
        "phone": "555-1234",
        "email": "john@example.com"
    }

def test_create_patient(test_patient_data):
    response = client.post("/api/patients/", json=test_patient_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == test_patient_data["name"]
    assert "id" in data

def test_read_patient(test_patient_data):
    create_response = client.post("/api/patients/", json=test_patient_data)
    patient_id = create_response.json()["id"]
    
    response = client.get(f"/api/patients/{patient_id}")
    assert response.status_code == 200
    assert response.json()["id"] == patient_id

def test_read_patients(test_patient_data):
    client.post("/api/patients/", json=test_patient_data)
    
    response = client.get("/api/patients/")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_update_patient(test_patient_data):
    create_response = client.post("/api/patients/", json=test_patient_data)
    patient_id = create_response.json()["id"]
    
    update_data = {"name": "Jane Doe", "age": 31}
    response = client.put(f"/api/patients/{patient_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["name"] == "Jane Doe"
    assert response.json()["age"] == 31

def test_delete_patient(test_patient_data):
    create_response = client.post("/api/patients/", json=test_patient_data)
    patient_id = create_response.json()["id"]
    
    response = client.delete(f"/api/patients/{patient_id}")
    assert response.status_code == 204
    
    get_response = client.get(f"/api/patients/{patient_id}")
    assert get_response.status_code == 404

def test_bad_patient_input():
    bad_data = {"name": "", "age": -5}
    response = client.post("/api/patients/", json=bad_data)
    assert response.status_code == 422