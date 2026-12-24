from llmkit.retrieval import hybrid_search

def test_hybrid_search_finds_invoice_doc():
    docs = [
        {"id": "1", "text": "报销需要在每月 5 日前提交发票。"},
        {"id": "2", "text": "年假申请要提前三个工作日。"},
    ]
    hits = hybrid_search("发票报销", docs, top_k=1)
    assert hits[0]["id"] == "1"
