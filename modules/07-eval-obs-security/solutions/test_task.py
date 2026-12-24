from modules_helper import load_solution
mod = load_solution("07-eval-obs-security")

def test_pass_rate():
    assert mod.pass_rate([("a", "a"), ("b", "c"), ("d", "d")]) == 2 / 3
