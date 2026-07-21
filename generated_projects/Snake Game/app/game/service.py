from typing import List, Optional
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.game.models import Game, GameState
from app.game.schemas import GameCreate, GameUpdate, GameOut


class GameService:
    @staticmethod
    def create_game(db: Session, game_data: GameCreate) -> GameOut:
        game = Game(
            width=game_data.width,
            height=game_data.height,
            snake_positions=game_data.snake_positions,
            food_position=game_data.food_position,
            direction=game_data.direction,
            score=0,
            state=GameState.RUNNING,
            created_at=datetime.utcnow()
        )
        db.add(game)
        db.commit()
        db.refresh(game)
        return GameOut.from_orm(game)

    @staticmethod
    def get_game(db: Session, game_id: int) -> Optional[GameOut]:
        game = db.query(Game).filter(Game.id == game_id).first()
        if not game:
            return None
        return GameOut.from_orm(game)

    @staticmethod
    def update_game(db: Session, game_id: int, game_data: GameUpdate) -> Optional[GameOut]:
        game = db.query(Game).filter(Game.id == game_id).first()
        if not game:
            return None

        for field, value in game_data.dict(exclude_unset=True).items():
            setattr(game, field, value)

        game.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(game)
        return GameOut.from_orm(game)

    @staticmethod
    def delete_game(db: Session, game_id: int) -> bool:
        game = db.query(Game).filter(Game.id == game_id).first()
        if not game:
            return False

        db.delete(game)
        db.commit()
        return True

    @staticmethod
    def move_snake(db: Session, game_id: int, direction: str) -> GameOut:
        game = db.query(Game).filter(Game.id == game_id).first()
        if not game:
            raise HTTPException(status_code=404, detail="Game not found")

        if game.state != GameState.RUNNING:
            raise HTTPException(status_code=400, detail="Game is not running")

        # Basic movement logic (simplified for example)
        head_x, head_y = game.snake_positions[0]
        
        if direction == "UP":
            head_y -= 1
        elif direction == "DOWN":
            head_y += 1
        elif direction == "LEFT":
            head_x -= 1
        elif direction == "RIGHT":
            head_x += 1

        new_head = (head_x, head_y)
        
        # Check boundaries
        if (head_x < 0 or head_x >= game.width or 
            head_y < 0 or head_y >= game.height):
            game.state = GameState.GAME_OVER
            db.commit()
            db.refresh(game)
            return GameOut.from_orm(game)

        # Check self-collision
        if new_head in game.snake_positions[:-1]:
            game.state = GameState.GAME_OVER
            db.commit()
            db.refresh(game)
            return GameOut.from_orm(game)

        # Move snake
        new_positions = [new_head] + game.snake_positions[:-1]
        
        # Check food collision
        if new_head == game.food_position:
            new_positions.append(game.snake_positions[-1])  # Grow snake
            game.score += 1
            # Generate new food (simplified random position)
            game.food_position = (head_x % game.width, head_y % game.height)

        game.snake_positions = new_positions
        game.direction = direction
        game.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(game)
        return GameOut.from_orm(game)

    @staticmethod
    def list_games(db: Session, skip: int = 0, limit: int = 100) -> List[GameOut]:
        games = db.query(Game).offset(skip).limit(limit).all()
        return [GameOut.from_orm(game) for game in games]