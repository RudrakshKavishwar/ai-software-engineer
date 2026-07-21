import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Task, Employee, Department
from app.schemas import TaskCreate, TaskUpdate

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

@pytest.fixture(scope="module")
def test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_task(test_db):
    department = Department(name="IT")
    employee = Employee(name="John Doe", email="john@example.com", department_id=1)
    db = next(override_get_db())
    db.add(department)
    db.add(employee)
    db.commit()
    
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "employee_id": 1,
        "status": "pending"
    }
    response = client.post("/tasks/", json=task_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert data["employee_id"] == task_data["employee_id"]
    assert data["status"] == task_data["status"]

def test_read_task(test_db):
    response = client.get("/tasks/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["title"] == "Test Task"

def test_read_tasks(test_db):
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_update_task(test_db):
    update_data = {
        "title": "Updated Task",
        "status": "completed"
    }
    response = client.put("/tasks/1", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["status"] == update_data["status"]

def test_delete_task(test_db):
    response = client.delete("/tasks/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    
    response = client.get("/tasks/1")
    assert response.status_code == 404