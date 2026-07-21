from fastapi import APIRouter

from app.models.common import QueryRequest
from app.models.response import AIResponse

from app.agents.planner_agent import PlannerAgent

router = APIRouter(
    prefix="/planner",
    tags=["Planner"]
)

planner = PlannerAgent()


@router.post("/", response_model=AIResponse)
async def planner_route(request: QueryRequest):

    result = planner.create_plan(request.query)

    return AIResponse(
        response=result
    )