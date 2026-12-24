"""Implement teaching int8 quantization."""

def mean_abs_error(original, restored):
    if not original:
        return 0.0
    return sum(abs(a - b) for a, b in zip(original, restored)) / len(original)
