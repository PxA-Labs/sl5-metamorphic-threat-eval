"""OpenAI-compatible chat client for NIM, Groq and OpenRouter, with transport retries.

Transport retries (429, 5xx, timeouts) are separate from validation retries and do not count
against the 2-retry schema limit. Keys are never included in logs or return values.
"""
import json
import time
import urllib.error
import urllib.request

from common import ENDPOINTS, load_keys

_KEYS = None


def _key(name):
    global _KEYS
    if _KEYS is None:
        _KEYS = load_keys()
    return _KEYS[name]


def chat(cfg, messages, temperature, tries=6, log=print):
    url, keyname = ENDPOINTS[cfg["provider"]]
    headers = {"Authorization": "Bearer " + _key(keyname), "Content-Type": "application/json",
               "User-Agent": "research-harness/1.0"}
    if cfg["provider"] == "openrouter":
        headers["X-Title"] = "research-harness"
    body = {"model": cfg["model"], "messages": messages, "temperature": temperature,
            "max_tokens": cfg["max_tokens"]}
    body.update(cfg.get("extra") or {})
    delay, transport = 5, []
    for t in range(tries):
        t0 = time.time()
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=cfg.get("timeout_s", 120)) as r:
                d = json.loads(r.read().decode())
            ch = (d.get("choices") or [{}])[0]
            msg = ch.get("message") or {}
            return {"content": msg.get("content") or "", "finish_reason": ch.get("finish_reason"),
                    "usage": d.get("usage"), "provider_model": d.get("model"),
                    "provider_name": d.get("provider"), "latency_s": round(time.time() - t0, 1),
                    "transport_errors": transport}
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            transport.append(f"HTTP {e.code}: {msg[:120]}")
            if e.code in (400, 401, 402, 403, 404):
                return {"error": f"HTTP {e.code}: {msg}", "transport_errors": transport}
            ra = e.headers.get("retry-after")
            wait = float(ra) + 1 if ra and ra.replace(".", "", 1).isdigit() else delay
            log(f"  HTTP {e.code} {cfg['model']}; wait {min(wait, 120):.0f}s")
            time.sleep(min(wait, 120))
            delay = min(delay * 2, 120)
        except Exception as e:  # timeouts, connection resets, bad JSON
            transport.append(f"{type(e).__name__}: {str(e)[:120]}")
            log(f"  {type(e).__name__} {cfg['model']}; wait {delay}s")
            time.sleep(delay)
            delay = min(delay * 2, 120)
    return {"error": "transport retries exhausted", "transport_errors": transport}
