from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm import chat

CORPUS_DIR = Path(__file__).resolve().parent / "corpus"


@dataclass
class Chunk:
    chunk_id: str
    source: str
    text: str


def load_chunks() -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(CORPUS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        for idx, para in enumerate(paragraphs, start=1):
            chunks.append(Chunk(chunk_id=f"{path.stem}-{idx}", source=path.name, text=para))
    return chunks


def score(query: str, text: str) -> int:
    tokens = [tok for tok in re.split(r"\W+", query.lower()) if tok]
    if not tokens:
        tokens = [query]
    hay = text.lower()
    return sum(1 for tok in tokens if tok in hay or tok in text)


def retrieve(query: str, top_k: int = 3) -> list[Chunk]:
    ranked = sorted(load_chunks(), key=lambda c: score(query, c.text), reverse=True)
    return [chunk for chunk in ranked[:top_k] if score(query, chunk.text) > 0]


def answer(query: str, top_k: int = 3) -> str:
    hits = retrieve(query, top_k=top_k)
    if not hits:
        return "根据当前资料无法回答：没有检索到相关内容。"

    context = "\n\n".join(
        f"[{chunk.chunk_id}] ({chunk.source})\n{chunk.text}" for chunk in hits
    )
    prompt = f"""只根据下列资料回答问题。
每个关键结论后标注引用编号，例如 [02-rag-2]。
如果资料不足，明确说无法回答。

资料：
{context}

问题：{query}
"""
    result = chat(
        [
            {"role": "system", "content": "你是严谨的课程助教，禁止使用资料外的事实。"},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )
    cites = ", ".join(chunk.chunk_id for chunk in hits)
    return f"{result.content}\n\n检索到的片段: {cites}\nlatency_ms={result.latency_ms}"


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit('用法: python rag.py "问题"')
    print(answer(sys.argv[1]))


if __name__ == "__main__":
    main()
