import pytest
from app.game_logic.ludo import LudoGame
from app.models.player import Player
from app.models.game import Game
from app.schemas.game import GameCreate, GameUpdate
from app.schemas.player import PlayerCreate
from app.database import SessionLocal

@pytest.fixture
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def sample_players():
    return [
        PlayerCreate(name="Player1", color="red"),
        PlayerCreate(name="Player2", color="blue"),
        PlayerCreate(name="Player3", color="green"),
        PlayerCreate(name="Player4", color="yellow")
    ]

@pytest.fixture
def sample_game(sample_players):
    game = GameCreate()
    return game

def test_initialize_game(sample_game, sample_players, db_session):
    ludo_game = LudoGame()
    game = ludo_game.initialize_game(db_session, sample_game, sample_players)
    
    assert game is not None
    assert len(game.players) == 4
    assert game.status == "created"
    assert game.current_turn == 0

def test_start_game(sample_game, sample_players, db_session):
    ludo_game = LudoGame()
    game = ludo_game.initialize_game(db_session, sample_game, sample_players)
    started_game = ludo_game.start_game(db_session, game.id)
    
    assert started_game.status == "started"
    assert started_game.current_turn in [0, 1, 2, 3]

def test_roll_dice(sample_game, sample_players, db_session):
    ludo_game = LudoGame()
    game = ludo_game.initialize_game(db_session, sample_game, sample_players)
    started_game = ludo_game.start_game(db_session, game.id)
    
    dice_value = ludo_game.roll_dice(started_game.current_player_id)
    
    assert 1 <= dice_value <= 6

def test_move_piece(sample_game, sample_players, db_session):
    ludo_game = LudoGame()
    game = ludo_game.initialize_game(db_session, sample_game, sample_players)
    started_game = ludo_game.start_game(db_session, game.id)
    
    # Get first player's first piece
    player = started_game.players[started_game.current_turn]
    piece = player.pieces[0]
    
    # Roll dice and move
    dice_value = ludo_game.roll_dice(player.id)
    updated_game = ludo_game.move_piece(db_session, started_game.id, player.id, piece.id, dice_value)
    
    assert updated_game is not None
    assert any(p.position != 0 for p in updated_game.players[updated_game.current_turn].pieces)

def test_check_winner(sample_game, sample_players, db_session):
    ludo_game = LudoGame()
    game = ludo_game.initialize_game(db_session, sample_game, sample_players)
    started_game = ludo_game.start_game(db_session, game.id)
    
    # Simulate all pieces reaching home for first player
    player = started_game.players[0]
    for piece in player.pieces:
        piece.position = 57  # Home position
    
    winner = ludo_game.check_winner(db_session, started_game.id)
    
    assert winner == player.id
    assert started_game.status == "completed"