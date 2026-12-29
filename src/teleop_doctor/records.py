"""CSV loader: read teleop logs, skip bad rows, raise on bad header."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REQUIRED_COLUMNS = [
    "t_s",
    "cmd_x_mm", "cmd_y_mm", "cmd_z_mm",
    "act_x_mm", "act_y_mm", "act_z_mm",
]


@dataclass(frozen=True)
class Record:
    """One row of a teleop log. cmd = commanded offset (mm), act = actual offset (mm)."""
    t_s: float
    cmd: tuple[float, float, float]
    act: tuple[float, float, float]


@dataclass
class LoadResult:
    records: list[Record]
    skipped: int


def load_log(path: str | Path) -> LoadResult:
    """Read a teleop CSV log.

    Rules:
    - The header MUST contain every column in REQUIRED_COLUMNS (extra columns are ignored).
      If any required column is missing -> raise ValueError.
    - A row with a non-numeric / empty / missing value is skipped and counted in
      LoadResult.skipped (do NOT crash).
    - Rows are returned in file order.
    """
    # TODO(day1): 用 csv 模块读文件；表头校验 -> 用 csv.DictReader 逐行解析 -> 出错就 skipped += 1
    raise NotImplementedError("TODO: day 1 — implement load_log")
