import pytest
from sqlalchemy.exc import IntegrityError
from app.models.base import Base
from app.models.game import Game
from app.models.player import Player
from app.database import SessionLocal

@pytest.fixture
def db_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

def test_game_model(db_session):
    game = Game(
        name="Test Game",
        max_players=4,
        status="waiting"
    )
    db_session.add(game)
    db_session.commit()
    
    assert game.id is not None
    assert game.name == "Test Game"
    assert game.max_players == 4
    assert game.status == "waiting"
    assert game.created_at is not None
    assert game.updated_at is not None

def test_player_model(db_session):
    game = Game(
        name="Test Game",
        max_players=4,
        status="waiting"
    )
    db_session.add(game)
    db_session.commit()
    
    player = Player(
        name="Test Player",
        color="red",
        game_id=game.id
    )
    db_session.add(player)
    db_session.commit()
    
    assert player.id is not None
    assert player.name == "Test Player"
    assert player.color == "red"
    assert player.game_id == game.id
    assert player.created_at is not None
    assert player.updated_at is not None

def test_player_requires_game(db_session):
    player = Player(
        name="Test Player",
        color="red"
    )
    db_session.add(player)
    with pytest.raises(IntegrityError):
        db_session.commit()

def test_game_player_relationship(db_session):
    game = Game(
        name="Test Game",
        max_players=4,
        status="waiting"
    )
    db_session.add(game)
    db_session.commit()
    
    player1 = Player(
        name="Player 1",
        color="red",
        game_id=game.id
    )
    player2 = Player(
        name="Player 2",
        color="blue",
        game_id=game.id
    )
    db_session.add_all([player1, player2])
    db_session.commit()
    
    assert len(game.players) == 2
    assert player1 in game.players
    assert player2 in game.players