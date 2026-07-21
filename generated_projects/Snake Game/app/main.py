from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app.game.models import Base
from app.game.routes import router as game_router

app = FastAPI(title="Snake Game API")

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
app.include_router(game_router, prefix="/api/game", tags=["game"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Snake Game API"}