from app.agents.base_agent import BaseAgent

agent = BaseAgent()

print(
    agent.ask_llm(
        "Say hello in one sentence."
    )
)