from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB03 = ROOT / "lab03-structured-extract"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(LAB03) not in sys.path:
    sys.path.insert(0, str(LAB03))

from schema import FeedbackExtract

CASES_PATH = Path(__file__).resolve().parent / "cases.json"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"


def score_case(pred: dict, expect_sentiment: str, expect_action_needed: bool) -> dict:
    parsed = FeedbackExtract.model_validate(pred)
    sentiment_ok = parsed.sentiment == expect_sentiment
    action_ok = parsed.action_needed == expect_action_needed
    return {
        "schema_ok": True,
        "sentiment_ok": sentiment_ok,
        "action_ok": action_ok,
        "passed": sentiment_ok and action_ok,
    }


def run(live: bool) -> dict:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    rows = []
    for case in cases:
        try:
            if live:
                from extract import extract_feedback

                pred = extract_feedback(case["text"]).model_dump()
            else:
                pred = case["pred"]
            metrics = score_case(pred, case["expect_sentiment"], case["expect_action_needed"])
            rows.append({"id": case["id"], "pred": pred, **metrics, "error": None})
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "id": case["id"],
                    "pred": None,
                    "schema_ok": False,
                    "sentiment_ok": False,
                    "action_ok": False,
                    "passed": False,
                    "error": str(exc),
                }
            )

    total = len(rows)
    passed = sum(1 for row in rows if row["passed"])
    report = {
        "mode": "live" if live else "fixture",
        "total": total,
        "passed": passed,
        "pass_rate": round(passed / total, 3) if total else 0,
        "failures": [row for row in rows if not row["passed"]],
        "rows": rows,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    report = run(live=args.live)
    print(json.dumps({k: report[k] for k in ("mode", "total", "passed", "pass_rate")}, ensure_ascii=False, indent=2))
    print(f"详细报告: {OUTPUT_DIR / 'report.json'}")


if __name__ == "__main__":
    main()
