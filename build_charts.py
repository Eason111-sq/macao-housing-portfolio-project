"""Reproduce two portfolio charts using documented aggregate project results."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
INK = "#173a40"
ACCENT = "#167766"
PALE = "#a5bdb7"


def build():
    with (ROOT / "summary.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    comparisons = [
        ("rppi", "Macao residential property price index", "Index points (2011 = 100)",
         "rppi-comparison.png", [f"{row['label']}\n{row['period']}" for row in rows if row["kind"] == "rppi"]),
        ("mae", "Three-step holdout comparison", "Mean absolute error (index points)",
         "holdout-mae.png", [row["label"] for row in rows if row["kind"] == "mae"]),
    ]
    for kind, title, unit, filename, labels in comparisons:
        values = [float(row["value"]) for row in rows if row["kind"] == kind]
        colors = [PALE, ACCENT] if kind == "rppi" else [ACCENT, PALE]
        fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
        bars = ax.bar(labels, values, color=colors, width=.54, zorder=3)
        decimals = 1 if kind == "rppi" else 2
        ax.bar_label(bars, labels=[f"{value:.{decimals}f}" for value in values],
                     padding=6, fontsize=12, color=INK)
        ax.set_title(title, loc="left", fontsize=17, fontweight="bold", color=INK, pad=13)
        ax.set_ylabel(unit, color=INK)
        ax.set_ylim(0, max(values) * 1.21)
        ax.grid(axis="y", color="#dce7e3", zorder=0)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#92ada5")
        ax.tick_params(length=0, pad=8, labelcolor=INK)
        fig.savefig(ROOT / filename, dpi=170)
        plt.close(fig)


if __name__ == "__main__":
    build()
