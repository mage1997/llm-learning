"""Load exercise or solution modules by folder name."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(kind: str, slug: str, filename: str = "task.py"):
    path = ROOT / "modules" / slug / kind / filename
    spec = importlib.util.spec_from_file_location(f"{slug}_{kind}", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load_exercise(slug: str, filename: str = "task.py"):
    return _load("exercises", slug, filename)


def load_solution(slug: str, filename: str = "task.py"):
    return _load("solutions", slug, filename)
