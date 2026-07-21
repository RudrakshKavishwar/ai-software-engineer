from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.validator.validator import ProjectValidator

router = APIRouter(
    prefix="/validator",
    tags=["Validator"],
)

PROJECTS = (
    Path(__file__).resolve().parents[2]
    / "generated_projects"
)


@router.get("/{project}")

def validate(project: str):

    folder = PROJECTS / project

    if not folder.exists():

        raise HTTPException(
            status_code=404,
            detail="Project not found.",
        )

    validator = ProjectValidator()

    return validator.validate(folder)