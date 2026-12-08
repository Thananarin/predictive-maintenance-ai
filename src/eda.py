"""v0 · Exploratory data analysis of the AI4I 2020 dataset.

Run:  .venv\\Scripts\\python src\\eda.py
Saves 3 charts to reports/figures/ and prints a short summary.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ai4i2020.csv"
FIG_DIR = ROOT / "reports" / "figures"

FAILURE_TYPES = {
    "TWF": "Tool wear",
    "HDF": "Heat dissipation",
    "PWF": "Power",
    "OSF": "Overstrain",
    "RNF": "Random",
}


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df = df.rename(
        columns={
            "Air temperature [K]": "air_temp_k",
            "Process temperature [K]": "process_temp_k",
            "Rotational speed [rpm]": "speed_rpm",
            "Torque [Nm]": "torque_nm",
            "Tool wear [min]": "tool_wear_min",
            "Machine failure": "failure",
        }
    )
    df["temp_diff_k"] = df["process_temp_k"] - df["air_temp_k"]
    df["power_w"] = df["torque_nm"] * df["speed_rpm"] * 2 * 3.14159 / 60
    return df


def summary(df: pd.DataFrame) -> None:
    print(f"Rows: {len(df):,} · Columns: {df.shape[1]}")
    print(f"Missing values: {int(df.isna().sum().sum())}")
    rate = df["failure"].mean() * 100
    print(f"Machine failure rate: {rate:.2f}% ({int(df['failure'].sum())} of {len(df):,})")
    print("\nFailures by type:")
    for code, name in FAILURE_TYPES.items():
        print(f"  {code} {name:<17} {int(df[code].sum()):>4}")
    print("\nFailure rate by product quality (L / M / H):")
    print((df.groupby("Type")["failure"].mean() * 100).round(2).to_string())


def chart_failure_types(df: pd.DataFrame) -> None:
    counts = pd.Series({name: int(df[code].sum()) for code, name in FAILURE_TYPES.items()})
    counts = counts.sort_values()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(counts.index, counts.values, color="#2b6cb0")
    for i, v in enumerate(counts.values):
        ax.text(v + 1, i, str(v), va="center")
    ax.set_title("1 · How machines fail (count by failure type)")
    ax.set_xlabel("Number of failures")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "01_failure_types.png", dpi=150)
    plt.close(fig)


def chart_torque_speed(df: pd.DataFrame) -> None:
    ok, bad = df[df["failure"] == 0], df[df["failure"] == 1]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(ok["speed_rpm"], ok["torque_nm"], s=4, alpha=0.25, color="#a0aec0", label="Normal")
    ax.scatter(bad["speed_rpm"], bad["torque_nm"], s=14, alpha=0.9, color="#e53e3e", label="Failure")
    ax.set_title("2 · Failures cluster at extreme torque / speed")
    ax.set_xlabel("Rotational speed [rpm]")
    ax.set_ylabel("Torque [Nm]")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG_DIR / "02_torque_vs_speed.png", dpi=150)
    plt.close(fig)


def chart_tool_wear(df: pd.DataFrame) -> None:
    bins = list(range(0, 260, 20))
    df = df.assign(wear_bin=pd.cut(df["tool_wear_min"], bins=bins, include_lowest=True))
    rate = df.groupby("wear_bin", observed=True)["failure"].mean() * 100
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar([str(int(b.right)) for b in rate.index], rate.values, color="#dd6b20")
    ax.set_title("3 · Failure rate rises with tool wear")
    ax.set_xlabel("Tool wear up to [min]")
    ax.set_ylabel("Failure rate [%]")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "03_failure_rate_by_tool_wear.png", dpi=150)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = load()
    summary(df)
    chart_failure_types(df)
    chart_torque_speed(df)
    chart_tool_wear(df)
    print(f"\nSaved 3 charts to {FIG_DIR}")


if __name__ == "__main__":
    main()
