from pathlib import Path


class ProjectTool:

    @staticmethod
    def create_project(name: str):

        base = Path("generated_projects") / name

        folders = [
            "app",
            "app/api",
            "app/models",
            "app/services",
            "tests",
            "docs"
        ]

        for folder in folders:
            (base / folder).mkdir(parents=True, exist_ok=True)

        return str(base)