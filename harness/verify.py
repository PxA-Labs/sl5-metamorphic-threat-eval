"""Integrity checks on cached runs, and export of a tidy scores table.

Checks (plan §5): no cell holds byte-identical responses (cache-key bug guard), every record's
prompt hash matches the current manifest, completeness per (model, cell), retry and failure rates.

  python3 harness/verify.py                 # report
  python3 harness/verify.py --export runs/scores.csv
"""
import argparse
import collections
import csv
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import RAW, load_manifest, load_vectors, sha256
import prompt as P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=None)
    ap.add_argument("--export", default=None)
    a = ap.parse_args()
    man = load_manifest(a.manifest)
    expected = {c: sha256(P.prompt_text(P.build(m["text"], m["checklist"]))) for c, m in man["cells"].items()}
    ids = [v["id"] for v in load_vectors()]

    recs = []
    for p in glob.glob(os.path.join(RAW, "*", "*", "*", "*.json")):
        with open(p) as f:
            recs.append(json.load(f))
    problems = []
    groups = collections.defaultdict(list)
    for r in recs:
        if r["cell"] in expected and r["prompt_sha256"] != expected[r["cell"]]:
            problems.append(f"stale prompt hash: {r['model_name']}/{r['cell']}/r{r['run_index']}")
            continue
        groups[(r["model_name"], r["temperature"], r["cell"])].append(r)

    print(f"{'model':20} {'T':>4} {'cell':12} {'ok':>3} {'inv':>3} {'err':>3} {'retry%':>6} {'dupes':>5}")
    for (m, t, c), rs in sorted(groups.items()):
        st = collections.Counter(r["status"] for r in rs)
        retries = sum(len(r["attempts"]) - 1 for r in rs if r["status"] != "error")
        contents = [r["attempts"][-1].get("content") for r in rs if r["status"] == "ok"]
        dupes = len(contents) - len(set(contents))
        if dupes and t > 0:
            problems.append(f"byte-identical responses in {m}/T{t}/{c}: {dupes}")
        print(f"{m:20} {t:>4g} {c:12} {st['ok']:>3} {st['invalid']:>3} {st['error']:>3} "
              f"{100 * retries / max(1, len(rs)):>6.0f} {dupes:>5}")
    print("\nPROBLEMS:" if problems else "\nno problems found")
    for p in problems:
        print("  " + p)

    if a.export:
        with open(a.export, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["model", "temperature", "cell", "run_index", "vector", "score"])
            for (m, t, c), rs in sorted(groups.items()):
                for r in sorted(rs, key=lambda r: r["run_index"]):
                    if r["status"] == "ok":
                        for v in ids:
                            w.writerow([m, t, c, r["run_index"], v, r["scores"][v]])
        print(f"exported {a.export}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
