"""Demonstrate a mock tool call round trip."""
from llmkit.client import chat

TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查询城市天气",
        "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]},
    },
}]

def main() -> None:
    first = chat([{"role": "user", "content": "上海天气怎么样"}], tools=TOOLS)
    print(first.tool_calls)
    second = chat([
        {"role": "user", "content": "上海天气怎么样"},
        {"role": "tool", "content": "上海 12 度"},
    ])
    print(second.text)

if __name__ == "__main__":
    main()
