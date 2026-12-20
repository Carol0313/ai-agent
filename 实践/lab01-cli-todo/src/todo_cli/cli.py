from __future__ import annotations

import argparse
import os
from pathlib import Path

from todo_cli.store import TaskStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="待办 CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_parser = sub.add_parser("add", help="添加任务")
    add_parser.add_argument("title")

    sub.add_parser("list", help="列出任务")

    done_parser = sub.add_parser("done", help="完成任务")
    done_parser.add_argument("task_id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = TaskStore(Path(os.getenv("TODO_DATA_PATH", "实践/lab01-cli-todo/data/tasks.json")))

    try:
        if args.command == "add":
            task = store.add(args.title)
            print(f"已添加 #{task.id}: {task.title}")
        elif args.command == "list":
            tasks = store.load()
            if not tasks:
                print("暂无任务")
            for task in tasks:
                flag = "x" if task.done else " "
                print(f"[{flag}] #{task.id} {task.title}")
        elif args.command == "done":
            task = store.mark_done(args.task_id)
            print(f"已完成 #{task.id}: {task.title}")
    except (ValueError, KeyError) as exc:
        print(f"错误: {exc}")
        return 1
    return 0
