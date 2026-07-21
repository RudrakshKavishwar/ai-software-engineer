from pathlib import Path

from app.models.project import ProjectStructure


class ProjectGenerator:

    @staticmethod
    def generate(project: ProjectStructure):

        root = Path("generated_projects") / project.project_name

        root.mkdir(parents=True, exist_ok=True)

        for file in project.files:

            filepath = root / file.path

            filepath.parent.mkdir(parents=True, exist_ok=True)

            filepath.write_text(
                file.content,
                encoding="utf-8"
            )

        return str(root)