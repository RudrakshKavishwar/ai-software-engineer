from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas.task import TaskCreate, TaskUpdate, Task
from app.models.task import Task as TaskModel
from app.models.user import User as UserModel
from app.models.department import Department as DepartmentModel
from app.database import get_db

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

@router.post("/", response_model=Task)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    # Check if assigned_to user exists
    db_user = db.query(UserModel).filter(UserModel.id == task.assigned_to).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if department exists if provided
    if task.department_id:
        db_department = db.query(DepartmentModel).filter(DepartmentModel.id == task.department_id).first()
        if not db_department:
            raise HTTPException(status_code=404, detail="Department not found")
    
    db_task = TaskModel(
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        due_date=task.due_date,
        assigned_to=task.assigned_to,
        department_id=task.department_id
    )
    
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.get("/", response_model=List[Task])
def read_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = db.query(TaskModel).offset(skip).limit(limit).all()
    return tasks

@router.get("/{task_id}", response_model=Task)
def read_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    db_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.assigned_to:
        db_user = db.query(UserModel).filter(UserModel.id == task.assigned_to).first()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")
    
    if task.department_id:
        db_department = db.query(DepartmentModel).filter(DepartmentModel.id == task.department_id).first()
        if not db_department:
            raise HTTPException(status_code=404, detail="Department not found")
    
    update_data = task.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)
    
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully"}