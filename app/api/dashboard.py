from pathlib import Path
from datetime import datetime

from fastapi import APIRouter

from app.services.project_detector import ProjectDetector

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)

PROJECTS_DIR = (
    Path(__file__).resolve().parents[2]
    / "generated_projects"
)


@router.get("/stats")
def dashboard_stats():

    PROJECTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    projects = [
        p
        for p in PROJECTS_DIR.iterdir()
        if p.is_dir()
    ]

    total_files = 0
    total_lines = 0

    recent_projects = []

    framework_stats = {}

    generated_today = 0

    today = datetime.now().date()

    for project in sorted(
        projects,
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    ):

        code_files = [
            f
            for f in project.rglob("*")
            if f.is_file()
        ]

        file_count = len(code_files)

        total_files += file_count

        # -----------------------------
        # Count lines
        # -----------------------------
        for file in code_files:

            try:

                total_lines += len(
                    file.read_text(
                        encoding="utf-8",
                        errors="ignore",
                    ).splitlines()
                )

            except Exception:
                pass

        # -----------------------------
        # Detect framework
        # -----------------------------
        try:

            framework = ProjectDetector.detect(project)

        except Exception:

            framework = "Unknown"

        framework_stats[framework] = (
            framework_stats.get(framework, 0) + 1
        )

        # -----------------------------
        # Generated Today
        # -----------------------------
        modified = datetime.fromtimestamp(
            project.stat().st_mtime
        )

        if modified.date() == today:
            generated_today += 1

        # -----------------------------
        # Recent Projects
        # -----------------------------
        recent_projects.append(
            {
                "name": project.name,
                "framework": framework,
                "files": file_count,
                "created_at": modified.strftime(
                    "%d %b %Y %I:%M %p"
                ),
            }
        )

    average_files = (
        round(total_files / len(projects), 1)
        if projects
        else 0
    )

    return {

        "projects": len(projects),

        "files": total_files,

        "lines": total_lines,

        "average_files": average_files,

        "generated_today": generated_today,

        "frameworks": framework_stats,

        "recent_projects": recent_projects[:5],

    }