from rag import retrieve


def test_retrieve_max_steps() -> None:
    hits = retrieve("max_steps 是什么")
    assert hits
    assert any("max_steps" in hit.text for hit in hits)


def test_retrieve_unknown_returns_empty_or_weak() -> None:
    hits = retrieve("北京烤鸭店推荐电话")
    assert hits == []
