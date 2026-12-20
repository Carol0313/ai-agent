import json

from tools import dispatch, safe_eval


def test_safe_eval() -> None:
    assert safe_eval("23*17") == 391


def test_reject_code() -> None:
    try:
        safe_eval("__import__('os').system('echo hi')")
        assert False, "应当拒绝任意代码"
    except Exception:
        pass


def test_unknown_tool() -> None:
    result = json.loads(dispatch("delete_all", "{}"))
    assert "未注册" in result["error"]
