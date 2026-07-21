import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeUpdate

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

def test_create_employee(test_db):
    employee_data = {"name": "John Doe", "email": "john@example.com", "department_id": 1}
    response = client.post("/employees/", json=employee_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == employee_data["name"]
    assert data["email"] == employee_data["email"]
    assert "id" in data

def test_get_employee(test_db):
    employee_data = {"name": "Jane Smith", "email": "jane@example.com", "department_id": 1}
    response = client.post("/employees/", json=employee_data)
    emp_id = response.json()["id"]
    
    response = client.get(f"/employees/{emp_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == emp_id
    assert data["name"] == employee_data["name"]

def test_get_non_existent_employee(test_db):
    response = client.get("/employees/999")
    assert response.status_code == 404

def test_get_all_employees(test_db):
    client.post("/employees/", json={"name": "Emp1", "email": "emp1@test.com", "department_id": 1})
    client.post("/employees/", json={"name": "Emp2", "email": "emp2@test.com", "department_id": 1})
    
    response = client.get("/employees/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_update_employee(test_db):
    employee_data = {"name": "Original", "email": "original@test.com", "department_id": 1}
    response = client.post("/employees/", json=employee_data)
    emp_id = response.json()["id"]
    
    update_data = {"name": "Updated", "email": "updated@test.com"}
    response = client.put(f"/employees/{emp_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]
    assert data["email"] == update_data["email"]

def test_delete_employee(test_db):
    employee_data = {"name": "To Delete", "email": "delete@test.com", "department_id": 1}
    response = client.post("/employees/", json=employee_data)
    emp_id = response.json()["id"]
    
    response = client.delete(f"/employees/{emp_id}")
    assert response.status_code == 204
    
    response = client.get(f"/employees/{emp_id}")
    assert response.status_code == 404