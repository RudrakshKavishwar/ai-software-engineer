from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import user, department, task
from .models import Base
from .database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="hahaha Office Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(department.router)
app.include_router(task.router)