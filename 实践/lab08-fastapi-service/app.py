from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
LAB03 = ROOT / "lab03-structured-extract"
for path in (ROOT, LAB03):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from extract import extract_feedback

app = FastAPI(title="Feedback Extractor")


class ExtractRequest(BaseModel):
    text: str = Field(min_length=2, max_length=2000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/extract")
def extract(req: ExtractRequest) -> dict:
    try:
        result = extract_feedback(req.text)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=f"抽取失败: {exc}") from exc
    return result.model_dump()
