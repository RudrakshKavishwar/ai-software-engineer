from pathlib import Path
import subprocess

from app.services.project_detector import ProjectDetector


class ProjectRunner:
    """
    Runs generated projects based on their detected framework.
    """

    DEFAULT_PORT = 8001

    @staticmethod
    def run(project_path: Path):

        framework = ProjectDetector.detect(project_path)

        command = None

        # -----------------------------
        # FastAPI
        # -----------------------------
        if framework == "fastapi":

            command = [
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                str(ProjectRunner.DEFAULT_PORT),
            ]

        # -----------------------------
        # Django
        # -----------------------------
        elif framework == "django":

            command = [
                "python",
                "manage.py",
                "runserver",
                str(ProjectRunner.DEFAULT_PORT),
            ]

        # -----------------------------
        # Flask
        # -----------------------------
        elif framework == "flask":

            command = [
                "python",
                "app.py",
            ]

        # -----------------------------
        # React
        # -----------------------------
        elif framework == "react":

            command = [
                "npm",
                "start",
            ]

        # -----------------------------
        # Next.js
        # -----------------------------
        elif framework == "nextjs":

            command = [
                "npm",
                "run",
                "dev",
            ]

        # -----------------------------
        # Express / Node
        # -----------------------------
        elif framework in ("express", "node"):

            command = [
                "npm",
                "start",
            ]

        # -----------------------------
        # Flutter
        # -----------------------------
        elif framework == "flutter":

            command = [
                "flutter",
                "run",
            ]

        # -----------------------------
        # Spring Boot
        # -----------------------------
        elif framework == "spring":

            command = [
                "mvn",
                "spring-boot:run",
            ]

        else:

            raise Exception(
                f"Unsupported project type: {framework}"
            )

        process = subprocess.Popen(
            command,
            cwd=project_path,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        return {
            "status": "running",
            "framework": framework,
            "command": " ".join(command),
            "pid": process.pid,
            "url": (
                f"http://127.0.0.1:{ProjectRunner.DEFAULT_PORT}"
                if framework in ("fastapi", "django")
                else None
            ),
        }