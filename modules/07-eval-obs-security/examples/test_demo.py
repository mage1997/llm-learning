import importlib.util
from pathlib import Path

def test_exact_match_example():
    path = Path(__file__).with_name("demo.py")
    spec = importlib.util.spec_from_file_location("eval_demo", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.exact_match(" 上海 ", "上海")
    assert not mod.exact_match("北京", "上海")
