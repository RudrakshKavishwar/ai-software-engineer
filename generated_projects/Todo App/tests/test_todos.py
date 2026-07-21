import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Todo
from app.schemas import TodoCreate

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(test_db):
    def override_get_db():
        try:
            yield test_db
        finally:
            test_db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

def test_create_todo(client):
    response = client.post(
        "/todos/",
        json={"title": "Test Todo", "description": "Test Description"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "Test Description"
    assert "id" in data

def test_read_todos(client):
    client.post("/todos/", json={"title": "Todo 1", "description": "Desc 1"})
    client.post("/todos/", json={"title": "Todo 2", "description": "Desc 2"})
    
    response = client.get("/todos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Todo 1"
    assert data[1]["title"] == "Todo 2"

def test_read_todo(client):
    response = client.post(
        "/todos/",
        json={"title": "Test Todo", "description": "Test Description"},
    )
    todo_id = response.json()["id"]
    
    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "Test Description"

def test_update_todo(client):
    response = client.post(
        "/todos/",
        json={"title": "Original Title", "description": "Original Desc"},
    )
    todo_id = response.json()["id"]
    
    response = client.put(
        f"/todos/{todo_id}",
        json={"title": "Updated Title", "description": "Updated Desc", "completed": True},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Desc"
    assert data["completed"] == True

def test_delete_todo(client):
    response = client.post(
        "/todos/",
        json={"title": "To Delete", "description": "Delete Me"},
    )
    todo_id = response.json()["id"]
    
    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Todo deleted successfully"
    
    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 404