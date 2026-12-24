"""OpenAI-compatible chat client with an automatic mock fallback."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Iterator

import httpx

from llmkit.mock import mock_chat
from llmkit.settings import get_settings
from llmkit.text import estimate_tokens


@dataclass
class ChatResult:
    text: str
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    finish_reason: str = "stop"
    usage: dict[str, int] = field(default_factory=dict)
    mocked: bool = False


def _usage_for(messages: list[dict[str, Any]], text: str) -> dict[str, int]:
    prompt = sum(estimate_tokens(str(m.get("content") or "")) for m in messages)
    completion = estimate_tokens(text)
    return {
        "prompt_tokens": prompt,
        "completion_tokens": completion,
        "total_tokens": prompt + completion,
        "estimated": 1,
    }


def chat(
    messages: list[dict[str, Any]],
    tools: list[dict[str, Any]] | None = None,
    json_mode: bool = False,
    temperature: float = 0.0,
    timeout: float = 30.0,
) -> ChatResult:
    settings = get_settings()
    if settings.use_mock:
        raw = mock_chat(messages, tools=tools, json_mode=json_mode)
        return ChatResult(
            text=raw["text"],
            tool_calls=raw["tool_calls"],
            finish_reason=raw["finish_reason"],
            usage=_usage_for(messages, raw["text"]),
            mocked=True,
        )

    payload: dict[str, Any] = {
        "model": settings.model,
        "messages": messages,
        "temperature": temperature,
    }
    if tools:
        payload["tools"] = tools
    if json_mode:
        payload["response_format"] = {"type": "json_object"}

    headers = {"Authorization": f"Bearer {settings.api_key}"}
    with httpx.Client(timeout=timeout) as client:
        response = client.post(f"{settings.base_url}/chat/completions", headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

    choice = data["choices"][0]
    message = choice.get("message") or {}
    tool_calls = []
    for item in message.get("tool_calls") or []:
        function = item.get("function") or {}
        arguments = function.get("arguments") or "{}"
        if isinstance(arguments, str):
            arguments = json.loads(arguments or "{}")
        tool_calls.append(
            {
                "id": item.get("id") or "",
                "name": function.get("name") or "",
                "arguments": arguments,
            }
        )
    usage = data.get("usage") or {}
    return ChatResult(
        text=message.get("content") or "",
        tool_calls=tool_calls,
        finish_reason=choice.get("finish_reason") or "stop",
        usage={
            "prompt_tokens": int(usage.get("prompt_tokens") or 0),
            "completion_tokens": int(usage.get("completion_tokens") or 0),
            "total_tokens": int(usage.get("total_tokens") or 0),
            "estimated": 0,
        },
        mocked=False,
    )


def stream_chat(messages: list[dict[str, Any]], timeout: float = 30.0) -> Iterator[str]:
    settings = get_settings()
    if settings.use_mock:
        text = mock_chat(messages)["text"]
        step = 8
        for i in range(0, len(text), step):
            yield text[i : i + step]
        return

    payload = {"model": settings.model, "messages": messages, "stream": True, "temperature": 0}
    headers = {"Authorization": f"Bearer {settings.api_key}"}
    with httpx.Client(timeout=timeout) as client:
        with client.stream(
            "POST",
            f"{settings.base_url}/chat/completions",
            headers=headers,
            json=payload,
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line or not line.startswith("data:"):
                    continue
                data = line[5:].strip()
                if data == "[DONE]":
                    break
                chunk = json.loads(data)
                delta = chunk["choices"][0].get("delta") or {}
                piece = delta.get("content")
                if piece:
                    yield piece
