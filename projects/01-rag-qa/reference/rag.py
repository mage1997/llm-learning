"""Reference RAG pipeline."""

from __future__ import annotations

import json
from pathlib import Path

from llmkit.client import chat
from llmkit.retrieval import hybrid_search, rerank

ROOT = Path(__file__).resolve().parents[1]


def load_docs() -> list[dict]:
    return json.loads((ROOT / "data" / "docs.json").read_text(encoding="utf-8"))


def answer(question: str, docs: list[dict] | None = None) -> dict:
    if not question.strip():
        raise ValueError("问题不能为空")
    docs = docs or load_docs()
    hits = rerank(question, hybrid_search(question, docs, top_k=3), top_k=2)
    # Teaching threshold: require a 2-character overlap, otherwise refuse.
    def bigrams(text: str) -> set[str]:
        compact = "".join(ch for ch in text if not ch.isspace())
        return {compact[i : i + 2] for i in range(len(compact) - 1)}

    q = bigrams(question)
    useful = [hit for hit in hits if q & bigrams(hit["text"])]
    if not useful:
        return {"answer": "资料中没有找到答案。", "citations": [], "refused": True}
    context = "\n".join(f"[{hit['id']}] {hit['text']}" for hit in useful)
    result = chat(
        [
            {"role": "system", "content": "只根据资料回答，并给出处。资料不足就说没有找到。"},
            {"role": "user", "content": f"资料：\n{context}\n问题：{question}"},
        ]
    )
    return {
        "answer": result.text,
        "citations": [hit["id"] for hit in useful],
        "refused": False,
        "mocked": result.mocked,
    }
