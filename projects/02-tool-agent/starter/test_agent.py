from pathlib import Path
import importlib.util

def load():
    path = Path(__file__).with_name("agent.py")
    spec = importlib.util.spec_from_file_location("tool_agent_starter", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_weather(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    agent = load()
    weather = agent.run("上海天气怎么样")
    assert weather["trace"][0]["tool"] == "get_weather"
