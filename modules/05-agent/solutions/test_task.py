from modules_helper import load_solution
mod = load_solution("05-agent")

def test_agent_answers_weather(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    text = mod.run_agent("杭州天气怎么样")
    assert "杭州" in text
