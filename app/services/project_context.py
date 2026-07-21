from pathlib import Path


class ProjectContextService:
    """
    Collects the important context of a generated project
    for AI agents.
    """

    MAX_FILE_SIZE = 15000

    def build_context(
        self,
        project_path: Path
    ) -> str:

        context = []

        # ---------------------------------
        # Project Name
        # ---------------------------------

        context.append(
            f"# Project\n{project_path.name}\n"
        )

        # ---------------------------------
        # Folder Structure
        # ---------------------------------

        context.append(
            "# Folder Structure"
        )

        for file in sorted(project_path.rglob("*")):

            if file.is_file():

                relative = file.relative_to(
                    project_path
                )

                context.append(
                    str(relative).replace("\\", "/")
                )

        # ---------------------------------
        # Important Files
        # ---------------------------------

        important_files = [
            "README.md",
            "requirements.txt",
            "package.json",
            "pyproject.toml",
            ".env.example",
            "Dockerfile",
            "docker-compose.yml",
        ]

        for filename in important_files:

            file = project_path / filename

            if not file.exists():
                continue

            try:

                content = file.read_text(
                    encoding="utf-8"
                )

                context.append(
                    f"\n# {filename}\n"
                )

                context.append(content)

            except Exception:
                pass

        # ---------------------------------
        # Source Files
        # ---------------------------------

        for file in sorted(project_path.rglob("*")):

            if not file.is_file():
                continue

            suffix = file.suffix.lower()

            if suffix not in (
                ".py",
                ".ts",
                ".tsx",
                ".js",
                ".jsx",
                ".json",
                ".css",
                ".html",
                ".md",
            ):
                continue

            try:

                content = file.read_text(
                    encoding="utf-8"
                )

                if len(content) > self.MAX_FILE_SIZE:

                    content = (
                        content[
                            : self.MAX_FILE_SIZE
                        ]
                        + "\n\n...TRUNCATED..."
                    )

                relative = file.relative_to(
                    project_path
                )

                context.append(
                    f"\n# FILE: {relative}\n"
                )

                context.append(content)

            except Exception:
                continue

        return "\n".join(context)