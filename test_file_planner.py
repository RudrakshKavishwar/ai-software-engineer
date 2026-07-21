from app.planner.file_planner import FilePlanner

planner = FilePlanner()

plan = planner.plan(
    "Build Hospital Management System"
)

for file in plan.files:

    print(file.path)

    print(file.description)

    print("=" * 40)