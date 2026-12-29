from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

METRICS_PATH = Path("results/metrics_summary.csv")
FIG_DIR = Path("results/figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(METRICS_PATH)

MODELS = ["TF-IDF Content-Based", "Popularity Baseline"]
COLORS = {
    "TF-IDF Content-Based": "#1f5fa6",
    "Popularity Baseline": "#d64545",
}
K_VALUES = [5, 10]

plt.rcParams.update({
    "figure.dpi": 200,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.linestyle": "--",
    "grid.alpha": 0.45,
})


def grouped_panel(ax, metric, title, fmt="{:.2f}", ylim=None):
  ax.grid(True, axis="y", linestyle="--", alpha=0.45)
  x = np.arange(len(K_VALUES))
  width = 0.36

  for idx, model in enumerate(MODELS):
    sub = df[df["model"] == model].set_index("K").reindex(K_VALUES)
    vals = sub[metric].to_numpy(dtype=float)
    offset = (idx - 0.5) * width
    bars = ax.bar(
        x + offset,
        vals,
        width=width,
        label=model,
        color=COLORS[model],
        zorder=3,
    )

    for bar, val in zip(bars, vals):
      label_y = val + (ylim[1] * 0.02 if ylim else max(vals) * 0.02)
      ax.text(
          bar.get_x() + bar.get_width() / 2,
          label_y,
          fmt.format(val),
          ha="center",
          va="bottom",
          fontsize=9,
          color="#111827",
      )

  ax.set_title(title, fontsize=11, fontweight="bold", pad=10)
  ax.set_xticks(x)
  ax.set_xticklabels([f"K = {k}" for k in K_VALUES])
  if ylim:
    ax.set_ylim(*ylim)


# Figure 1: Coverage, Gini, Long-Tail Share
fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.4))
grouped_panel(
    axes[0],
    "catalog_coverage_pct",
    "Catalog Coverage (%)",
    "{:.2f}",
    (0, 114),
)
grouped_panel(
    axes[1],
    "gini_index",
    "Gini Index (Exposure Bias)",
    "{:.4f}",
    (0, 1.14),
)
grouped_panel(
    axes[2],
    "long_tail_share_pct",
    "Long-Tail Share (%)",
    "{:.2f}",
    (0, 105),
)

handles, labels = axes[0].get_legend_handles_labels()
fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=2,
    frameon=False,
    bbox_to_anchor=(0.5, 1.02),
)
fig.text(
    0.5,
    -0.03,
    "Note: Popularity baseline uses Score as a rating-based proxy (not raw viewership). Values > 0 may appear thin at K=5/10.",
    ha="center",
    fontsize=8.5,
    color="#4b5563",
)
fig.tight_layout(rect=[0, 0.02, 1, 0.93])
fig.savefig(FIG_DIR / "audit_metrics_comparison.png", bbox_inches="tight")
plt.close(fig)

# Figure 2: Score vs. Unique Items Trade-off
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
grouped_panel(
    axes[0],
    "avg_recommended_pop_score",
    "Avg Recommended Score (Proxy)",
    "{:.3f}",
    (0, 10.6),
)
grouped_panel(
    axes[1],
    "unique_items_recommended",
    "Unique Dramas Recommended",
    "{:.0f}",
    (0, 1850),
)

handles, labels = axes[0].get_legend_handles_labels()
fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=2,
    frameon=False,
    bbox_to_anchor=(0.5, 1.03),
)
fig.tight_layout(rect=[0, 0, 1, 0.92])
fig.savefig(FIG_DIR / "popularity_diversity_tradeoff.png", bbox_inches="tight")
plt.close(fig)

print("Saved figures to", FIG_DIR.resolve())