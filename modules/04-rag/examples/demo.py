"""Run a tiny hybrid retrieval demo."""
from llmkit.retrieval import hybrid_search

DOCS = [
    {"id": "1", "text": "报销需要在每月 5 日前提交发票。"},
    {"id": "2", "text": "年假申请要提前三个工作日。"},
    {"id": "3", "text": "RAG 回答必须引用资料来源。"},
]

def main() -> None:
    for hit in hybrid_search("发票报销截止到哪天", DOCS, top_k=2):
        print(hit["id"], round(hit["score"], 3), hit["text"])

if __name__ == "__main__":
    main()
