from run_eval import run


def test_fixture_eval_passes() -> None:
    report = run(live=False)
    assert report["total"] == 3
    assert report["passed"] == 3
