from fastapi import FastAPI
from app.api.endpoints import router as api_router
from app.models import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

def create_app():
    app = FastAPI(title="Yellow Snake Game", version="1.0.0")
    app.include_router(api_router, prefix="/api")

    engine = create_engine("postgresql://user:password@localhost/yellow")
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    return app, SessionLocal

app, SessionLocal = create_app()