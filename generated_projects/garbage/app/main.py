from fastapi import FastAPI
from app.db.database import engine, Base
from app.routes import garbage_routes
from app.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Garbage Collection App",
    description="An app to manage garbage collection",
    version="0.1.0",
)

app.include_router(garbage_routes.router, prefix="/api")