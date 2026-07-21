from app.agents.base_agent import BaseAgent
from app.prompts.file_generation_prompt import FILE_GENERATION_PROMPT
from app.memory.project_memory import ProjectMemory


class CodeGenerator(BaseAgent):

    def __init__(self):
        super().__init__()

    def generate(
        self,
        requirement: str,
        filepath: str,
        description: str,
        memory: ProjectMemory
    ):

        existing_files = memory.summary()

        prompt = f"""
{FILE_GENERATION_PROMPT}

Project Requirement:
{requirement}

Existing Files:
{existing_files if existing_files else "No files have been generated yet."}

Generate ONLY this file:
{filepath}

Purpose:
{description}

Important Instructions:
- Use the existing project structure.
- Keep naming consistent.
- Reuse existing modules if applicable.
- Return ONLY the file content.
- Do not use markdown.
- Do not use triple backticks.
"""

        return self.ask_llm(prompt)