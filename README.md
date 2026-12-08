# Predictive Maintenance + AI Explainer

> 🚧 Work in progress · started 2026-12-08

Predict which machines are about to fail from sensor data, then let an AI explain **why** and **what to check** in Thai, Chinese and English.

预测设备故障，并用 AI 以泰语、中文、英语解释故障原因和检修建议。

## Why
Unplanned downtime is one of the biggest costs in a factory. Maintenance teams in Chinese-invested plants in Thailand often work across three languages. This project combines both problems: a failure-prediction model **plus** multilingual explanations a technician can act on.

## Data
[AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) (UCI Machine Learning Repository): 10,000 rows of synthetic machine data — air/process temperature, rotational speed, torque, tool wear, and failure type.

## First findings (v0)
- 3.39% of runs end in failure (339 of 10,000) · no missing values
- Most common causes: heat dissipation (115), overstrain (98), power (95)
- Failures cluster at **high torque + low speed** and at **very high speed + low torque**
- Failure rate jumps from ~2% to **over 20%** once tool wear passes 220 min

| | |
|---|---|
| ![Failure types](reports/figures/01_failure_types.png) | ![Torque vs speed](reports/figures/02_torque_vs_speed.png) |

![Failure rate by tool wear](reports/figures/03_failure_rate_by_tool_wear.png)

Reproduce: `python src/eda.py`

## Roadmap
- [x] **v0** · load data, explore it, 3 key charts (EDA)
- [ ] SQL queries for failure analysis
- [ ] Baseline failure-prediction model (scikit-learn) · measure recall / precision
- [ ] Interactive dashboard (Streamlit) · deployed online
- [ ] AI explanation of each prediction in TH / 中文 / EN
- [ ] **v1.0** · polished README with screenshots

## Project structure
```
data/        raw dataset (not committed)
notebooks/   exploration (EDA)
sql/         SQL analysis queries
src/         model + data code
app/         Streamlit dashboard
```

## Tech
Python · pandas · SQL · scikit-learn · Streamlit · LLM API

## Author
Thananarin Trinnachatwanich (林永安) · Mechanical Engineering (Intelligent Manufacturing), Xi'an Jiaotong University
