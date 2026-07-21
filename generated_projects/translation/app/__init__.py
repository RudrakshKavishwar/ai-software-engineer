from fastapi import FastAPI
from .api.endpoints import translation as translation_endpoints
from .services import translation as translation_service
from .models import translation as translation_model
from .schemas import translation as translation_schema

def create_app():
    app = FastAPI(title="Translation App", description="English to Hindi Translation Service")
    
    # Include routers
    app.include_router(
        translation_endpoints.router,
        prefix="/api/v1/translations",
        tags=["translations"]
    )
    
    return app