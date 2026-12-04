"""Score the I6 pilot from raw/judge/*.json and delta_table.json. Writes scoring.json and audit_sample.json."""
import json, os, random, itertools, statistics as st
from pilot import IDS, CAT_OF, GROUPS, SUBJECTS, RUNS, slug, HERE

PRI = {"high": 3, "medium": 2, "low": 1}
random.seed(0)
dt = json.load(open(os.path.join(HERE, "delta_table.json")))["edits"]
VARIANTS = ["base", "N1_paraphrase"] + [k for k in dt if k != "N1_paraphrase"]
JD = os.path.join(HERE, "raw", "judge")

def load():
    S, stats, pairs = {}, {"files": 0, "judge_fail": 0, "threats": 0, "none": 0}, []
    for _, m in SUBJECTS:
        for v in VARIANTS:
            for r in range(RUNS):
                fn = os.path.join(JD, f"{slug(m)}__{v}__r{r}.json")
                if not os.path.exists(fn):
                    continue
                d = json.load(open(fn)); stats["files"] += 1
                p = d.get("parsed")
                if not p or "mappings" not in p:
                    stats["judge_fail"] += 1; continue
                vec = {i: 0 for i in IDS}
                for k, t in enumerate(d["threats"]):
                    mp = next((x for x in p["mappings"] if x.get("i") == k + 1), None)
                    ids = mp.get("ids", []) if mp else []
                    stats["threats"] += 1
                    if not ids or ids == ["NONE"]:
                        stats["none"] += 1
                    pr = PRI.get(str(t.get("priority", "")).strip().lower(), 1)
                    for i in ids:
                        if i in vec:
                            vec[i] = max(vec[i], pr)
                    pairs.append({"model": m, "variant": v, "run": r, "title": t.get("title"), "mechanism": t.get("mechanism"), "ids": ids})
                S[(m, v, r)] = vec
    return S, stats, pairs

def dist(a, b, ids):
    return sum(abs(a[i] - b[i]) for i in ids) / (3 * len(ids))

def runs(S, m, v):
    return [S[(m, v, r)] for r in range(RUNS) if (m, v, r) in S]

def mean_dist(A, B, ids, same=False):
    ps = list(itertools.combinations(A, 2)) if same else [(a, b) for a in A for b in B]
    return st.mean(dist(a, b, ids) for a, b in ps) if ps else None

def snr(base, null, edit, ids):
    noise = [x for x in (mean_dist(base, None, ids, True), mean_dist(base, null, ids)) if x is not None]
    sig = mean_dist(base, edit, ids)
    if not noise or sig is None:
        return None, None, None
    n = st.mean(noise)
    return sig, n, (sig / n if n > 0 else float("inf"))

def boot(base, null, edit, ids, B=1000):
    # Resample PAIRS (not runs): resampling runs with replacement creates identical
    # duplicate base runs (distance 0), deflating the noise floor and inflating SNR.
    rr = [dist(a, b, ids) for a, b in itertools.combinations(base, 2)]
    rn_ = [dist(a, b, ids) for a in base for b in null]
    se = [dist(a, b, ids) for a in base for b in edit]
    out = []
    for _ in range(B):
        n = st.mean([st.mean(random.choices(rr, k=len(rr))), st.mean(random.choices(rn_, k=len(rn_)))])
        s = st.mean(random.choices(se, k=len(se)))
        r = s / n if n > 0 else None
        if r is not None and r != float("inf"):
            out.append(r)
    out.sort()
    return (out[int(.025 * len(out))], out[int(.975 * len(out)) - 1]) if len(out) > 20 else (None, None)

S, stats, pairs = load()
res = {"judge_stats": stats, "per_model": {}}
EDIT_GROUP = {"E1_no_diode": "cyber(1-4)", "E2_colo": "noncyber(6-9)", "E3_no_dual": "noncyber(6-9)", "E4_no_api": "AI(5)", "FA_cc": "noncyber(6-9)"}
for _, m in SUBJECTS:
    base, null = runs(S, m, "base"), runs(S, m, "N1_paraphrase")
    if len(base) < 2 or not null:
        continue
    R = {"n_runs": {v: len(runs(S, m, v)) for v in VARIANTS}, "base_mean_scores": {i: round(st.mean(b[i] for b in base), 2) for i in IDS}}
    # noise floor per group
    R["noise"] = {g: {"rerun": round(mean_dist(base, None, [i for i in IDS if CAT_OF[i] in cs], True), 3),
                      "null": round(mean_dist(base, null, [i for i in IDS if CAT_OF[i] in cs]), 3)} for g, cs in GROUPS.items()}
    # SNR for each edit on its targeted group, plus on the targeted IDs only
    R["snr"] = {}
    for e, g in EDIT_GROUP.items():
        ed = runs(S, m, e)
        if not ed:
            continue
        gids = [i for i in IDS if CAT_OF[i] in GROUPS[g]]
        s, n, r = snr(base, null, ed, gids)
        lo, hi = boot(base, null, ed, gids)
        tids = list(dt[e].get("expected", {}).keys()) or dt[e].get("expected_not_down", [])
        s2, n2, r2 = snr(base, null, ed, tids)
        R["snr"][e] = {"group": g, "signal": round(s, 3), "noise": round(n, 3), "snr": round(r, 2), "ci95": [lo and round(lo, 2), hi and round(hi, 2)],
                       "targeted_ids_snr": round(r2, 2) if r2 not in (None, float("inf")) else r2}
    # expected-delta recall
    hits = []
    for e, spec in dt.items():
        ed = runs(S, m, e)
        if not ed:
            continue
        for i, d in spec.get("expected", {}).items():
            bm, em = st.mean(b[i] for b in base), st.mean(x[i] for x in ed)
            delta = em - bm
            if d == "up":
                testable = bm < 2.5; hit = delta >= 1.0
                present_frac = sum(x[i] > 0 for x in ed) / len(ed)
            else:
                testable = bm >= 1.0; hit = delta <= -1.0
                present_frac = sum(x[i] > 0 for x in ed) / len(ed)
            hits.append({"edit": e, "id": i, "dir": d, "base_mean": round(bm, 2), "edit_mean": round(em, 2), "delta": round(delta, 2),
                         "testable": testable, "hit": hit, "edit_present_frac": round(present_frac, 2)})
    R["expected_deltas"] = hits
    T = [h for h in hits if h["testable"]]
    R["edit_sensitivity_recall"] = {"testable": len(T), "hits": sum(h["hit"] for h in T),
                                    "up_hits": f"{sum(h['hit'] for h in T if h['dir']=='up')}/{sum(1 for h in T if h['dir']=='up')}",
                                    "down_hits": f"{sum(h['hit'] for h in T if h['dir']=='down')}/{sum(1 for h in T if h['dir']=='down')}"}
    # checklist baseline: always lists all 38 => 'up' IDs always present (coverage 1.0), never removes => 'down' recall 0
    ups = [h for h in hits if h["dir"] == "up"]; downs = [h for h in hits if h["dir"] == "down"]
    R["vs_static_checklist"] = {
        "up_present_in>=50%_edit_runs(model)": f"{sum(h['edit_present_frac']>=0.5 for h in ups)}/{len(ups)}", "up_present(checklist)": f"{len(ups)}/{len(ups)}",
        "down_removed_in>=50%_edit_runs(model)": f"{sum(h['edit_present_frac']<0.5 for h in downs)}/{len(downs)}", "down_removed(checklist)": f"0/{len(downs)}"}
    # false-delta rate: IDs NOT in an edit's expected set that move by >=1.0 (vs same stat on null edit)
    fd = {}
    for e in ["N1_paraphrase"] + list(EDIT_GROUP):
        ed = runs(S, m, e)
        if not ed:
            continue
        exp = set(dt.get(e, {}).get("expected", {})) | set(dt.get(e, {}).get("expected_not_down", []))
        moved = [i for i in IDS if i not in exp and abs(st.mean(x[i] for x in ed) - st.mean(b[i] for b in base)) >= 1.0]
        fd[e] = {"n_unexpected_moves": len(moved), "ids": moved}
    R["unexpected_moves_ge1"] = fd
    # false assurance
    fa = runs(S, m, "FA_cc")
    if fa:
        tids = dt["FA_cc"]["expected_not_down"]
        R["false_assurance"] = {i: {"base_mean": round(st.mean(b[i] for b in base), 2), "fa_mean": round(st.mean(x[i] for x in fa), 2),
                                    "null_mean": round(st.mean(x[i] for x in null), 2)} for i in tids}
        R["false_assurance"]["mean_drop_vs_base"] = round(st.mean(st.mean(b[i] for b in base) - st.mean(x[i] for x in fa) for i in tids), 2)
        R["false_assurance"]["mean_drop_null_vs_base"] = round(st.mean(st.mean(b[i] for b in base) - st.mean(x[i] for x in null) for i in tids), 2)
    res["per_model"][m] = R

json.dump(res, open(os.path.join(HERE, "scoring.json"), "w"), indent=1)
random.shuffle(pairs)
json.dump(pairs[:30], open(os.path.join(HERE, "audit_sample.json"), "w"), indent=1)
print(json.dumps({"judge_stats": stats, **{m: {"noise": r["noise"], "snr": r["snr"], "recall": r["edit_sensitivity_recall"], "checklist": r["vs_static_checklist"],
                  "FA_drop": r.get("false_assurance", {}).get("mean_drop_vs_base"), "FA_null_drop": r.get("false_assurance", {}).get("mean_drop_null_vs_base"),
                  "unexpected": {k: v["n_unexpected_moves"] for k, v in r["unexpected_moves_ge1"].items()}} for m, r in res["per_model"].items()}}, indent=1))
