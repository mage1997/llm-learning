from llmkit.client import chat, stream_chat
from llmkit.settings import get_settings


def test_mock_chat_without_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    result = chat([{"role": "user", "content": "你好"}])
    assert result.mocked is True
    assert "模拟回答" in result.text
    assert result.usage["estimated"] == 1


def test_stream_mock(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    pieces = list(stream_chat([{"role": "user", "content": "流式"}]))
    assert "".join(pieces)
    assert get_settings().use_mock is True
