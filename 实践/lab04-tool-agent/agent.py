from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm import get_client, get_model
from tools import TOOL_SPECS, dispatch

SYSTEM_PROMPT = """你是谨慎的工具助手。
需要计算、查询时间或搜索本地笔记时，必须调用对应工具。
不要编造工具结果。最终用中文简洁回答。"""


def run_agent(question: str, max_steps: int = 6) -> str:
    client = get_client()
    model = get_model()
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for step in range(1, max_steps + 1):
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOL_SPECS,
            temperature=0,
            timeout=45,
        )
        message = resp.choices[0].message
        tool_calls = message.tool_calls or []
        messages.append(
            {
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [tc.model_dump() for tc in tool_calls] or None,
            }
        )
        if not tool_calls:
            print(f"[step {step}] 最终回答")
            return message.content or ""

        for call in tool_calls:
            print(f"[step {step}] tool={call.function.name} args={call.function.arguments}")
            result = dispatch(call.function.name, call.function.arguments)
            print(f"[step {step}] result={result}")
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": result,
                }
            )

    raise RuntimeError(f"超过最大步数 {max_steps}，任务未完成")


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit('用法: python agent.py "你的问题"')
    print(run_agent(sys.argv[1]))


if __name__ == "__main__":
    main()
