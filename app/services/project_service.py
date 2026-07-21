from pathlib import Path
import re


class ProjectService:

    @staticmethod
    def sanitize_name(name: str) -> str:
        """
        Remove invalid characters from project name.
        """
        name = re.sub(r'[<>:"/\\|?*]', "", name).strip()

        if not name:
            name = "Untitled Project"

        return name

    @staticmethod
    def create_project(project_name: str) -> Path:
        """
        Creates the generated project inside:

        ai-software-engineer/
        └── generated_projects/
            └── <project_name>
        """

        # Project root
        project_root = Path(__file__).resolve().parents[2]

        # Existing generated_projects folder
        generated_projects = project_root / "generated_projects"

        generated_projects.mkdir(
            parents=True,
            exist_ok=True
        )

        project_name = ProjectService.sanitize_name(project_name)

        project_path = generated_projects / project_name

        project_path.mkdir(
            parents=True,
            exist_ok=True
        )

        print("=" * 80)
        print("PROJECT ROOT :", project_root)
        print("SAVE LOCATION:", project_path)
        print("=" * 80)

        return project_path