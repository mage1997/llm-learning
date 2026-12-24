"""Run the completed tool-agent demo."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
sys.path.insert(0, str(ROOT / "reference"))

import agent  # noqa: E402


def main() -> None:
    for question in ("上海天气怎么样", "请计算 7*6", "搜索笔记 rag"):
        print(json.dumps({"question": question, **agent.run(question)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
