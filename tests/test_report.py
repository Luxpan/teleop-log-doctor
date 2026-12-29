from teleop_doctor.metrics import Metrics
from teleop_doctor.report import overall_passed, render_markdown
from teleop_doctor.rules import Check, evaluate

GOOD_METRICS = Metrics(
    n_records=60, duration_s=1.967, avg_rate_hz=30.0, max_gap_s=0.033,
    max_error_mm=0.6, p95_error_mm=0.5, out_of_bounds=0,
)
TH = {
    "min_rate_hz": 20.0, "max_gap_s": 0.2, "max_error_mm": 5.0,
    "max_p95_error_mm": 3.0, "max_out_of_bounds": 0,
}


def test_evaluate_names_and_order():
    checks = evaluate(GOOD_METRICS, TH)
    assert [c.name for c in checks] == ["平均采样率", "最大时间间隔", "最大跟踪误差", "P95 跟踪误差", "越界样本数"]
    assert all(c.passed for c in checks)
    assert overall_passed(checks) is True


def test_render_pass():
    checks = evaluate(GOOD_METRICS, TH)
    text = render_markdown(GOOD_METRICS, checks)
    assert "Teleop Log Doctor Report" in text
    assert "Result: PASS" in text


def test_render_fail():
    bad = Metrics(
        n_records=30, duration_s=2.0, avg_rate_hz=14.5, max_gap_s=1.0,
        max_error_mm=20.0, p95_error_mm=20.0, out_of_bounds=1,
    )
    checks = evaluate(bad, TH)
    assert overall_passed(checks) is False
    text = render_markdown(bad, checks)
    assert "Result: FAIL" in text
