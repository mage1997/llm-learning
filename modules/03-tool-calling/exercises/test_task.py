from modules_helper import load_exercise
mod = load_exercise("03-tool-calling")

def test_calculator_loop(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    answer = mod.run_calculator_loop("请计算 7*6")
    assert "42" in answer
