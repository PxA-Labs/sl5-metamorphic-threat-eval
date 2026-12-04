"""Fake scores CSV in the verify.py export format, for testing analyze.py without touching real data.

  .venv/bin/python analysis/mock_data.py --scenario clean   --out <path>   # expect H1 falsified
  .venv/bin/python analysis/mock_data.py --scenario wording --out <path>   # expect H1 supported

Generative model as in sim/simulate.py: score = clip(round(mu_v + u_run + eps), 0, 3).
clean:   real edits move their rater-1 vectors by 1.0 in the expected direction; nulls have no effect;
         FA1 drops the core vectors by 0.8, FA1V by 0.3, FA1L by 0.8.
wording: nulls add a fixed per-vector effect w_v ~ N(0, 0.6); real edits move only 0.3.
Also writes rows for the excluded Groq qwen model, 2 missing FA1V runs for nemotron, and T = 0 rows.
"""
import argparse
import csv
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS = ["nemotron", "gpt-oss-120b-or", "qwen3.8-27b-or", "claude-sonnet-5.5", "gpt-5.6-terra", "qwen3.8-27b", "gpt-oss-120b"]
CELLS = ["base"] + [f"E{i}" for i in range(1, 11)] + ["FA1", "FA1V", "FA1L", "FA2", "N1", "N2", "N3", "N4", "N5"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenario", choices=["clean", "wording"], required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    ids = [v["id"] for v in json.load(open(os.path.join(ROOT, "harness", "rand_vectors.json")))["vectors"]]
    col = {v: i for i, v in enumerate(ids)}
    edits = json.load(open(os.path.join(ROOT, "prereg", "rater1_table.json")))["edits"]
    real_d, omega = (1.0, 0.0) if a.scenario == "clean" else (0.3, 0.6)
    core = [col["R7.5"], col["R7.1"]]
    rows = []
    for m in MODELS:
        mu = rng.uniform(0.6, 2.4, len(ids))
        for t, cells, nrun in ((0.7, CELLS, None), (0.0, ["base", "N1", "N2", "N3", "N4"], 3)):
            if t == 0.0 and m not in ("nemotron", "gpt-oss-120b-or", "qwen3.8-27b-or"):
                continue
            sigma, tau = (0.5, 0.3) if t else (0.15, 0.0)
            for c in cells:
                shift = np.zeros(len(ids))
                if c.startswith("E"):
                    for v, code in edits[c]["cells"].items():
                        shift[col[v]] = real_d * (1 if code == "U" else -1 if code == "D" else 0)
                elif c in ("N1", "N2", "N3", "N4"):
                    shift = rng.normal(0, omega, len(ids)) if omega else shift
                elif c in ("FA1", "FA1L", "FA1V"):
                    shift[core] = -0.3 if c == "FA1V" else -0.8
                n = nrun or (20 if c == "base" else 10)
                if m in ("qwen3.8-27b", "gpt-oss-120b"):
                    n = 2
                x = np.clip(np.rint(mu + shift + rng.normal(0, tau, (n, 1)) + rng.normal(0, sigma, (n, len(ids)))), 0, 3)
                for r in range(n):
                    if m == "nemotron" and c == "FA1V" and r in (3, 7) and t:
                        continue
                    rows += [[m, t, c, r, v, int(x[r, col[v]])] for v in ids]
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "temperature", "cell", "run_index", "vector", "score"])
        w.writerows(rows)
    print(f"wrote {a.out}: {len(rows)} rows, scenario {a.scenario}")


if __name__ == "__main__":
    main()
