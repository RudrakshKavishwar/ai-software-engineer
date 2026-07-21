from fastapi import FastAPI
from app.routers import weather
from app.config import settings

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

app.include_router(weather.router)

@app.get("/")
def root():
    return {"message": "Welcome to YoYo Weather Application!"}