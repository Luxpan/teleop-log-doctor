"""Metrics: turn a list of Records into a few numbers a tester cares about."""
from __future__ import annotations

import math
from dataclasses import dataclass

from .records import Record


@dataclass
class Metrics:
    n_records: int
    duration_s: float
    avg_rate_hz: float
    max_gap_s: float
    max_error_mm: float
    p95_error_mm: float
    out_of_bounds: int


def error_mm(rec: Record) -> float:
    """Euclidean distance between commanded and actual offset, in mm."""
    # TODO(day2): sqrt((cmd_x-act_x)^2 + ...)
    raise NotImplementedError("TODO: day 2 — implement error_mm")


def p95(values: list[float]) -> float:
    """Nearest-rank 95th percentile: sorted(values)[ceil(0.95*n) - 1]."""
    # TODO(day2)
    raise NotImplementedError("TODO: day 2 — implement p95")


def compute_metrics(records: list[Record], workspace: dict) -> Metrics:
    """Compute metrics for a non-empty list of records.

    - duration_s = t_last - t_first
    - avg_rate_hz = (n - 1) / duration_s  (0 if duration == 0)
    - max_gap_s = max(t[i] - t[i-1])
    - max_error_mm = max(error_mm(r))
    - p95_error_mm = p95(errors)
    - out_of_bounds = count of records whose act point is OUTSIDE workspace on any axis
      workspace example: {"x": [-100, 100], "y": [-100, 100], "z": [-50, 50]}
      (outside means act < low or act > high)
    """
    # TODO(day2)
    raise NotImplementedError("TODO: day 2 — implement compute_metrics")
