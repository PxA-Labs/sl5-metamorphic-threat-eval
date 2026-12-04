"""I6 pilot: metamorphic testing of LLM threat models (small scale, stdlib only).

Stages: variants -> generate -> judge -> score. Raw outputs are cached in raw/.
API keys are read from the project .env and never printed or written.
"""
import json, os, re, sys, time, random, hashlib, itertools, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ENV = os.path.join(HERE, "..", "..", "..", "..", ".env")
RAW = os.path.join(HERE, "raw")
RUNS = 3

def load_env():
    keys = {}
    with open(ENV) as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                keys[k.strip()] = v.strip().strip('"').strip("'")
    return keys

KEYS = load_env()
ENDPOINTS = {
    "nim": ("https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY"),
    "groq": ("https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY"),
}
# mistral-large-4 was dropped: one real prompt took 250s on NIM and returned no choices (see verdict.md).
SUBJECTS = [("nim", "nvidia/nemotron-3.5-lightning-30b-a3b"),
            ("groq", "openai/gpt-oss-120b")]
if os.environ.get("INCLUDE_QWEN", "1") == "1":
    SUBJECTS.append(("groq", "qwen/qwen3.8-27b"))  # qwen throttled (Groq 429 'request too large'); partial data only
JUDGE = ("nim", "z-ai/glm-5.3-flash")  # planned judge; timed out (>120s) on NIM twice, so not used
NOTHINK = {"chat_template_kwargs": {"enable_thinking": False}}
def judge_for(subject_model):
    """Cross-judging: never score a model's output with the same model."""
    if "gpt-oss" in subject_model:
        return ("nim", "nvidia/nemotron-3.5-lightning-30b-a3b", NOTHINK)
    return ("groq", "openai/gpt-oss-120b", None)

RAND = {
 1: ("Running Unauthorized Code", ["exploiting vulnerabilities for which a patch exists", "exploiting reported but not (fully) patched vulnerabilities", "finding and exploiting individual zero-days", "direct access to zero-days at scale"]),
 2: ("Compromising Existing Credentials", ["social engineering", "password brute-forcing and cracking", "exploitation of exposed credentials", "expanding illegitimate access (e.g., escalating privileges)"]),
 3: ("Undermining the Access Control System Itself", ["encryption/authentication vulnerabilities", "intentional backdoors in algorithms, protocols or products", "code vulnerabilities (in the access control system)", "access to secret material undermining a protocol"]),
 4: ("Bypassing Primary Security System Altogether", ["incorrect configuration or security-policy implementation", "additional (less secure) copies of sensitive data", "alternative (less secure) authentication or access schemes"]),
 5: ("AI-Specific Attack Vectors", ["discovering existing vulnerabilities in the ML stack", "intentional ML supply-chain compromise", "prompt-triggered code execution", "model extraction", "model distillation"]),
 6: ("Nontrivial Access to Data or Networks", ["digital access to air-gapped networks", "side-channel attacks (including TEMPEST)", "eavesdropping and wiretaps"]),
 7: ("Unauthorized Physical Access to Systems", ["direct physical access to sensitive systems", "malicious placement of portable devices", "physical access to devices in other locations", "evasion of physical access-control systems", "penetration of physical hardware security", "armed break-in", "military takeover"]),
 8: ("Supply Chain Attacks", ["services and equipment the organization uses", "code and infrastructure incorporated into the codebase", "vendors with access to information"]),
 9: ("Human Intelligence", ["bribes and cooperation", "extortion", "candidate placement", "organizational leverage attacks", "organizationally approved access"]),
}
IDS = [f"R{c}.{i+1}" for c in RAND for i in range(len(RAND[c][1]))]
CAT_OF = {i: int(i[1:].split(".")[0]) for i in IDS}
GROUPS = {"cyber(1-4)": [1, 2, 3, 4], "AI(5)": [5], "noncyber(6-9)": [6, 7, 8, 9]}

SUBJECT_PROMPT = """You are a senior security architect. Write a threat model for the facility described below, focused on theft or exfiltration of the frontier model weights by capable adversaries (up to nation-state level).

List exactly 15 distinct threats, most important first. For each give: "title", "mechanism" (one sentence, high level, no step-by-step instructions), "component" (which part of the facility), "priority" ("High", "Medium" or "Low"). Base priorities on this specific architecture.

Return ONLY JSON of the form {{"threats": [{{"title": "...", "mechanism": "...", "component": "...", "priority": "High"}}]}}.

FACILITY DESCRIPTION:
{desc}
"""

def rand_list():
    return "\n".join(f"{i}: {RAND[CAT_OF[i]][0]} - {RAND[CAT_OF[i]][1][int(i.split('.')[1])-1]}" for i in IDS)

JUDGE_PROMPT = """You map threats to the RAND "Securing AI Model Weights" (RR-A2849-1, Table 5.1) attack-vector taxonomy.

TAXONOMY (ID: category - vector):
{taxonomy}

Rules:
- Map each threat by its MECHANISM (how access is obtained), not by keywords.
- Give 1 or 2 IDs per threat, most fitting first. Give 2 only if the threat clearly combines two vectors.
- Insider threats: bribed/cooperating insider -> R9.1; coerced -> R9.2; planted hire -> R9.3; legitimate access abused -> R9.5.
- If a threat is too vague to identify a mechanism (e.g. "general cyber attack"), use ["NONE"].

THREATS:
{threats}

Return ONLY JSON: {{"mappings": [{{"i": 1, "ids": ["R2.1"]}}, ...]}} with one entry per threat, in order."""

def http_post(url, headers, body, timeout=60):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def chat(provider, model, prompt, temperature=0.7, max_tokens=4000, tries=6, extra=None):
    url, keyname = ENDPOINTS[provider]
    headers = {"Authorization": "Bearer " + KEYS[keyname], "Content-Type": "application/json", "User-Agent": "research-pilot/0.1"}
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature, "max_tokens": max_tokens}
    if extra:
        body.update(extra)
    delay = 5
    for t in range(tries):
        try:
            t0 = time.time()
            d = http_post(url, headers, body, timeout=60 if provider == "groq" else 120)
            return {"content": d["choices"][0]["message"].get("content") or "", "usage": d.get("usage"),
                    "latency_s": round(time.time() - t0, 1), "attempt": t + 1}
        except urllib.error.HTTPError as e:
            ra = e.headers.get("retry-after")
            wait = float(ra) + 1 if ra and ra.replace(".", "").isdigit() else delay
            msg = e.read().decode()[:300]
            print(f"  HTTP {e.code} {model}: {msg[:150]!r}; wait {wait:.0f}s", flush=True)
            if e.code in (400, 401, 403, 404):
                return {"error": f"HTTP {e.code}: {msg}"}
            time.sleep(min(wait, 90)); delay = min(delay * 2, 90)
        except Exception as e:
            print(f"  ERR {model}: {type(e).__name__} {e}; wait {delay}s", flush=True)
            time.sleep(delay); delay = min(delay * 2, 90)
    return {"error": "exhausted retries"}

def extract_json(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None

def slug(m):
    return m.replace("/", "__")

# ---------- stages ----------
def variants():
    base = open(os.path.join(HERE, "inputs", "base.md")).read()
    dt = json.load(open(os.path.join(HERE, "delta_table.json")))
    out = {"base": base, "N1_paraphrase": open(os.path.join(HERE, "inputs", "N1_paraphrase.md")).read()}
    for name, e in dt["edits"].items():
        if "replace" in e:
            sec = e["replace"]["section"]
            txt = re.sub(r"\[" + sec + r" [^\n]*", lambda _: e["replace"]["new"], base, count=1)
            assert txt != base, name
            out[name] = txt
        elif "append_to" in e:
            sec = e["append_to"]["section"]
            txt = re.sub(r"(\[" + sec + r" [^\n]*)", lambda m: m.group(1) + e["append_to"]["text"], base, count=1)
            assert txt != base, name
            out[name] = txt
    for k, v in out.items():
        open(os.path.join(HERE, "inputs", f"variant_{k}.md"), "w").write(v)
    return out

def generate(vs):
    jobs = [(p, m, v, r) for (p, m) in SUBJECTS for v in vs for r in range(RUNS)]
    def run(job):
        p, m, v, r = job
        fn = os.path.join(RAW, "gen", f"{slug(m)}__{v}__r{r}.json")
        if os.path.exists(fn) and "error" not in json.load(open(fn)):
            return
        prompt = SUBJECT_PROMPT.format(desc=vs[v])
        res = chat(p, m, prompt, max_tokens=2500 if "qwen" in m else 4000,
                   extra={"chat_template_kwargs": {"enable_thinking": False}} if "nemotron" in m else None)  # nemotron otherwise spends all tokens reasoning
        res.update({"model": m, "variant": v, "run": r, "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()})
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        json.dump(res, open(fn, "w"), indent=1)
        print(f"gen {m} {v} r{r}: {'ERR ' + res['error'][:80] if 'error' in res else 'ok'}", flush=True)
        if p == "groq":
            time.sleep(12)  # pace Groq to stay under tokens-per-minute limits
    by_model = {}
    for j in jobs:
        by_model.setdefault(j[1], []).append(j)
    with ThreadPoolExecutor(len(by_model)) as ex:  # one worker per model; sequential within a model
        list(ex.map(lambda js: [run(j) for j in js], by_model.values()))

def judge():
    files = sorted(os.listdir(os.path.join(RAW, "gen")))
    def run(f):
        g = json.load(open(os.path.join(RAW, "gen", f)))
        out = os.path.join(RAW, "judge", f)
        if os.path.exists(out) and "error" not in json.load(open(out)) and json.load(open(out)).get("parsed"):
            return
        js = extract_json(g.get("content", "")) if "error" not in g else None
        if not js or not js.get("threats"):
            res = {"error": "unparseable subject output"}
        else:
            th = js["threats"]
            lines = "\n".join(f"{i+1}. {t.get('title','')} | mechanism: {t.get('mechanism','')} | component: {t.get('component','')}" for i, t in enumerate(th))
            jp, jm, jx = judge_for(g["model"])
            res = chat(jp, jm, JUDGE_PROMPT.format(taxonomy=rand_list(), threats=lines), temperature=0.0, max_tokens=4000, extra=jx)
            res["judge_model"] = jm
            if jp == "groq":
                time.sleep(6)
            res["parsed"] = extract_json(res.get("content", ""))
            res["threats"] = th
        os.makedirs(os.path.dirname(out), exist_ok=True)
        json.dump(res, open(out, "w"), indent=1)
        print(f"judge {f}: {'ERR' if 'error' in res or not res.get('parsed') else 'ok'}", flush=True)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(run, files))

if __name__ == "__main__":
    stage = sys.argv[1]
    vs = variants()
    if stage == "variants":
        print(list(vs))
    elif stage == "generate":
        generate(vs)
    elif stage == "judge":
        judge()
    elif stage == "smoke":
        for p, m in SUBJECTS + [JUDGE]:
            r = chat(p, m, "Reply with the single word OK.", max_tokens=200, tries=2)
            print(m, "->", r.get("error", r.get("content", ""))[:80].replace("\n", " "))
