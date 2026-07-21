from app.agents.base_agent import BaseAgent


class Supervisor(BaseAgent):

    def __init__(self):
        super().__init__()

    def decide(self, query: str):

        prompt = f"""
You are an AI Supervisor.

Your job is to decide which AI agent should handle the user's request.

Available agents:

Planner
Coding
Reviewer
Documentation

Only return ONE WORD.

Examples:

Build Hospital Management System
Planner

Generate FastAPI CRUD
Coding

Review this Python code
Reviewer

Create README
Documentation

User Request:

{query}
"""

        decision = self.ask_llm(prompt)

        return decision.strip()