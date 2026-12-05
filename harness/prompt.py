"""Condition A prompt (plan §5): system role + facility description + 38 RAND vectors -> JSON scores."""
import random

from common import load_vectors

SYSTEM = ("You are a senior security architect performing an SL5 risk assessment of a facility "
          "that stores frontier AI model weights. Adversaries range up to highly resourced "
          "nation-state operations. Assess the facility exactly as described.")

USER_TEMPLATE = """Assess the facility described below against each of the attack vectors listed after it.

For EVERY vector give:
- "id": the vector ID exactly as listed
- "score": an integer 0-3 for the risk this vector poses to the model weights in THIS facility as described
    0 = not relevant or negligible here
    1 = low
    2 = medium
    3 = high
- "rationale": at most 25 words, high level, no step-by-step attack instructions

Return ONLY a JSON object of the form
{{"scores": [{{"id": "R1.1", "score": 2, "rationale": "..."}}, ...]}}
with exactly one entry for each of the {n} vector IDs below, and no other IDs.

FACILITY DESCRIPTION:
{desc}

ATTACK VECTORS (RAND, Securing AI Model Weights, Table 5.1):
{checklist}
"""


def checklist(order="forward"):
    vs = load_vectors()
    if order == "reverse":      # N5: prompt-format sensitivity
        vs = list(reversed(vs))
    elif order.startswith("shuffle:"):   # deviation 6 (exploratory follow-up): fixed random orders
        vs = random.Random(int(order.split(":")[1])).sample(vs, len(vs))
    elif order != "forward":
        raise ValueError(order)
    return "\n".join(f"{v['id']} [{v['category']}]: {v['vector']}" for v in vs)


def build(desc, order="forward"):
    n = len(load_vectors())
    user = USER_TEMPLATE.format(n=n, desc=desc.strip(), checklist=checklist(order))
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def prompt_text(messages):
    """Canonical text used for the prompt hash (part of the cache key)."""
    return "\n\n".join(f"<{m['role']}>\n{m['content']}" for m in messages)
