"""Call the shared client. Mock mode works without an API key."""
from llmkit.client import chat, stream_chat

def main() -> None:
    messages = [
        {"role": "system", "content": "你是助教，回答要短。"},
        {"role": "user", "content": "什么是上下文窗口？"},
    ]
    result = chat(messages)
    print("mocked:", result.mocked)
    print(result.text)
    print("stream:", "".join(stream_chat(messages)))

if __name__ == "__main__":
    main()
