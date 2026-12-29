from pathlib import Path

import pytest

from teleop_doctor.records import Record, load_log

ROOT = Path(__file__).resolve().parents[1]


def test_load_good_sample():
    result = load_log(ROOT / "data" / "sample_good.csv")
    assert len(result.records) == 60
    assert result.skipped == 0
    first = result.records[0]
    assert isinstance(first, Record)
    assert first.t_s == pytest.approx(0.0)
    assert first.cmd == pytest.approx((0.0, 0.0, 0.0))
    assert result.records[-1].t_s == pytest.approx(1.967, abs=1e-3)


def test_load_skips_bad_rows(tmp_path):
    p = tmp_path / "bad.csv"
    p.write_text(
        "t_s,cmd_x_mm,cmd_y_mm,cmd_z_mm,act_x_mm,act_y_mm,act_z_mm\n"
        "0.0,0,0,0,0,0,0\n"
        "0.1,1,0,0,1,0,0\n"
        "0.2,abc,0,0,1,0,0\n"
        "0.3,1,0,0\n",
        encoding="utf-8",
    )
    result = load_log(p)
    assert len(result.records) == 2
    assert result.skipped == 2


def test_missing_column_raises(tmp_path):
    p = tmp_path / "missing.csv"
    p.write_text("t_s,cmd_x_mm\n0.0,0\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_log(p)
