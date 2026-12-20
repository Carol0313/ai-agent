from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm import get_client, get_model

CORPUS_DIR = Path(__file__).resolve().parents[1] / "lab05-rag-qa" / "corpus"

TOOL_SPECS = [
    {
        "type": "function",
        "function": {
            "name": "search_corpus",
            "description": "按关键词搜索课程资料，返回文件名和摘要。",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_doc",
            "description": "读取指定课程资料全文。filename 必须是搜索结果中的文件名。",
            "parameters": {
                "type": "object",
                "properties": {"filename": {"type": "string"}},
                "required": ["filename"],
            },
        },
    },
]


def search_corpus(query: str) -> str:
    hits = []
    for path in sorted(CORPUS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if query.lower() in text.lower() or any(tok and tok in text for tok in query.split()):
            hits.append({"filename": path.name, "snippet": text.replace("\n", " ")[:160]})
    return json.dumps({"hits": hits}, ensure_ascii=False)


def read_doc(filename: str) -> str:
    safe_name = Path(filename).name
    path = CORPUS_DIR / safe_name
    if not path.exists() or path.suffix != ".md":
        return json.dumps({"error": "文件不存在或不允许读取"}, ensure_ascii=False)
    return path.read_text(encoding="utf-8")


def dispatch(name: str, raw_args: str) -> str:
    payload = json.loads(raw_args or "{}")
    if name == "search_corpus":
        return search_corpus(str(payload.get("query", "")))
    if name == "read_doc":
        return read_doc(str(payload.get("filename", "")))
    return json.dumps({"error": f"未注册工具: {name}"}, ensure_ascii=False)


def run(question: str, max_steps: int = 6) -> str:
    client = get_client()
    model = get_model()
    messages: list[dict[str, Any]] = [
        {
            "role": "system",
            "content": (
                "你是课程研究助手。先搜索再阅读，最后用中文回答。"
                "答案必须给出依据文件名。资料不足就明确说不足。不要编造。"
            ),
        },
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
            print(f"[step {step}] done")
            return message.content or ""
        for call in tool_calls:
            print(f"[step {step}] {call.function.name}({call.function.arguments})")
            result = dispatch(call.function.name, call.function.arguments)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return f"已停止：超过最大步数 {max_steps}。请缩小问题或检查工具轨迹。"


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit('用法: python research_agent.py "问题"')
    print(run(sys.argv[1]))


if __name__ == "__main__":
    main()
