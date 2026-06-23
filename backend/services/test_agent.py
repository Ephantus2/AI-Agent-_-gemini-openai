from .agent_service import run_agent

response = run_agent(
    "what is my email?"
)

print(response)