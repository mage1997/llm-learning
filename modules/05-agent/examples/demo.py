"""Run a handwritten agent loop with the mock model."""
from llmkit.client import chat

TOOLS = [{"type": "function", "function": {"name": "get_weather", "parameters": {"type": "object", "properties": {"city": {"type": "string"}}}}}]

def run(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    for _ in range(3):
        result = chat(messages, tools=TOOLS)
        if not result.tool_calls:
            return result.text
        city = result.tool_calls[0]["arguments"]["city"]
        messages.append({"role": "tool", "content": f"{city} 晴 12 度"})
    return "超过最大步数"

def main() -> None:
    print(run("北京天气怎么样"))

if __name__ == "__main__":
    main()
