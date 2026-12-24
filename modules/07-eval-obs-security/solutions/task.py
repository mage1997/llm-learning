"""Score predictions against gold answers."""

def pass_rate(pairs):
    if not pairs:
        return 0.0
    passed = sum(1 for pred, gold in pairs if pred.strip() == gold.strip())
    return passed / len(pairs)
