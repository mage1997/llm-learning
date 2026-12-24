"""Minimal LangGraph with mock nodes. Verified against langgraph 1.3.6 docs on 2026-12-24."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    question: str
    answer: str

def normalize(state: State) -> dict:
    return {"question": state["question"].strip()}

def answer(state: State) -> dict:
    return {"answer": f"模拟回答：{state['question']}"}

def build():
    graph = StateGraph(State)
    graph.add_node("normalize", normalize)
    graph.add_node("answer", answer)
    graph.add_edge(START, "normalize")
    graph.add_edge("normalize", "answer")
    graph.add_edge("answer", END)
    return graph.compile()

def main() -> None:
    print(build().invoke({"question": " 什么是 MCP？ ", "answer": ""}))

if __name__ == "__main__":
    main()
