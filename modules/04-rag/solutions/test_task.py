from modules_helper import load_solution
mod = load_solution("04-rag")

def test_hybrid_search_ranks_keyword_hit():
    docs = [
        {"id": "a", "text": "年假申请要提前三个工作日。"},
        {"id": "b", "text": "报销需要在每月 5 日前提交发票。"},
    ]
    hits = mod.hybrid_search("发票报销", docs, top_k=1)
    assert hits[0]["id"] == "b"
