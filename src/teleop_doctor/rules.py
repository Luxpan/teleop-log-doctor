"""Pass/fail rules on top of Metrics."""
from __future__ import annotations

from dataclasses import dataclass

from .metrics import Metrics


@dataclass
class Check:
    name: str
    value: float
    limit: float
    passed: bool
    unit: str = ""


def evaluate(metrics: Metrics, thresholds: dict) -> list[Check]:
    """Return 5 checks, in this order:

    1. "平均采样率"   value=avg_rate_hz      limit=min_rate_hz        passed = value >= limit   unit="Hz"
    2. "最大时间间隔" value=max_gap_s        limit=max_gap_s         passed = value <= limit   unit="s"
    3. "最大跟踪误差" value=max_error_mm     limit=max_error_mm      passed = value <= limit   unit="mm"
    4. "P95 跟踪误差" value=p95_error_mm     limit=max_p95_error_mm  passed = value <= limit   unit="mm"
    5. "越界样本数"   value=out_of_bounds    limit=max_out_of_bounds passed = value <= limit   unit=""
    """
    # TODO(day3)
    raise NotImplementedError("TODO: day 3 — implement evaluate")
