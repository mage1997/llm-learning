from llmkit.client import chat, stream_chat

def test_chat_and_stream_work_in_mock(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    messages = [{"role": "user", "content": "什么是上下文窗口？"}]
    result = chat(messages)
    assert result.text
    assert "".join(stream_chat(messages))
