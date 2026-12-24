"""Reference implementation of scaled dot-product attention."""

import math


def softmax(scores):
    peak = max(scores)
    exps = [math.exp(s - peak) for s in scores]
    total = sum(exps)
    return [v / total for v in exps]


def attention(query, keys, values):
    dim = len(query)
    scale = math.sqrt(dim)
    scores = []
    for key in keys:
        dot = sum(q * k for q, k in zip(query, key))
        scores.append(dot / scale)
    weights = softmax(scores)
    width = len(values[0])
    out = [0.0] * width
    for weight, value in zip(weights, values):
        for i in range(width):
            out[i] += weight * value[i]
    return out
