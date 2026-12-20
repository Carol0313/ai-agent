from pathlib import Path

import pytest

from todo_cli.store import TaskStore


def test_add_and_list(tmp_path: Path) -> None:
    store = TaskStore(tmp_path / "tasks.json")
    task = store.add("学习 Python")
    assert task.id == 1
    assert store.load()[0].title == "学习 Python"


def test_reject_empty_title(tmp_path: Path) -> None:
    store = TaskStore(tmp_path / "tasks.json")
    with pytest.raises(ValueError):
        store.add("   ")


def test_mark_done_missing(tmp_path: Path) -> None:
    store = TaskStore(tmp_path / "tasks.json")
    with pytest.raises(KeyError):
        store.mark_done(99)
