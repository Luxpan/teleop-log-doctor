"""Command line interface: teleop-doctor report <csv> --config <json>."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .metrics import compute_metrics
from .records import load_log
from .report import overall_passed, render_markdown
from .rules import evaluate


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="teleop-doctor", description="Teleop log doctor")
    sub = p.add_subparsers(dest="command", required=True)

    r = sub.add_parser("report", help="make a Markdown report for one CSV log")
    r.add_argument("csv_path", help="path to the teleop CSV log")
    r.add_argument("--config", required=True, help="path to thresholds JSON")
    r.add_argument("--title", default=None, help="optional report title")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "report":
        # TODO(day4):
        # 1) load thresholds json
        # 2) load_log -> 如果丢的行数 > 0，在 stderr 打印一句提醒
        # 3) compute_metrics(records, thresholds["workspace_mm"])
        # 4) checks = evaluate(metrics, thresholds)
        # 5) print(render_markdown(metrics, checks, title=...))
        # 6) return 0 if overall_passed(checks) else 1
        raise NotImplementedError("TODO: day 4 — implement CLI")

    return 2


if __name__ == "__main__":
    sys.exit(main())
