from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.models.game import Game
from app.schemas.game import GameCreate, GameUpdate, GameInDB
from app.db.session import get_db

router = APIRouter()

@router.post("/games/", response_model=GameInDB)
def create_game(game: GameCreate, db: Session = Depends(get_db)):
    db_game = Game(**game.dict())
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game

@router.get("/games/", response_model=List[GameInDB])
def read_games(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    games = db.query(Game).offset(skip).limit(limit).all()
    return games

@router.get("/games/{game_id}", response_model=GameInDB)
def read_game(game_id: int, db: Session = Depends(get_db)):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return game

@router.put("/games/{game_id}", response_model=GameInDB)
def update_game(game_id: int, game: GameUpdate, db: Session = Depends(get_db)):
    db_game = db.query(Game).filter(Game.id == game_id).first()
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    for var, value in vars(game).items():
        setattr(db_game, var, value) if value is not None else None
    db.add(db_game)
    db.commit()
    db.refresh(db_game)
    return db_game

@router.delete("/games/{game_id}", response_model=GameInDB)
def delete_game(game_id: int, db: Session = Depends(get_db)):
    game = db.query(Game).filter(Game.id == game_id).first()
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    db.delete(game)
    db.commit()
    return game