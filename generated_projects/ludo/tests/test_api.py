import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.api.game import router as game_router
from app.api.player import router as player_router
from app.database import Base, get_db
from app.main import app
from app.models.game import Game
from app.models.player import Player
from app.schemas.game import GameCreate, GameUpdate
from app.schemas.player import PlayerCreate, PlayerUpdate

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost/test_ludo"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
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

def test_create_game(test_db):
    game_data = {"name": "Test Game", "max_players": 4}
    response = client.post("/games/", json=game_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == game_data["name"]
    assert data["max_players"] == game_data["max_players"]
    assert "id" in data

def test_get_game(test_db):
    game_data = {"name": "Test Game", "max_players": 4}
    response = client.post("/games/", json=game_data)
    game_id = response.json()["id"]
    
    response = client.get(f"/games/{game_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == game_data["name"]
    assert data["max_players"] == game_data["max_players"]

def test_update_game(test_db):
    game_data = {"name": "Test Game", "max_players": 4}
    response = client.post("/games/", json=game_data)
    game_id = response.json()["id"]
    
    update_data = {"name": "Updated Game", "max_players": 2}
    response = client.put(f"/games/{game_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]
    assert data["max_players"] == update_data["max_players"]

def test_delete_game(test_db):
    game_data = {"name": "Test Game", "max_players": 4}
    response = client.post("/games/", json=game_data)
    game_id = response.json()["id"]
    
    response = client.delete(f"/games/{game_id}")
    assert response.status_code == 200
    
    response = client.get(f"/games/{game_id}")
    assert response.status_code == 404

def test_create_player(test_db):
    player_data = {"name": "Test Player", "color": "red"}
    response = client.post("/players/", json=player_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == player_data["name"]
    assert data["color"] == player_data["color"]
    assert "id" in data

def test_get_player(test_db):
    player_data = {"name": "Test Player", "color": "red"}
    response = client.post("/players/", json=player_data)
    player_id = response.json()["id"]
    
    response = client.get(f"/players/{player_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == player_data["name"]
    assert data["color"] == player_data["color"]

def test_update_player(test_db):
    player_data = {"name": "Test Player", "color": "red"}
    response = client.post("/players/", json=player_data)
    player_id = response.json()["id"]
    
    update_data = {"name": "Updated Player", "color": "blue"}
    response = client.put(f"/players/{player_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]
    assert data["color"] == update_data["color"]

def test_delete_player(test_db):
    player_data = {"name": "Test Player", "color": "red"}
    response = client.post("/players/", json=player_data)
    player_id = response.json()["id"]
    
    response = client.delete(f"/players/{player_id}")
    assert response.status_code == 200
    
    response = client.get(f"/players/{player_id}")
    assert response.status_code == 404