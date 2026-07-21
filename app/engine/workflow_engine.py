from app.planner.task_planner import TaskPlanner
from app.planner.file_planner import FilePlanner

from app.generator.code_generator import CodeGenerator
from app.agents.reviewer_agent import ReviewerAgent

from app.services.file_writer import FileWriter
from app.services.project_service import ProjectService
from app.services.progress_tracker import ProgressTracker

from app.queue.generation_queue import GenerationQueue
from app.memory.project_memory import ProjectMemory

from app.resolver.dependency_resolver import DependencyResolver

from app.state.state_manager import generation_state
print("=" * 60)
print("ENGINE STATE ID:", id(generation_state))
print("=" * 60)
from app.state.notification_state import NotificationState

class WorkflowEngine:

    MAX_RETRIES = 2

    def __init__(self):
        self.task_planner = TaskPlanner()
        self.file_planner = FilePlanner()

        self.generator = CodeGenerator()
        self.reviewer = ReviewerAgent()

    def execute(self, requirement: str):

        # ---------------------------------
        # Initialize Generation State
        # ---------------------------------

        generation_state.requirement = requirement
        generation_state.status = "Planning"
        generation_state.progress = 0
        generation_state.current_file = None
        generation_state.completed_files.clear()
        generation_state.failed_files.clear()
        generation_state.logs.clear()
        generation_state.project_path = ""

        generation_state.add_log("🧠 Planning project...")

        # ---------------------------------
        # Step 1 - Plan Project
        # ---------------------------------

        print("STEP 1 - Planning")
        task_plan = self.task_planner.plan(requirement)
        print("✓ STEP 1 COMPLETE")
        NotificationState.add(
            "Generation Started",
            f"Generating {task_plan.project_name}"
)
        generation_state.status = "Architecture"
        generation_state.add_log("🏗️ Project plan created.")

        # ---------------------------------
        # Step 2 - Plan Files
        # ---------------------------------

        print("STEP 2 - File Planning")
        file_plan = self.file_planner.plan(requirement)
        print("✓ STEP 2 COMPLETE")

        # ---------------------------------
        # Step 3 - Resolve Dependencies
        # ---------------------------------

        print("STEP 3 - Dependency Resolution")
        ordered_files = DependencyResolver.sort_files(
            file_plan.files
        )
        print("✓ STEP 3 COMPLETE")

        # ---------------------------------
        # Step 4 - Create Project Folder
        # ---------------------------------

        print("STEP 4 - Creating Project")
        project_root = ProjectService.create_project(
            task_plan.project_name
        )
        print("✓ STEP 4 COMPLETE")

        generation_state.project_path = str(project_root)

        print("=" * 60)
        print("PROJECT ROOT:", project_root)
        print("=" * 60)

        # ---------------------------------
        # Step 5 - Initialize Memory
        # ---------------------------------

        memory = ProjectMemory()

        # ---------------------------------
        # Step 6 - Queue
        # ---------------------------------

        queue = GenerationQueue()

        for file in ordered_files:
            queue.add(file)

        # ---------------------------------
        # Step 7 - Progress Tracker
        # ---------------------------------

        tracker = ProgressTracker(len(ordered_files))

        generated = []

        generation_state.status = "Generating"

        # ---------------------------------
        # Step 8 - Generate Files
        # ---------------------------------

        print("STEP 5 - Entering Generation Loop")

        while not queue.empty():

            file = queue.get()

            print(f"Generating file: {file.path}")

            tracker.start_file(file.path)

            generation_state.status = "Generating"

            generation_state.current_file = file.path

            generation_state.progress = tracker.progress()

            generation_state.add_log(
                f"📄 Generating {file.path}"
            )

            print(f"\nGenerating: {file.path}")

            attempt = 0
            success = False

            while attempt <= self.MAX_RETRIES:

                generation_state.status = "Generating"

                generation_state.current_file = file.path

                generation_state.add_log(
                    f"🤖 Requesting AI for {file.path}"
                )

                content = self.generator.generate(
                    requirement=requirement,
                    filepath=file.path,
                    description=file.description,
                    memory=memory
                )

                generation_state.status = "Reviewing"

                generation_state.add_log(
                    f"🔍 Reviewing {file.path}"
                )

                review = self.reviewer.review(
                    filepath=file.path,
                    code=content
                )

                print(f"Review Result: {review}")

                if review.strip().upper().startswith("PASS"):
                    success = True
                    break

                attempt += 1

                generation_state.add_log(
                    f"🔁 Retry {attempt}: {file.path}"
                )

            # ---------------------------------
            # Failed
            # ---------------------------------

            if not success:

                generation_state.fail_file(file.path)

                generation_state.add_log(
                    f"❌ Failed {file.path}"
                )

                NotificationState.add(
                    "File Failed",
                    file.path,
                    "error"
                )

                generated.append({
                    "name": file.path.split("/")[-1],
                    "path": file.path,
                    "content": "",
                    "status": "failed",
                    "retries": attempt
                })

                continue

            # ---------------------------------
            # Save File
            # ---------------------------------

            generation_state.status = "Saving"

            generation_state.add_log(
                f"💾 Saving {file.path}"
            )

            FileWriter.save(
                str(project_root),
                file.path,
                content
            )

            memory.add(
                file.path,
                content
            )

            tracker.step()

            generation_state.complete_file(file.path)

            generation_state.progress = tracker.progress()
            print(
                "ENGINE:",
                generation_state.progress,
                generation_state.status,
                generation_state.current_file
            )

            generation_state.complete_file(file.path)

            generation_state.progress = tracker.progress()

            generation_state.add_log(
                f"✅ Generated {file.path}"
            )

            generation_state.status = "Generating"

            NotificationState.add(
                "File Generated",
                file.path,
                "success"
            )

            print(
                f"Progress : {tracker.progress()}%"
            )

            # ---------------------------------
            # Success
            # ---------------------------------

            generated.append({
                "name": file.path.split("/")[-1],
                "path": file.path,
                "content": content,
                "status": "generated",
                "retries": attempt
            })

        # ---------------------------------
        # Finish
        # ---------------------------------

        generation_state.status = "Completed"
        generation_state.progress = 100
        generation_state.current_file = None

        generation_state.add_log(
            "🎉 Project generation completed."
        )

        tracker.finish()

        NotificationState.add(
            "Generation Completed",
            task_plan.project_name,
            "success"
)

        # ---------------------------------
        # Final Response
        # ---------------------------------

        return {
            "project": task_plan.project_name,
            "project_path": str(project_root),
            "files": generated,
            "total_files": len(generated),
            "progress": tracker.progress()
        }