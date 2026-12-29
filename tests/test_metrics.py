import pytest

from teleop_doctor.metrics import compute_metrics, error_mm, p95
from teleop_doctor.records import Record

WS = {"x": [-5.0, 5.0], "y": [-100.0, 100.0], "z": [-100.0, 100.0]}


def _recs():
    out = []
    for i in range(10):
        t = round(i * 0.1, 3)
        out.append(Record(t_s=t, cmd=(0.0, 0.0, 0.0), act=(float(i), 0.0, 0.0)))
    return out


def test_error_mm():
    r = Record(t_s=0.0, cmd=(0.0, 0.0, 0.0), act=(3.0, 4.0, 0.0))
    assert error_mm(r) == 5.0


def test_p95_nearest_rank():
    assert p95([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]) == 9.0


def test_compute_metrics():
    m = compute_metrics(_recs(), WS)
    assert m.n_records == 10
    assert m.duration_s == pytest.approx(0.9)
    assert m.avg_rate_hz == pytest.approx(10.0)
    assert m.max_gap_s == pytest.approx(0.1)
    assert m.max_error_mm == pytest.approx(9.0)
    assert m.p95_error_mm == pytest.approx(9.0)
    # x > 5 的有 i = 6,7,8,9 共 4 条
    assert m.out_of_bounds == 4
