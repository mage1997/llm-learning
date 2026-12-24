import asyncio
import importlib.util
from pathlib import Path

from fastapi.testclient import TestClient
from mcp import Client


def load(name):
    path = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_auth_and_permission(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    monkeypatch.setenv("APP_API_TOKEN", "dev-token")
    appmod = load("app.py")
    client = TestClient(appmod.app)
    assert client.get("/health").json()["ok"] is True
    denied = client.post("/ask", json={"question": "搜索笔记 rag"})
    assert denied.status_code == 401
    ok = client.post("/ask", headers={"X-API-Token": "dev-token", "X-Role": "user"}, json={"question": "搜索笔记 rag"})
    assert ok.status_code == 200
    assert ok.json()["trace"][0]["tool"] == "search_notes"
    blocked = client.post("/ask", headers={"X-API-Token": "dev-token", "X-Role": "user"}, json={"question": "删除笔记 n1"})
    assert "权限不足" in blocked.json()["trace"][0]["result"]


def test_mcp_search():
    server = load("mcp_server.py")

    async def run():
        async with Client(server.mcp) as client:
            result = await client.call_tool("search_notes", {"query": "RAG"})
            return result.structured_content

    content = asyncio.run(run())
    assert "RAG" in str(content)
