import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from app.main import app
from app.db.models.users import User
from app.schemas.users import UserCreate, UserUpdate
from app.services.users import create_user, update_user, delete_user, get_user_by_email
from app.db.session import SessionLocal
from app.utils.security import get_password_hash

client = TestClient(app)

@pytest.fixture(scope="module")
def db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_user(db: Session):
    user_data = UserCreate(email="test@example.com", password="password123", full_name="Test User")
    user = create_user(db, user_data)
    assert user.email == user_data.email
    assert user.hashed_password != user_data.password
    assert user.full_name == user_data.full_name

def test_get_user_by_email(db: Session):
    user_data = UserCreate(email="test2@example.com", password="password123", full_name="Test User 2")
    user = create_user(db, user_data)
    retrieved_user = get_user_by_email(db, user.email)
    assert retrieved_user.email == user.email
    assert retrieved_user.hashed_password == user.hashed_password
    assert retrieved_user.full_name == user.full_name

def test_update_user(db: Session):
    user_data = UserCreate(email="test3@example.com", password="password123", full_name="Test User 3")
    user = create_user(db, user_data)
    update_data = UserUpdate(full_name="Updated User")
    updated_user = update_user(db, user.id, update_data)
    assert updated_user.full_name == update_data.full_name

def test_delete_user(db: Session):
    user_data = UserCreate(email="test4@example.com", password="password123", full_name="Test User 4")
    user = create_user(db, user_data)
    delete_user(db, user.id)
    deleted_user = get_user_by_email(db, user.email)
    assert deleted_user is None

def test_create_user_api():
    response = client.post("/api/v1/users/", json={"email": "api_test@example.com", "password": "password123", "full_name": "API Test User"})
    assert response.status_code == 200
    assert response.json()["email"] == "api_test@example.com"
    assert response.json()["full_name"] == "API Test User"

def test_get_user_api(db: Session):
    user_data = UserCreate(email="api_test2@example.com", password="password123", full_name="API Test User 2")
    user = create_user(db, user_data)
    response = client.get(f"/api/v1/users/{user.id}")
    assert response.status_code == 200
    assert response.json()["email"] == user.email
    assert response.json()["full_name"] == user.full_name

def test_update_user_api(db: Session):
    user_data = UserCreate(email="api_test3@example.com", password="password123", full_name="API Test User 3")
    user = create_user(db, user_data)
    response = client.put(f"/api/v1/users/{user.id}", json={"full_name": "Updated API User"})
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated API User"

def test_delete_user_api(db: Session):
    user_data = UserCreate(email="api_test4@example.com", password="password123", full_name="API Test User 4")
    user = create_user(db, user_data)
    response = client.delete(f"/api/v1/users/{user.id}")
    assert response.status_code == 200
    deleted_user = get_user_by_email(db, user.email)
    assert deleted_user is None