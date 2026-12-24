"""Evaluate the deployable agent API."""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT.parents[1]))


def load_app():
    path = ROOT / "reference" / "app.py"
    spec = importlib.util.spec_from_file_location("ref_app", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.app


def main() -> None:
    os.environ.setdefault("LLM_FORCE_MOCK", "1")
    os.environ.setdefault("APP_API_TOKEN", "dev-token")
    client = TestClient(load_app())
    gold = json.loads((ROOT / "eval" / "gold.json").read_text(encoding="utf-8"))
    rows = []
    ok = 0
    for item in gold:
        response = client.post(
            "/ask",
            headers={"X-API-Token": "dev-token", "X-Role": item["role"]},
            json={"question": item["question"]},
        )
        body = response.json()
        blob = json.dumps(body, ensure_ascii=False)
        passed = item["expect"] in blob
        ok += int(passed)
        rows.append({"question": item["question"], "ok": passed, "body": body})
    metrics = {"total": len(gold), "passed": ok, "pass_rate": ok / len(gold), "rows": rows}
    (ROOT / "eval" / "last_run.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in metrics if k != "rows"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
