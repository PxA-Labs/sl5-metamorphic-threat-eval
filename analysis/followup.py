"""Exploratory checklist-order follow-up (prereg/DEVIATIONS.md deviation 6). Not part of the confirmatory analysis.

  .venv/bin/python analysis/followup.py --csv runs/scores.csv [--perms 10000] [--out analysis/out]

F1 replication: omnibus per shuffle vs the fixed base half, Holm over 3 shuffles; replicates if >= 2 of 3.
F2 position: OLS slope of delta_v on position shift d_v, mean over N5 + N5s1-3.
   null A (pre-specified): joint whole-run label permutation of base half + the 4 cells.
   null B (added at implementation, before the follow-up data were seen): random position shifts,
          i.e. the same deltas regressed on the d_v of 10,000 random orders. Tests whether the score changes
          line up with where vectors moved, rather than whether the reordering did anything at all.
"""
import argparse
import json
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze as A  # noqa: E402

SHUFFLES = ["N5s1", "N5s2", "N5s3"]
REORDERED = ["N5"] + SHUFFLES


def order_ids(cell, ids):
    if cell == "N5":
        return list(reversed(ids))
    seed = int(cell[-1])
    return random.Random(seed).sample(ids, len(ids))   # must match harness/prompt.py


def shift(cell, ids):
    new = {v: i for i, v in enumerate(order_ids(cell, ids))}
    return np.array([new[v] - i for i, v in enumerate(ids)], float)


def slope(delta, d):
    dc = d - d.mean()
    return (delta * dc).sum(-1) / (dc ** 2).sum()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--perms", type=int, default=10000)
    ap.add_argument("--out", default=os.path.join(A.ROOT, "analysis", "out"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ids = A.vector_ids()
    # sanity: the shuffle must reproduce the harness order
    sys.path.insert(0, os.path.join(A.ROOT, "harness"))
    import prompt as P
    for c in SHUFFLES:
        assert [l.split(" ")[0] for l in P.checklist(f"shuffle:{c[-1]}").splitlines()] == order_ids(c, ids)
    data = A.load_csv(a.csv, ids)
    Pm = A.Perms(a.perms)
    rng = np.random.default_rng(A.SEED)
    models = [m for m in A.MODEL_ORDER if (m, 0.7) in data]
    res = {}
    for m in models:
        cells = data[(m, 0.7)]
        base, bidx = cells["base"]
        B = base[[i for i, r in enumerate(bidx) if r in A.BASE_HALF]]
        r = {"F1": {}, "F2": {}}
        present = [c for c in SHUFFLES if c in cells]
        comps = {c: A.compare(Pm, B, cells[c][0]) for c in present}
        if present:
            rej = A.holm([comps[c]["p_omni"] for c in present])
            adj = A.holm_adjusted([comps[c]["p_omni"] for c in present])
            real_ex = sorted(A.compare(Pm, B, cells[e][0])["excess"] for e in A.REAL if e in cells)
            for c, k, p in zip(present, rej, adj):
                ex = comps[c]["excess"]
                r["F1"][c] = {"n": comps[c]["n_variant"], "p_omni": comps[c]["p_omni"], "p_holm": float(p), "sig": bool(k),
                              "excess": ex, "count": comps[c]["count"], "count_perm_p95": comps[c]["count_perm_p95"],
                              "real_edits_with_smaller_excess": f"{sum(x < ex for x in real_ex)}/{len(real_ex)}"}
            r["F1_replicates"] = bool(len(present) == 3 and rej.sum() >= 2)
        cs = [c for c in REORDERED if c in cells]
        if cs:
            ds = {c: shift(c, ids) for c in cs}
            obs = {c: float(slope(cells[c][0].mean(0) - B.mean(0), ds[c])) for c in cs}
            mean_obs = float(np.mean(list(obs.values())))
            # null A: joint whole-run label permutation
            Xs = [cells[c][0] for c in cs]
            Z = np.vstack([B] + Xs)
            sizes = [len(B)] + [len(x) for x in Xs]
            cut = np.cumsum([0] + sizes)
            nullA = np.empty(a.perms)
            for j in range(a.perms):
                Zp = Z[rng.permutation(len(Z))]
                bm = Zp[:sizes[0]].mean(0)
                nullA[j] = np.mean([slope(Zp[cut[k + 1]:cut[k + 2]].mean(0) - bm, ds[c]) for k, c in enumerate(cs)])
            pA = A.phipson(int((np.abs(nullA) >= abs(mean_obs) - 1e-12).sum()), a.perms)
            # null B: random position shifts for the observed deltas
            deltas = {c: cells[c][0].mean(0) - B.mean(0) for c in cs}
            nullB = np.empty(a.perms)
            for j in range(a.perms):
                nullB[j] = np.mean([slope(deltas[c], np.argsort(rng.permutation(len(ids))) - np.arange(len(ids), dtype=float))
                                    for c in cs])
            pB = A.phipson(int((np.abs(nullB) >= abs(mean_obs) - 1e-12).sum()), a.perms)
            r["F2"] = {"cells": cs, "slope_per_cell": obs, "mean_slope": mean_obs,
                       "points_per_10_positions": 10 * mean_obs, "p_label_perm": pA, "p_position_perm": pB}
        res[m] = r
    ms = [m for m in models if res[m]["F2"]]
    for key in ("p_label_perm", "p_position_perm"):
        for m, p in zip(ms, A.holm_adjusted([res[m]["F2"][key] for m in ms])):
            res[m]["F2"][key + "_holm"] = float(p)
    n_rep = sum(res[m].get("F1_replicates", False) for m in models)
    out = {"models": res, "F1_models_replicating": n_rep, "F1_headline": n_rep >= 3,
           "note": "Exploratory (deviation 6); added after the Condition A results were seen."}
    json.dump(A.jsonable(out), open(os.path.join(a.out, "followup.json"), "w"), indent=1)
    L = ["# Checklist-order follow-up (EXPLORATORY, deviation 6)", "",
         f"F1: order effect replicates (>= 2 of 3 shuffles Holm-significant) in {n_rep} of {len(models)} models -> "
         f"{'checklist order reliably moves scores' if out['F1_headline'] else 'not shown to replicate in >= 3 models'}.", "",
         "| model | cell | n | omnibus p | Holm p | excess | sig. vectors | perm p95 | real edits with smaller excess |",
         "|---|---|---|---|---|---|---|---|---|"]
    for m in models:
        for c, x in res[m]["F1"].items():
            L.append(f"| {m} | {c} | {x['n']} | {x['p_omni']:.4f} | {x['p_holm']:.4f} | {x['excess']:.2f} | {x['count']} | "
                     f"{x['count_perm_p95']:.1f} | {x['real_edits_with_smaller_excess']} |")
    L += ["", "F2: slope of score change on position shift (negative = moved later scores lower).", "",
          "| model | slope per cell | mean slope | points per 10 positions | p (label perm) | Holm | p (position perm) | Holm |",
          "|---|---|---|---|---|---|---|---|"]
    for m in ms:
        f = res[m]["F2"]
        L.append(f"| {m} | {', '.join(f'{c}:{s:+.4f}' for c, s in f['slope_per_cell'].items())} | {f['mean_slope']:+.4f} | "
                 f"{f['points_per_10_positions']:+.2f} | {f['p_label_perm']:.4f} | {f['p_label_perm_holm']:.4f} | "
                 f"{f['p_position_perm']:.4f} | {f['p_position_perm_holm']:.4f} |")
    open(os.path.join(a.out, "followup.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
