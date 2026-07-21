from fastapi import APIRouter

router = APIRouter(
    prefix="/agents",
    tags=["AI Agents"]
)


@router.get("/")
def get_agents():

    return {
        "agents": [

            {
                "id": "planner",
                "name": "Planner Agent",
                "description": "Analyzes requirements and prepares the software development plan.",
                "status": "Online",
                "jobs": 28,
                "icon": "brain",
            },

            {
                "id": "generator",
                "name": "Code Generator",
                "description": "Generates production-ready source code.",
                "status": "Online",
                "jobs": 412,
                "icon": "code",
            },

            {
                "id": "reviewer",
                "name": "Reviewer Agent",
                "description": "Reviews generated code using AI.",
                "status": "Online",
                "jobs": 398,
                "icon": "shield",
            },

            {
                "id": "validator",
                "name": "Validator",
                "description": "Validates project structure and syntax.",
                "status": "Online",
                "jobs": 392,
                "icon": "check",
            },

            {
                "id": "documentation",
                "name": "Documentation Agent",
                "description": "Creates README and documentation.",
                "status": "Online",
                "jobs": 45,
                "icon": "file",
            },

            {
                "id": "runner",
                "name": "Runner Agent",
                "description": "Runs generated projects.",
                "status": "Ready",
                "jobs": 14,
                "icon": "rocket",
            },

        ]
    }