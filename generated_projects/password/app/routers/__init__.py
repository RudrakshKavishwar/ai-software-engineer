from fastapi import APIRouter
from . import auth, passwords

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(passwords.router, prefix="/passwords", tags=["passwords"])