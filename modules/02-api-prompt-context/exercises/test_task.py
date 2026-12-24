from modules_helper import load_exercise
mod = load_exercise("02-api-prompt-context")

def test_extract_json_from_wrapped_text():
    data = mod.extract_json('结果如下：\n{"title": "会议通知", "date": "2026-12-24"}\n谢谢')
    assert data["title"] == "会议通知"
    assert data["date"] == "2026-12-24"
