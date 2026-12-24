from modules_helper import load_exercise
mod = load_exercise("07-eval-obs-security")

def test_pass_rate():
    assert mod.pass_rate([("a", "a"), ("b", "c"), ("d", "d")]) == 2 / 3
