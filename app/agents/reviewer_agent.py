from app.agents.base_agent import BaseAgent
from app.prompts.reviewer_prompt import REVIEWER_PROMPT


class ReviewerAgent(BaseAgent):

    def __init__(self):
        super().__init__()

    def review(
        self,
        filepath: str,
        code: str
    ):

        prompt = f"""
{REVIEWER_PROMPT}

File

{filepath}

Code

{code}
"""

        return self.ask_llm(prompt)