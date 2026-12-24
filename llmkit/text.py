"""Tokenization and a deterministic local embedding used when no embedding API is configured."""

from __future__ import annotations

import hashlib
import math
import re

_TOKEN = re.compile(r"[\u4e00-\u9fff]|[A-Za-z0-9_]+")


def tokenize(text: str) -> list[str]:
    return [m.group(0).lower() for m in _TOKEN.finditer(text or "")]


def estimate_tokens(text: str) -> int:
    """A teaching estimate, not a vendor tokenizer.

    Chinese characters count as one token each. Other words count as one token.
    Real billing uses the provider tokenizer.
    """
    return max(1, len(tokenize(text))) if text else 0


def embed_text(text: str, dim: int = 64) -> list[float]:
    vec = [0.0] * dim
    for token in tokenize(text):
        digest = hashlib.md5(token.encode("utf-8")).hexdigest()
        idx = int(digest[:8], 16) % dim
        sign = 1.0 if int(digest[8:10], 16) % 2 == 0 else -1.0
        vec[idx] += sign
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))
