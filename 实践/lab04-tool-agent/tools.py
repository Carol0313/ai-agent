from __future__ import annotations

import ast
import json
import operator
from datetime import datetime
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field, ValidationError

NOTES_DIR = Path(__file__).resolve().parent / "notes"

ALLOWED_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}


class CalculatorArgs(BaseModel):
    expression: str = Field(min_length=1, max_length=80)


class SearchArgs(BaseModel):
    query: str = Field(min_length=1, max_length=50)


class EmptyArgs(BaseModel):
    pass


def safe_eval(expression: str) -> float:
    def _eval(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_OPS:
            return ALLOWED_OPS[type(node.op)](_eval(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPS:
            return ALLOWED_OPS[type(node.op)](_eval(node.left), _eval(node.right))
        raise ValueError("只允许数字和 + - * /")

    tree = ast.parse(expression, mode="eval")
    return _eval(tree)


def calculator(expression: str) -> str:
    value = safe_eval(expression)
    return json.dumps({"expression": expression, "value": value}, ensure_ascii=False)


def now() -> str:
    return json.dumps({"now": datetime.now().isoformat(timespec="seconds")}, ensure_ascii=False)


def search_notes(query: str) -> str:
    hits: list[dict[str, str]] = []
    for path in sorted(NOTES_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if query.lower() in text.lower() or query in text:
            snippet = text.strip().replace("\n", " ")[:180]
            hits.append({"file": path.name, "snippet": snippet})
    return json.dumps({"query": query, "hits": hits}, ensure_ascii=False)


TOOL_SPECS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "计算只包含数字和加减乘除的表达式。不要用于搜索或读取文件。",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string"}},
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "now",
            "description": "获取当前本地时间。",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_notes",
            "description": "在本地课程笔记中按关键词搜索。只读，不能修改文件。",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    },
]


def dispatch(name: str, raw_args: str) -> str:
    try:
        payload: dict[str, Any] = json.loads(raw_args or "{}")
    except json.JSONDecodeError:
        return json.dumps({"error": "参数不是合法 JSON"}, ensure_ascii=False)

    try:
        if name == "calculator":
            args = CalculatorArgs.model_validate(payload)
            return calculator(args.expression)
        if name == "now":
            EmptyArgs.model_validate(payload)
            return now()
        if name == "search_notes":
            args = SearchArgs.model_validate(payload)
            return search_notes(args.query)
        return json.dumps({"error": f"未注册工具: {name}"}, ensure_ascii=False)
    except (ValidationError, ValueError, ZeroDivisionError) as exc:
        return json.dumps({"error": str(exc)}, ensure_ascii=False)
