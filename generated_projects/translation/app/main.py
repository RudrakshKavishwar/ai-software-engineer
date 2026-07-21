from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import translation
from app.models.database import Base, engine

def create_app():
    app = FastAPI(title="English to Hindi Translation API")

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
        translation.router,
        prefix="/api/translate",
        tags=["translation"]
    )

    return app

app = create_app()