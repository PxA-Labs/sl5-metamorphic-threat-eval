"""Plan §7.1 base-rate check: drop expected deltas that cannot move far enough in ANY model.

U dropped if the base-rate mean >= 2.5 in any model; D dropped if the mean <= 0.5 in any model.
Uses only the discarded `baserate` cell. Writes prereg/baserate_drops.json.
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    means = {}
    for p in glob.glob(os.path.join(ROOT, "runs/raw/*/t0.7/baserate/*.json")):
        r = json.load(open(p))
        if r["status"] == "ok":
            means.setdefault(r["model_name"], []).append(r["scores"])
    means = {m: {v: sum(s[v] for s in runs) / len(runs) for v in runs[0]} for m, runs in means.items()}
    n_runs = {m: len(glob.glob(os.path.join(ROOT, f"runs/raw/{m}/t0.7/baserate/*.json"))) for m in means}
    r1 = json.load(open(os.path.join(ROOT, "prereg/rater1_table.json")))["edits"]
    drops, kept = [], 0
    for e, d in r1.items():
        if not e.startswith("E"):
            continue
        for v, code in d["cells"].items():
            bad = [m for m in means if (code == "U" and means[m][v] >= 2.5) or (code == "D" and means[m][v] <= 0.5)]
            if bad:
                drops.append({"edit": e, "vector": v, "code": code, "saturated_in": bad,
                              "base_means": {m: round(means[m][v], 2) for m in means}})
            elif code in "UD":
                kept += 1
    out = {"runs_per_model": n_runs, "dropped": drops, "kept_directional": kept,
           "base_means": {m: {v: round(x, 2) for v, x in mv.items()} for m, mv in means.items()}}
    json.dump(out, open(os.path.join(ROOT, "prereg/baserate_drops.json"), "w"), indent=1)
    print(f"runs per model: {n_runs}\nkept {kept} directional deltas, dropped {len(drops)}:")
    for d in drops:
        print(f"  {d['edit']} {d['vector']} {d['code']}  saturated in {d['saturated_in']}  means {d['base_means']}")


if __name__ == "__main__":
    main()
