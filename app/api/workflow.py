from fastapi import APIRouter

from app.graph.workflow import graph

router = APIRouter(
    prefix="/workflow",
    tags=["Workflow"]
)


@router.post("/")
async def workflow(request: dict):

    result = graph.invoke({

        "query": request["query"],

        "agent": "",

        "response": ""

    })

    return result