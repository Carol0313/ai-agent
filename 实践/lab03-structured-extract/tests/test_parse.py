from extract import parse_extract, strip_code_fence


def test_strip_code_fence() -> None:
    raw = """```json
{"sentiment":"positive","topics":["讲解"],"action_needed":false,"summary":"课程讲解清楚"}
```"""
    assert strip_code_fence(raw).startswith("{")


def test_parse_extract_ok() -> None:
    text = '{"sentiment":"negative","topics":["例子"],"action_needed":true,"summary":"例子与正文不一致"}'
    result = parse_extract(text)
    assert result.action_needed is True
