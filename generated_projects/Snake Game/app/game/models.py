from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Game(Base):
    __tablename__ = 'games'

    id = Column(Integer, primary_key=True, index=True)
    width = Column(Integer, default=20)
    height = Column(Integer, default=20)
    is_active = Column(Boolean, default=True)
    snake = relationship("Snake", back_populates="game", uselist=False)
    food = relationship("Food", back_populates="game")

class Snake(Base):
    __tablename__ = 'snakes'

    id = Column(Integer, primary_key=True, index=True)
    game_id = Column(Integer, ForeignKey('games.id'))
    direction = Column(String, default="RIGHT")
    game = relationship("Game", back_populates="snake")
    segments = relationship("SnakeSegment", back_populates="snake")

class SnakeSegment(Base):
    __tablename__ = 'snake_segments'

    id = Column(Integer, primary_key=True, index=True)
    snake_id = Column(Integer, ForeignKey('snakes.id'))
    x = Column(Integer)
    y = Column(Integer)
    sequence = Column(Integer)
    snake = relationship("Snake", back_populates="segments")

class Food(Base):
    __tablename__ = 'food'

    id = Column(Integer, primary_key=True, index=True)
    game_id = Column(Integer, ForeignKey('games.id'))
    x = Column(Integer)
    y = Column(Integer)
    game = relationship("Game", back_populates="food")