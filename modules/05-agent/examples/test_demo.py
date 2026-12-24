import importlib.util
from pathlib import Path

def test_example_agent(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    path = Path(__file__).with_name("demo.py")
    spec = importlib.util.spec_from_file_location("agent_demo", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert "北京" in mod.run("北京天气怎么样")
