from fastapi import APIRouter

from app.api.v1.endpoints import books, users, loans

router = APIRouter()

router.include_router(books.router, prefix="/books", tags=["books"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(loans.router, prefix="/loans", tags=["loans"])