from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


@dataclass
class LLMResult:
    content: str
    model: str
    latency_ms: int
    prompt_tokens: int | None
    completion_tokens: int | None
    raw: Any


def get_client() -> OpenAI:
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    if not api_key or not base_url:
        raise SystemExit("请先复制 .env.example 为 .env，并填写 LLM_API_KEY 与 LLM_BASE_URL")
    return OpenAI(api_key=api_key, base_url=base_url)


def get_model() -> str:
    model = os.getenv("LLM_MODEL")
    if not model:
        raise SystemExit("请在 .env 中设置 LLM_MODEL")
    return model


def chat(
    messages: list[dict[str, Any]],
    *,
    temperature: float = 0.2,
    tools: list[dict[str, Any]] | None = None,
    timeout: float = 45.0,
) -> LLMResult:
    client = get_client()
    model = get_model()
    start = time.perf_counter()
    kwargs: dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "timeout": timeout,
    }
    if tools:
        kwargs["tools"] = tools
    resp = client.chat.completions.create(**kwargs)
    latency_ms = int((time.perf_counter() - start) * 1000)
    choice = resp.choices[0].message
    usage = resp.usage
    return LLMResult(
        content=choice.content or "",
        model=model,
        latency_ms=latency_ms,
        prompt_tokens=getattr(usage, "prompt_tokens", None),
        completion_tokens=getattr(usage, "completion_tokens", None),
        raw=resp,
    )
