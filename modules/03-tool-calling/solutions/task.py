"""Run a tiny tool loop."""
from llmkit.client import chat

TOOLS = [{
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "计算一个只包含数字和运算符的表达式",
        "parameters": {
            "type": "object",
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"],
        },
    },
}]

def calculator(expression: str) -> str:
    allowed = set("0123456789+-*/(). ")
    if not expression or any(ch not in allowed for ch in expression):
        raise ValueError("非法表达式")
    return str(eval(expression, {"__builtins__": {}}, {}))

def run_calculator_loop(user_text: str) -> str:
    messages = [{"role": "user", "content": user_text}]
    for _ in range(3):
        result = chat(messages, tools=TOOLS)
        if not result.tool_calls:
            return result.text
        call = result.tool_calls[0]
        value = calculator(call["arguments"]["expression"])
        messages.append({"role": "tool", "content": value})
    raise RuntimeError("超过最大工具调用次数")
