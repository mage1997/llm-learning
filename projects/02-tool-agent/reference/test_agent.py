from pathlib import Path
import importlib.util

def load():
    path = Path(__file__).with_name("agent.py")
    spec = importlib.util.spec_from_file_location("tool_agent_ref", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_weather_and_calc(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    agent = load()
    weather = agent.run("上海天气怎么样")
    assert weather["trace"][0]["tool"] == "get_weather"
    assert "上海" in weather["answer"]
    calc = agent.run("请计算 7*6")
    assert calc["trace"][0]["result"] == "42"

def test_calculator_rejects_bad_expression():
    agent = load()
    try:
        agent.calculator("__import__('os')")
        assert False, "should reject"
    except ValueError:
        pass
