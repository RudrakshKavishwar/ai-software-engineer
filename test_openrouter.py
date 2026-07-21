from app.services.llm_service import LLMService

llm = LLMService()

response = llm.generate_response(
    "Reply with exactly: OpenRouter is working."
)

print(response)