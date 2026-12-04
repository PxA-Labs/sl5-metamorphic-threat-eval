"""Pilot step 3: deterministic field-by-field scoring of LLM extractions against the reference.
No LLM is used for scoring (avoids self-scoring). Writes scores.json."""
import json, math, pathlib, collections

HERE = pathlib.Path(__file__).parent
G = json.load(open(HERE / "gold_and_coding.json"))
OUT = json.load(open(HERE / "raw" / "llm_outputs.json"))
FIELDS = ["attacker_location", "required_privileges", "shared_resource", "physical_access_required",
          "goal", "asset", "requires_cotenant_or_colocated_process"]


def wilson(k, n, z=1.96):
    if n == 0:
        return (None, None)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(c - h, 3), round(c + h, 3))


def match(field, pred, gold):
    if field == "goal":
        a = set(pred or []) if isinstance(pred, list) else {pred}
        b = set(gold)
        return len(a & b) / len(a | b) if a | b else 1.0  # Jaccard
    return float(pred == gold)


per_model = collections.defaultdict(lambda: collections.defaultdict(list))
per_model_unamb = collections.defaultdict(lambda: collections.defaultdict(list))
parse_ok = collections.Counter(); attempts = collections.Counter()
consistency = collections.defaultdict(list)
by_mp = collections.defaultdict(list)
for r in OUT:
    attempts[r["model"]] += 1
    if not r["parsed"]:
        continue
    parse_ok[r["model"]] += 1
    g = G["gold"][r["paper"]]
    by_mp[(r["model"], r["paper"])].append(r["parsed"])
    for f in FIELDS:
        s = match(f, r["parsed"].get(f), g[f])
        per_model[r["model"]][f].append(s)
        if f not in g["ambiguous"]:
            per_model_unamb[r["model"]][f].append(s)

# run-to-run consistency: share of (model, paper, field) where all runs agree
for (m, p), runs in by_mp.items():
    if len(runs) < 2:
        continue
    for f in FIELDS:
        vals = [json.dumps(sorted(x.get(f)) if isinstance(x.get(f), list) else x.get(f)) for x in runs]
        consistency[m].append(float(len(set(vals)) == 1))

# majority vote across all models/runs for the H1 field
h1_votes = collections.defaultdict(collections.Counter)
for (m, p), runs in by_mp.items():
    for x in runs:
        h1_votes[p][x.get("requires_cotenant_or_colocated_process")] += 1

res = {"models": {}}
for m in attempts:
    fields = {f: round(sum(v) / len(v), 3) for f, v in per_model[m].items() if v}
    fields_u = {f: round(sum(v) / len(v), 3) for f, v in per_model_unamb[m].items() if v}
    allv = [s for v in per_model[m].values() for s in v]
    res["models"][m] = {"attempts": attempts[m], "parsed": parse_ok[m],
                        "field_accuracy": fields, "field_accuracy_unambiguous_only": fields_u,
                        "mean_accuracy": round(sum(allv) / len(allv), 3) if allv else None,
                        "run_consistency": round(sum(consistency[m]) / len(consistency[m]), 3) if consistency[m] else None}

codes = collections.Counter(v["code"] for v in G["sl5_coding"].values())
n = len(G["sl5_coding"])
res["sl5_coding_counts"] = {k: {"n": c, "share": round(c / n, 3), "wilson95": wilson(c, n)} for k, c in codes.items()}
cot = sum(G["gold"][p]["requires_cotenant_or_colocated_process"] for p in G["gold"])
res["H1_reference_cotenancy_share"] = {"k": cot, "n": n, "wilson95": wilson(cot, n)}
res["H1_strict_negated_share"] = {"k": codes.get("negates", 0), "n": n, "wilson95": wilson(codes.get("negates", 0), n)}
naive = sum(v == "covered" for k, v in G["naive_category_baseline"].items() if not k.startswith("_"))
res["H2_naive_vs_precondition"] = {"naive_covered_share": naive / n,
                                   "precondition_fully_negated_share": codes.get("negates", 0) / n,
                                   "precondition_negated_or_partial_share": (codes.get("negates", 0) + codes.get("partially_negates", 0)) / n,
                                   "overstatement_points_vs_full": round(100 * (naive - codes.get("negates", 0)) / n, 1),
                                   "overstatement_points_vs_partial": round(100 * (naive - codes.get("negates", 0) - codes.get("partially_negates", 0)) / n, 1)}
res["H1_llm_vote_cotenancy"] = {p: dict(c) for p, c in h1_votes.items()}
json.dump(res, open(HERE / "scores.json", "w"), indent=2, default=str)
print(json.dumps(res, indent=2, default=str))
