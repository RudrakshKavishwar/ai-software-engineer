from fastapi import APIRouter
from app.routers import todos

router = APIRouter()
router.include_router(todos.router, prefix="/todos", tags=["todos"])