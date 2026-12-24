import importlib.util
from pathlib import Path

def test_langgraph_example():
    path = Path(__file__).with_name("demo.py")
    spec = importlib.util.spec_from_file_location("lg_demo", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.build().invoke({"question": " 什么是 MCP？ ", "answer": ""})
    assert out["question"] == "什么是 MCP？"
    assert "MCP" in out["answer"]
