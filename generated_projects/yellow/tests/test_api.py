import pytest
from fastapi.testclient import TestClient
from app.api.endpoints import app
from app.models.game import Game
from app.schemas.game import GameCreate, GameUpdate

client = TestClient(app)

@pytest.fixture
def test_game():
    return Game(
        id=1,
        player_name="test_player",
        score=0,
        level=1,
        is_active=True
    )

def test_create_game():
    game_data = {"player_name": "test_player"}
    response = client.post("/games/", json=game_data)
    assert response.status_code == 201
    data = response.json()
    assert data["player_name"] == "test_player"
    assert data["score"] == 0
    assert data["level"] == 1
    assert data["is_active"] is True

def test_get_game(test_game):
    response = client.get(f"/games/{test_game.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_game.id
    assert data["player_name"] == test_game.player_name

def test_update_game(test_game):
    update_data = {"score": 100, "level": 2}
    response = client.put(f"/games/{test_game.id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["score"] == 100
    assert data["level"] == 2

def test_delete_game(test_game):
    response = client.delete(f"/games/{test_game.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["is_active"] is False

def test_list_games():
    response = client.get("/games/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_nonexistent_game():
    response = client.get("/games/9999")
    assert response.status_code == 404

def test_update_nonexistent_game():
    update_data = {"score": 100}
    response = client.put("/games/9999", json=update_data)
    assert response.status_code == 404

def test_delete_nonexistent_game():
    response = client.delete("/games/9999")
    assert response.status_code == 404