from __future__ import annotations

import json
import sys
from pathlib import Path

from pydantic import ValidationError

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm import chat
from schema import FeedbackExtract

SYSTEM_PROMPT = """你是信息抽取器。只根据用户给出的课程反馈抽取字段。
只输出 JSON，不要 Markdown。字段：
- sentiment: positive | neutral | negative
- topics: 字符串数组，至少 1 个
- action_needed: 是否需要课程作者采取行动
- summary: 4 到 80 字的中文摘要
"""


def strip_code_fence(text: str) -> str:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        lines = [line for line in lines if not line.strip().startswith("```")]
        cleaned = "\n".join(lines).strip()
    return cleaned


def parse_extract(text: str) -> FeedbackExtract:
    data = json.loads(strip_code_fence(text))
    return FeedbackExtract.model_validate(data)


def extract_feedback(text: str) -> FeedbackExtract:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": text},
    ]
    first = chat(messages, temperature=0)
    try:
        return parse_extract(first.content)
    except (json.JSONDecodeError, ValidationError) as exc:
        repair_messages = messages + [
            {"role": "assistant", "content": first.content},
            {
                "role": "user",
                "content": f"上次输出未通过校验：{exc}。请只重新输出合法 JSON。",
            },
        ]
        second = chat(repair_messages, temperature=0)
        return parse_extract(second.content)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("用法: python extract.py \"反馈文本\"")
    result = extract_feedback(sys.argv[1])
    print(result.model_dump_json(ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
