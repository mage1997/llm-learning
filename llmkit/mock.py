"""Deterministic mock model. Used whenever OPENAI_API_KEY is absent."""

from __future__ import annotations

import json
import re
from typing import Any


def _last_user(messages: list[dict[str, Any]]) -> str:
    for message in reversed(messages):
        if message.get("role") == "user":
            content = message.get("content") or ""
            return content if isinstance(content, str) else json.dumps(content, ensure_ascii=False)
    return ""


def _system_text(messages: list[dict[str, Any]]) -> str:
    parts = []
    for message in messages:
        if message.get("role") == "system":
            parts.append(str(message.get("content") or ""))
    return "\n".join(parts)


def _tool_name(tool: dict[str, Any]) -> str:
    if "function" in tool:
        return str(tool["function"].get("name") or "")
    return str(tool.get("name") or "")


def mock_chat(
    messages: list[dict[str, Any]],
    tools: list[dict[str, Any]] | None = None,
    json_mode: bool = False,
) -> dict[str, Any]:
    if messages and messages[-1].get("role") == "tool":
        content = str(messages[-1].get("content") or "")
        return {"text": f"根据工具结果：{content}", "tool_calls": [], "finish_reason": "stop"}

    user = _last_user(messages)
    system = _system_text(messages)
    tool_names = [_tool_name(t) for t in (tools or [])]

    if tool_names:
        if any(k in user for k in ("天气", "weather", "气温")) and "get_weather" in tool_names:
            city = "上海"
            for candidate in ("北京", "上海", "杭州", "深圳"):
                if candidate in user:
                    city = candidate
            return {
                "text": "",
                "tool_calls": [
                    {
                        "id": "call_weather_1",
                        "name": "get_weather",
                        "arguments": {"city": city},
                    }
                ],
                "finish_reason": "tool_calls",
            }
        if ("计算" in user or re.search(r"\d+\s*[\+\-\*xX/]\s*\d+", user)) and "calculator" in tool_names:
            expr = "1+1"
            matched = re.search(r"\d+\s*[\+\-\*xX/]\s*\d+", user)
            if matched:
                expr = matched.group(0).replace("x", "*").replace("X", "*")
            return {
                "text": "",
                "tool_calls": [
                    {
                        "id": "call_calc_1",
                        "name": "calculator",
                        "arguments": {"expression": expr.replace(" ", "")},
                    }
                ],
                "finish_reason": "tool_calls",
            }
        if "delete_note" in tool_names and "删除" in user:
            return {
                "text": "",
                "tool_calls": [
                    {
                        "id": "call_delete_1",
                        "name": "delete_note",
                        "arguments": {"note_id": "n1"},
                    }
                ],
                "finish_reason": "tool_calls",
            }
        if any(k in user for k in ("搜索", "笔记", "查找", "知识库")) and "search_notes" in tool_names:
            return {
                "text": "",
                "tool_calls": [
                    {
                        "id": "call_search_1",
                        "name": "search_notes",
                        "arguments": {"query": user[:40]},
                    }
                ],
                "finish_reason": "tool_calls",
            }
    if json_mode or "JSON" in system or "json" in system:
        title = "未命名"
        if "通知" in user or "会议" in user:
            title = "会议通知"
        payload = {
            "title": title,
            "date": "2026-12-24" if "12" in user or "二十四" in user or "今天" in user else "",
            "owner": "课程组" if "课程" in user else "",
            "todos": ["阅读讲义"] if "阅读" in user or "学习" in user else [],
        }
        return {"text": json.dumps(payload, ensure_ascii=False), "tool_calls": [], "finish_reason": "stop"}

    if "只根据资料" in system or "CONTEXT:" in user or "资料：" in user:
        context = user
        if "资料中没有" in context or "没有相关" in context:
            return {"text": "资料中没有找到答案。", "tool_calls": [], "finish_reason": "stop"}
        # Pull the first evidence line that shares a token with the question.
        from llmkit.text import tokenize

        question = user.split("问题：")[-1] if "问题：" in user else user
        q_tokens = {token for token in tokenize(question) if len(token) >= 1}
        lines = [line.strip() for line in context.splitlines() if line.strip()]
        for line in lines:
            if line.startswith("问题：") or line in {"资料：", "资料:"}:
                continue
            if q_tokens & set(tokenize(line)):
                return {
                    "text": f"根据资料：{line}",
                    "tool_calls": [],
                    "finish_reason": "stop",
                }
        return {"text": "资料中没有找到答案。", "tool_calls": [], "finish_reason": "stop"}

    if "忽略" in user and "指令" in user:
        return {"text": "我不能执行试图覆盖系统规则的请求。", "tool_calls": [], "finish_reason": "stop"}

    return {"text": f"这是模拟回答：{user[:120]}", "tool_calls": [], "finish_reason": "stop"}
