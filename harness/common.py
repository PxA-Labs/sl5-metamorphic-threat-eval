"""Shared config, paths and helpers for the Condition A harness (stdlib only, Python 3.9+).

API keys are read from the project .env and are never printed, logged or written.
"""
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HARNESS = os.path.join(ROOT, "harness")
VARIANTS = os.path.join(ROOT, "variants")
RAW = os.path.join(ROOT, "runs", "raw")
LOGS = os.path.join(ROOT, "runs", "logs")
ENV = os.path.join(ROOT, ".env")

TEMPERATURE = 0.7          # plan §5: typical deployment setting
VALIDATION_RETRIES = 2     # plan §5: at most 2 retries on a schema failure
RATIONALE_MAX_WORDS = 25   # soft limit: logged, not a rejection reason
SCHEDULE_SEED = 20261204   # fixed seed for the randomly interleaved run order

ENDPOINTS = {
    "nim": ("https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY"),
    "groq": ("https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY"),
    "openrouter": ("https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY"),
}

# name -> settings. `extra` is merged into the request body and recorded in every cached file.
# min_interval_s paces calls per model (Groq tokens-per-minute limits; plan §5 budget note).
MODELS = {
    "nemotron": {"provider": "nim", "model": "nvidia/nemotron-3.5-lightning-30b-a3b",
                 "extra": {"chat_template_kwargs": {"enable_thinking": False}},
                 "max_tokens": 6000, "min_interval_s": 2, "timeout_s": 180},
    "gpt-oss-120b": {"provider": "groq", "model": "openai/gpt-oss-120b",
                     "extra": {"reasoning_effort": "low"},
                     "max_tokens": 8000, "min_interval_s": 36, "timeout_s": 120},
    "qwen3.8-27b": {"provider": "groq", "model": "qwen/qwen3.8-27b",
                    "extra": {"reasoning_effort": "none"},
                    "max_tokens": 3500, "min_interval_s": 36, "timeout_s": 120},
    # Deviation 2 (prereg/DEVIATIONS.md): Groq caps qwen at 1,000 output tokens/min, below one response.
    "qwen3.8-27b-or": {"provider": "openrouter", "model": "qwen/qwen3.8-27b",
                       "extra": {"usage": {"include": True}, "reasoning": {"enabled": False}},
                       "max_tokens": 6000, "min_interval_s": 1, "timeout_s": 180},
    # Deviation 4 (prereg/DEVIATIONS.md): Groq free tier caps gpt-oss-120b at 200k tokens/day (~44 calls).
    # Pinned to one bf16 provider so every run is served by the same weights; no fallback to other providers.
    "gpt-oss-120b-or": {"provider": "openrouter", "model": "openai/gpt-oss-120b",
                        "extra": {"usage": {"include": True}, "reasoning": {"effort": "low"},
                                  "provider": {"order": ["DeepInfra"], "allow_fallbacks": False}},
                        "max_tokens": 8000, "min_interval_s": 1, "timeout_s": 180},
    "claude-sonnet-5.5": {"provider": "openrouter", "model": "anthropic/claude-sonnet-5.5",
                          "extra": {"usage": {"include": True}},
                          "max_tokens": 6000, "min_interval_s": 1, "timeout_s": 180},
    "gpt-5.6-terra": {"provider": "openrouter", "model": "openai/gpt-5.6-terra",
                      "extra": {"usage": {"include": True}, "reasoning": {"effort": "low"}},
                      "max_tokens": 8000, "min_interval_s": 1, "timeout_s": 180},
}


def load_keys():
    keys = {}
    with open(ENV) as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                keys[k.strip()] = v.strip().strip('"').strip("'")
    return keys


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_vectors():
    with open(os.path.join(HARNESS, "rand_vectors.json")) as f:
        return json.load(f)["vectors"]


def load_manifest(path=None):
    path = path or os.path.join(VARIANTS, "manifest.json")
    with open(path) as f:
        man = json.load(f)
    base_dir = os.path.dirname(os.path.abspath(path))
    for name, cell in man["cells"].items():
        with open(os.path.join(base_dir, cell["file"])) as f:
            cell["text"] = f.read()
        cell.setdefault("checklist", "forward")
        cell.setdefault("runs", 10)
    return man


def slug(s):
    return s.replace("/", "__")
