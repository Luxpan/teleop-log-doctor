# teleop-log-doctor

> 把机器人遥操作日志（CSV）变成一份能看懂的「体检报告」。

[![CI](https://github.com/<your-name>/teleop-log-doctor/actions/workflows/ci.yml/badge.svg)](https://github.com/<your-name>/teleop-log-doctor/actions/workflows/ci.yml)

> ⚠️ 状态：v0.1.0 开发中，先跑通 `report` 子命令。

## 它解决什么问题

做遥操作 / 真机联调时，日志里常见的毛病是：**断流、掉帧、跟踪误差变大、指令越界**。
靠肉眼翻 CSV 很难判断「这次到底稳不稳」。这个工具用几条可配置的阈值，把日志变成一份 Markdown 报告：

- 平均采样率（Hz）
- 最大时间间隔 / 断流（s）
- 最大 / P95 跟踪误差（mm）
- 越界样本数
- 逐项 PASS / FAIL，最后一行给出 `Result: PASS` 或 `Result: FAIL`

## 快速开始

```bash
python -m pip install -e ".[dev]"
teleop-doctor report data/sample_good.csv --config config/thresholds.json
```

也可以不安装直接跑：

```bash
python -m teleop_doctor report data/sample_good.csv --config config/thresholds.json
```

示例输出（v0.1.0 完成后）：

```
# Teleop Log Doctor Report

| 指标 | 数值 |
| --- | --- |
| 样本数 | 60 |
| 时长 (s) | 1.967 |
| 平均采样率 (Hz) | 30.00 |
...
Result: PASS
```

## CSV 格式

```csv
t_s,cmd_x_mm,cmd_y_mm,cmd_z_mm,act_x_mm,act_y_mm,act_z_mm
0.000,0.00,0.00,0.00,0.40,0.30,0.20
...
```

- `cmd_*`：指令位移（mm）；`act_*`：实测位移（mm）
- 非数字 / 缺字段的行会被跳过并计数（不会崩）
- 缺列会直接抛 `ValueError`

## 阈值配置

见 `config/thresholds.json`：`min_rate_hz`、`max_gap_s`、`max_error_mm`、
`max_p95_error_mm`、`max_out_of_bounds`、`workspace_mm`。

## 项目结构

```
src/teleop_doctor/
  records.py   # CSV 读取 + 坏行跳过
  metrics.py   # 指标计算
  rules.py     # 阈值判定
  report.py    # Markdown 报告
  cli.py       # 命令行入口
tests/         # pytest（先写测试，再实现）
data/          # 示例日志
config/        # 阈值
```

## 开发

```bash
python -m pip install -e ".[dev]"
pytest -q
```

## Roadmap

- [x] 项目脚手架 + 测试规格
- [ ] v0.1.0：`report` 子命令全流程（读日志 → 指标 → 判定 → 报告）
- [ ] v0.2.0：支持多文件对比 / HTML 报告
- [ ] v0.3.0：接自己 PiPER 遥操作的脱敏真实日志

## License

MIT
