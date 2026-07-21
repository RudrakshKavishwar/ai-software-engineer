import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.db.session import SessionLocal
from app.utils.auth import get_password_hash

client = TestClient(app)

@pytest.fixture(scope="module")
def db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_user(db: Session):
    user_data = {
        "email": "test@example.com",
        "password": "testpass123",
        "full_name": "Test User",
        "is_active": True,
        "is_superuser": False
    }
    user_create = UserCreate(**user_data)
    user = User(
        email=user_create.email,
        hashed_password=get_password_hash(user_create.password),
        full_name=user_create.full_name,
        is_active=user_create.is_active,
        is_superuser=user_create.is_superuser
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    assert user.email == user_data["email"]
    assert user.full_name == user_data["full_name"]
    assert user.is_active == user_data["is_active"]
    assert user.is_superuser == user_data["is_superuser"]

def test_read_users(db: Session):
    users = db.query(User).all()
    assert isinstance(users, list)

def test_update_user(db: Session):
    user = db.query(User).filter(User.email == "test@example.com").first()
    update_data = {"full_name": "Updated Name"}
    user_update = UserUpdate(**update_data)
    
    for field, value in user_update.dict(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    
    assert user.full_name == "Updated Name"

def test_delete_user(db: Session):
    user = db.query(User).filter(User.email == "test@example.com").first()
    db.delete(user)
    db.commit()
    
    deleted_user = db.query(User).filter(User.email == "test@example.com").first()
    assert deleted_user is None

def test_user_api_create():
    response = client.post(
        "/users/",
        json={
            "email": "api_test@example.com",
            "password": "apitest123",
            "full_name": "API Test User"
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "api_test@example.com"
    assert "id" in data

def test_user_api_read():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_user_api_read_single():
    # First create a user to test reading
    create_response = client.post(
        "/users/",
        json={
            "email": "single_test@example.com",
            "password": "singletest123",
            "full_name": "Single Test User"
        },
    )
    user_id = create_response.json()["id"]
    
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["email"] == "single_test@example.com"

def test_user_api_update():
    create_response = client.post(
        "/users/",
        json={
            "email": "update_test@example.com",
            "password": "updatetest123",
            "full_name": "Update Test User"
        },
    )
    user_id = create_response.json()["id"]
    
    update_response = client.patch(
        f"/users/{user_id}",
        json={"full_name": "Updated Name"}
    )
    assert update_response.status_code == 200
    data = update_response.json()
    assert data["full_name"] == "Updated Name"

def test_user_api_delete():
    create_response = client.post(
        "/users/",
        json={
            "email": "delete_test@example.com",
            "password": "deletetest123",
            "full_name": "Delete Test User"
        },
    )
    user_id = create_response.json()["id"]
    
    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 200
    
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404