"""Evaluate the reference tool agent."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[1]))
sys.path.insert(0, str(ROOT / "reference"))
import agent  # noqa: E402


def main() -> None:
    gold = json.loads((ROOT / "eval" / "gold.json").read_text(encoding="utf-8"))
    rows = []
    ok = 0
    for item in gold:
        result = agent.run(item["question"])
        passed = bool(result["trace"]) and result["trace"][0]["tool"] == item["expect_tool"]
        ok += int(passed)
        rows.append({"question": item["question"], "ok": passed, "trace": result["trace"]})
    metrics = {"total": len(gold), "passed": ok, "pass_rate": ok / len(gold), "rows": rows}
    (ROOT / "eval" / "last_run.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in metrics if k != "rows"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
