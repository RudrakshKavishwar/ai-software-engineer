import pytest
from app.core.game import SnakeGame
from app.models.game import Direction

@pytest.fixture
def game():
    return SnakeGame(width=20, height=20)

def test_initial_snake_position(game):
    assert game.snake == [(10, 10)]
    assert game.direction == Direction.RIGHT

def test_snake_movement(game):
    initial_head = game.snake[0]
    game.move()
    assert game.snake[0] == (initial_head[0] + 1, initial_head[1])

def test_snake_growth(game):
    initial_length = len(game.snake)
    game.generate_food()
    food_pos = game.food_position
    game.snake.insert(0, food_pos)
    game.move()
    assert len(game.snake) == initial_length + 1

def test_collision_with_wall(game):
    game.snake = [(19, 10)]
    game.direction = Direction.RIGHT
    assert game.check_collision() is True

def test_collision_with_self(game):
    game.snake = [(10, 10), (10, 11), (11, 11), (11, 10), (10, 10)]
    assert game.check_collision() is True

def test_direction_change(game):
    game.change_direction(Direction.UP)
    assert game.direction == Direction.UP
    game.change_direction(Direction.LEFT)  # Should not change to opposite direction
    assert game.direction == Direction.UP

def test_food_generation(game):
    game.generate_food()
    assert game.food_position not in game.snake
    assert 0 <= game.food_position[0] < game.width
    assert 0 <= game.food_position[1] < game.height

def test_score_increment(game):
    initial_score = game.score
    game.snake.insert(0, game.food_position)
    game.move()
    assert game.score == initial_score + 1