"""Implement hybrid retrieval."""
from llmkit.retrieval import hybrid_search as _hybrid_search

def hybrid_search(query, documents, top_k=3):
    return _hybrid_search(query, documents, top_k=top_k)
