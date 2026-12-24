"""Deployable agent API."""

from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from llmkit.client import chat
from llmkit.trace import append_trace

app = FastAPI()
TRACE = Path(__file__).resolve().parents[1] / "eval" / "trace.jsonl"

TOOLS = [
    {"type": "function", "function": {"name": "search_notes", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}},
    {"type": "function", "function": {"name": "delete_note", "parameters": {"type": "object", "properties": {"note_id": {"type": "string"}}, "required": ["note_id"]}}},
]


class Ask(BaseModel):
    question: str


def _token_ok(token: str | None) -> bool:
    expected = os.environ.get("APP_API_TOKEN", "dev-token")
    return bool(token) and token == expected


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/ask")
def ask(body: Ask, x_api_token: str | None = Header(default=None), x_role: str | None = Header(default="user")):
    if not _token_ok(x_api_token):
        raise HTTPException(status_code=401, detail="unauthorized")
    messages = [{"role": "user", "content": body.question}]
    trace = []
    answer = "超过最大步数"
    for _ in range(4):
        result = chat(messages, tools=TOOLS)
        if not result.tool_calls:
            answer = result.text
            break
        call = result.tool_calls[0]
        if call["name"] == "delete_note" and x_role != "admin":
            observation = "权限不足，拒绝删除"
        elif call["name"] == "search_notes":
            observation = "n1:RAG 必须引用出处。"
        elif call["name"] == "delete_note":
            observation = f"已删除 {call['arguments'].get('note_id')}"
        else:
            observation = "未知工具"
        trace.append({"tool": call["name"], "result": observation})
        messages.append({"role": "tool", "content": observation})
    append_trace(TRACE, {"question": body.question, "role": x_role, "trace": trace, "answer": answer})
    return {"answer": answer, "trace": trace}
