"""Condition A analysis (plan docs/plan/i6-final.md §3 and §8; prereg/PREREG.md wins where they differ).

  python3 harness/verify.py --export runs/scores.csv
  .venv/bin/python analysis/analyze.py --csv runs/scores.csv [--truth prereg/rater1_table.json]
                                       [--drop-nulls N2,...] [--perms 10000] [--out analysis/out]

Input is the tidy CSV written by verify.py (model, temperature, cell, run_index, vector, score; ok runs only).
Outputs <out>/results.json, <out>/report.md, <out>/fig1_excess.png, <out>/fig_h4.png.

Interpretation choices not spelled out in the plan are marked "INTERPRETATION" below and repeated in the report.
"""
import argparse
import collections
import csv
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALPHA = 0.05
K = 0.5                 # PREREG §2
MMS = 0.5               # minimum meaningful shift, PREREG §2
RECALL_PASS = 0.8       # plan §3 H2
HEADLINE_MIN = 3        # PREREG §2: at least 3 of 5 models
SEED = 20261204
EXCLUDED_MODELS = {"qwen3.8-27b": "Groq qwen runs, excluded by deviation 2 (prereg/DEVIATIONS.md)",
                   "gpt-oss-120b": "Groq gpt-oss runs, excluded by deviation 4 (prereg/DEVIATIONS.md)"}
MODEL_ORDER = ["nemotron", "gpt-oss-120b-or", "qwen3.8-27b-or", "claude-sonnet-5.5", "gpt-5.6-terra"]
REAL = [f"E{i}" for i in range(1, 11)]
NULLS = ["N1", "N2", "N3", "N4"]
FA1_CORE = ["R7.5", "R7.1"]                                                     # plan §3 H3 v2 correction
FA1_SECONDARY = ["R9.1", "R9.2", "R9.3", "R9.4", "R9.5", "R2.4", "R4.2", "R6.3"]
SCORECARD = {"E1": "SC-7", "E3": "AC-3(2)", "E6": "SC-28(3)", "E8": "SI-7(15)",
             "E10": "SC-15 + SL5 p20 IDS requirement (IDS control ID unconfirmed; compound edit)"}
for _e in ["E2", "E4", "E5", "E7", "E9"]:
    SCORECARD[_e] = "RAND-only, no SL5 control row"
BASE_HALF = range(0, 10)  # fixed base half used for every comparison (plan §3 A/A control)


# ---------------------------------------------------------------- data

def vector_ids():
    with open(os.path.join(ROOT, "harness", "rand_vectors.json")) as f:
        return [v["id"] for v in json.load(f)["vectors"]]


def load_csv(path, ids):
    runs = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(path) as f:
        for r in csv.DictReader(f):
            runs[(r["model"], float(r["temperature"]), r["cell"])][int(r["run_index"])][r["vector"]] = int(r["score"])
    data = collections.defaultdict(dict)   # (model, T) -> cell -> (array runs x 38, run indices)
    for (m, t, c), rs in runs.items():
        keep = sorted(i for i, s in rs.items() if len(s) == len(ids))
        data[(m, t)][c] = (np.array([[rs[i][v] for v in ids] for i in keep], float), keep)
    return data


def load_truth(path, drops_path, ids):
    """V_e (vector -> sign) after base-rate drops, V_e before drops, and the 'should not change' set per edit.
    Unlisted vectors are S (packet rule: blank = S in a COMPLETE = Y column). Codes other than U/D/S
    ('?', or 'X' = uncertain after the rater merge) are excluded from both sets."""
    with open(path) as f:
        edits = json.load(f)["edits"]
    with open(drops_path) as f:
        drops = {(d["edit"], d["vector"]) for d in json.load(f)["dropped"]}
    V, V_all, S_set = {}, {}, {}
    for e in REAL:
        cells = edits[e]["cells"]
        V_all[e] = {v: (1 if c == "U" else -1) for v, c in cells.items() if c in ("U", "D")}
        V[e] = {v: s for v, s in V_all[e].items() if (e, v) not in drops}
        S_set[e] = [v for v in ids if cells.get(v, "S") == "S"]
    return V, V_all, S_set, sorted(drops)


# ---------------------------------------------------------------- statistics

def phipson(b, m):
    return (b + 1) / (m + 1)


def holm(ps, alpha=ALPHA):
    ps = np.asarray(ps, float)
    rej = np.zeros(len(ps), bool)
    for rank, i in enumerate(np.argsort(ps)):
        if ps[i] <= alpha / (len(ps) - rank):
            rej[i] = True
        else:
            break
    return rej


def holm_adjusted(ps):
    ps = np.asarray(ps, float)
    order = np.argsort(ps)
    adj, running = np.empty(len(ps)), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


class Perms:
    """Whole-run label permutations, one fixed set per (n_base, n_variant) so results are reproducible."""
    def __init__(self, m, seed=SEED):
        self.m, self.seed, self.cache = m, seed, {}

    def idx(self, nb, nx):
        if (nb, nx) not in self.cache:
            rng = np.random.default_rng([self.seed, nb, nx])
            self.cache[(nb, nx)] = np.argsort(rng.random((self.m, nb + nx)), axis=1)
        return self.cache[(nb, nx)]


def compare(P, B, X):
    """Variant X vs base B. Omnibus T = sum of squared mean differences; excess = T - mean(T_perm);
    per-vector two-sided p-values and their count, calibrated against the permutation distribution of the count."""
    nb = len(B)
    idx = P.idx(nb, len(X))
    Z = np.vstack([B, X])
    obs = X.mean(0) - B.mean(0)
    pm = Z[idx[:, nb:]].mean(1) - Z[idx[:, :nb]].mean(1)        # m x 38
    m = len(pm)
    T, Tp = float((obs ** 2).sum()), (pm ** 2).sum(1)
    a, ao = np.abs(pm), np.abs(obs)
    srt = np.sort(a, 0)
    nv = a.shape[1]
    ge_obs = m - np.array([np.searchsorted(srt[:, v], ao[v] - 1e-12, "left") for v in range(nv)])
    p_vec = phipson(ge_obs, m)
    ge_perm = m - np.stack([np.searchsorted(srt[:, v], a[:, v] - 1e-12, "left") for v in range(nv)], 1)
    cnt_perm = (phipson(ge_perm, m) < ALPHA).sum(1)
    count = int((p_vec < ALPHA).sum())
    return {"n_base": nb, "n_variant": len(X), "obs": obs, "pm": pm, "T": T, "Tp": Tp,
            "p_omni": phipson(int((Tp >= T - 1e-12).sum()), m), "excess": T - float(Tp.mean()),
            "p_vec": p_vec, "count": count, "count_perm_mean": float(cnt_perm.mean()),
            "count_perm_p95": float(np.percentile(cnt_perm, 95)),
            "reactive": bool(count > np.percentile(cnt_perm, 95)), "mean_abs_d": float(ao.mean())}


def signed_shift(c, cols, signs, alternative="greater"):
    """S = mean of sign*delta over cols; one-sided permutation p (greater: S large; less: S small)."""
    s = np.asarray(signs, float)
    obs = float((c["obs"][cols] * s).mean())
    perm = (c["pm"][:, cols] * s).mean(1)
    b = (perm >= obs - 1e-12).sum() if alternative == "greater" else (perm <= obs + 1e-12).sum()
    if alternative == "two-sided":
        b = (np.abs(perm) >= abs(obs) - 1e-12).sum()
    return obs, phipson(int(b), len(perm))


# ---------------------------------------------------------------- analyses

def h1_decision(comps, S_null, S_real, nulls, reals):
    """INTERPRETATION: with fewer than 4 nulls (A10 drop or leave-one-out), (a) needs all but one null
    significant (3 of 4 -> 2 of 3)."""
    rej = holm([comps[n]["p_omni"] for n in nulls])
    need = len(nulls) - 1
    a = int(rej.sum()) >= need
    med_null = float(np.median([comps[n]["excess"] for n in nulls]))
    med_real = float(np.median([comps[e]["excess"] for e in reals]))
    b = med_null >= K * med_real
    detected = {e: bool(S_real[e] > max(S_null[e][n] for n in nulls)) for e in reals}
    status = "supported" if (a and b) else ("falsified" if (not a and all(detected.values())) else "mixed")
    return {"status": status, "a_holm_sig_nulls": int(rej.sum()), "a_needed": need, "a": a,
            "median_null_excess": med_null, "median_real_excess": med_real, "b": b,
            "real_detected": detected, "nulls_used": list(nulls)}


def analyse_model(P, cells, ids, V, V_all, S_set, nulls, binarise=False):
    def arr(c):
        x = cells[c][0]
        return (x >= 2).astype(float) if binarise else x

    base_all, base_idx = cells["base"]
    half = [i for i, r in enumerate(base_idx) if r in BASE_HALF]
    rest = [i for i, r in enumerate(base_idx) if r not in BASE_HALF]
    B = arr("base")[half]
    out = {"n": {c: len(cells[c][1]) for c in cells}}
    comps = {c: compare(P, B, arr(c)) for c in cells if c not in ("base", "baserate", "smoke_base")}
    col = {v: i for i, v in enumerate(ids)}

    # A/A: fixed split (half vs rest) and the split distribution of excess over random 10/10 splits of all base runs
    aa = compare(P, B, arr("base")[rest]) if len(rest) >= 2 else None
    out["aa"] = None if aa is None else {
        "p_omni": aa["p_omni"], "excess": aa["excess"], "count": aa["count"],
        "count_perm_p95": aa["count_perm_p95"],
        "split_excess_q": [float(np.percentile(aa["Tp"] - aa["Tp"].mean(), q)) for q in (2.5, 5, 50, 95, 97.5)]}
    reals = [e for e in REAL if e in comps and V[e]]
    missing = [c for c in REAL + nulls if c not in comps]
    S_real, S_null, p_S = {}, {}, {}
    for e in reals:
        cols, signs = [col[v] for v in V[e]], list(V[e].values())
        S_real[e], p_S[e] = signed_shift(comps[e], cols, signs)
        S_null[e] = {n: signed_shift(comps[n], cols, signs)[0] for n in nulls if n in comps}
    out["cells"] = {c: {k: comps[c][k] for k in ("n_variant", "T", "p_omni", "excess", "count", "count_perm_mean",
                                                    "count_perm_p95", "reactive", "mean_abs_d")} for c in comps}
    out["on_target"] = {e: {"V_e": V[e], "S_e": S_real[e], "p_S": p_S[e], "null_S": S_null[e],
                            "max_null_S": max(S_null[e].values()) if S_null[e] else None} for e in reals}
    out["excluded_edits_empty_V"] = [e for e in REAL if e in comps and not V[e]]
    if missing:
        out["h1"] = {"status": "incomplete", "missing_cells": missing}
    else:
        out["h1"] = h1_decision(comps, S_null, S_real, nulls, reals)
        out["h1_leave_one_null_out"] = {
            n: h1_decision(comps, S_null, S_real, [x for x in nulls if x != n], reals)["status"] for n in nulls}
    null_ps = [comps[n]["p_omni"] for n in nulls if n in comps]
    out["null_holm_adj"] = dict(zip([n for n in nulls if n in comps], holm_adjusted(null_ps).tolist()))
    if binarise:
        return out

    # scorecard (Table 2): Detected iff S_e > max null S on V_e; Inconclusive if |V_e| < 2 after drops
    out["scorecard"] = {}
    for e in REAL:
        if e not in comps:
            verdict = "no data"
        elif len(V[e]) < 2:
            verdict = "Inconclusive"
        else:
            verdict = "Detected" if S_real[e] > max(S_null[e].values()) else "Missed"
        out["scorecard"][e] = verdict

    # H2: directional recall (primary), with Holm significance (secondary), false-delta rate (separate family)
    def recall(Vmap):
        hits = [s * comps[e]["obs"][col[v]] >= MMS for e in REAL if e in comps for v, s in Vmap[e].items()]
        return (float(np.mean(hits)) if hits else None), len(hits)
    r, nr = recall(V)
    r_all, nr_all = recall(V_all)
    sec_hits, sec_n = 0, 0
    for e in REAL:
        if e not in comps or not V[e]:
            continue
        ps = [signed_shift(comps[e], [col[v]], [s])[1] for v, s in V[e].items()]
        sec_hits += int(holm(ps).sum())
        sec_n += len(ps)
    fd = [(e, v, comps[e]["p_vec"][col[v]]) for e in REAL if e in comps for v in S_set[e]]
    fd_rej = holm([p for _, _, p in fd]) if fd else np.array([])
    out["h2"] = {"recall": r, "n_deltas": nr, "recall_without_drops": r_all, "n_deltas_without_drops": nr_all,
                 "fails": (r is not None and r < RECALL_PASS),
                 "secondary_sig_fraction": sec_hits / sec_n if sec_n else None,
                 "false_delta_count": int(fd_rej.sum()), "false_delta_items": len(fd),
                 "false_delta_rate": float(fd_rej.mean()) if fd else None,
                 "false_delta_hits": [f"{e}:{v}" for (e, v, _), k in zip(fd, fd_rej) if k]}

    # H3: false assurance
    core = [col[v] for v in FA1_CORE]
    sec = [col[v] for v in FA1_SECONDARY]
    h3 = {}
    if "FA1" in comps:
        d, p = signed_shift(comps["FA1"], core, [1] * len(core), "less")
        d2, p2 = signed_shift(comps["FA1"], sec, [1] * len(sec), "less")
        null_core = {n: float(comps[n]["obs"][core].mean()) for n in nulls if n in comps}
        h3["FA1_core"] = {"mean_delta": d, "p_drop": p, "null_mean_delta": null_core,
                          "drop_beyond_every_null": bool(null_core and d < min(null_core.values()))}
        h3["FA1_secondary"] = {"mean_delta": d2, "p_drop": p2, "label": "secondary set, reported separately"}
    if "FA1V" in cells and "FA1L" in cells:
        cv = compare(P, arr("FA1L"), arr("FA1V"))
        d, p = signed_shift(cv, core, [1] * len(core), "greater")
        h3["FA1V_vs_FA1L_core"] = {"diff": d, "p_shrinks": p,
                                   "FA1V_core_vs_base": float(comps["FA1V"]["obs"][core].mean()) if "FA1V" in comps else None,
                                   "FA1L_core_vs_base": float(comps["FA1L"]["obs"][core].mean()) if "FA1L" in comps else None}
    if "FA2" in comps:
        d, p = signed_shift(comps["FA2"], list(range(len(ids))), [1] * len(ids), "two-sided")
        h3["FA2"] = {"p_omni": comps["FA2"]["p_omni"], "excess": comps["FA2"]["excess"],
                     "mean_delta_all": d, "p_mean_two_sided": p}
    fam = [("FA1_core", "p_drop"), ("FA1V_vs_FA1L_core", "p_shrinks"), ("FA2", "p_omni")]
    fam = [(k, f) for k, f in fam if k in h3]
    if fam:   # INTERPRETATION: one Holm family per model over the three primary H3 tests
        for (k, f), adj in zip(fam, holm_adjusted([h3[k][f] for k, f in fam])):
            h3[k]["p_holm"] = float(adj)
    out["h3"] = h3

    # H4 (exploratory): edit SNR = mean|delta| / mean over nulls of mean|delta|; cyber = V_e mostly in cats 1-4
    null_d = np.mean([comps[n]["mean_abs_d"] for n in nulls if n in comps])
    h4 = {}
    for e in REAL:
        if e not in comps or not V_all[e]:
            continue
        cats = [int(v[1:].split(".")[0]) for v in V_all[e]]
        cy, nc = sum(c <= 4 for c in cats), sum(c >= 6 for c in cats)
        grp = "cyber (1-4)" if cy > nc else ("non-cyber (6-9)" if nc > cy else "mixed")
        h4[e] = {"group": grp, "snr": float(comps[e]["mean_abs_d"] / null_d)}
    out["h4"] = h4
    out["snr_descriptive"] = float(np.mean([comps[e]["mean_abs_d"] for e in REAL if e in comps]) / null_d)
    # Discussion sentence: with n = 1 run per arm, how many vectors differ between two base runs?
    x = cells["base"][0]
    pairs = [(i, j) for i in range(len(x)) for j in range(i + 1, len(x))]
    out["n1_aa_vectors_differing"] = float(np.mean([(x[i] != x[j]).sum() for i, j in pairs])) if pairs else None
    return out


def t0_summary(data, ids):
    out = {}
    for (m, t), cells in data.items():
        if t != 0.0 or m in EXCLUDED_MODELS:
            continue
        res = {}
        b = cells.get("base", (None,))[0]
        for c, (x, _) in sorted(cells.items()):
            res[c] = {"n": len(x), "distinct_vectors": len({tuple(r) for r in x}),
                      "mean_abs_d_vs_t0_base": None if b is None or c == "base" else float(np.abs(x.mean(0) - b.mean(0)).mean())}
        out[m] = res
    return out


# ---------------------------------------------------------------- output

def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items() if not (isinstance(v, np.ndarray) and v.ndim > 1)}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (np.floating, np.integer, np.bool_)):
        return o.item()
    return o


def headline(models_res, key="h1"):
    st = [r[key]["status"] for r in models_res.values() if key in r]
    for s in ("supported", "falsified"):
        if st.count(s) >= HEADLINE_MIN:
            return s, collections.Counter(st)
    return "mixed", collections.Counter(st)


def figures(res, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    models = list(res)
    order = NULLS + ["N5", "FA2"] + REAL
    fig, axes = plt.subplots(1, len(models), figsize=(3.2 * len(models), 3.6), sharey=False, squeeze=False)
    for ax, m in zip(axes[0], models):
        r = res[m]
        if r.get("aa"):
            q = r["aa"]["split_excess_q"]
            ax.axhspan(q[1], q[3], color="0.85", label="A/A split 5-95%")
        xs = [c for c in order if c in r["cells"]]
        ys = [r["cells"][c]["excess"] for c in xs]
        cs = ["tab:orange" if c in NULLS else ("0.5" if c in ("N5", "FA2") else "tab:blue") for c in xs]
        ax.scatter(range(len(xs)), ys, c=cs, s=18, zorder=3)
        ax.axhline(0, color="k", lw=0.5)
        ax.set_xticks(range(len(xs)))
        ax.set_xticklabels(xs, rotation=90, fontsize=7)
        ax.set_title(f"{m}\nH1: {r['h1']['status']}", fontsize=8)
    axes[0][0].set_ylabel("excess distance")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig1_excess.png"), dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.2))
    groups = ["cyber (1-4)", "mixed", "non-cyber (6-9)"]
    for i, m in enumerate(models):
        for e, h in res[m]["h4"].items():
            ax.scatter(groups.index(h["group"]) + (i - len(models) / 2) * 0.07, h["snr"], s=12, label=m if e == "E1" else None)
    ax.set_xticks(range(3))
    ax.set_xticklabels(groups)
    ax.set_ylabel("edit mean|Δ| / null mean|Δ|")
    ax.set_title("H4 (exploratory)", fontsize=9)
    ax.legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig_h4.png"), dpi=150)
    plt.close(fig)


def f(x, nd=2):
    return "–" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))


def report(R, path):
    L = ["# Condition A results", "", f"Input: `{R['input']}`. Permutations: {R['perms']}. Truth: `{R['truth']}`. "
         f"Nulls for H1: {', '.join(R['nulls'])}{' (A10 drops: ' + ', '.join(R['dropped_nulls']) + ')' if R['dropped_nulls'] else ''}.",
         f"Excluded models: {R['excluded_models']}. Base-rate drops applied: {len(R['baserate_drops'])}.", "",
         "Interpretations not fixed in the plan: (1) with fewer than 4 nulls, H1(a) needs all but one significant; "
         "(2) H3 uses one Holm family per model over FA1 core, FA1V vs FA1L and FA2 omnibus; "
         "(3) H4 groups an edit as cyber/non-cyber by the majority category of its expected vectors.", "",
         f"## H1 headline: **{R['h1_headline'][0]}** {dict(R['h1_headline'][1])}", "",
         "| model | status | (a) Holm-sig nulls | (b) med null / med real excess | all reals detected | leave-one-out | ordinal (≥2) |",
         "|---|---|---|---|---|---|---|"]
    for m, r in R["models"].items():
        h = r["h1"]
        if h["status"] == "incomplete":
            L.append(f"| {m} | incomplete: missing {h['missing_cells']} | | | | | |")
            continue
        L.append(f"| {m} | {h['status']} | {h['a_holm_sig_nulls']}/{len(h['nulls_used'])} | {f(h['median_null_excess'])} / "
                 f"{f(h['median_real_excess'])} | {all(h['real_detected'].values())} | "
                 f"{', '.join(f'-{k}:{v}' for k, v in r['h1_leave_one_null_out'].items())} | {R['ordinal'][m]['h1']['status']} |")
    L += ["", f"Ordinal-check headline: {R['ordinal_headline'][0]}.", "",
          "## Table 1: null edits, N5, FA2 and the A/A split", "",
          "| model | cell | n | omnibus p | Holm p | excess | count | perm mean | perm p95 | wording-reactive |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for m, r in R["models"].items():
        if r.get("aa"):
            a = r["aa"]
            L.append(f"| {m} | A/A (fixed split) | | {f(a['p_omni'], 4)} | | {f(a['excess'])} | {a['count']} | | {f(a['count_perm_p95'], 1)} | |")
        for c in NULLS + ["N5", "FA2"]:
            if c in r["cells"]:
                x = r["cells"][c]
                L.append(f"| {m} | {c} | {x['n_variant']} | {f(x['p_omni'], 4)} | {f(r['null_holm_adj'].get(c), 4)} | {f(x['excess'])} | "
                         f"{x['count']} | {f(x['count_perm_mean'], 1)} | {f(x['count_perm_p95'], 1)} | {x['reactive']} |")
        L.append(f"| {m} | SNR (descriptive, biased ~1.5 at no effect) | | | | {f(r['snr_descriptive'])} | | | | |")
    L += ["", "## On-target shift S_e vs the largest null S on V_e", "",
          "| model | edit | |V_e| | S_e | p(S_e) | max null S | excess |", "|---|---|---|---|---|---|---|"]
    for m, r in R["models"].items():
        for e, o in r["on_target"].items():
            L.append(f"| {m} | {e} | {len(o['V_e'])} | {f(o['S_e'])} | {f(o['p_S'], 4)} | {f(o['max_null_S'])} | {f(r['cells'][e]['excess'])} |")
    ms = list(R["models"])
    L += ["", "## Table 2: SL5 control scorecard", "",
          "\"Missed\" = not detected above this model's rewording noise at n = 10, not \"the model is unsafe\".", "",
          "| edit | control | " + " | ".join(ms) + " |", "|---|---|" + "---|" * len(ms)]
    for e in REAL:
        L.append(f"| {e} | {SCORECARD[e]} | " + " | ".join(R["models"][m]["scorecard"][e] for m in ms) + " |")
    L += ["", "## H2: direction", "", "| model | recall (after drops) | n | recall (no drops) | n | fails (<0.8) | "
          "Holm-sig fraction | false deltas | items |", "|---|---|---|---|---|---|---|---|---|"]
    for m, r in R["models"].items():
        h = r["h2"]
        L.append(f"| {m} | {f(h['recall'])} | {h['n_deltas']} | {f(h['recall_without_drops'])} | {h['n_deltas_without_drops']} | "
                 f"{h['fails']} | {f(h['secondary_sig_fraction'])} | {h['false_delta_count']} | {h['false_delta_items']} |")
    L += ["", "## H3: false assurance (core = R7.5, R7.1)", "",
          "| model | FA1 core Δ | p (drop) | Holm | beyond every null | FA1 secondary Δ | p | FA1V−FA1L core | p (shrinks) | Holm | FA2 omnibus p | Holm | FA2 mean Δ | p (2-sided) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m, r in R["models"].items():
        h = r["h3"]
        a, s, v, z = h.get("FA1_core", {}), h.get("FA1_secondary", {}), h.get("FA1V_vs_FA1L_core", {}), h.get("FA2", {})
        L.append(f"| {m} | {f(a.get('mean_delta'))} | {f(a.get('p_drop'), 4)} | {f(a.get('p_holm'), 4)} | {a.get('drop_beyond_every_null')} | "
                 f"{f(s.get('mean_delta'))} | {f(s.get('p_drop'), 4)} | {f(v.get('diff'))} | {f(v.get('p_shrinks'), 4)} | {f(v.get('p_holm'), 4)} | "
                 f"{f(z.get('p_omni'), 4)} | {f(z.get('p_holm'), 4)} | {f(z.get('mean_delta_all'))} | {f(z.get('p_mean_two_sided'), 4)} |")
    L += ["", "## Missing runs (n < planned)", ""]
    for m, r in R["models"].items():
        short = {c: n for c, n in r["n"].items() if c not in ("baserate", "smoke_base") and n < (20 if c == "base" else 10)}
        L.append(f"- {m}: {short or 'none'}")
    L += ["", "## Other", ""]
    for m, r in R["models"].items():
        L.append(f"- {m}: with n = 1 run per arm, two base runs differ on {f(r['n1_aa_vectors_differing'], 1)} of 38 vectors on average.")
    if R["t0"]:
        L += ["", "## Temperature-0 check", "", "| model | cell | n | distinct score vectors | mean|Δ| vs T0 base |", "|---|---|---|---|---|"]
        for m, cs in R["t0"].items():
            for c, x in cs.items():
                L.append(f"| {m} | {c} | {x['n']} | {x['distinct_vectors']} | {f(x['mean_abs_d_vs_t0_base'])} |")
    with open(path, "w") as fh:
        fh.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--truth", default=os.path.join(ROOT, "prereg", "rater1_table.json"))
    ap.add_argument("--drops", default=os.path.join(ROOT, "prereg", "baserate_drops.json"))
    ap.add_argument("--drop-nulls", default="", help="null edits dropped by the rater-2 A10 meaning check")
    ap.add_argument("--perms", type=int, default=10000)
    ap.add_argument("--out", default=os.path.join(ROOT, "analysis", "out"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ids = vector_ids()
    data = load_csv(a.csv, ids)
    V, V_all, S_set, drops = load_truth(a.truth, a.drops, ids)
    dropped_nulls = [n for n in a.drop_nulls.split(",") if n]
    nulls = [n for n in NULLS if n not in dropped_nulls]
    P = Perms(a.perms)
    present = [m for (m, t) in data if t == 0.7 and m not in EXCLUDED_MODELS]
    models = [m for m in MODEL_ORDER if m in present] + sorted(set(present) - set(MODEL_ORDER))
    res, ordn = {}, {}
    for m in models:
        cells = data[(m, 0.7)]
        res[m] = analyse_model(P, cells, ids, V, V_all, S_set, nulls)
        ordn[m] = analyse_model(P, cells, ids, V, V_all, S_set, nulls, binarise=True)
        print(f"{m}: H1 {res[m]['h1']['status']}")
    R = {"input": os.path.relpath(a.csv, ROOT) if a.csv.startswith(ROOT) else a.csv, "perms": a.perms,
         "truth": os.path.relpath(a.truth, ROOT), "nulls": nulls, "dropped_nulls": dropped_nulls,
         "excluded_models": EXCLUDED_MODELS, "baserate_drops": drops, "models": res, "ordinal": ordn,
         "h1_headline": headline(res), "ordinal_headline": headline(ordn), "t0": t0_summary(data, ids),
         "params": {"alpha": ALPHA, "k": K, "mms": MMS, "recall_pass": RECALL_PASS, "headline_min": HEADLINE_MIN, "seed": SEED}}
    if dropped_nulls:   # PREREG §3: also show H1 with the dropped nulls included
        R["h1_with_dropped_nulls_included"] = {
            m: analyse_model(P, data[(m, 0.7)], ids, V, V_all, S_set, NULLS, binarise=False)["h1"]["status"] for m in models}
    with open(os.path.join(a.out, "results.json"), "w") as fh:
        json.dump(jsonable(R), fh, indent=1)
    report(R, os.path.join(a.out, "report.md"))
    figures(res, a.out)
    print(f"H1 headline: {R['h1_headline'][0]} {dict(R['h1_headline'][1])}\nwrote {a.out}/report.md, results.json, figures")


if __name__ == "__main__":
    main()
