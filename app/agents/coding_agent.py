from app.agents.base_agent import BaseAgent
from app.prompts.coding_prompt import CODING_PROMPT
from app.tools.project_tool import ProjectTool


class CodingAgent(BaseAgent):

    def __init__(self):
        super().__init__()

    def generate_code(self, requirement: str):

        # Create the project directory
        project_path = ProjectTool.create_project("demo_project")

        prompt = f"""
{CODING_PROMPT}

Generate production-ready code for the following requirement.

Requirement:
{requirement}

The project folder has already been created at:
{project_path}

Generate clean, modular code with proper explanations.
"""

        return self.ask_llm(prompt)