"""Retry a flaky function."""

def retry(fn, attempts=3):
    last = None
    for _ in range(attempts):
        try:
            return fn()
        except Exception as exc:  # teaching example: retry any failure
            last = exc
    raise last
