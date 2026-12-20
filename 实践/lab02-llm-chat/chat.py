from __future__ import annotations

import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm import get_client, get_model


SYSTEM_PROMPT = "你是严谨的 AI 工程师学习助手。回答简洁，不知道就明确说不知道。"


def stream_chat(messages: list[dict[str, str]]) -> tuple[str, int]:
    client = get_client()
    model = get_model()
    start = time.perf_counter()
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
        stream=True,
        timeout=45,
    )
    chunks: list[str] = []
    for event in stream:
        delta = event.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
            chunks.append(delta)
    print()
    latency_ms = int((time.perf_counter() - start) * 1000)
    return "".join(chunks), latency_ms


def main() -> None:
    print("lab02 对话已启动。输入 /reset 清空历史，/exit 退出。")
    history: list[dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        try:
            user = input("\n你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见")
            return
        if not user:
            continue
        if user == "/exit":
            print("再见")
            return
        if user == "/reset":
            history = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("历史已清空")
            continue

        history.append({"role": "user", "content": user})
        print("助手: ", end="", flush=True)
        try:
            answer, latency_ms = stream_chat(history)
        except Exception as exc:  # noqa: BLE001
            history.pop()
            print(f"\n调用失败: {exc}")
            continue
        history.append({"role": "assistant", "content": answer})
        print(f"[model={os.getenv('LLM_MODEL')} latency_ms={latency_ms} chars={len(answer)}]")


if __name__ == "__main__":
    main()
