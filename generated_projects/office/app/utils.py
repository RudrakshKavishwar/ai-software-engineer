from sqlalchemy.orm import Session
from . import models, schemas

def get_or_create_department(db: Session, department_name: str):
    department = db.query(models.Department).filter(models.Department.name == department_name).first()
    if not department:
        department = models.Department(name=department_name)
        db.add(department)
        db.commit()
        db.refresh(department)
    return department

def get_or_create_role(db: Session, role_name: str):
    role = db.query(models.Role).filter(models.Role.name == role_name).first()
    if not role:
        role = models.Role(name=role_name)
        db.add(role)
        db.commit()
        db.refresh(role)
    return role

def assign_task_to_employee(db: Session, task: schemas.TaskCreate, employee_id: int):
    db_task = models.Task(**task.dict(), employee_id=employee_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_employee_by_email(db: Session, email: str):
    return db.query(models.Employee).filter(models.Employee.email == email).first()

def get_employee_tasks(db: Session, employee_id: int):
    return db.query(models.Task).filter(models.Task.employee_id == employee_id).all()

def get_department_employees(db: Session, department_id: int):
    return db.query(models.Employee).filter(models.Employee.department_id == department_id).all()