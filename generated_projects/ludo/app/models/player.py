from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base
from app.models.game import Game

class Player(Base):
    __tablename__ = 'players'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    color = Column(String, nullable=False)
    game_id = Column(Integer, ForeignKey('games.id'))
    position = Column(Integer, default=0)
    status = Column(String, default='waiting')  # waiting, playing, finished

    game = relationship("Game", back_populates="players")

    def __repr__(self):
        return f"<Player(name='{self.name}', color='{self.color}', status='{self.status}')>"