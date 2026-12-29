"""Render a Markdown health report."""
from __future__ import annotations

from .metrics import Metrics
from .rules import Check


def overall_passed(checks: list[Check]) -> bool:
    # TODO(day3)
    raise NotImplementedError("TODO: day 3 — implement overall_passed")


def render_markdown(metrics: Metrics, checks: list[Check], title: str = "Teleop Log Doctor Report") -> str:
    """Return Markdown text. It MUST contain:

    - the title line
    - a metrics table (n_records / duration_s / avg_rate_hz / max_gap_s /
      max_error_mm / p95_error_mm / out_of_bounds)
    - one line per check, with PASS or FAIL
    - a final result line: exactly "Result: PASS" or "Result: FAIL"
      (so tests can assert on it)
    """
    # TODO(day3)
    raise NotImplementedError("TODO: day 3 — implement render_markdown")
