"""Write prereg/prereg.txt: SHA-256 of every pre-registered file, plus one combined hash.

  python3 tools/hash_prereg.py
"""
import glob
import hashlib
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATTERNS = ["prereg/PREREG.md", "prereg/rater1_table.csv", "prereg/rater1_table.json", "prereg/baserate_drops.json",
            "rater/rater2_packet.md", "variants/manifest.json", "variants/*.md",
            "harness/*.py", "harness/rand_vectors.json", "sim/simulate.py", "sim/results.json",
            "sim/summary.md", "docs/plan/i6-final.md", "docs/plan/research/round3/mitigation-design.md"]


def main():
    files = sorted({os.path.relpath(p, ROOT) for pat in PATTERNS for p in glob.glob(os.path.join(ROOT, pat))})
    lines = []
    for f in files:
        with open(os.path.join(ROOT, f), "rb") as fh:
            lines.append(f"{hashlib.sha256(fh.read()).hexdigest()}  {f}")
    combined = hashlib.sha256("\n".join(lines).encode()).hexdigest()
    body = "\n".join(lines) + f"\n\nCOMBINED  {combined}\n"
    with open(os.path.join(ROOT, "prereg", "prereg.txt"), "w") as fh:
        fh.write(body)
    print(body)


if __name__ == "__main__":
    main()
