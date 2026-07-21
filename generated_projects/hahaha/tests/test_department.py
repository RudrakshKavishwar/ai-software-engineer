import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from app.main import app
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate
from app.db.session import SessionLocal

client = TestClient(app)

@pytest.fixture(scope="module")
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_department(db_session: Session):
    department_data = {"name": "Engineering"}
    response = client.post("/departments/", json=department_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Engineering"

def test_read_department(db_session: Session):
    department = Department(name="HR")
    db_session.add(department)
    db_session.commit()
    db_session.refresh(department)
    response = client.get(f"/departments/{department.id}")
    assert response.status_code == 200
    assert response.json()["name"] == "HR"

def test_update_department(db_session: Session):
    department = Department(name="Finance")
    db_session.add(department)
    db_session.commit()
    db_session.refresh(department)
    update_data = {"name": "Accounting"}
    response = client.put(f"/departments/{department.id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["name"] == "Accounting"

def test_delete_department(db_session: Session):
    department = Department(name="Marketing")
    db_session.add(department)
    db_session.commit()
    db_session.refresh(department)
    response = client.delete(f"/departments/{department.id}")
    assert response.status_code == 200
    assert db_session.query(Department).filter(Department.id == department.id).first() is None

def test_list_departments(db_session: Session):
    department1 = Department(name="Sales")
    department2 = Department(name="IT")
    db_session.add_all([department1, department2])
    db_session.commit()
    response = client.get("/departments/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    assert any(d["name"] == "Sales" for d in data)
    assert any(d["name"] == "IT" for d in data)