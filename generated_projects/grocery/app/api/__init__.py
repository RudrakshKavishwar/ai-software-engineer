from fastapi import APIRouter
from app.api.endpoints import grocery

router = APIRouter()
router.include_router(grocery.router, prefix="/groceries", tags=["groceries"])