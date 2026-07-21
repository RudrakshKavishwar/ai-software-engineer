from app.agents.planner_agent import PlannerAgent
from app.agents.coding_agent import CodingAgent


class AgentRegistry:

    def __init__(self):

        self.agents = {

            "Planner": PlannerAgent(),

            "Coding": CodingAgent(),

        }

    def get(self, name: str):

        return self.agents.get(name)