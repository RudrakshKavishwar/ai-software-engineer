import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app.models import Steps
from app.schemas import StepsCreate

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Daily Steps App"}

def test_create_step():
    step_data = {"date": "2023-10-01", "steps": 5000}
    response = client.post("/steps/", json=step_data)
    assert response.status_code == 200
    assert response.json()["date"] == "2023-10-01"
    assert response.json()["steps"] == 5000

def test_read_steps():
    db = SessionLocal()
    step = Steps(date="2023-10-02", steps=6000)
    db.add(step)
    db.commit()
    db.refresh(step)
    response = client.get("/steps/2023-10-02")
    assert response.status_code == 200
    assert response.json()["date"] == "2023-10-02"
    assert response.json()["steps"] == 6000
    db.delete(step)
    db.commit()

def test_read_steps_not_found():
    response = client.get("/steps/2023-10-03")
    assert response.status_code == 404
    assert response.json()["detail"] == "Steps not found"