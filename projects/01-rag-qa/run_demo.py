"""Run the completed RAG project demo."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
sys.path.insert(0, str(ROOT / "reference"))

import rag  # noqa: E402


def main() -> None:
    questions = [
        "遥测入库前要核对什么",
        "地面测试开始前要确认什么",
        "今晚发射窗口是几点",
    ]
    for question in questions:
        result = rag.answer(question)
        print(json.dumps({"question": question, **result}, ensure_ascii=False))


if __name__ == "__main__":
    main()
