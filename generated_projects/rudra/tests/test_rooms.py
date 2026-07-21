import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Room
from app.schemas import RoomCreate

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

def test_create_room():
    room_data = {
        "hotel_id": 1,
        "room_number": "101",
        "room_type": "Deluxe",
        "price": 150.0,
        "capacity": 2,
        "status": "available"
    }
    response = client.post("/api/rooms/", json=room_data)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["room_number"] == "101"
    assert response_data["room_type"] == "Deluxe"
    assert response_data["price"] == 150.0

def test_get_room():
    response = client.get("/api/rooms/1")
    assert response.status_code == 200
    data = response.json()
    assert "room_number" in data
    assert "room_type" in data

def test_get_rooms():
    response = client.get("/api/rooms/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    if data:
        assert "room_number" in data[0]

def test_update_room():
    room_update = {
        "price": 200.0,
        "status": "booked"
    }
    response = client.put("/api/rooms/1", json=room_update)
    assert response.status_code == 200
    data = response.json()
    assert data["price"] == 200.0
    assert data["status"] == "booked"

def test_delete_room():
    response = client.delete("/api/rooms/1")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Room deleted successfully"

def test_get_nonexistent_room():
    response = client.get("/api/rooms/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Room not found"