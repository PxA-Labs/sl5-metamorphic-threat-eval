"""Condition A runner: randomly interleaved runs, cached per (model, cell, prompt hash, run index).

Usage:
  python3 harness/run.py --models nemotron,gpt-oss-120b --manifest variants/manifest.json
  python3 harness/run.py --mock                  # offline dry run with a fake model, no API calls
  python3 harness/run.py --runs 1 --cells base   # override run count (e.g. smoke test)
  python3 harness/run.py --temperature 0 --cells base,N1,N2,N3,N4 --runs 3   # T=0 check

Each attempt (including schema retries) is stored. A record's status is:
  ok       valid 38-score JSON
  invalid  still invalid after VALIDATION_RETRIES retries (final; reported, never imputed)
  error    transport failure (retried on the next invocation)
"""
import argparse
import datetime
import json
import os
import random
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (LOGS, MODELS, RAW, SCHEDULE_SEED, TEMPERATURE, VALIDATION_RETRIES,
                    load_manifest, load_vectors, sha256)
import prompt as P
import validate as V

_lock = threading.Lock()


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def record_path(model, cell, temperature, run_idx, phash):
    return os.path.join(RAW, model, f"t{temperature:g}", cell, f"r{run_idx:02d}_{phash[:12]}.json")


def mock_chat(cfg, messages, temperature, **_):
    """Deterministic-per-call fake model for offline tests. Occasionally emits invalid JSON."""
    rnd = random.Random(sha256(messages[1]["content"])[:8] + str(time.time_ns()))
    if rnd.random() < 0.1:
        return {"content": "Sorry, here is my analysis without JSON.", "usage": None, "latency_s": 0}
    items = [{"id": v["id"], "score": max(0, min(3, int(round(1.5 + rnd.gauss(0, 0.8))))),
              "rationale": "mock rationale"} for v in load_vectors()]
    return {"content": json.dumps({"scores": items}), "usage": {"total_tokens": 0}, "latency_s": 0}


def run_one(job, chat_fn, log):
    model, cell, run_idx, messages, phash, cell_meta, temperature = job
    cfg = MODELS[model] if model in MODELS else {"provider": "mock", "model": "mock", "max_tokens": 0}
    out = {"model_name": model, "provider": cfg["provider"], "model": cfg["model"], "cell": cell,
           "run_index": run_idx, "temperature": temperature, "prompt_sha256": phash,
           "variant_sha256": cell_meta["sha"], "checklist": cell_meta["checklist"],
           "settings": {k: cfg.get(k) for k in ("extra", "max_tokens")},
           "started_utc": now(), "attempts": []}
    status = "invalid"
    for attempt in range(VALIDATION_RETRIES + 1):
        res = chat_fn(cfg, messages, temperature, log=log)
        if "error" in res:
            out["attempts"].append(res)
            status = "error"
            break
        scores, err, warns = V.validate(res.get("content"))
        res.update({"validation_error": err, "warnings": warns})
        out["attempts"].append(res)
        if err is None:
            out["scores"] = scores
            status = "ok"
            break
        log(f"  invalid {model}/{cell}/r{run_idx} attempt {attempt + 1}: {err}")
    out["status"], out["finished_utc"] = status, now()
    path = record_path(model, cell, temperature, run_idx, phash)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(out, f, indent=1)
    os.replace(tmp, path)
    return status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=None)
    ap.add_argument("--models", default=",".join(MODELS))
    ap.add_argument("--cells", default=None, help="comma list; default all cells in manifest")
    ap.add_argument("--runs", type=int, default=None, help="override runs per cell")
    ap.add_argument("--temperature", type=float, default=TEMPERATURE)
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--plan-only", action="store_true", help="print the job count and exit")
    a = ap.parse_args()

    man = load_manifest(a.manifest)
    cells = a.cells.split(",") if a.cells else list(man["cells"])
    models = ["mock"] if a.mock else a.models.split(",")
    for m in models:
        if m != "mock" and m not in MODELS:
            sys.exit(f"unknown model {m}")

    jobs, skipped = [], 0
    for m in models:
        for c in cells:
            meta = man["cells"][c]
            meta["sha"] = sha256(meta["text"])
            msgs = P.build(meta["text"], meta["checklist"])
            phash = sha256(P.prompt_text(msgs))
            for r in range(a.runs if a.runs is not None else meta["runs"]):
                p = record_path(m, c, a.temperature, r, phash)
                if os.path.exists(p):
                    with open(p) as f:
                        if json.load(f).get("status") in ("ok", "invalid"):
                            skipped += 1
                            continue
                jobs.append((m, c, r, msgs, phash, meta, a.temperature))
    random.Random(SCHEDULE_SEED).shuffle(jobs)  # interleave cells so drift cannot line up with cells
    print(f"{len(jobs)} jobs to run, {skipped} cached; models={models} cells={len(cells)} T={a.temperature}")
    if a.plan_only or not jobs:
        return

    os.makedirs(LOGS, exist_ok=True)
    logf = open(os.path.join(LOGS, f"run_{datetime.datetime.now():%Y%m%d_%H%M%S}.log"), "a")

    def log(msg):
        line = f"{now()} {msg}"
        with _lock:
            print(line, flush=True)
            logf.write(line + "\n")
            logf.flush()

    if a.mock:
        chat_fn = mock_chat
    else:
        from client import chat as chat_fn

    counts = {"ok": 0, "invalid": 0, "error": 0}

    def worker(model):
        mine = [j for j in jobs if j[0] == model]  # keeps the global shuffled order
        interval = MODELS.get(model, {}).get("min_interval_s", 0)
        for i, job in enumerate(mine):
            t0 = time.time()
            st = run_one(job, chat_fn, log)
            with _lock:
                counts[st] += 1
            log(f"{model} {job[1]} r{job[2]} -> {st} ({i + 1}/{len(mine)})")
            time.sleep(max(0, interval - (time.time() - t0)))

    threads = [threading.Thread(target=worker, args=(m,)) for m in models]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    log(f"done: {counts}")


if __name__ == "__main__":
    main()
