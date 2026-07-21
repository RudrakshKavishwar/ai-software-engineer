from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

Base = declarative_base()

def init_db():
    from .game import Game
    from .player import Player
    from .score import Score
    Base.metadata.create_all(bind=engine)

DATABASE_URL = "postgresql://postgres:postgres@localhost/yellow"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()