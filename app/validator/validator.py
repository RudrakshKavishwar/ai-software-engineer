from pathlib import Path


class ProjectValidator:

    REQUIRED_FILES = [
        "README.md",
    ]

    OPTIONAL_FILES = [
        "Dockerfile",
        ".env.example",
        ".gitignore",
        "LICENSE",
    ]

    SOURCE_EXTENSIONS = {
        ".py",
        ".js",
        ".jsx",
        ".ts",
        ".tsx",
        ".java",
        ".dart",
        ".go",
    }

    def validate(self, project: Path):

        report = []

        score = 100

        # -----------------------------------
        # Required Files
        # -----------------------------------

        for file in self.REQUIRED_FILES:

            exists = (project / file).exists()

            report.append({
                "title": file,
                "status": exists,
                "required": True,
            })

            if not exists:
                score -= 15

        # -----------------------------------
        # Optional Files
        # -----------------------------------

        for file in self.OPTIONAL_FILES:

            exists = (project / file).exists()

            report.append({
                "title": file,
                "status": exists,
                "required": False,
            })

            if not exists:
                score -= 3

        # -----------------------------------
        # Dependency File
        # -----------------------------------

        dependency = any([
            (project / "requirements.txt").exists(),
            (project / "package.json").exists(),
            (project / "pyproject.toml").exists(),
            (project / "pubspec.yaml").exists(),
            (project / "pom.xml").exists(),
        ])

        report.append({
            "title": "Dependencies",
            "status": dependency,
            "required": True,
        })

        if not dependency:
            score -= 15

        # -----------------------------------
        # Source Files
        # -----------------------------------

        source_files = []

        for file in project.rglob("*"):

            if file.is_file():

                if file.suffix.lower() in self.SOURCE_EXTENSIONS:

                    source_files.append(file)

        report.append({
            "title": "Source Files",
            "status": len(source_files) > 0,
            "count": len(source_files),
        })

        if len(source_files) == 0:
            score -= 25

        # -----------------------------------
        # Test Files
        # -----------------------------------

        tests = list(project.rglob("test_*")) + \
                list(project.rglob("*test*"))

        report.append({
            "title": "Tests",
            "status": len(tests) > 0,
            "count": len(tests),
        })

        if len(tests) == 0:
            score -= 5

        # -----------------------------------
        # GitHub Actions
        # -----------------------------------

        github = (
            project
            / ".github"
            / "workflows"
        )

        report.append({
            "title": "GitHub Actions",
            "status": github.exists(),
        })

        if not github.exists():
            score -= 3

        # -----------------------------------
        # Empty Files
        # -----------------------------------

        empty = 0

        for file in source_files:

            try:

                if file.stat().st_size == 0:
                    empty += 1

            except Exception:
                pass

        report.append({
            "title": "Empty Files",
            "status": empty == 0,
            "count": empty,
        })

        if empty > 0:
            score -= empty

        return {

            "score": max(score, 0),

            "checks": report,

            "source_files": len(source_files),

            "empty_files": empty,

            "tests": len(tests),

        }