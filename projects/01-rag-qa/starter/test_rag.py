from pathlib import Path
import importlib.util

def load():
    path = Path(__file__).with_name("rag.py")
    spec = importlib.util.spec_from_file_location("rag_starter", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_answer_cites_telemetry_doc(monkeypatch):
    monkeypatch.setenv("LLM_FORCE_MOCK", "1")
    rag = load()
    result = rag.answer("遥测入库前要核对什么")
    assert result["refused"] is False
    assert "telemetry" in result["citations"]
