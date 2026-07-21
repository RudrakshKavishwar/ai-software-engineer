from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.services.project_runner import ProjectRunner

router = APIRouter(
    prefix="/runner",
    tags=["Project Runner"],
)

PROJECTS_DIR = (
    Path(__file__).resolve().parents[2]
    / "generated_projects"
)


@router.post("/run/{project_name}")
def run_project(project_name: str):

    project = PROJECTS_DIR / project_name

    if not project.exists():
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    try:
        return ProjectRunner.run(project)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )