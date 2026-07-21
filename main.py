from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.settings import settings

from app.api.chat import router as chat_router
from app.api.planner import router as planner_router
from app.api.workflow import router as workflow_router
from app.api.coding import router as coding_router
from app.api.engine import router as engine_router
from app.api.projects import router as projects_router
from app.api.dashboard import router as dashboard_router
from app.api.runner import router as runner_router
from app.api.validator import router as validator_router
from app.api.progress import router as progress_router
from app.api.notifications import router as notifications_router
from app.api.agents import router as agents_router
from app.api.history import router as history_router
from app.api.settings import router as settings_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI SDLC Engineer - Multi-Agent AI Platform"
)

# ----------------------------------------------------
# CORS Configuration
# ----------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
        "http://192.168.1.9:3000",
        "http://192.168.1.9:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------------------
# Register Routers
# ----------------------------------------------------
app.include_router(chat_router)
app.include_router(planner_router)
app.include_router(workflow_router)
app.include_router(coding_router)
app.include_router(engine_router)
app.include_router(projects_router)
app.include_router(dashboard_router)
app.include_router(runner_router)
app.include_router(validator_router)
app.include_router(progress_router)
app.include_router(notifications_router)
app.include_router(agents_router)
app.include_router(history_router)
app.include_router(settings_router)

# ----------------------------------------------------
# Root Endpoint
# ----------------------------------------------------
@app.get("/")
async def root():
    return {
        "message": "AI SDLC Engineer Running 🚀",
        "version": settings.APP_VERSION,
        "docs": "/docs",
    }


# ----------------------------------------------------
# Health Check
# ----------------------------------------------------
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "model": settings.MODEL_NAME,
        "version": settings.APP_VERSION,
    }