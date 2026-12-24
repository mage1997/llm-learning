from modules_helper import load_exercise
mod = load_exercise("08-engineering")

def test_retry_succeeds_on_third_try():
    state = {"n": 0}
    def flaky():
        state["n"] += 1
        if state["n"] < 3:
            raise RuntimeError("temporary")
        return "ok"
    assert mod.retry(flaky, attempts=3) == "ok"
    assert state["n"] == 3
