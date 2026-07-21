from fastapi import APIRouter, HTTPException

from app.models.common import QueryRequest
from app.models.response import AIResponse
from app.services.llm_service import LLMService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

llm = LLMService()


@router.post("/", response_model=AIResponse)
async def chat(request: QueryRequest):

    try:

        answer = llm.generate_response(request.query)

        return AIResponse(
            response=answer
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )