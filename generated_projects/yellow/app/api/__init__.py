from fastapi import APIRouter
from app.api.endpoints import game

router = APIRouter()
router.include_router(game.router, prefix="/game", tags=["game"])