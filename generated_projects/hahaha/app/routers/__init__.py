from fastapi import APIRouter
from app.routers import user, department, task

router = APIRouter()

router.include_router(user.router, prefix="/users", tags=["users"])
router.include_router(department.router, prefix="/departments", tags=["departments"])
router.include_router(task.router, prefix="/tasks", tags=["tasks"])