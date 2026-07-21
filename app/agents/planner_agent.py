from app.agents.base_agent import BaseAgent
from app.prompts.planner_prompt import PLANNER_PROMPT


class PlannerAgent(BaseAgent):

    def __init__(self):
        super().__init__()

    def create_plan(self, project: str):

        prompt = f"""
{PLANNER_PROMPT}

Project:
{project}
"""

        return self.ask_llm(prompt)