from fastapi import FastAPI
from .api import router as api_router
from .models.base import Base
from .models.grocery import Grocery
from .schemas.grocery import GroceryCreate, GroceryUpdate, GroceryResponse

app = FastAPI(title="Grocery Management App")

app.include_router(api_router, prefix="/api")

__all__ = ["app", "Base", "Grocery", "GroceryCreate", "GroceryUpdate", "GroceryResponse"]