from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import grocery as grocery_api
from app.models.base import Base
from app.models.database import engine

app = FastAPI(
    title="Grocery Management App",
    description="API for managing grocery items",
    version="1.0.0"
)

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(
    grocery_api.router,
    prefix="/api/groceries",
    tags=["groceries"]
)