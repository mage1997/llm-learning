"""Run RAG evaluation and write metrics from this execution."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[1]))
sys.path.insert(0, str(ROOT / "reference"))
import rag  # noqa: E402


def main() -> None:
    gold = json.loads((ROOT / "eval" / "gold.json").read_text(encoding="utf-8"))
    rows = []
    hit = 0
    refuse_ok = 0
    for item in gold:
        result = rag.answer(item["question"])
        if item["should_refuse"]:
            ok = result["refused"] is True
            refuse_ok += int(ok)
        else:
            ok = item["expected_doc_id"] in result["citations"]
            hit += int(ok)
        rows.append({"question": item["question"], "ok": ok, "result": result})
    answerable = sum(1 for item in gold if not item["should_refuse"])
    refusals = sum(1 for item in gold if item["should_refuse"])
    metrics = {
        "total": len(gold),
        "retrieval_hit": hit,
        "retrieval_hit_rate": hit / answerable if answerable else None,
        "refusal_correct": refuse_ok,
        "refusal_accuracy": refuse_ok / refusals if refusals else None,
        "rows": rows,
    }
    out = ROOT / "eval" / "last_run.json"
    out.write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in metrics if k != "rows"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
