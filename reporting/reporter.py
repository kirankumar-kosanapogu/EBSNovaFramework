"""
EBSNovaFramework — reporter.py
Lightweight HTML summary report generator.
Wraps pytest-html output and adds a migration coverage banner.
"""

from __future__ import annotations
import json
import logging
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

OUTPUT_DIR = Path(__file__).parent / "output"


def build_summary(report_json_path: str | Path) -> dict:
    """
    Parse a pytest-json-report output file and return a summary dict.
    """
    path = Path(report_json_path)
    if not path.exists():
        logger.warning(f"Report JSON not found: {path}")
        return {}

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    summary = data.get("summary", {})
    return {
        "total":   summary.get("total", 0),
        "passed":  summary.get("passed", 0),
        "failed":  summary.get("failed", 0),
        "skipped": summary.get("skipped", 0),
        "errors":  summary.get("errors", 0),
        "duration": round(data.get("duration", 0), 2),
        "ran_at":  data.get("created", ""),
    }


def print_summary(report_json_path: str | Path) -> None:
    """Print a coloured summary table to stdout."""
    s = build_summary(report_json_path)
    if not s:
        return
    total   = s["total"]
    passed  = s["passed"]
    failed  = s["failed"]
    skipped = s["skipped"]
    pct     = round(passed / total * 100, 1) if total else 0.0

    line = "=" * 50
    print(line)
    print("EBSNovaFramework — Test Run Summary")
    print(line)
    print(f"  Total:   {total}")
    print(f"  Passed:  {passed}  ({pct}%)")
    print(f"  Failed:  {failed}")
    print(f"  Skipped: {skipped}")
    print(f"  Duration: {s['duration']}s")
    print(line)
