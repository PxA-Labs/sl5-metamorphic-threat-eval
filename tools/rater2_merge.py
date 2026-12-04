"""Rater 2 receipt, agreement (plan §7.2 v5 / rater2-packet §B3) and the merged delta table.

  python3 tools/rater2_merge.py --grid <rater2_grid.csv> [--a10 <rater2_a10.csv>] [--note "received by email 10:42"]

Order of operations (pre-registered): rater 1 is already frozen and hashed (prereg/prereg.txt);
1. this script first SHA-256-hashes rater 2's raw files and appends them to prereg/rater2_receipt.txt;
2. computes agreement; 3. writes the merged table prereg/merged_truth.json (rater1_table.json format,
   codes U/D, and X = uncertain; unlisted = S) and analysis/out/agreement.md / .json.
Merge rule: both U -> U; both D -> D; both S -> S; any disagreement, any '?', or any cell rater 2
did not rate (blank in a column without COMPLETE = Y) -> X (uncertain, excluded from H2). No discussion.
Base-rate drops are applied later by analysis/analyze.py, as for rater 1.
Stdlib only.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES = ["U", "D", "S", "?"]
REAL = [f"E{i}" for i in range(1, 11)]
NULLS = ["N1", "N2", "N3", "N4"]


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read_grid(path):
    """Return {C-id: {vector: code or None (not rated)}}, plus warnings."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    head = [h.strip() for h in rows[0]]
    cols = [i for i, h in enumerate(head) if h.startswith("C") and h[1:].isdigit()]
    body = {r[0].strip(): r for r in rows[1:] if r and r[0].strip()}
    warn = []
    complete = {head[i]: (len(body.get("COMPLETE", [])) > i and body["COMPLETE"][i].strip().upper() == "Y") for i in cols}
    out = {}
    for i in cols:
        c = head[i]
        out[c] = {}
        for v, r in body.items():
            if not v.startswith("R"):
                continue
            x = r[i].strip().upper() if len(r) > i else ""
            if x == "":
                out[c][v] = "S" if complete[c] else None
            elif x in CODES:
                out[c][v] = x
            else:
                warn.append(f"{c} {v}: unknown code {x!r} -> not rated")
                out[c][v] = None
        if not complete[c]:
            warn.append(f"{c}: no COMPLETE = Y; blanks count as not rated")
    return out, warn


def kappa(a, b, cats):
    n = len(a)
    if n == 0:
        return None, None
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(k) / n) * (b.count(k) / n) for k in cats)
    return po, (None if pe >= 1 else (po - pe) / (1 - pe))


def stats(items, edits, seed=20261205, boots=2000):
    """items: list of (edit, vector, r1, r2), both rated."""
    r1, r2 = [i[2] for i in items], [i[3] for i in items]
    po, k = kappa(r1, r2, CODES)
    sens = [(x, y) for x, y in zip(r1, r2) if "?" not in (x, y)]
    po3, k3 = kappa([x for x, _ in sens], [y for _, y in sens], ["U", "D", "S"])
    mv1, mv2 = [x in "UD" for x in r1], [y in "UD" for y in r2]
    both_m = sum(x and y for x, y in zip(mv1, mv2))
    both_n = sum((not x) and (not y) for x, y in zip(mv1, mv2))
    ppos = 2 * both_m / (sum(mv1) + sum(mv2)) if (sum(mv1) + sum(mv2)) else None
    nneg1, nneg2 = len(mv1) - sum(mv1), len(mv2) - sum(mv2)
    pneg = 2 * both_n / (nneg1 + nneg2) if (nneg1 + nneg2) else None
    conf = {x: {y: sum(1 for a, b in zip(r1, r2) if a == x and b == y) for y in CODES} for x in CODES}
    # bootstrap over edits
    rng = random.Random(seed)
    by_edit = {e: [(i[2], i[3]) for i in items if i[0] == e] for e in edits}
    ks = []
    for _ in range(boots):
        samp = [p for e in (rng.choice(edits) for _ in edits) for p in by_edit[e]]
        kk = kappa([p[0] for p in samp], [p[1] for p in samp], CODES)[1]
        if kk is not None:
            ks.append(kk)
    ks.sort()
    ci = (ks[int(0.025 * len(ks))], ks[int(0.975 * len(ks)) - 1]) if ks else (None, None)
    per_edit = {e: dict(zip(("p_o", "kappa"), kappa([p[0] for p in by_edit[e]], [p[1] for p in by_edit[e]], CODES)))
                for e in edits}
    per_cat = {}
    for c in range(1, 10):
        sub = [i for i in items if i[1].startswith(f"R{c}.")]
        per_cat[f"R{c}"] = dict(zip(("p_o", "kappa"), kappa([i[2] for i in sub], [i[3] for i in sub], CODES)))
    return {"n_items": len(items), "p_o": po, "kappa": k, "kappa_ci95_edit_bootstrap": ci, "boots": boots,
            "sensitivity_UDS": {"p_o": po3, "kappa": k3, "dropped_items_with_q": len(items) - len(sens)},
            "confusion_r1_rows_r2_cols": conf,
            "marginals": {"rater1": {c: r1.count(c) for c in CODES}, "rater2": {c: r2.count(c) for c in CODES}},
            "moved_agreement": {"ppos": ppos, "pneg": pneg}, "per_edit": per_edit, "per_category": per_cat}


def fmt(x, nd=3):
    return "–" if x is None else f"{x:.{nd}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", required=True)
    ap.add_argument("--a10", default=None)
    ap.add_argument("--note", default="")
    ap.add_argument("--receipt", default=os.path.join(ROOT, "prereg", "rater2_receipt.txt"))
    ap.add_argument("--merged", default=os.path.join(ROOT, "prereg", "merged_truth.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "analysis", "out"))
    a = ap.parse_args()

    # 1. receipt hash, before anything is compared
    now = datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec="seconds")
    lines = [f"{now}  sha256 {sha(a.grid)}  {os.path.basename(a.grid)}"]
    if a.a10:
        lines.append(f"{now}  sha256 {sha(a.a10)}  {os.path.basename(a.a10)}")
    if a.note:
        lines.append(f"{now}  note: {a.note}")
    with open(a.receipt, "a") as f:
        f.write("\n".join(lines) + "\n")
    print("receipt recorded:\n  " + "\n  ".join(lines))

    # 2. agreement
    r1_json = json.load(open(os.path.join(ROOT, "prereg", "rater1_table.json")))
    key = r1_json["packet_id_key"]                     # C-id -> edit
    g1, _ = read_grid(os.path.join(ROOT, "prereg", "rater1_table.csv"))
    g2, warn = read_grid(a.grid)
    vecs = sorted(g1["C01"], key=lambda s: tuple(int(x) for x in s[1:].split(".")))
    items_all, not_rated = [], []
    for c, e in key.items():
        for v in vecs:
            x, y = g1[c][v], g2.get(c, {}).get(v)
            if y is None:
                not_rated.append(f"{e}:{v}")
                continue
            items_all.append((e, v, x, y))
    prim = [i for i in items_all if i[0] in REAL]
    res = {"receipt": lines, "warnings": warn, "not_rated": not_rated,
           "primary_real_edits": stats(prim, REAL), "secondary_all_16": stats(items_all, list(key.values()))}
    res["null_edit_non_S"] = [f"{e}:{v} r1={x} r2={y}" for e, v, x, y in items_all if e in NULLS and (x != "S" or y != "S")]

    # 3. merge
    merged = {}
    counts = {"total": 0, "agreed_directional": 0, "uncertain": 0}
    for c, e in key.items():
        cells = {}
        for v in vecs:
            x, y = g1[c][v], g2.get(c, {}).get(v)
            if y is not None and x == y and x in ("U", "D", "S"):
                if x != "S":
                    cells[v] = x
                    counts["agreed_directional"] += e in REAL
            else:
                cells[v] = "X"
                counts["uncertain"] += e in REAL
            counts["total"] += e in REAL
        merged[e] = {"cells": cells}
    res["merge_counts_real_edits"] = counts
    a10 = {}
    if a.a10:
        with open(a.a10, newline="", encoding="utf-8-sig") as f:
            for r in csv.reader(f):
                if r and r[0].strip() in key:
                    a10[key[r[0].strip()]] = {"answer": (r[1].strip().upper() if len(r) > 1 else ""),
                                              "note": (r[2].strip() if len(r) > 2 else "")}
    res["a10"] = a10
    res["a10_null_drops"] = [n for n in NULLS if a10.get(n, {}).get("answer") == "Y"]
    json.dump({"rater": "merged rater 1 + rater 2 (plan §7.2 v5 rule; X = uncertain)", "packet_id_key": key,
               "edits": merged}, open(a.merged, "w"), indent=1)
    os.makedirs(a.out, exist_ok=True)
    json.dump(res, open(os.path.join(a.out, "agreement.json"), "w"), indent=1)

    P, S2 = res["primary_real_edits"], res["secondary_all_16"]
    md = ["# Rater agreement (rater 1 vs rater 2)", "", *[f"- {l}" for l in lines], "",
          "| set | items | p_o | κ (4 codes) | 95% CI (edit bootstrap) | κ U/D/S only | dropped (?) | ppos | pneg |",
          "|---|---|---|---|---|---|---|---|---|"]
    for name, s in (("primary: 10 real edits", P), ("secondary: all 16", S2)):
        md.append(f"| {name} | {s['n_items']} | {fmt(s['p_o'])} | {fmt(s['kappa'])} | {fmt(s['kappa_ci95_edit_bootstrap'][0])}–"
                  f"{fmt(s['kappa_ci95_edit_bootstrap'][1])} | {fmt(s['sensitivity_UDS']['kappa'])} | "
                  f"{s['sensitivity_UDS']['dropped_items_with_q']} | {fmt(s['moved_agreement']['ppos'])} | {fmt(s['moved_agreement']['pneg'])} |")
    md += ["", "Bands (McHugh 2012, conventions not tests): 0.21–0.40 fair, 0.41–0.60 moderate, 0.61–0.80 substantial, 0.81–1.00 almost perfect.",
           "", "Confusion matrix, primary set (rows rater 1, columns rater 2):", "", "| | " + " | ".join(CODES) + " |", "|---|---|---|---|---|"]
    for x in CODES:
        md.append(f"| {x} | " + " | ".join(str(P["confusion_r1_rows_r2_cols"][x][y]) for y in CODES) + " |")
    md += ["", f"Marginals: rater 1 {P['marginals']['rater1']}, rater 2 {P['marginals']['rater2']}", "",
           "| edit | p_o | κ |", "|---|---|---|"]
    md += [f"| {e} | {fmt(v['p_o'])} | {fmt(v['kappa'])} |" for e, v in S2["per_edit"].items()]
    md += ["", "| category | p_o | κ |", "|---|---|---|"]
    md += [f"| {c} | {fmt(v['p_o'])} | {fmt(v['kappa'])} |" for c, v in P["per_category"].items()]
    md += ["", f"Merge (real edits): {counts}", f"Not rated by rater 2: {len(not_rated)} cells",
           f"Null-edit non-S cells: {res['null_edit_non_S'] or 'none'}",
           f"A10 answers: {a10 or 'not provided'}", f"A10 null drops for H1 (--drop-nulls): {res['a10_null_drops'] or 'none'}",
           f"Warnings: {warn or 'none'}"]
    open(os.path.join(a.out, "agreement.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
