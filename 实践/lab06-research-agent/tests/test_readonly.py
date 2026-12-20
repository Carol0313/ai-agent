import json

from research_agent import dispatch, read_doc


def test_read_doc_blocks_path_escape() -> None:
    text = read_doc("../README.md")
    assert "不允许" in text or "不存在" in text


def test_unknown_tool() -> None:
    result = json.loads(dispatch("shell", "{}"))
    assert "未注册" in result["error"]
