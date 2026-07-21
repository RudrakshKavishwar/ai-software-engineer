from app.registry.agent_registry import AgentRegistry


class TaskExecutor:

    def __init__(self):

        self.registry = AgentRegistry()

    def execute(self, plan):

        results = []

        for task in plan.tasks:

            agent = self.registry.get(task.agent)

            if agent is None:

                continue

            if task.agent == "Planner":

                output = agent.create_plan(task.title)

            elif task.agent == "Coding":

                output = agent.generate_code(task.title)

            else:

                output = f"{task.agent} not implemented"

            results.append({

                "task": task.title,

                "agent": task.agent,

                "result": output

            })

        return results