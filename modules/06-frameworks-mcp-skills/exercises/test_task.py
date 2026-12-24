from modules_helper import load_exercise
mod = load_exercise("06-frameworks-mcp-skills")

def test_graph_normalizes_and_answers():
    graph = mod.build_graph()
    out = graph.invoke({"question": "  RAG  ", "answer": ""})
    assert out["question"] == "RAG"
    assert "RAG" in out["answer"]
