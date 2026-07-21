from pydantic import BaseModel
from typing import List


class ProjectFile(BaseModel):
    path: str
    description: str


class FilePlan(BaseModel):
    files: List[ProjectFile]