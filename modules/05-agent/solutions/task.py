"""Implement an agent loop with a step limit."""
from llmkit.client import chat

TOOLS = [{"type": "function", "function": {"name": "get_weather", "parameters": {"type": "object", "properties": {"city": {"type": "string"}}}}}]

def run_agent(question: str, max_steps: int = 3) -> str:
    messages = [{"role": "user", "content": question}]
    for _ in range(max_steps):
        result = chat(messages, tools=TOOLS)
        if not result.tool_calls:
            return result.text
        city = result.tool_calls[0]["arguments"].get("city", "未知")
        messages.append({"role": "tool", "content": f"{city} 晴 12 度"})
    return "超过最大步数"
