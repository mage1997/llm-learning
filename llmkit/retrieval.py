"""Minimal retrieval helpers shared by RAG exercises and projects."""

from __future__ import annotations

from llmkit.text import cosine, embed_text, tokenize


def chunk_text(text: str, max_chars: int = 80) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    chunks: list[str] = []
    buf = ""
    for para in paragraphs:
        if not buf:
            buf = para
        elif len(buf) + 1 + len(para) <= max_chars:
            buf = f"{buf}\n{para}"
        else:
            chunks.append(buf)
            buf = para
    if buf:
        chunks.append(buf)
    return chunks


def keyword_score(query: str, document: str) -> float:
    q = set(tokenize(query))
    if not q:
        return 0.0
    doc_tokens = tokenize(document)
    if not doc_tokens:
        return 0.0
    hits = sum(1 for token in doc_tokens if token in q)
    return hits / len(doc_tokens)


def hybrid_search(query: str, documents: list[dict], top_k: int = 3) -> list[dict]:
    q_vec = embed_text(query)
    scored = []
    for doc in documents:
        text = doc["text"]
        vector = cosine(q_vec, embed_text(text))
        keyword = keyword_score(query, text)
        score = 0.55 * vector + 0.45 * keyword
        scored.append({**doc, "score": score, "vector_score": vector, "keyword_score": keyword})
    scored.sort(key=lambda item: item["score"], reverse=True)
    return scored[:top_k]


def rerank(query: str, hits: list[dict], top_k: int = 3) -> list[dict]:
    q = set(tokenize(query))
    rescored = []
    for hit in hits:
        overlap = len(q & set(tokenize(hit["text"])))
        rescored.append({**hit, "rerank_score": hit.get("score", 0) + 0.1 * overlap})
    rescored.sort(key=lambda item: item["rerank_score"], reverse=True)
    return rescored[:top_k]
