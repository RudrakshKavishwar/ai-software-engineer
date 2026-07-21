from pathlib import Path
from datetime import datetime
import shutil

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.state.state_manager import generation_state

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

# ---------------------------------------------------------
# Generated Projects Directory
# ---------------------------------------------------------

PROJECTS_DIR = (
    Path(__file__).resolve().parents[2]
    / "generated_projects"
)

PROJECTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ---------------------------------------------------------
# List Projects
# ---------------------------------------------------------

@router.get("/")
def get_projects():

    projects = []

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

        projects.append({
            "name": project.name,
            "path": str(project),
            "created_at": datetime.fromtimestamp(
                project.stat().st_mtime
            ).strftime("%d %b %Y %I:%M %p"),
            "status": "Completed",
            "total_files": len(files),
            "file_list": [
                str(
                    f.relative_to(project)
                ).replace("\\", "/")
                for f in files
            ]
        })

    return {
        "count": len(projects),
        "projects": projects
    }


# ---------------------------------------------------------
# Latest Generated Project
# ---------------------------------------------------------

@router.get("/latest")
def get_latest_project():

    project_path = generation_state.project_path

    if not project_path:
        raise HTTPException(
            status_code=404,
            detail="No generated project available."
        )

    project = Path(project_path)

    if not project.exists():
        raise HTTPException(
            status_code=404,
            detail="Generated project folder not found."
        )

    files = []

    for file in sorted(project.rglob("*")):

        if not file.is_file():
            continue

        relative = file.relative_to(project)

        try:
            content = file.read_text(
                encoding="utf-8"
            )
        except Exception:
            content = ""

        files.append({
            "name": file.name,
            "path": str(relative).replace("\\", "/"),
            "content": content,
            "status": "generated",
            "retries": 0
        })

    return {
        "project": project.name,
        "project_path": str(project),
        "status": generation_state.status,
        "progress": generation_state.progress,
        "total_files": len(files),
        "files": files
    }


# ---------------------------------------------------------
# Project Details
# ---------------------------------------------------------

@router.get("/{project_name}")
def get_project(project_name: str):

    project = PROJECTS_DIR / project_name

    if not project.exists():
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    files = []

    for file in sorted(project.rglob("*")):

        if not file.is_file():
            continue

        relative = file.relative_to(project)

        try:
            content = file.read_text(
                encoding="utf-8"
            )
        except Exception:
            content = ""

        files.append({
            "name": file.name,
            "path": str(relative).replace("\\", "/"),
            "content": content,
            "status": "generated",
            "retries": 0
        })

    return {
        "project": project.name,
        "project_path": str(project),
        "status": "Completed",
        "created_at": datetime.fromtimestamp(
            project.stat().st_mtime
        ).strftime("%d %b %Y %I:%M %p"),
        "total_files": len(files),
        "files": files
    }


# ---------------------------------------------------------
# Download Project
# ---------------------------------------------------------

@router.get("/{project_name}/download")
def download_project(project_name: str):

    project = PROJECTS_DIR / project_name

    if not project.exists():
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    zip_path = shutil.make_archive(
        str(project),
        "zip",
        project
    )

    return FileResponse(
        zip_path,
        filename=f"{project_name}.zip",
        media_type="application/zip"
    )


# ---------------------------------------------------------
# Delete Project
# ---------------------------------------------------------

@router.delete("/{project_name}")
def delete_project(project_name: str):

    project = PROJECTS_DIR / project_name

    if not project.exists():
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    shutil.rmtree(project)

    return {
        "message": "Project deleted successfully."
    }