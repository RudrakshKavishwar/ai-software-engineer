import json
from fastapi.testclient import TestClient
from app.main import app
from app.models.garbage_model import Garbage
from app.schemas.garbage_schema import GarbageCreate, GarbageUpdate
from app.tests.conftest import override_get_db
from app.db.database import get_db
from sqlalchemy.orm import Session
import pytest

client = TestClient(app)
app.dependency_overrides[get_db] = override_get_db

def test_create_garbage():
    garbage_data = {
        "name": "Test Garbage",
        "category": "organic",
        "weight": 5.5
    }
    response = client.post("/garbage/", json=garbage_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == garbage_data["name"]
    assert data["category"] == garbage_data["category"]
    assert data["weight"] == garbage_data["weight"]
    assert "id" in data

def test_read_garbage():
    garbage = Garbage(name="Test Read", category="plastic", weight=2.0)
    db = next(override_get_db())
    db.add(garbage)
    db.commit()
    db.refresh(garbage)

    response = client.get(f"/garbage/{garbage.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == garbage.id
    assert data["name"] == garbage.name
    assert data["category"] == garbage.category
    assert data["weight"] == garbage.weight

def test_read_garbage_not_found():
    response = client.get("/garbage/99999")
    assert response.status_code == 404

def test_update_garbage():
    garbage = Garbage(name="Test Update", category="metal", weight=7.0)
    db = next(override_get_db())
    db.add(garbage)
    db.commit()
    db.refresh(garbage)

    update_data = {"weight": 10.5}
    response = client.patch(f"/garbage/{garbage.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["weight"] == update_data["weight"]

def test_delete_garbage():
    garbage = Garbage(name="Test Delete", category="glass", weight=3.0)
    db = next(override_get_db())
    db.add(garbage)
    db.commit()
    db.refresh(garbage)

    response = client.delete(f"/garbage/{garbage.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Garbage deleted successfully"

    response = client.get(f"/garbage/{garbage.id}")
    assert response.status_code == 404

def test_list_garbage():
    db = next(override_get_db())
    db.query(Garbage).delete()
    db.commit()

    garbage1 = Garbage(name="Test List 1", category="paper", weight=1.0)
    garbage2 = Garbage(name="Test List 2", category="metal", weight=2.0)
    db.add_all([garbage1, garbage2])
    db.commit()

    response = client.get("/garbage/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    names = [item["name"] for item in data]
    assert "Test List 1" in names
    assert "Test List 2" in names