import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.database import get_db
from app.models import Booking, User, Room
from app.schemas import BookingCreate
from app.crud import create_booking
from app.utils.auth import get_current_user

client = TestClient(app)

@pytest.fixture
def test_user(db: Session):
    user = User(email="test@example.com", hashed_password="fakehashedpass")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@pytest.fixture
def test_room(db: Session):
    room = Room(number="101", type="standard", price=100.0)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

def test_create_booking(db: Session, test_user: User, test_room: Room):
    app.dependency_overrides[get_current_user] = lambda: test_user
    
    booking_data = {
        "room_id": test_room.id,
        "start_date": "2023-01-01",
        "end_date": "2023-01-05",
        "guest_count": 2
    }
    
    response = client.post("/bookings/", json=booking_data)
    assert response.status_code == 201
    data = response.json()
    assert data["room_id"] == test_room.id
    assert data["user_id"] == test_user.id
    
    app.dependency_overrides.clear()

def test_get_bookings(db: Session, test_user: User):
    app.dependency_overrides[get_current_user] = lambda: test_user
    
    response = client.get("/bookings/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    
    app.dependency_overrides.clear()

def test_get_booking(db: Session, test_user: User, test_room: Room):
    app.dependency_overrides[get_current_user] = lambda: test_user
    
    booking = create_booking(db, BookingCreate(
        room_id=test_room.id,
        start_date="2023-01-01",
        end_date="2023-01-05",
        guest_count=2
    ), user_id=test_user.id)
    
    response = client.get(f"/bookings/{booking.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == booking.id
    
    app.dependency_overrides.clear()

def test_cancel_booking(db: Session, test_user: User, test_room: Room):
    app.dependency_overrides[get_current_user] = lambda: test_user
    
    booking = create_booking(db, BookingCreate(
        room_id=test_room.id,
        start_date="2023-01-01",
        end_date="2023-01-05",
        guest_count=2
    ), user_id=test_user.id)
    
    response = client.delete(f"/bookings/{booking.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == booking.id
    
    db_booking = db.query(Booking).filter(Booking.id == booking.id).first()
    assert db_booking is None
    
    app.dependency_overrides.clear()