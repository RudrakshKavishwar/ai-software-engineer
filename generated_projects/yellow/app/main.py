from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.endpoints import router as api_router
from app.models import Base
from app.database import engine

def create_application() -> FastAPI:
    application = FastAPI(
        title="yellow",
        description="Snake Game API",
        version="0.1.0"
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(api_router, prefix="/api")

    return application

app = create_application()

@app.on_event("startup")
async def startup():
    Base.metadata.create_all(bind=engine)