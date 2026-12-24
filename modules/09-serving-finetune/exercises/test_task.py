from modules_helper import load_exercise
mod = load_exercise("09-serving-finetune")

def test_mean_abs_error():
    assert mod.mean_abs_error([1.0, 2.0], [1.0, 3.0]) == 0.5
