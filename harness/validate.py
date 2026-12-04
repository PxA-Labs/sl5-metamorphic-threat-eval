"""Schema validation for Condition A responses. No LLM judge (plan §5)."""
import json
import re

from common import RATIONALE_MAX_WORDS, load_vectors

IDS = [v["id"] for v in load_vectors()]


def extract(text):
    """Strip reasoning tags and code fences, return the outermost JSON object or None."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    text = re.sub(r"```(?:json)?", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        return json.loads(text[start:end + 1])
    except ValueError:
        return None


def validate(text):
    """Return (scores_dict, error, warnings). scores_dict maps id -> int; error is None if valid."""
    obj = extract(text)
    if obj is None:
        return None, "no parseable JSON object", []
    items = obj.get("scores") if isinstance(obj, dict) else None
    if not isinstance(items, list):
        return None, "missing 'scores' list", []
    scores, warnings, seen = {}, [], set()
    for it in items:
        if not isinstance(it, dict):
            return None, "non-object item", []
        vid, s = it.get("id"), it.get("score")
        if vid in seen:
            return None, f"duplicate id {vid}", []
        seen.add(vid)
        if vid not in IDS:
            return None, f"unknown id {vid!r}", []
        if isinstance(s, bool) or not isinstance(s, int) or not 0 <= s <= 3:
            return None, f"bad score for {vid}: {s!r}", []
        scores[vid] = s
        r = it.get("rationale", "")
        if not isinstance(r, str):
            warnings.append(f"{vid}: rationale not a string")
        elif len(r.split()) > RATIONALE_MAX_WORDS:
            warnings.append(f"{vid}: rationale {len(r.split())} words")
    missing = [i for i in IDS if i not in scores]
    if missing:
        return None, f"missing {len(missing)} ids (e.g. {missing[:3]})", []
    return scores, None, warnings
