"""Framework-free tool calling agent."""

from __future__ import annotations

from llmkit.client import chat

NOTES = {
    "rag": "RAG 回答必须引用资料来源。",
    "agent": "Agent 是带停止条件的工具循环。",
}

TOOLS = [
    {"type": "function", "function": {"name": "get_weather", "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}}},
    {"type": "function", "function": {"name": "calculator", "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}}},
    {"type": "function", "function": {"name": "search_notes", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}},
]


def get_weather(city: str) -> str:
    table = {"上海": "12 度", "北京": "3 度", "杭州": "10 度", "深圳": "18 度"}
    return f"{city} {table.get(city, '未知')}"


def calculator(expression: str) -> str:
    allowed = set("0123456789+-*/(). ")
    if not expression or any(ch not in allowed for ch in expression):
        raise ValueError("非法表达式")
    return str(eval(expression, {"__builtins__": {}}, {}))


def search_notes(query: str) -> str:
    hits = [text for key, text in NOTES.items() if key in query.lower() or key in query]
    return "；".join(hits) if hits else "没有找到笔记"


def run_tool(name: str, arguments: dict) -> str:
    if name == "get_weather":
        return get_weather(arguments["city"])
    if name == "calculator":
        return calculator(arguments["expression"])
    if name == "search_notes":
        return search_notes(arguments["query"])
    raise ValueError(f"未知工具: {name}")


def run(question: str, max_steps: int = 4) -> dict:
    messages = [{"role": "user", "content": question}]
    trace = []
    for _ in range(max_steps):
        result = chat(messages, tools=TOOLS)
        if not result.tool_calls:
            return {"answer": result.text, "trace": trace, "mocked": result.mocked}
        call = result.tool_calls[0]
        try:
            observation = run_tool(call["name"], call["arguments"])
        except Exception as exc:
            observation = f"工具错误: {exc}"
        trace.append({"tool": call["name"], "arguments": call["arguments"], "result": observation})
        messages.append({"role": "tool", "content": observation})
    return {"answer": "超过最大步数", "trace": trace, "mocked": True}
