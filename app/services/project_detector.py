from pathlib import Path


class ProjectDetector:
    """
    Detects the framework used by a generated project.
    """

    @staticmethod
    def detect(project_path: Path) -> str:

        # -----------------------------
        # Flutter
        # -----------------------------
        if (project_path / "pubspec.yaml").exists():
            return "flutter"

        # -----------------------------
        # Java Spring Boot
        # -----------------------------
        if (
            (project_path / "pom.xml").exists()
            or (project_path / "build.gradle").exists()
        ):
            return "spring"

        # -----------------------------
        # Node / React / Next
        # -----------------------------
        package_json = project_path / "package.json"

        if package_json.exists():

            try:
                content = package_json.read_text(
                    encoding="utf-8"
                ).lower()

                if "next" in content:
                    return "nextjs"

                if "react" in content:
                    return "react"

                if "express" in content:
                    return "express"

                return "node"

            except Exception:
                return "node"

        # -----------------------------
        # Python Projects
        # -----------------------------
        if (project_path / "requirements.txt").exists():

            try:

                req = (
                    project_path / "requirements.txt"
                ).read_text(
                    encoding="utf-8"
                ).lower()

                if "fastapi" in req:
                    return "fastapi"

                if "django" in req:
                    return "django"

                if "flask" in req:
                    return "flask"

            except Exception:
                pass

            return "python"

        # -----------------------------
        # Unknown
        # -----------------------------
        return "unknown"