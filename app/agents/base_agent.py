from app.services.llm_service import LLMService

class BaseAgent:
    """
    Base class for all AI agents.
    Provides access to the Gemini service.
    """

    def __init__(self):
        self.llm = LLMService()

    def ask_llm(self, prompt: str) -> str:
        return self.llm.generate_response(prompt)