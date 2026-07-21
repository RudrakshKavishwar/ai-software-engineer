import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.models.doctor import Doctor
from app.schemas.doctor import DoctorCreate, DoctorUpdate

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

@pytest.fixture
def db_session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

def test_create_doctor(client):
    doctor_data = {"name": "Dr. Smith", "specialization": "Cardiology"}
    response = client.post("/doctors/", json=doctor_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Dr. Smith"
    assert data["specialization"] == "Cardiology"
    assert "id" in data

def test_get_doctor(client):
    doctor_data = {"name": "Dr. Smith", "specialization": "Cardiology"}
    response = client.post("/doctors/", json=doctor_data)
    doctor_id = response.json()["id"]
    response = client.get(f"/doctors/{doctor_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Dr. Smith"
    assert data["specialization"] == "Cardiology"
    assert data["id"] == doctor_id

def test_update_doctor(client):
    doctor_data = {"name": "Dr. Smith", "specialization": "Cardiology"}
    response = client.post("/doctors/", json=doctor_data)
    doctor_id = response.json()["id"]
    update_data = {"name": "Dr. Johnson", "specialization": "Neurology"}
    response = client.put(f"/doctors/{doctor_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Dr. Johnson"
    assert data["specialization"] == "Neurology"
    assert data["id"] == doctor_id

def test_delete_doctor(client):
    doctor_data = {"name": "Dr. Smith", "specialization": "Cardiology"}
    response = client.post("/doctors/", json=doctor_data)
    doctor_id = response.json()["id"]
    response = client.delete(f"/doctors/{doctor_id}")
    assert response.status_code == 200
    response = client.get(f"/doctors/{doctor_id}")
    assert response.status_code == 404

def test_list_doctors(client):
    doctor_data1 = {"name": "Dr. Smith", "specialization": "Cardiology"}
    doctor_data2 = {"name": "Dr. Johnson", "specialization": "Neurology"}
    client.post("/doctors/", json=doctor_data1)
    client.post("/doctors/", json=doctor_data2)
    response = client.get("/doctors/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] in ["Dr. Smith", "Dr. Johnson"]
    assert data[1]["name"] in ["Dr. Smith", "Dr. Johnson"]