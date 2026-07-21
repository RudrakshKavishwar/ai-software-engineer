from fastapi import APIRouter

router = APIRouter()

def include_api_routes():
    from . import game, player
    router.include_router(game.router, prefix="/game", tags=["game"])
    router.include_router(player.router, prefix="/player", tags=["player"])

include_api_routes()