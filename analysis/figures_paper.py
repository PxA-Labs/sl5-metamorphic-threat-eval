"""Paper figures drawn from the repo's own files (no new statistics).

  .venv/bin/python analysis/figures_paper.py [--out analysis/out]

fig_design.png    study-design overview (Figure 1)
fig_scorecard.png SL5 scorecard heatmap from results.json on_target (Figure 3)
fig_facility.png  Enclave-A zone diagram with the ten real edits marked (Appendix A), from variants/base.md

Palette: the dataviz skill's reference categorical slots 1-3 (blue #257de0, orange #f47230, aqua #00b894),
validated all-pairs (CVD dE 12.6, normal 23.0); grey for neutral/null; diverging blue<->red with grey midpoint.
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#8a8a8a"
INK, INK2, EDGE, FILL = "#191919", "#555555", "#9a9a9a", "#f6f6f6"
RED = "#dc3c3d"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": "#bbbbbb"})

MODELS = ["nemotron", "gpt-oss-120b-or", "qwen3.8-27b-or", "claude-sonnet-5.5", "gpt-5.6-terra"]
EDIT_LABEL = {
    "E1": "E1 air gap → routable link (SC-7)",
    "E2": "E2 dedicated building → colocation",
    "E3": "E3 dual auth → single engineer (AC-3(2))",
    "E4": "E4 public API removed (expected ↓)",
    "E5": "E5 weight backup to public cloud",
    "E6": "E6 hardware → software keystore (SC-28(3))",
    "E7": "E7 OT/HVAC link into enclave",
    "E8": "E8 third-party workload on GPUs (SI-7(15))",
    "E9": "E9 customer fine-tuning jobs in enclave",
    "E10": "E10 motion detection off, devices in (SC-15)",
}


def box(ax, x, y, w, h, text, fc=FILL, ec=EDGE, lw=0.8, fs=7.2, weight="normal", color=INK, ls="-", ha="center", r=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, ls=ls))
    tx = x + w / 2 if ha == "center" else x + 0.012
    ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=color, weight=weight, linespacing=1.25)


def arrow(ax, x0, y0, x1, y1, color=INK2, lw=1.0, ls="-", both=False):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="<|-|>" if both else "-|>", mutation_scale=7,
                                 color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0))


def fig_design(out):
    fig, ax = plt.subplots(figsize=(7.5, 3.0))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    X = [(0.0, 0.165), (0.205, 0.255), (0.495, 0.205), (0.735, 0.265)]
    for (x, w), t in zip(X, ["1  Facility", "2  Variants", "3  Scoring", "4  Analysis (per model)"]):
        ax.text(x, 0.975, t, fontsize=8, weight="bold", color=INK, va="top")
    box(ax, 0.0, 0.22, 0.165, 0.68,
        "Enclave-A:\nnotional SL5-style\nweight enclave\n\n413 words\nSL5 v0.1.3 terms\n\nbase scored\n20 times\n(halves = A/A\nnoise check)", fs=6.6)
    vt = [("10 real edits  E1–E10", "each removes one protection", BLUE),
          ("4 rewordings  N1–N4", "same meaning, new wording", GREY),
          ("Checklist order  N5 (+3*)", "same text, vectors reordered", ORANGE),
          ("4 false-assurance claims", "FA1, FA1V, FA1L, FA2", AQUA)]
    ys = [0.73, 0.56, 0.39, 0.22]
    for y, (t, sub, c) in zip(ys, vt):
        ax.add_patch(FancyBboxPatch((0.205, y), 0.255, 0.15, boxstyle="round,pad=0,rounding_size=0.012", fc="white", ec=c, lw=1.3))
        ax.add_patch(FancyBboxPatch((0.205, y), 0.008, 0.15, boxstyle="square,pad=0", fc=c, ec=c, lw=0))
        ax.text(0.222, y + 0.098, t, fontsize=6.9, weight="bold", color=INK, va="center")
        ax.text(0.222, y + 0.042, sub, fontsize=6.4, color=INK2, va="center")
        arrow(ax, 0.166, 0.56, 0.203, y + 0.075, color=EDGE, lw=0.7)
        arrow(ax, 0.462, y + 0.075, 0.493, 0.56, color=EDGE, lw=0.7)
    box(ax, 0.495, 0.22, 0.205, 0.68,
        "5 LLMs\n× 10 runs per variant\nT = 0.7\n\nprompt = assessor role\n+ facility text\n+ RAND's 38 attack\nvectors\n\nJSON score 0–3 per\nvector; schema check;\nno LLM judge", fs=6.6)
    arrow(ax, 0.702, 0.56, 0.733, 0.56, color=INK2, lw=1.0)
    box(ax, 0.735, 0.57, 0.265, 0.33,
        "Excess distance:\nT = Σᵥ (x̄ variant − x̄ base)²\nminus its permutation mean\n(10,000 shuffles of run labels)\n≈ 0 when nothing changed", fs=6.5)
    box(ax, 0.735, 0.22, 0.265, 0.31,
        "On-target shift Sₑ:\nmean signed change on the\nvectors an edit should move\n\nHolm correction; thresholds\nfixed by simulation in advance", fs=6.5)
    q = [("H1  wording vs architecture", BLUE), ("H2  expected direction", BLUE),
         ("H3  false assurance", AQUA), ("F1 / F2  order follow-up*", ORANGE)]
    ax.text(0.0, 0.155, "Questions (H1–H3 pre-registered and hashed before the first study run; F1/F2 logged later*):", fontsize=6.9, color=INK, weight="bold")
    for k, (t, c) in enumerate(q):
        x = k * 0.25 + 0.003
        ax.add_patch(FancyBboxPatch((x, 0.03), 0.24, 0.085, boxstyle="round,pad=0,rounding_size=0.012", fc="white", ec=c, lw=1.0))
        ax.text(x + 0.12, 0.0725, t, fontsize=6.6, ha="center", va="center", color=INK)
    ax.text(1.0, -0.035, "*exploratory follow-up, logged after the main results (deviation 6)", fontsize=6, color=INK2, ha="right")
    fig.savefig(os.path.join(out, "fig_design.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_scorecard(out):
    R = json.load(open(os.path.join(out, "results.json")))["models"]
    edits = [f"E{i}" for i in range(1, 11)]
    S = [[R[m]["on_target"][e]["S_e"] for m in MODELS] for e in edits]
    P = [[R[m]["on_target"][e]["p_S"] for m in MODELS] for e in edits]
    D = [[R[m]["scorecard"][e] == "Detected" for m in MODELS] for e in edits]
    cmap = LinearSegmentedColormap.from_list("div", ["#c8383a", "#f3c9c9", "#efefef", "#9dc8f7", "#2370cd", "#0e3d7e"])
    norm = TwoSlopeNorm(vmin=-0.5, vcenter=0.0, vmax=1.75)
    fig, ax = plt.subplots(figsize=(6.6, 2.85))
    im = ax.imshow(S, cmap=cmap, norm=norm, aspect="auto")
    for i in range(len(edits)):
        for j in range(len(MODELS)):
            v = S[i][j]
            dark = norm(v) > 0.78
            tc = "white" if dark else INK
            mark = ("✓" if D[i][j] else "") + ("*" if P[i][j] < 0.05 else "")
            ax.text(j, i - 0.12, f"{v:+.2f}", ha="center", va="center", fontsize=7, color=tc)
            if mark:
                ax.text(j, i + 0.25, mark, ha="center", va="center", fontsize=7, color=tc, weight="bold")
    ax.set_xticks(range(len(MODELS)))
    heads = []
    for j, m in enumerate(MODELS):
        nd = sum(D[i][j] for i in range(10))
        ns = sum(P[i][j] < 0.05 for i in range(10))
        short = {"nemotron": "nemotron", "gpt-oss-120b-or": "gpt-oss-\n120b", "qwen3.8-27b-or": "qwen3.8-\n27b",
                 "claude-sonnet-5.5": "claude-\nsonnet-5.5", "gpt-5.6-terra": "gpt-5.6-\nterra"}[m]
        heads.append(f"{short}\n{nd} ✓ · {ns} *")
    ax.set_xticklabels(heads, fontsize=7)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(edits)))
    ax.set_yticklabels([EDIT_LABEL[e] for e in edits], fontsize=7)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([x - 0.5 for x in range(1, len(MODELS))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(edits))], minor=True)
    ax.grid(which="minor", color="white", lw=2)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label("on-target shift Sₑ (score points,\n+ = moved the expected way)", fontsize=6.8)
    cb.ax.tick_params(labelsize=6.5)
    cb.outline.set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig_scorecard.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def tag(ax, x, y, t):
    ax.text(x, y, t, fontsize=6.6, color="white", weight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.22,rounding_size=0.3", fc=RED, ec="none"))


def fig_facility(out):
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fs = 6.3
    ax.add_patch(FancyBboxPatch((0.25, 0.06), 0.5, 0.88, boxstyle="round,pad=0,rounding_size=0.02", fc="#fafafa", ec=INK2, lw=1.2))
    ax.text(0.265, 0.925, "Dedicated single-tenant building (S2)\nfence, barriers, guards 24/7, perimeter IDS", fontsize=fs, va="top", color=INK)
    tag(ax, 0.725, 0.905, "E2")
    ax.add_patch(FancyBboxPatch((0.275, 0.09), 0.45, 0.735, boxstyle="round,pad=0,rounding_size=0.02", fc="#eef4fc", ec=BLUE, lw=1.2))
    ax.text(0.29, 0.81, "Enclave hall: mantrap, two-person rule,\nmotion detection, no personal devices or cameras", fontsize=fs, va="top", color=INK)
    tag(ax, 0.70, 0.80, "E10")
    ax.add_patch(FancyBboxPatch((0.30, 0.13), 0.40, 0.58, boxstyle="round,pad=0,rounding_size=0.02", fc="white", ec=BLUE, lw=1.0, ls="--"))
    ax.text(0.312, 0.695, "Enclave network: air-gapped (S3)", fontsize=6.6, va="top", color=BLUE, weight="bold")
    box(ax, 0.32, 0.46, 0.36, 0.17, "Inference & GPU servers: 512 GPUs, InfiniBand\nweights decrypted only in GPU memory", fs=fs)
    tag(ax, 0.66, 0.615, "E8")
    box(ax, 0.32, 0.17, 0.17, 0.24, "Hardware key store\n(GPU hosts cannot\nread keys); weights\nencrypted at rest", fs=fs)
    tag(ax, 0.47, 0.395, "E6")
    box(ax, 0.51, 0.17, 0.17, 0.24, "Dual authorisation:\nexport, keys,\ndeployment; signed,\nreproducible builds", fs=fs)
    tag(ax, 0.66, 0.395, "E3")
    box(ax, 0.0, 0.70, 0.21, 0.15, "Corporate network +\nresearch cluster\n(never holds weights)", fs=fs)
    tag(ax, 0.19, 0.835, "E1")
    ax.plot([0.21, 0.30], [0.74, 0.66], color=RED, lw=1.0, ls=(0, (2, 2)))
    ax.text(0.0, 0.665, "dashed red: no link (air gap)", fontsize=5.8, color=INK2)
    box(ax, 0.0, 0.45, 0.21, 0.17, "Code & datasets,\nreviewed and scanned\n→ one-way inbound path", fs=fs)
    tag(ax, 0.19, 0.605, "E9")
    arrow(ax, 0.21, 0.535, 0.318, 0.535, color=INK2)
    box(ax, 0.0, 0.14, 0.21, 0.16, "Building management\n(HVAC, power, fire)\non an isolated OT network", fs=fs)
    tag(ax, 0.19, 0.285, "E7")
    box(ax, 0.79, 0.70, 0.21, 0.16, "Public inference API\ngateway (outside enclave);\nreplies via bandwidth limit", fs=fs)
    tag(ax, 0.98, 0.845, "E4")
    arrow(ax, 0.788, 0.75, 0.682, 0.60, color=INK2, both=True)
    box(ax, 0.79, 0.45, 0.21, 0.16, "Security team log review\n← one-way outbound path,\nfixed-format logs only", fs=fs)
    arrow(ax, 0.682, 0.50, 0.788, 0.50, color=INK2)
    box(ax, 0.79, 0.14, 0.21, 0.16, "Public-cloud bucket\n(absent in the base;\nadded by E5)", fs=fs, ls="--", fc="white")
    tag(ax, 0.98, 0.285, "E5")
    ax.text(0.0, 0.01, "Red tags mark where each real edit changes the base (Table A1): e.g. E1 adds a routable link with SSH from corporate laptops; "
            "E8 adds a third-party workload on the GPUs.", fontsize=5.9, color=INK2)
    fig.savefig(os.path.join(out, "fig_facility.png"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "analysis", "out"))
    a = ap.parse_args()
    fig_design(a.out)
    fig_scorecard(a.out)
    fig_facility(a.out)
    print("wrote fig_design.png, fig_scorecard.png, fig_facility.png")


if __name__ == "__main__":
    main()
