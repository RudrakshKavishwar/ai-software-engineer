from fastapi import APIRouter

from app.models.common import QueryRequest
from app.models.response import AIResponse

from app.agents.coding_agent import CodingAgent

router = APIRouter(
    prefix="/coding",
    tags=["Coding"]
)

agent = CodingAgent()


@router.post("/", response_model=AIResponse)
async def coding_route(request: QueryRequest):

    code = agent.generate_code(request.query)

    return AIResponse(
        response=code
    )