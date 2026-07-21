import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.routers.task import get_db
from app.db.session import SessionLocal

client = TestClient(app)

def override_get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def test_task(db: Session):
    task = Task(
        title="Test Task",
        description="Test Description",
        status="pending",
        assigned_to=1,
        department_id=1
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def test_create_task():
    task_data = {
        "title": "New Task",
        "description": "New Description",
        "status": "pending",
        "assigned_to": 1,
        "department_id": 1
    }
    response = client.post("/tasks/", json=task_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == task_data["title"]
    assert "id" in data

def test_read_task(test_task):
    response = client.get(f"/tasks/{test_task.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_task.id
    assert data["title"] == test_task.title

def test_read_tasks():
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_task(test_task):
    update_data = {
        "title": "Updated Task",
        "status": "completed"
    }
    response = client.put(f"/tasks/{test_task.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["status"] == update_data["status"]

def test_delete_task(test_task):
    response = client.delete(f"/tasks/{test_task.id}")
    assert response.status_code == 200
    response = client.get(f"/tasks/{test_task.id}")
    assert response.status_code == 404