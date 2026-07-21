from typing import Optional
from threading import Lock


class ProgressTracker:

    def __init__(self, total: int):

        self.total = total
        self.completed = 0

        self.current_file: Optional[str] = None
        self.current_step = "Initializing"

        self.logs: list[str] = []

        self._lock = Lock()

    def log(
        self,
        message: str,
        step: Optional[str] = None,
    ):
        with self._lock:

            if step:
                self.current_step = step

            self.logs.append(message)

    def start_file(self, filepath: str):

        with self._lock:

            self.current_file = filepath
            self.current_step = "Generating"

            self.logs.append(
                f"Generating {filepath}"
            )

    def step(self):

        with self._lock:

            self.completed += 1

    def review(
        self,
        filepath: str,
        result: str,
    ):

        with self._lock:

            self.logs.append(
                f"Review {filepath}: {result}"
            )

    def fail(
        self,
        reason: str = "Generation Failed",
    ):

        with self._lock:

            self.current_step = "Failed"

            self.logs.append(reason)

    def finish(self):

        with self._lock:

            self.current_step = "Completed"

            self.logs.append(
                "Project generation completed."
            )

    def progress(self):

        if self.total == 0:
            return 100.0

        return round(
            self.completed / self.total * 100,
            2,
        )

    def get_status(self):

        return {

            "step": self.current_step,

            "current_file": self.current_file,

            "completed": self.completed,

            "total": self.total,

            "progress": self.progress(),

            "logs": self.logs,
        }