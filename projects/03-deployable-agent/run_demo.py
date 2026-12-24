"""Run the completed deployable agent demo without starting a public server."""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent
import sys
sys.path.insert(0, str(ROOT.parents[1]))


def load_app():
    path = ROOT / "reference" / "app.py"
    spec = importlib.util.spec_from_file_location("ref_app", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module.app


def main() -> None:
    os.environ.setdefault("LLM_FORCE_MOCK", "1")
    os.environ.setdefault("APP_API_TOKEN", "dev-token")
    client = TestClient(load_app())
    health = client.get("/health").json()
    search = client.post(
        "/ask",
        headers={"X-API-Token": "dev-token", "X-Role": "user"},
        json={"question": "搜索笔记 rag"},
    ).json()
    denied = client.post(
        "/ask",
        headers={"X-API-Token": "dev-token", "X-Role": "user"},
        json={"question": "删除笔记 n1"},
    ).json()
    print(json.dumps({"health": health, "search": search, "denied_delete": denied}, ensure_ascii=False))


if __name__ == "__main__":
    main()
