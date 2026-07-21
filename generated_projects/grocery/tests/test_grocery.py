import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.models.grocery import Grocery
from app.schemas.grocery import GroceryCreate, GroceryUpdate
from app.crud.grocery import create_grocery, get_grocery, update_grocery, delete_grocery
from app.db.session import SessionLocal

client = TestClient(app)

@pytest.fixture(scope="module")
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_grocery(db_session: Session):
    grocery_data = {"name": "Test Grocery", "quantity": 5, "price": 10.99}
    grocery = GroceryCreate(**grocery_data)
    created_grocery = create_grocery(db_session, grocery)
    assert created_grocery.name == grocery_data["name"]
    assert created_grocery.quantity == grocery_data["quantity"]
    assert created_grocery.price == grocery_data["price"]

def test_get_grocery(db_session: Session):
    grocery_data = {"name": "Test Get Grocery", "quantity": 3, "price": 5.99}
    grocery = GroceryCreate(**grocery_data)
    created_grocery = create_grocery(db_session, grocery)
    retrieved_grocery = get_grocery(db_session, created_grocery.id)
    assert retrieved_grocery.name == grocery_data["name"]
    assert retrieved_grocery.quantity == grocery_data["quantity"]
    assert retrieved_grocery.price == grocery_data["price"]

def test_update_grocery(db_session: Session):
    grocery_data = {"name": "Test Update Grocery", "quantity": 2, "price": 7.99}
    grocery = GroceryCreate(**grocery_data)
    created_grocery = create_grocery(db_session, grocery)
    
    update_data = {"name": "Updated Grocery", "quantity": 4, "price": 8.99}
    updated_grocery = update_grocery(db_session, created_grocery.id, GroceryUpdate(**update_data))
    
    assert updated_grocery.name == update_data["name"]
    assert updated_grocery.quantity == update_data["quantity"]
    assert updated_grocery.price == update_data["price"]

def test_delete_grocery(db_session: Session):
    grocery_data = {"name": "Test Delete Grocery", "quantity": 1, "price": 3.99}
    grocery = GroceryCreate(**grocery_data)
    created_grocery = create_grocery(db_session, grocery)
    
    deleted_grocery = delete_grocery(db_session, created_grocery.id)
    assert deleted_grocery.id == created_grocery.id
    
    retrieved_grocery = get_grocery(db_session, created_grocery.id)
    assert retrieved_grocery is None

def test_api_create_grocery():
    grocery_data = {"name": "API Test Grocery", "quantity": 10, "price": 12.99}
    response = client.post("/api/groceries/", json=grocery_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == grocery_data["name"]
    assert data["quantity"] == grocery_data["quantity"]
    assert data["price"] == grocery_data["price"]

def test_api_get_grocery():
    # First create a grocery item
    grocery_data = {"name": "API Get Test", "quantity": 7, "price": 9.99}
    create_response = client.post("/api/g