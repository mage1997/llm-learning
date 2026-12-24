import importlib.util
from pathlib import Path

def test_quantize_example_roundtrip():
    path = Path(__file__).with_name("demo.py")
    spec = importlib.util.spec_from_file_location("q_demo", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ints, restored, scale = mod.quantize_int8([0.0, 1.0, -1.0])
    assert scale > 0
    assert len(ints) == 3
    assert abs(restored[1] - 1.0) < 0.05
