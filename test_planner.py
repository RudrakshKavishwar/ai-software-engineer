from app.planner.task_planner import TaskPlanner

planner = TaskPlanner()

plan = planner.plan("Build a Hospital Management System")

print(plan)