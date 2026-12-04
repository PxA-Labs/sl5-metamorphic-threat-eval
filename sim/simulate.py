"""Synthetic power / calibration simulation (plan §8 step 0; red-team stats-redteam.md §4).

Generative model per run r, vector v:  score = clip(round(mu_v + u_r + eps_rv), 0, 3)
  u_r ~ N(0, tau^2) shared across vectors in a run; eps ~ N(0, sigma^2).
Null edits add a fixed wording effect w_v ~ N(0, omega^2) to every vector.
Real edits add +delta on 4 expected vectors (signs all +; clipping at 3 is part of the model).
mu_v = per-vector mean over the 5 models in the smoke test (realistic ceiling/floor structure).

Outputs sim/results.json and sim/summary.md. Run with the analysis venv:
  .venv/bin/python sim/simulate.py [--reps 200] [--perms 500]
"""
import argparse
import glob
import itertools
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "sim")
ALPHA = 0.05
N_VEC = 38
DELTAS = (0.5, 1.0, 1.5)
N_NULL = 4
K_GRID = (0.25, 0.5, 0.75, 1.0)
MMS = 0.5  # minimum meaningful shift (starting value, plan §3)


def smoke_mu():
    recs = [json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "runs/raw/*/t0.7/smoke_base/*.json"))]
    ids = sorted(recs[0]["scores"], key=lambda s: tuple(int(x) for x in s[1:].split(".")))
    return np.array([np.mean([r["scores"][i] for r in recs]) for i in ids]), len(recs)


def gen(rng, n, mu, sigma, tau):
    u = rng.normal(0, tau, size=(n, 1)) if tau > 0 else 0
    return np.clip(np.rint(mu + u + rng.normal(0, sigma, size=(n, mu.size))), 0, 3)


def perm_idx(rng, n, m):
    return np.array([rng.permutation(2 * n) for _ in range(m)])


def phipson(b, m):
    return (b + 1) / (m + 1)


def compare(B, X, idx, V=None):
    """Whole-run label permutation. Returns omnibus p, excess, S on V (one-sided +), per-vector count."""
    n = B.shape[0]
    Z = np.vstack([B, X])
    obs = X.mean(0) - B.mean(0)
    pm = Z[idx[:, n:]].mean(1) - Z[idx[:, :n]].mean(1)           # m x 38
    T_obs, T_perm = (obs ** 2).sum(), (pm ** 2).sum(1)
    out = {"p_omni": phipson((T_perm >= T_obs - 1e-12).sum(), len(idx)),
           "excess": T_obs - T_perm.mean(),
           "d": np.abs(obs).mean()}
    pv = phipson((np.abs(pm) >= np.abs(obs) - 1e-12).sum(0), len(idx))
    out["count"] = int((pv < ALPHA).sum())
    if V is not None:
        s_obs, s_perm = obs[V].mean(), pm[:, V].mean(1)
        out["S"] = s_obs
        out["p_S"] = phipson((s_perm >= s_obs - 1e-12).sum(), len(idx))
    return out


def holm(ps, alpha=ALPHA):
    order = np.argsort(ps)
    rej = np.zeros(len(ps), bool)
    for rank, i in enumerate(order):
        if ps[i] <= alpha / (len(ps) - rank):
            rej[i] = True
        else:
            break
    return rej


def one_setting(rng, mu, sigma, tau, n, omega, reps, m):
    idx = perm_idx(rng, n, m)
    acc = {k: [] for k in ["fpr_raw", "null_sig", "aa_count", "null_count", "snr", "h1_a"] +
           [f"omni_pow_{d}" for d in DELTAS] + [f"S_pow_{d}" for d in DELTAS] +
           [f"detected_{d}" for d in DELTAS] + [f"h1_supported_k{k}" for k in K_GRID] + ["h1_falsified"]}
    for _ in range(reps):
        B = gen(rng, n, mu, sigma, tau)
        B2 = gen(rng, n, mu, sigma, tau)  # A/A
        acc["aa_count"].append(compare(B, B2, idx)["count"])
        perm_vecs = rng.permutation(N_VEC)
        Vs = [perm_vecs[4 * i:4 * i + 4] for i in range(len(DELTAS))]
        nulls = []
        for _j in range(N_NULL):
            w = rng.normal(0, omega, N_VEC) if omega > 0 else 0
            X = gen(rng, n, mu + w, sigma, tau)
            nulls.append([compare(B, X, idx, V) for V in Vs])
        reals = []
        for d, V in zip(DELTAS, Vs):
            shift = np.zeros(N_VEC)
            shift[V] = d
            reals.append(compare(B, gen(rng, n, mu + shift, sigma, tau), idx, V))
        p_null = np.array([nl[0]["p_omni"] for nl in nulls])
        rej = holm(p_null)
        acc["fpr_raw"].append(float((p_null < ALPHA).mean()))
        acc["null_sig"].append(rej.mean())
        acc["null_count"].append(np.mean([nl[0]["count"] for nl in nulls]))
        h1a = rej.sum() >= 3
        acc["h1_a"].append(h1a)
        med_null_ex = np.median([nl[0]["excess"] for nl in nulls])
        med_real_ex = np.median([r["excess"] for r in reals])
        for k in K_GRID:
            acc[f"h1_supported_k{k}"].append(bool(h1a and med_null_ex >= k * med_real_ex))
        all_beat = True
        for i, (d, r) in enumerate(zip(DELTAS, reals)):
            acc[f"omni_pow_{d}"].append(r["p_omni"] < ALPHA)
            acc[f"S_pow_{d}"].append(r["p_S"] < ALPHA)
            det = r["S"] > max(nl[i]["S"] for nl in nulls)
            acc[f"detected_{d}"].append(det)
            all_beat &= det
        acc["h1_falsified"].append(bool((not h1a) and all_beat))
        acc["snr"].append(np.mean([r["d"] for r in reals]) / np.mean([nl[0]["d"] for nl in nulls]))
    res = {k: float(np.mean(v)) for k, v in acc.items()}
    res["aa_count_p95"] = float(np.percentile(acc["aa_count"], 95))
    res["null_count_mean"] = res.pop("null_count")
    return res


def h5_power(rng, mu, sigma, tau, n, omega, reps, delta=1.0):
    """TOST power for interaction I = (N1E - N1) - (E - B) on V_e, true interaction 0."""
    eq = []
    for _ in range(reps):
        V = rng.permutation(N_VEC)[:4]
        w = rng.normal(0, omega, N_VEC) if omega > 0 else 0
        shift = np.zeros(N_VEC)
        shift[V] = delta
        cells = [gen(rng, n, mu, sigma, tau), gen(rng, n, mu + w, sigma, tau),
                 gen(rng, n, mu + shift, sigma, tau), gen(rng, n, mu + w + shift, sigma, tau)]
        m = [c[:, V].mean(1) for c in cells]  # per-run V_e means
        I = (m[3].mean() - m[1].mean()) - (m[2].mean() - m[0].mean())
        se = np.sqrt(sum(x.var(ddof=1) for x in m) / n)
        eq.append(abs(I) + 1.645 * se < MMS)
    return float(np.mean(eq))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--perms", type=int, default=500)
    ap.add_argument("--seed", type=int, default=20261204)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    mu, n_models = smoke_mu()
    rows = []
    for sigma, tau, n, omega in itertools.product((0.2, 0.5, 0.8), (0.0, 0.3), (5, 10), (0.0, 0.1, 0.3)):
        r = one_setting(rng, mu, sigma, tau, n, omega, a.reps, a.perms)
        r.update(sigma=sigma, tau=tau, n=n, omega=omega, h5_tost_power=h5_power(rng, mu, sigma, tau, n, omega, a.reps))
        rows.append(r)
        print(f"s={sigma} t={tau} n={n} w={omega}: rawsig={r['fpr_raw']:.3f} holmsig={r['null_sig']:.3f} "
              f"pow(1.0)={r['omni_pow_1.0']:.2f} S(0.5)={r['S_pow_0.5']:.2f} SNR={r['snr']:.2f} "
              f"H1sup(k=.5)={r['h1_supported_k0.5']:.2f} fals={r['h1_falsified']:.2f} "
              f"AA95={r['aa_count_p95']:.0f} H5={r['h5_tost_power']:.2f}", flush=True)
    meta = {"reps": a.reps, "perms": a.perms, "seed": a.seed, "mu_from_smoke_models": n_models,
            "mu": mu.round(3).tolist(), "deltas": DELTAS, "n_null": N_NULL, "k_grid": K_GRID, "mms": MMS}
    json.dump({"meta": meta, "rows": rows}, open(os.path.join(OUT, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
