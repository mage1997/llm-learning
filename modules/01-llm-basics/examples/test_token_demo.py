from llmkit.text import estimate_tokens, tokenize


def test_tokenize_keeps_chinese_chars():
    tokens = tokenize("RAG 评测")
    assert "rag" in tokens
    assert "评" in tokens
    assert estimate_tokens("RAG 评测") >= 3
