from fastapi.testclient import TestClient
import importlib.util
from pathlib import Path

def load_app():
    path = Path(__file__).with_name("demo.py")
    spec = importlib.util.spec_from_file_location("eng_demo", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.app

def test_health_and_echo():
    client = TestClient(load_app())
    assert client.get("/health").json() == {"ok": True}
    assert client.post("/echo", json={"question": "hi"}).json()["question"] == "hi"
