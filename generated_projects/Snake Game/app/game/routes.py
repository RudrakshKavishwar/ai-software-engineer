from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.game import schemas, service
from app.game.models import Game

router = APIRouter(prefix="/game", tags=["game"])

@router.post("/", response_model=schemas.Game)
def create_game(db: Session = Depends(get_db)):
    return service.create_game(db)

@router.get("/{game_id}", response_model=schemas.Game)
def get_game(game_id: int, db: Session = Depends(get_db)):
    game = service.get_game(db, game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game

@router.put("/{game_id}/move", response_model=schemas.Game)
def move_snake(game_id: int, direction: schemas.Direction, db: Session = Depends(get_db)):
    game = service.move_snake(db, game_id, direction)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game

@router.delete("/{game_id}", response_model=schemas.Game)
def delete_game(game_id: int, db: Session = Depends(get_db)):
    game = service.delete_game(db, game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game