import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Hotel
from app.schemas import HotelCreate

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

def test_create_hotel(test_db):
    hotel_data = {
        "name": "Test Hotel",
        "location": "Test Location",
        "description": "Test Description",
        "rating": 4.5
    }
    response = client.post("/hotels/", json=hotel_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == hotel_data["name"]
    assert "id" in data

def test_read_hotels(test_db):
    response = client.get("/hotels/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_read_hotel(test_db):
    hotel_data = {
        "name": "Test Hotel",
        "location": "Test Location",
        "description": "Test Description",
        "rating": 4.5
    }
    response = client.post("/hotels/", json=hotel_data)
    hotel_id = response.json()["id"]
    
    response = client.get(f"/hotels/{hotel_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == hotel_id
    assert data["name"] == hotel_data["name"]

def test_update_hotel(test_db):
    hotel_data = {
        "name": "Test Hotel",
        "location": "Test Location",
        "description": "Test Description",
        "rating": 4.5
    }
    response = client.post("/hotels/", json=hotel_data)
    hotel_id = response.json()["id"]

    update_data = {"name": "Updated Hotel"}
    response = client.put(f"/hotels/{hotel_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]

def test_delete_hotel(test_db):
    hotel_data = {
        "name": "Test Hotel",
        "location": "Test Location",
        "description": "Test Description",
        "rating": 4.5
    }
    response = client.post("/hotels/", json=hotel_data)
    hotel_id = response.json()["id"]

    response = client.delete(f"/hotels/{hotel_id}")
    assert response.status_code == 200
    
    response = client.get(f"/hotels/{hotel_id}")
    assert response.status_code == 404