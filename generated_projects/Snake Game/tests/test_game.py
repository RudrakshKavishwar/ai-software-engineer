import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.game.models import GameState
from app.game.schemas import GameCreate, Direction
from app.game.service import create_game, move_snake, check_collision
from app.database import get_db, Base, engine, SessionLocal

client = TestClient(app)

@pytest.fixture(scope="module")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_game(db_session):
    game_data = GameCreate(width=20, height=20)
    game = create_game(db_session, game_data)
    assert game.width == 20
    assert game.height == 20
    assert len(game.snake) > 0
    assert game.food is not None

def test_move_snake(db_session):
    game_data = GameCreate(width=20, height=20)
    game = create_game(db_session, game_data)
    
    initial_snake = game.snake.copy()
    game = move_snake(db_session, game.id, Direction.RIGHT)
    
    assert game.snake != initial_snake
    assert game.snake[0][0] == initial_snake[0][0] + 1
    assert game.snake[0][1] == initial_snake[0][1]

def test_check_collision_wall(db_session):
    game_data = GameCreate(width=5, height=5)
    game = create_game(db_session, game_data)
    
    # Force snake to hit the wall
    game.snake = [[0, 0]]  # Left wall
    assert check_collision(game) == True
    
    game.snake = [[4, 0]]  # Right wall (width=5)
    assert check_collision(game) == True
    
    game.snake = [[0, 0]]  # Top wall
    assert check_collision(game) == True
    
    game.snake = [[0, 4]]  # Bottom wall (height=5)
    assert check_collision(game) == True

def test_check_collision_self(db_session):
    game_data = GameCreate(width=20, height=20)
    game = create_game(db_session, game_data)
    
    game.snake = [[5, 5], [5, 6], [5, 5]]  # Snake colliding with itself
    assert check_collision(game) == True

def test_api_create_game(db_session):
    response = client.post("/games/", json={"width": 20, "height": 20})
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["width"] == 20
    assert data["height"] == 20

def test_api_move_snake(db_session):
    # First create a game
    response = client.post("/games/", json={"width": 20, "height": 20})
    game_id = response.json()["id"]
    
    # Then move the snake
    response = client.patch(f"/games/{game_id}/move", json={"direction": "RIGHT"})
    assert response.status_code == 200
    data = response.json()
    assert "snake" in data
    assert len(data["snake"]) > 0