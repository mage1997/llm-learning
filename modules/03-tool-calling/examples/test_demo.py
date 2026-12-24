from llmkit.client import chat

def test_mock_requests_weather_tool(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    tools = [{"type": "function", "function": {"name": "get_weather", "parameters": {}}}]
    result = chat([{"role": "user", "content": "上海天气怎么样"}], tools=tools)
    assert result.tool_calls[0]["name"] == "get_weather"
    assert result.tool_calls[0]["arguments"]["city"] == "上海"
