"""Figure 2: excess distance of checklist reorderings vs real and null edits, per model.

  .venv/bin/python analysis/fig_followup.py [--out analysis/out]

Reads results.json (Condition A) and followup.json (exploratory, deviation 6) from --out; no new statistics.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = [("real edits E1–E10", [f"E{i}" for i in range(1, 11)], "#3b6fb6", "o"),
          ("null rewordings N1–N4", ["N1", "N2", "N3", "N4"], "#8a8a8a", "s"),
          ("reversed checklist N5", ["N5"], "#c0392b", "D"),
          ("shuffled checklists (exploratory)", ["N5s1", "N5s2", "N5s3"], "#e67e22", "^")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "analysis", "out"))
    a = ap.parse_args()
    R = json.load(open(os.path.join(a.out, "results.json")))
    F = json.load(open(os.path.join(a.out, "followup.json")))
    models = list(R["models"])
    fig, ax = plt.subplots(figsize=(7.5, 3.1))
    for i, m in enumerate(models):
        cells = R["models"][m]["cells"]
        fu = F["models"].get(m, {}).get("F1", {})
        for j, (label, cs, col, mk) in enumerate(GROUPS):
            ys = [cells[c]["excess"] if c in cells else fu[c]["excess"] for c in cs if c in cells or c in fu]
            xs = [i + (j - 1.5) * 0.17] * len(ys)
            ax.scatter(xs, ys, s=22, c=col, marker=mk, alpha=0.8, edgecolors="none", label=label if i == 0 else None)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xticks(range(len(models)))
    ax.set_xticklabels([m.replace("-or", "") for m in models], fontsize=8)
    ax.set_ylabel("excess distance (T − permutation mean)", fontsize=8)
    ax.tick_params(axis="y", labelsize=8)
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    ax.set_title("Checklist order vs architecture: excess distance from the base half (n = 10 runs per cell)", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "fig2_order.png"), dpi=200)
    print("wrote", os.path.join(a.out, "fig2_order.png"))


if __name__ == "__main__":
    main()
