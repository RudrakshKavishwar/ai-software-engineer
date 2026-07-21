import json
import re

from app.agents.base_agent import BaseAgent
from app.models.file_plan import FilePlan
from app.prompts.file_prompt import FILE_PROMPT


class FilePlanner(BaseAgent):

    def __init__(self):
        super().__init__()

    def plan(self, requirement: str):

        prompt = f"""
{FILE_PROMPT}

Requirement

{requirement}
"""

        response = self.ask_llm(prompt)

        response = re.sub(r"```json", "", response)
        response = re.sub(r"```", "", response)

        data = json.loads(response)

        return FilePlan(**data)