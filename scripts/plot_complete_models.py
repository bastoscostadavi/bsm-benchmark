"""Render the public aggregate snapshot: python3 scripts/plot_complete_models.py."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "docs" / "figures"
CONDITIONS = ("all_tools", "tools_no_websearch", "no_tools")
COLORS = ("#234c79", "#3d9188", "#d49a46")
LABELS = ("All tools", "Tools without web search", "No tools")


def main():
    with (FIGURES / "complete-models.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    models = list(dict.fromkeys(row["model"] for row in rows))
    cells = {(row["model"], row["condition"]): row for row in rows}
    assert len(cells) == len(rows) == len(models) * 3
    for row in rows:
        assert int(row["answered"]) == int(row["questions"]) == 200
        assert int(row["numeric_responses"]) + int(row["reviewed_nonnumeric_claims"]) == 200
        assert 0 <= int(row["correct"]) <= 200
    labels = [cells[model, CONDITIONS[0]]["label"] for model in models]
    providers = [cells[model, CONDITIONS[0]]["provider"] for model in models]
    boundary = providers.index("Anthropic")
    assert providers == ["OpenAI"] * boundary + ["Anthropic"] * (len(models) - boundary)

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, ax = plt.subplots(figsize=(15, 7.6), facecolor="white")
    fig.subplots_adjust(left=.065, right=.985, top=.76, bottom=.22)
    fig.text(.07, .943, "Benchmark results for models with complete answer coverage",
             fontsize=21, weight="bold", color="#172f38")
    fig.text(.071, .9, "200 questions in each of three tool settings · High reasoning effort · Snapshot: 1 Dec 2026",
             fontsize=11, color="#4b5c64")
    fig.legend(handles=[Patch(color=c, label=l) for c, l in zip(COLORS, LABELS)],
               loc="upper left", bbox_to_anchor=(.065, .875), ncol=3, frameon=False)
    width = .25
    for k, (condition, color) in enumerate(zip(CONDITIONS, COLORS)):
        for i, model in enumerate(models):
            value = int(cells[model, condition]["correct"])
            x = i + (k - 1) * width
            ax.bar(x, value, width=width * .92, color=color, zorder=3)
            ax.text(x, value + 3, str(value), ha="center", va="bottom", fontsize=9, color="#243d46")
    ax.axvline(boundary - .5, color="#b8c5c7", lw=1, linestyle="--")
    ax.text((boundary - 1) / 2, 213, "OpenAI", ha="center", weight="bold", color="#4b5c64")
    ax.text((boundary + len(models) - 1) / 2, 213, "Anthropic", ha="center", weight="bold", color="#4b5c64")
    ax.set_xticks(range(len(models)), [label.replace(" ", "\n", 1) for label in labels])
    ax.set_xlim(-.6, len(models) - .4)
    ax.set_ylim(0, 222)
    ax.set_yticks(range(0, 201, 25))
    ax.set_ylabel("Correct answers out of 200", labelpad=12)
    ax.tick_params(axis="both", length=0, pad=9)
    ax.grid(axis="y", color="#dce3e4", lw=.7, zorder=0)
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color("#b8c5c7")
    fig.text(.071, .112, "Included only when all 200 questions received substantive responses in every tool setting.",
             fontsize=10, color="#4d6167")
    fig.text(.071, .079, "Sol 6.2 includes two reviewed nonnumeric claims; neither receives credit against the draft key.",
             fontsize=10, color="#4d6167")
    fig.text(.071, .046, "Draft answer key; Astra participated in authoring. One question is flagged for review. See README for evaluation details.",
             fontsize=9.5, color="#4d6167")
    for extension in ("png", "pdf"):
        fig.savefig(FIGURES / f"complete-models.{extension}", dpi=180)
    plt.close(fig)
    print(f"Rendered {len(models)} models from {len(rows)} aggregate rows.")


if __name__ == "__main__":
    main()
