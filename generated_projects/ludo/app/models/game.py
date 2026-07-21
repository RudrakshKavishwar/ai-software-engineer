from sqlalchemy import Column, Integer, String, ForeignKey, JSON, DateTime, Boolean
from datetime import datetime
from enum import Enum

from app.models.base import Base

class GameStatus(str, Enum):
    WAITING = "waiting"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    room_code = Column(String(6), unique=True, index=True, nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    current_turn = Column(Integer, ForeignKey("users.id"))
    status = Column(String(20), default=GameStatus.WAITING, nullable=False)
    players = Column(JSON, default=[], nullable=False)  # List of player user_ids
    board_state = Column(JSON, default={}, nullable=False)
    winner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_private = Column(Boolean, default=False, nullable=False)
    password = Column(String(100))