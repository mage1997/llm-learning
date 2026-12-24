from pathlib import Path
import importlib.util

def load():
    path = Path(__file__).with_name("rag.py")
    spec = importlib.util.spec_from_file_location("rag_starter", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_answer_cites_leave_doc(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    rag = load()
    result = rag.answer("年假要提前几天申请")
    assert result["refused"] is False
    assert "leave" in result["citations"]
