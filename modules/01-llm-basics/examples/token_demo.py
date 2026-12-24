"""Show the teaching token estimate."""

from llmkit.text import estimate_tokens, tokenize


def main() -> None:
    text = "上海的 Agent 岗位通常要求 RAG 和评测。"
    print("tokens:", tokenize(text))
    print("estimate:", estimate_tokens(text))


if __name__ == "__main__":
    main()
