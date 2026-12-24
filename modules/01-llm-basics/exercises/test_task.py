import math

from modules_helper import load_exercise

attn = load_exercise("01-llm-basics")


def test_softmax_sums_to_one():
    weights = attn.softmax([1.0, 2.0, 3.0])
    assert math.isclose(sum(weights), 1.0, rel_tol=1e-6)
    assert weights[2] > weights[0]


def test_attention_prefers_aligned_key():
    query = [1.0, 0.0]
    keys = [[1.0, 0.0], [0.0, 1.0]]
    values = [[10.0, 0.0], [0.0, 10.0]]
    out = attn.attention(query, keys, values)
    assert out[0] > out[1]
