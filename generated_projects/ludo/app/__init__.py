from fastapi import FastAPI
from app.database import engine

from app.models import base
from app.models.game import Game
from app.models.player import Player

from app.api import game as game_router
from app.api import player as player_router

base.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ludo Game API",
    description="API for Indian Ludo Game",
    version="0.1.0"
)

app.include_router(game_router.router, prefix="/api/game", tags=["game"])
app.include_router(player_router.router, prefix="/api/player", tags=["player"])