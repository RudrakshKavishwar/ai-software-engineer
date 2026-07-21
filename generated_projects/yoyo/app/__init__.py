from fastapi import FastAPI

from app.config import settings
from app.routers import weather

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(weather.router, prefix="/api/v1/weather", tags=["weather"])