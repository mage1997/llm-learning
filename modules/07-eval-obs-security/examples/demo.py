"""Score a tiny answer set."""

def exact_match(pred: str, gold: str) -> bool:
    return pred.strip() == gold.strip()

def main() -> None:
    rows = [("上海", "上海"), ("北京", "上海")]
    passed = sum(exact_match(p, g) for p, g in rows)
    print({"passed": passed, "total": len(rows)})

if __name__ == "__main__":
    main()
