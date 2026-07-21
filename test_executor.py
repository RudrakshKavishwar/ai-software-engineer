from app.planner.task_planner import TaskPlanner
from app.executor.task_executor import TaskExecutor

planner = TaskPlanner()

plan = planner.plan(
    "Build Hospital Management System"
)

executor = TaskExecutor()

results = executor.execute(plan)

for r in results:

    print("=" * 60)

    print(r["agent"])

    print(r["task"])

    print(r["result"][:300])