"""
EBSNovaFramework — SuiteRunner
Runs a full test suite (or subset) and produces an HTML/JSON report.

CLI usage:
    python -m runner.suite_runner --suite siebel --env Test1
    python -m runner.suite_runner --tc test_create_sales_order --env Stage1
"""

from __future__ import annotations

import argparse
import json
import logging
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

FRAMEWORK_ROOT = Path(__file__).parent.parent
TESTS_DIR      = FRAMEWORK_ROOT / "tests"
REPORTS_DIR    = FRAMEWORK_ROOT / "reporting" / "output"

SUITE_MAP = {
    "siebel":    "tests/siebel",
    "ebs":       "tests/ebs",
    "apex":      "tests/apex",
    "soa":       "tests/soa",
    "smoke":     "-m smoke",
    "regression": "-m regression",
    "all":       "tests",
}


def run_suite(
    suite:  str = "all",
    env:    str = "Test1",
    tc:     str = None,
    extra:  list[str] = None,
) -> int:
    """
    Invoke pytest for the requested suite/TC and return exit code.
    """
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp  = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report_dir = REPORTS_DIR / f"{suite}_{timestamp}"
    report_dir.mkdir(parents=True, exist_ok=True)

    # Build pytest command
    cmd = [
        sys.executable, "-m", "pytest",
        "--env", env,
        f"--html={report_dir}/report.html",
        f"--json-report", f"--json-report-file={report_dir}/report.json",
        "-v",
    ]

    if tc:
        cmd.append(f"tests/{tc}.py" if not tc.endswith(".py") else f"tests/{tc}")
    elif suite in SUITE_MAP:
        target = SUITE_MAP[suite]
        if target.startswith("-m "):
            cmd.extend(target.split())
            cmd.append("tests")
        else:
            cmd.append(str(FRAMEWORK_ROOT / target))
    else:
        logger.error(f"Unknown suite: {suite!r}. Valid: {list(SUITE_MAP)}")
        return 1

    if extra:
        cmd.extend(extra)

    logger.info(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=str(FRAMEWORK_ROOT))

    # Write a quick summary JSON alongside the report
    summary = {
        "suite":       suite,
        "env":         env,
        "tc":          tc,
        "exit_code":   result.returncode,
        "ran_at":      timestamp,
        "report_html": str(report_dir / "report.html"),
        "report_json": str(report_dir / "report.json"),
    }
    with open(report_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    logger.info(f"Report saved to: {report_dir}")
    return result.returncode


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )
    parser = argparse.ArgumentParser(description="EBSNovaFramework Suite Runner")
    parser.add_argument("--suite",  default="all",    help=f"Suite name: {list(SUITE_MAP)}")
    parser.add_argument("--env",    default="Test1",  help="Target environment")
    parser.add_argument("--tc",     default=None,     help="Single TC file (no path/extension needed)")
    parser.add_argument("extra",    nargs="*",        help="Extra pytest args")
    args = parser.parse_args()

    exit_code = run_suite(suite=args.suite, env=args.env, tc=args.tc, extra=args.extra)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
