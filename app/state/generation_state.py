from pydantic import BaseModel, Field


class GenerationState(BaseModel):

    requirement: str

    status: str = "Idle"

    progress: float = 0.0

    current_file: str | None = None

    completed_files: list[str] = Field(default_factory=list)

    failed_files: list[str] = Field(default_factory=list)

    logs: list[str] = Field(default_factory=list)

    project_path: str = ""

    def add_log(self, message: str):
        self.logs.append(message)

    def complete_file(self, filepath: str):
        self.completed_files.append(filepath)

    def fail_file(self, filepath: str):
        self.failed_files.append(filepath)