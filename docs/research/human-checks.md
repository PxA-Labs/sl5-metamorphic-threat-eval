# Human checks before the hackathon (Dec 4–6, 2026)

These are things an AI pass cannot settle. Please do them yourself.

## 1. Paste-ready Discord questions (one per top idea)

Each question is deliberately generic. It does not reveal our hypotheses, pilot results or the SL5 angle.

**I6 (metamorphic testing)**
> Hi all, quick prior-work question: does anyone know of work that tests whether LLM-based threat-modelling tools change their output when the *system description* changes in a security-relevant way, compared with when it is just reworded? Most evals I've seen score coverage on a fixed input. Papers, blog posts or tools all welcome. Thanks!

**I10 (accelerator attack preconditions)**
> Does anyone know of a survey or SoK that tabulates the *attacker preconditions* (co-tenancy, privileges, shared resource, physical access) of recent GPU/accelerator side-channel and rowhammer papers, ideally checked against a specific deployment model rather than generic cloud? I know of Wang & Oswald's 2024 CPU-GPU TEE survey. Is there anything more recent or more systematic?

**I4 (post-cutoff anticipation)** (ask only if you keep I4)
> Has anyone seen evaluations that score LLM-generated threat models against real incidents disclosed *after* the model's training cutoff, or prospective prediction sets that were committed and scored later? I'm looking for prior work on the forecasting validity of threat models rather than coverage.

## 2. Borderline dual-use items needing a human decision

| Item | Why it is borderline | Default we propose |
|---|---|---|
| I10's "residual attack class with **no owning SL5 control**" rows | In effect a prioritised gap list for the exact facility class being defended. The independent reviewer rated dual-use as "moderate". | Publish class-level rows only (e.g. "runtime weight integrity against DRAM bit-flips by an approved workload"), with no paper-specific recipe. **Decide:** publish in the main paper, or send it as a coordinated note to the SL5 maintainers under their disclosure process? |
| I6's failure gallery | Model-generated threat text could contain step-level narratives. | Release RAND IDs and statistics only. A human screens each example quote. |
| I4's prospective prediction set | A ranked list of likely future attack vectors on AI infrastructure. | Publish only the hash until disclosure, at vector level, with no named targets. |
| I4's attribution language for Fireworks | Rule 3 allows only publicly attributed adversaries. | Quote Fireworks exactly ("links to a cybercriminal threat actor group… 'LLMJacking'"). Name no further actors. |
| Plan B I3: per-control "weak loop element" list | A mild roadmap for an AI-agent insider. | Frame findings as architecture separation (keep AI workloads away from compliance and feedback infrastructure), not as procedures. |

Also re-read `docs/hackathon/08-rules-and-ethics.md` once against the final plan.

## 3. Facts to recheck before Dec 4

**Sources**
1. **RAND Table 5.1**: confirm the 38 vectors and the per-category counts (4+4+4+3+5+3+7+3+5) against the PDF. The RAND page blocks curl; it confirms "38 meaningfully distinct attack vectors". The local transcription is in `recon/field-agendas.md` §2.2.
2. **arXiv 2408.11601, Table 3**: confirm whether it already has precondition columns. So far this was seen only through a partial automated summary. It decides I10's novelty framing.
3. **SL5 Threat Model and Open Questions pages**, and the full control text: check whether SL5 already discusses co-located approved workloads, ECC or bit flips, or runtime weight integrity. If it does, I10's residual set shrinks.
4. **SL5 version**: confirm 0.1.3 is still current (the profile was last modified 2026-11-13; SL5 changes monthly). Re-hash the profile and PDF on Dec 4. Current sha256 prefixes: profile `a09766b4587e65db`, PDF `2093be1b06660610`.
5. **NVIDIA CC threat-model page**: re-snapshot it, since the page is versioned. The pilot hash prefix is `754cc8bdb43d5d12`.

**Dates and labels**
6. **Fireworks bulletin dates**: the page says the earlier bulletin was published on Oct 9 but also refers to an "October 10 bulletin". Quote both exactly.
7. **GTIG LLMjacking date**: the page says Nov 3, 2026; Fireworks says Nov 2. Cite the page.
8. **CISA AA26-281A has no AI content.** Do not call it an AI-infrastructure advisory. AA26-251A (on distillation by AI companies, Sep 8) appeared in the sidebar but is **unread**. Read it before any use.

**Corrections and access**
9. **Citation fixes** already applied (details in `analysis/citation-check.md`):
   - 2605.23695 is **Adamov et al.**, not Jedrzejewski.
   - PentestEval (2512.14233) is not cutoff-split precedent.
   - The ExAnte PDF link is dead; use https://aclanthology.org/2026.eacl-long.72.
   - The CSA "your own code" quote was not found.
10. **Model access**:
    - mistral-large-4 and glm-5.3-flash on NIM failed in both pilots, so re-test them on Dec 3 or plan without them.
    - Gemini returned 503 or timed out.
    - Groq has per-minute output-token caps, so pace calls.
11. **Team size**: these plans assume 1–3 people and about 30 hours. I4 needs a teammate who does not read the incidents until hour 8.
