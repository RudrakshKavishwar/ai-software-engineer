from pydantic import BaseModel


class GeneratedFile(BaseModel):
    path: str
    retries: int
    status: str


class GenerationReport(BaseModel):
    project: str
    total_files: int
    generated_files: list[GeneratedFile]