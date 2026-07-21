import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Department
from app.schemas import DepartmentCreate, DepartmentUpdate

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

def test_create_department(test_db):
    department_data = {"name": "Engineering", "description": "Software development team"}
    response = client.post("/departments/", json=department_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Engineering"
    assert "id" in data

def test_get_department(test_db):
    # First create a department
    department_data = {"name": "HR", "description": "Human Resources"}
    response = client.post("/departments/", json=department_data)
    department_id = response.json()["id"]

    # Then get it
    response = client.get(f"/departments/{department_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "HR"
    assert data["id"] == department_id

def test_get_all_departments(test_db):
    client.post("/departments/", json={"name": "Finance", "description": "Money stuff"})
    client.post("/departments/", json={"name": "Marketing", "description": "Ads etc"})

    response = client.get("/departments/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    names = [dept["name"] for dept in data]
    assert "Finance" in names
    assert "Marketing" in names

def test_update_department(test_db):
    # Create
    response = client.post("/departments/", json={"name": "Old Name", "description": "Old Desc"})
    department_id = response.json()["id"]

    # Update
    update_data = {"name": "New Name", "description": "New Desc"}
    response = client.put(f"/departments/{department_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New Name"
    assert data["description"] == "New Desc"

def test_delete_department(test_db):
    # Create
    response = client.post("/departments/", json={"name": "Temp Dept", "description": "To be deleted"})
    department_id = response.json()["id"]

    # Delete
    response = client.delete(f"/departments/{department_id}")
    assert response.status_code == 200

    # Verify deletion
    response = client.get(f"/departments/{department_id}")
    assert response.status_code == 404