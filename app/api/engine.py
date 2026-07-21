import traceback
from fastapi import (
    APIRouter,
    BackgroundTasks,
    HTTPException,
)

from app.models.common import QueryRequest
from app.engine.workflow_engine import WorkflowEngine
from app.state.state_manager import generation_state


router = APIRouter(
    prefix="/engine",
    tags=["Workflow Engine"],
)

engine = WorkflowEngine()


def run_generation(query: str):
    """
    Runs the Workflow Engine in the background.
    """

    try:
        engine.execute(query)

    except Exception as e:
        print(f"Background Workflow Error: {e}")


@router.post("/")
async def run_engine(
    request: QueryRequest,
    background_tasks: BackgroundTasks,
):
    """
    Starts project generation immediately and
    returns without waiting for completion.
    """

    try:

        background_tasks.add_task(
            run_generation,
            request.query,
        )

        return {
            "status": "started",
            "message": "Project generation started.",
        }

    except Exception as e:

        generation_state.status = "Failed"
        generation_state.current_file = None

    generation_state.add_log(
        f"❌ {str(e)}"
    )

    traceback.print_exc()