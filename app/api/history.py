from pathlib import Path
from datetime import datetime

from fastapi import APIRouter

router = APIRouter(
    prefix="/history",
    tags=["History"]
)

PROJECTS_DIR = (
    Path(__file__).resolve().parents[2]
    / "generated_projects"
)


@router.get("/")
def get_history():

    PROJECTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    history = []

    for project in sorted(
        PROJECTS_DIR.iterdir(),
        key=lambda p: p.stat().st_mtime,
        reverse=True
    ):

        if not project.is_dir():
            continue

        files = [
            f
            for f in project.rglob("*")
            if f.is_file()
        ]

        history.append({

            "project": project.name,

            "files": len(files),

            "created_at": datetime.fromtimestamp(
                project.stat().st_mtime
            ).strftime("%d %b %Y %I:%M %p"),

            "timestamp": project.stat().st_mtime,

            "status": "Completed"

        })

    return {
        "history": history
    }