from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
METRICS_PATH = ROOT / "results" / "metrics_summary.csv"
FIG_DIR = ROOT / "results" / "figures"
FIG_PATH = FIG_DIR / "audit_metrics_comparison.png"

FIG_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(METRICS_PATH)

fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4))
fig.patch.set_facecolor("white")

metrics = [
    ("catalog_coverage_pct", "Catalog Coverage (%)", (0, 112), "{:.2f}"),
    ("gini_index", "Gini Index (Exposure Bias)", (0, 1.12), "{:.4f}"),
    ("long_tail_share_pct", "Long-Tail Share (%)", (0, 102), "{:.2f}"),
]

colors = {
    "TF-IDF Content-Based": "#2B6CB0",
    "Popularity Baseline": "#D9534F",
}

k_vals = [5, 10]
x = np.arange(len(k_vals))
width = 0.34

for ax, (col, title, ylim, fmt) in zip(axes, metrics):
    ax.set_facecolor("#F8FAFC")
    vals_tfidf = [
        df[(df["model"] == "TF-IDF Content-Based") & (df["K"] == k)][col].iloc[0]
        for k in k_vals
    ]
    vals_pop = [
        df[(df["model"] == "Popularity Baseline") & (df["K"] == k)][col].iloc[0]
        for k in k_vals
    ]

    b1 = ax.bar(x - width / 2, vals_tfidf, width, label="TF-IDF Content-Based", color=colors["TF-IDF Content-Based"])
    b2 = ax.bar(x + width / 2, vals_pop, width, label="Popularity Baseline", color=colors["Popularity Baseline"])

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                h + (ylim[1] * 0.02),
                fmt.format(h),
                ha="center",
                va="bottom",
                fontsize=8.5,
                color="#1E293B",
            )

    ax.set_title(title, fontsize=11, fontweight="bold", color="#0F172A", pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(["K = 5", "K = 10"], color="#334155")
    ax.set_ylim(*ylim)
    ax.tick_params(colors="#334155")
    ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#94A3B8")
    ax.spines["bottom"].set_color("#94A3B8")

handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False, fontsize=10, bbox_to_anchor=(0.5, 0.99))
plt.tight_layout(rect=[0, 0, 1, 0.91])
plt.savefig(FIG_PATH, dpi=220, facecolor="white")
plt.close()

print(f"Saved figure to {FIG_PATH}")