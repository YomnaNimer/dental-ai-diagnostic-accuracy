import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"

COLORS = {
    "ink": "#172026",
    "muted": "#617079",
    "teal": "#17675f",
    "mint": "#dcefe9",
    "gold": "#c59a4f",
    "coral": "#b85d4b",
    "surface": "#f7faf9",
    "grid": "#d7e1de",
}


def read_counts() -> dict[str, int]:
    with (DATA / "fictional_periodontal_counts.csv").open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return {row["outcome"]: int(row["count"]) for row in rows}


def calculate_metrics(counts: dict[str, int]) -> dict[str, float]:
    tp = counts["True Positive"]
    fp = counts["False Positive"]
    tn = counts["True Negative"]
    fn = counts["False Negative"]
    total = tp + fp + tn + fn
    return {
        "Sensitivity": tp / (tp + fn),
        "Specificity": tn / (tn + fp),
        "PPV": tp / (tp + fp),
        "NPV": tn / (tn + fn),
        "Accuracy": (tp + tn) / total,
        "F1 score": (2 * tp) / (2 * tp + fp + fn),
    }


def configure_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": COLORS["surface"],
            "axes.facecolor": COLORS["surface"],
            "axes.edgecolor": COLORS["grid"],
            "axes.labelcolor": COLORS["ink"],
            "xtick.color": COLORS["muted"],
            "ytick.color": COLORS["muted"],
            "font.family": "DejaVu Sans",
        }
    )


def save_summary_plot(metrics: dict[str, float]) -> None:
    labels = list(metrics)
    values = [metrics[label] * 100 for label in labels]
    colors = [COLORS["teal"], COLORS["teal"], COLORS["gold"], COLORS["gold"], COLORS["coral"], COLORS["coral"]]

    fig, ax = plt.subplots(figsize=(11, 5.8))
    bars = ax.barh(labels[::-1], values[::-1], color=colors[::-1], height=0.62)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Performance (%)", fontsize=11)
    ax.grid(axis="x", color=COLORS["grid"], alpha=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_title(
        "Fictional PSR periodontal screening performance",
        loc="left",
        fontsize=20,
        fontweight="bold",
        color=COLORS["ink"],
        pad=34,
    )
    ax.text(
        0,
        1.02,
        "PSR >= 3 compared with a comprehensive periodontal examination; n = 200 patients",
        transform=ax.transAxes,
        color=COLORS["muted"],
        fontsize=11,
    )
    for bar in bars:
        ax.text(
            bar.get_width() + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.1f}%",
            va="center",
            fontweight="bold",
            color=COLORS["ink"],
        )
    fig.tight_layout()
    fig.savefig(FIGURES / "diagnostic_performance_summary.png", dpi=220)
    plt.close(fig)


def save_confusion_matrix(counts: dict[str, int]) -> None:
    matrix = np.array(
        [
            [counts["True Positive"], counts["False Positive"]],
            [counts["False Negative"], counts["True Negative"]],
        ]
    )
    labels = np.array([["True positive", "False positive"], ["False negative", "True negative"]])
    cell_colors = np.array([[0, 1], [1, 0]])

    fig, ax = plt.subplots(figsize=(8.5, 6.5))
    cmap = matplotlib.colors.ListedColormap([COLORS["mint"], "#f3ded8"])
    ax.imshow(cell_colors, cmap=cmap, vmin=0, vmax=1)
    ax.set_xticks([0, 1], ["Reference: disease", "Reference: no disease"])
    ax.set_yticks([0, 1], ["PSR positive", "PSR negative"])
    ax.tick_params(length=0, labelsize=11)
    for row in range(2):
        for column in range(2):
            ax.text(column, row - 0.08, labels[row, column], ha="center", color=COLORS["muted"], fontsize=11)
            ax.text(
                column,
                row + 0.18,
                str(matrix[row, column]),
                ha="center",
                va="center",
                color=COLORS["ink"],
                fontsize=28,
                fontweight="bold",
            )
    ax.set_xticks(np.arange(-0.5, 2, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 2, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=8)
    ax.tick_params(which="minor", bottom=False, left=False)
    ax.set_title(
        "Confusion matrix: fictional PSR screening study",
        loc="left",
        fontsize=18,
        fontweight="bold",
        color=COLORS["ink"],
        pad=28,
    )
    fig.tight_layout()
    fig.savefig(FIGURES / "fictional_confusion_matrix.png", dpi=220)
    plt.close(fig)


def save_threshold_plot() -> None:
    with (DATA / "fictional_psr_cutoff_performance.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    cutoffs = np.array([int(row["cutoff"]) for row in rows])
    sensitivity = np.array([float(row["sensitivity"]) for row in rows]) * 100
    specificity = np.array([float(row["specificity"]) for row in rows]) * 100

    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    ax.plot(cutoffs, sensitivity, marker="o", linewidth=3, color=COLORS["coral"], label="Sensitivity")
    ax.plot(cutoffs, specificity, marker="o", linewidth=3, color=COLORS["teal"], label="Specificity")
    ax.axvline(3, color=COLORS["gold"], linestyle="--", linewidth=2, label="Example cutoff: PSR >= 3")
    ax.set_xticks(cutoffs, [f">= {cutoff}" for cutoff in cutoffs])
    ax.set_ylim(35, 102)
    ax.set_xlabel("PSR code used to define a positive screen")
    ax.set_ylabel("Performance (%)")
    ax.grid(color=COLORS["grid"], alpha=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncol=3, loc="lower center")
    ax.set_title(
        "PSR cutoff choice changes screening performance",
        loc="left",
        fontsize=19,
        fontweight="bold",
        color=COLORS["ink"],
        pad=34,
    )
    ax.text(
        0,
        1.02,
        "Lower cutoffs increase sensitivity but may classify more disease-free patients as screen positive",
        transform=ax.transAxes,
        color=COLORS["muted"],
        fontsize=11,
    )
    fig.tight_layout()
    fig.savefig(FIGURES / "threshold_tradeoff.png", dpi=220)
    plt.close(fig)


def write_results(metrics: dict[str, float], counts: dict[str, int]) -> None:
    total = sum(counts.values())
    lines = [
        "# Fictional PSR Periodontal Screening Results",
        "",
        "Educational example only; these results are not from a clinical study.",
        "",
        "- Index test: highest PSR sextant code",
        "- Positive screen: PSR >= 3",
        "- Reference standard: fictional comprehensive periodontal examination",
        f"- Total patients: {total}",
        f"- True positives: {counts['True Positive']}",
        f"- False positives: {counts['False Positive']}",
        f"- True negatives: {counts['True Negative']}",
        f"- False negatives: {counts['False Negative']}",
        "",
        "## Calculated Performance",
        "",
    ]
    lines.extend(f"- {label}: {value * 100:.1f}%" for label, value in metrics.items())
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "At the fictional PSR >= 3 cutoff, the screening approach prioritizes sensitivity while maintaining moderate-to-high specificity. "
            "False negatives remain important because a negative screen in a patient with disease could delay comprehensive periodontal assessment. "
            "PPV and NPV depend on disease prevalence and may change in another population.",
        ]
    )
    (ROOT / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    FIGURES.mkdir(exist_ok=True)
    configure_style()
    counts = read_counts()
    metrics = calculate_metrics(counts)
    save_summary_plot(metrics)
    save_confusion_matrix(counts)
    save_threshold_plot()
    write_results(metrics, counts)
    print("Generated diagnostic accuracy figures and RESULTS.md")


if __name__ == "__main__":
    main()
