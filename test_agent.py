from agents.base_agent import run_agent

result = run_agent(
    system_prompt="You are a helpful assistant.",
    user_message="What is Polymarket in one sentence?"
)

print(result)