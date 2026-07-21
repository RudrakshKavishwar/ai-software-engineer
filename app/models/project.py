from pydantic import BaseModel
from typing import List


class GeneratedFile(BaseModel):
    path: str
    content: str


class ProjectStructure(BaseModel):
    project_name: str
    files: List[GeneratedFile]