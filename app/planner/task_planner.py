import json
import re

from app.agents.base_agent import BaseAgent
from app.prompts.task_prompt import TASK_PROMPT
from app.planner.task_model import TaskPlan


class TaskPlanner(BaseAgent):

    def __init__(self):
        super().__init__()

    def plan(self, requirement: str):

        prompt = f"""
{TASK_PROMPT}

Requirement:

{requirement}
"""

        response = self.ask_llm(prompt)

        print("=" * 80)
        print("RAW TASK PLANNER RESPONSE:")
        print(response)
        print("=" * 80)

        # Remove markdown code fences
        response = response.strip()

        response = re.sub(
            r"^```json\s*",
            "",
            response,
            flags=re.IGNORECASE,
        )

        response = re.sub(
            r"^```\s*",
            "",
            response,
        )

        response = re.sub(
            r"\s*```$",
            "",
            response,
        )

        response = response.strip()

        # Extract only the JSON object
        match = re.search(
            r"\{.*\}",
            response,
            flags=re.DOTALL,
        )

        if not match:
            raise Exception(
                f"TaskPlanner could not find JSON.\n\nResponse:\n{response}"
            )

        json_text = match.group(0)

        print("=" * 80)
        print("PARSED TASK JSON:")
        print(json_text)
        print("=" * 80)

        data = json.loads(json_text)

        return TaskPlan(**data)