import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.models.medical_record import MedicalRecord
from app.schemas.medical_record import MedicalRecordCreate, MedicalRecordUpdate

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
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_medical_record(test_db):
    medical_record_data = {
        "patient_id": 1,
        "doctor_id": 1,
        "diagnosis": "Common Cold",
        "treatment": "Rest and Hydration",
        "notes": "Patient should rest for 3 days."
    }
    response = client.post("/medical-records/", json=medical_record_data)
    assert response.status_code == 200
    data = response.json()
    assert data["diagnosis"] == "Common Cold"
    assert data["treatment"] == "Rest and Hydration"
    assert data["notes"] == "Patient should rest for 3 days."

def test_get_medical_record(test_db):
    medical_record = MedicalRecord(
        patient_id=1,
        doctor_id=1,
        diagnosis="Common Cold",
        treatment="Rest and Hydration",
        notes="Patient should rest for 3 days."
    )
    test_db.add(medical_record)
    test_db.commit()
    test_db.refresh(medical_record)

    response = client.get(f"/medical-records/{medical_record.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["diagnosis"] == "Common Cold"
    assert data["treatment"] == "Rest and Hydration"
    assert data["notes"] == "Patient should rest for 3 days."

def test_update_medical_record(test_db):
    medical_record = MedicalRecord(
        patient_id=1,
        doctor_id=1,
        diagnosis="Common Cold",
        treatment="Rest and Hydration",
        notes="Patient should rest for 3 days."
    )
    test_db.add(medical_record)
    test_db.commit()
    test_db.refresh(medical_record)

    update_data = {
        "diagnosis": "Flu",
        "treatment": "Antiviral Medication",
        "notes": "Patient should rest for 5 days."
    }
    response = client.put(f"/medical-records/{medical_record.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["diagnosis"] == "Flu"
    assert data["treatment"] == "Antiviral Medication"
    assert data["notes"] == "Patient should rest for 5 days."

def test_delete_medical_record(test_db):
    medical_record = MedicalRecord(
        patient_id=1,
        doctor_id=1,
        diagnosis="Common Cold",
        treatment="Rest and Hydration",
        notes="Patient should rest for 3 days."
    )
    test_db.add(medical_record)
    test_db.commit()
    test_db.refresh(medical_record)

    response = client.delete(f"/medical-records/{medical_record.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == medical_record.id

    response = client.get(f"/medical-records/{medical_record.id}")
    assert response.status_code == 404