from fastapi import APIRouter
from app.state.state_manager import generation_state

router = APIRouter(
    prefix="/progress",
    tags=["Progress"],
)

# Debug: printed once when FastAPI starts
print("=" * 60)
print("PROGRESS STATE ID:", id(generation_state))
print("=" * 60)


@router.get("/")
def get_progress():

    # Debug: printed every time frontend polls /progress
    print(
        "API:",
        generation_state.progress,
        generation_state.status,
        generation_state.current_file,
    )

    return {
        "requirement": generation_state.requirement,
        "status": generation_state.status,
        "progress": generation_state.progress,
        "current_file": generation_state.current_file,
        "completed_files": generation_state.completed_files,
        "failed_files": generation_state.failed_files,
        "logs": generation_state.logs,
        "project_path": generation_state.project_path,
    }