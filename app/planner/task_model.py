from typing import List
from pydantic import BaseModel


class ProjectTask(BaseModel):
    title: str
    agent: str


class TaskPlan(BaseModel):
    project_name: str
    tasks: List[ProjectTask]