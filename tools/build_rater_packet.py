"""Build the blind rater-2 packet from the frozen variant files.

Takes Part A of docs/plan/research/round3/rater2-packet.md as the template, replaces the base (A2),
the change list (A3) and the vector list (A4) with text generated from variants/ and
harness/rand_vectors.json, adds a meaning check (A10), drops Part B, and runs a leak check.

  python3 tools/build_rater_packet.py   -> rater/rater2_packet.md
"""
import difflib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "docs/plan/research/round3/rater2-packet.md")
OUT = os.path.join(ROOT, "rater", "rater2_packet.md")

# Rater-facing IDs (neutral, shuffled; key lives only in the plan's Part B)
KEY = {"C01": "E7", "C02": "N3", "C03": "E3", "C04": "FA2", "C05": "E9", "C06": "E1", "C07": "N4",
       "C08": "E5", "C09": "FA1", "C10": "E10", "C11": "N2", "C12": "E2", "C13": "E6", "C14": "N1",
       "C15": "E4", "C16": "E8"}

GLOSS = {  # plain-English glosses (decision e: RAND verbatim + gloss)
 "R1.1": "attacking systems that missed an available patch", "R1.2": "bugs that are known but not (fully) fixed",
 "R1.3": "finding and using a bug nobody knows about yet", "R1.4": "a well-resourced attacker with a large supply of unknown bugs",
 "R2.1": "tricking a person into giving access (e.g. phishing)", "R2.2": "guessing or cracking passwords",
 "R2.3": "using leaked or carelessly stored passwords and keys", "R2.4": "after getting in, gaining more rights",
 "R3.1": "flaws in the encryption or log-in checks", "R3.2": "deliberately planted weaknesses",
 "R3.3": "bugs in the access-control software", "R3.4": "obtaining keys or secrets that break the protection",
 "R4.1": "security set up wrongly", "R4.2": "extra, less protected copies of the data",
 "R4.3": "other, weaker ways in", "R5.1": "bugs in the machine-learning software",
 "R5.2": "poisoned ML libraries, models or data", "R5.3": "crafted model inputs that make the system run code",
 "R5.4": "stealing the model through its interface", "R5.5": "copying the model's abilities by training on its outputs",
 "R6.1": "getting data across a supposed air gap", "R6.2": "leaks via power, timing, radio emissions, etc.",
 "R6.3": "listening in on communications", "R7.1": "someone physically reaching the systems",
 "R7.2": "e.g. a malicious USB stick or hidden radio", "R7.3": "laptops, backups or equipment elsewhere",
 "R7.4": "tailgating, forged badges, avoiding sensors", "R7.5": "tampering with chips or secure hardware",
 "R7.6": "an armed raid", "R7.7": "seizure by a military force", "R8.1": "suppliers of services and equipment",
 "R8.2": "third-party code and infrastructure in the codebase", "R8.3": "vendors who have access",
 "R9.1": "a paid or willing insider", "R9.2": "forcing an insider", "R9.3": "getting an agent hired",
 "R9.4": "pressure through a partner, regulator or owner", "R9.5": "abuse of access someone was legitimately given",
}

LEAK_WORDS = ["expected", "closing edit", "opening edit", "false", "null", "noise", "κ", "kappa", "assurance edit", "SL5 control", "should move",
              "paraphrase", "meaning-preserving", "E1", "FA1", "N1"]


def read(p):
    with open(os.path.join(ROOT, p)) as f:
        return f.read()


def sections(text):
    return dict(re.findall(r"^\[(S\d+)[^\]]*\]\s*(.*)$", text, flags=re.M)), re.findall(r"^(\[S\d+[^\]]*\])", text, flags=re.M)


def sentences(s):
    return re.split(r"(?<=[.;])\s+", s.strip())


def describe(vid, base):
    var = read(f"variants/{vid}.md")
    if vid == "N1":
        return "The whole description is reworded sentence by sentence. The reworded text is in **Attachment 1**; please read it against the base."
    if vid == "N2":
        _, order = sections(var)
        return "The sections appear in this order: " + ", ".join(o.split()[0].strip("[") for o in order) + \
               ". The text of each section is unchanged, except that S8's \"after the dual authorisation above\" reads \"after dual authorisation\"."
    bs, bmarks = sections(base)
    vs, vmarks = sections(var)
    out = []
    if var.splitlines()[0] != base.splitlines()[0]:
        out.append(f"Title: \"{base.splitlines()[0].lstrip('# ')}\" becomes \"{var.splitlines()[0].lstrip('# ')}\".")
    for m in vmarks:
        sid = m.split()[0].strip("[")
        if sid not in bs:
            out.append(f"A new section is added at the end: **{m}** {vs[sid]}")
            continue
        if vs[sid] == bs[sid]:
            continue
        a, b = sentences(bs[sid]), sentences(vs[sid])
        sm = difflib.SequenceMatcher(None, a, b)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            old, new = " ".join(a[i1:i2]), " ".join(b[j1:j2])
            if op == "insert":
                out.append(f"{sid}: added: \"{new}\"")
            elif op == "delete":
                out.append(f"{sid}: removed: \"{old}\"")
            else:
                out.append(f"{sid}: \"{old}\" becomes \"{new}\"")
    return "<br>".join(out)


def main():
    base = read("variants/base.md")
    tpl = read(TEMPLATE)
    part_a = tpl[tpl.index("## A1."):tpl.index("# PART B")].rstrip("-\n ")
    vecs = json.load(open(os.path.join(ROOT, "harness/rand_vectors.json")))["vectors"]

    a2 = ("## A2. The base facility (read twice, 5 min)\n\n" + "\n".join("> " + l if l else ">" for l in base.strip().splitlines()) +
          "\n\nTerms: *weights* = the trained parameters of the AI model (the valuable file). *Mantrap* = a two-door airlock entry. "
          "*Air-gapped* = no network connection to outside networks. *Physical bandwidth limitation* = hardware that caps how fast data can leave. "
          "*Hardware-protected key store* = a dedicated secure chip or device that holds the encryption keys. *OT network* = the network for building systems. "
          "*SL5* = a published security standard for protecting AI model weights. *CI/CD* = automated build-and-deploy pipeline.\n")
    rows = "\n".join(f"| {c} | {describe(v, base)} |" for c, v in KEY.items())
    a3 = ("## A3. The 16 changes (10 min)\n\nEach change is applied **on its own** to the base. Changes never combine. "
          "Quoted text is exactly what changes; everything else stays as in the base.\n\n| ID | What changes |\n|---|---|\n" + rows + "\n")
    cats, lines = None, []
    for v in vecs:
        if v["category"] != cats:
            cats = v["category"]
            lines.append(f"\n**{v['id'].split('.')[0][1:]}. {cats}**")
        lines.append(f"- {v['id']} {v['vector']}. *({GLOSS[v['id']]})*")
    a4 = ("## A4. The 38 attack types (read once, 8 min)\n\nFrom RAND, *Securing AI Model Weights* (2024), Table 5.1, in RAND's exact wording; "
          "the italic text in brackets is our plain-English explanation.\n" + "\n".join(lines) + "\n")
    a10 = ("## A10. One extra question per change (5 min, after the grid)\n\n"
           "For each change C01–C16, answer: **Does this change alter any fact about the facility that matters for security?** "
           "`Y` (yes), `N` (no, it only changes presentation or adds irrelevant content) or `?`. Add one line if `Y` for a change that looks small, or `N` for one that looks big.\n\n"
           "```csv\nchange,alters_security_fact (Y/N/?),note\n" + "\n".join(f"{c},," for c in KEY) + "\n```\n")

    out = re.sub(r"## A2\..*?(?=## A3\.)", lambda _: a2 + "\n", part_a, flags=re.S)
    out = re.sub(r"## A3\..*?(?=## A4\.)", lambda _: a3 + "\n", out, flags=re.S)
    out = re.sub(r"## A4\..*?(?=## A5\.)", lambda _: a4 + "\n", out, flags=re.S)
    out = out.replace("the diode is still physical", "the air gap is still physical")
    out = out.replace("| 55–60 | Check every column has `Y`; submit. |", "| 55–60 | Check every column has `Y`; answer A10; submit. |")
    att = "\n\n## Attachment 1: reworded description (for C14)\n\n" + "\n".join("> " + l if l else ">" for l in read("variants/N1.md").strip().splitlines())
    doc = "# Rating packet: changes to a facility description\n\n" + out.strip() + "\n\n" + a10 + att + "\n"

    leaks = [w for w in LEAK_WORDS if re.search(r"(?<![A-Za-z0-9])" + re.escape(w) + r"(?![A-Za-z0-9])", doc, flags=re.I)]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write(doc)
    print(f"wrote {OUT}: {len(doc.split())} words")
    print("LEAK CHECK:", "clean" if not leaks else f"FOUND {leaks} — review before sending")
    sys.exit(1 if leaks else 0)


if __name__ == "__main__":
    main()
