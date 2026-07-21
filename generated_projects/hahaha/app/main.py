from fastapi import FastAPI
from app.routers import user, department, task
from app.models import Base
from app.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="hahaha - Office Management System", version="1.0.0")

app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(department.router, prefix="/departments", tags=["departments"])
app.include_router(task.router, prefix="/tasks", tags=["tasks"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Office Management System"}