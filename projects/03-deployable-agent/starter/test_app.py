import importlib.util
from pathlib import Path
from fastapi.testclient import TestClient

def test_health():
    path = Path(__file__).with_name("app.py")
    spec = importlib.util.spec_from_file_location("starter_app", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    client = TestClient(mod.app)
    assert client.get("/health").json()["ok"] is True
