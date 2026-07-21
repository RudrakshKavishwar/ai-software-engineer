import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.game.models import Game
from app.game.schemas import GameCreate, GameState
from app.database import SessionLocal
from app.game.service import create_game, get_game, update_game_state

client = TestClient(app)

@pytest.fixture(scope="module")
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_game():
    game_data = {"width": 20, "height": 20, "snake_length": 3}
    response = client.post("/games/", json=game_data)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["width"] == 20
    assert data["height"] == 20
    assert data["snake_length"] == 3

def test_get_game(db_session):
    game = create_game(db_session, GameCreate(width=20, height=20, snake_length=3))
    response = client.get(f"/games/{game.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == game.id
    assert data["width"] == 20

def test_update_game_state(db_session):
    game = create_game(db_session, GameCreate(width=20, height=20, snake_length=3))
    new_state = {"direction": "right", "snake": [[0,0],[0,1],[0,2]], "food": [5,5]}
    response = client.patch(f"/games/{game.id}/state", json=new_state)
    assert response.status_code == 200
    data = response.json()
    assert data["state"]["direction"] == "right"
    assert len(data["state"]["snake"]) == 3

def test_get_nonexistent_game():
    response = client.get("/games/99999")
    assert response.status_code == 404

def test_update_nonexistent_game_state():
    new_state = {"direction": "right", "snake": [[0,0],[0,1],[0,2]], "food": [5,5]}
    response = client.patch("/games/99999/state", json=new_state)
    assert response.status_code == 404

def test_invalid_game_creation():
    invalid_data = {"width": -10, "height": 20, "snake_length": 3}
    response = client.post("/games/", json=invalid_data)
    assert response.status_code == 422