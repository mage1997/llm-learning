"""Append-only JSONL traces. Never write secrets."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any


def append_trace(path: str | Path, event: dict[str, Any]) -> None:
    record = {"ts": time.time(), **event}
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
