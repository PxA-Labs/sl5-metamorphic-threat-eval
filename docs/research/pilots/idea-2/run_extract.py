"""Pilot step 2: LLM precondition extraction from abstracts (stdlib only).

Keys are read from the project .env into memory and never printed or written.
Outputs: raw/llm_outputs.json (all raw responses + parsed JSON), prompts/extract_prompt.txt.
"""
import json, os, pathlib, re, time, urllib.request, urllib.error

HERE = pathlib.Path(__file__).parent
ENV = HERE.parents[3] / ".env"
RAW = HERE / "raw"
(HERE / "prompts").mkdir(exist_ok=True)


def load_env(p):
    env = {}
    for line in open(p, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


KEYS = load_env(ENV)
PAPERS = ["2611.27115", "2611.23022", "2611.16158", "2611.24276", "2611.23666", "2507.08166"]
RUNS = 3
MODELS = [
    ("nim", "nvidia/nemotron-3.5-lightning-30b-a3b"),
    ("nim", "mistralai/mistral-large-4-1t-a52b"),
    ("nim", "z-ai/glm-5.3-flash"),
    ("groq", "qwen/qwen3.8-27b"),
    ("groq", "openai/gpt-oss-120b"),
]
BASE = {"nim": ("https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY"),
        "groq": ("https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY")}

PROMPT = """You extract the ATTACKER PRECONDITIONS of a published hardware/accelerator security paper from its abstract, for a defensive threat-model audit. Do not describe how to perform the attack.

Return ONLY a JSON object with exactly these keys and allowed values:
- "attacker_location": one of ["same_gpu_colocated", "same_host_other_device", "same_facility_or_power_grid", "remote_network_only", "physical_proximity", "infrastructure_operator"]
- "required_privileges": one of ["unprivileged_user_process", "privileged_root_or_driver", "rented_compute_tenant", "physical_only", "unclear"]
- "shared_resource": one of ["gpu_execution_units", "gpu_dram", "host_memory_subsystem", "kv_cache_or_serving_state", "power_grid", "interconnect", "none"]
- "physical_access_required": true or false
- "goal": list, subset of ["confidentiality", "integrity", "availability"]
- "asset": one of ["model_weights", "user_inputs_or_outputs", "deployment_configuration", "crypto_keys", "power_infrastructure", "other"]
- "requires_cotenant_or_colocated_process": true or false  (true if the attacker must run its own workload/process on hardware or facility shared with the victim)
- "evidence": one short quote from the abstract supporting the location field

Title: {title}
Abstract: {abstract}
"""


def post(url, headers, body, tries=4):
    data = json.dumps(body).encode()
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={**headers, "Content-Type": "application/json",
                                                                   "User-Agent": "research-pilot/0.1"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read()), None
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}"
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(5 * 2 ** i); continue
            return None, err
        except Exception as e:
            err = type(e).__name__
            time.sleep(5 * 2 ** i)
    return None, err


def parse_json(text):
    if not text:
        return None
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None


def call_openai(provider, model, prompt):
    url, keyname = BASE[provider]
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.3, "max_tokens": 8000}
    if model.startswith("openai/gpt-oss"):
        body["reasoning_effort"] = "low"
    resp, err = post(url, {"Authorization": "Bearer " + KEYS[keyname]}, body)
    if resp is None:
        return None, err
    try:
        c = resp["choices"][0]
        if not c["message"].get("content"):
            return None, "empty_content finish=" + str(c.get("finish_reason"))
        return c["message"]["content"], None
    except Exception:
        return None, "bad_response_shape"


def call_gemini(prompt):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent"
    resp, err = post(url, {"x-goog-api-key": KEYS["GEMINI_API_KEY"]},
                     {"contents": [{"parts": [{"text": prompt}]}]}, tries=1)
    if resp is None:
        return None, err
    try:
        return resp["candidates"][0]["content"]["parts"][0]["text"], None
    except Exception:
        return None, "bad_response_shape"


def call_openai_tries(provider, model, prompt, tries):
    url, keyname = BASE[provider]
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.3, "max_tokens": 8000}
    if model.startswith("openai/gpt-oss"):
        body["reasoning_effort"] = "low"
    resp, err = post(url, {"Authorization": "Bearer " + KEYS[keyname]}, body, tries=tries)
    if resp is None:
        return None, err
    c = resp["choices"][0]
    if not c["message"].get("content"):
        return None, "empty_content finish=" + str(c.get("finish_reason"))
    return c["message"]["content"], None


if __name__ == "__main__":
    # Resume mode (run 3): keeps parsed results from earlier runs, runs one thread per model.
    import threading
    seeds = {e["id"].split("v")[0]: e for e in json.load(open(RAW / "seeds.json"))["entries"]}
    fq = {e["id"].split("v")[0]: e for e in json.load(open(RAW / "frozen_query.json"))["entries"]}
    papers = {pid: (seeds.get(pid) or fq[pid]) for pid in PAPERS}
    (HERE / "prompts" / "extract_prompt.txt").write_text(PROMPT)
    out = json.load(open(RAW / "llm_outputs.json"))
    done = {(r["model"], r["paper"], r["run"]) for r in out if r["parsed"]}
    lock = threading.Lock()

    def worker(provider, model):
        consec_fail = 0
        tries = 1 if model.startswith("mistralai/") else 3   # mistral timed out repeatedly in run 2
        for pid in PAPERS:
            for run in range(RUNS):
                if (model, pid, run) in done:
                    continue
                if consec_fail >= 3:
                    print(model, "ABORT after 3 consecutive failures", flush=True); return
                prompt = PROMPT.format(title=papers[pid]["title"], abstract=papers[pid]["abstract"])
                t0 = time.time()
                txt, err = call_openai_tries(provider, model, prompt, tries)
                rec = {"provider": provider, "model": model, "paper": pid, "run": run, "error": err,
                       "latency_s": round(time.time() - t0, 1), "raw": txt, "parsed": parse_json(txt)}
                consec_fail = 0 if rec["parsed"] else consec_fail + 1
                with lock:
                    out.append(rec)
                    json.dump(out, open(RAW / "llm_outputs.json", "w"), indent=2)
                print(model, pid, run, "ok" if rec["parsed"] else f"FAIL {err}", flush=True)
                time.sleep(2.5 if provider == "groq" else 1)

    ts = [threading.Thread(target=worker, args=m) for m in MODELS]
    [t.start() for t in ts]; [t.join() for t in ts]
    print("total calls: see llm_outputs.json", flush=True)
