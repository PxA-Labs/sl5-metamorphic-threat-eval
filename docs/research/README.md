# Research summary: Apart × SL5 hackathon (Dec 4–6, 2026)

> **Update 2026-12-04:** I6 was chosen. The current plan is `docs/plan/i6-final.md` (v5.1); see `docs/plan/README.md`. This file is the original idea-selection summary and is not updated further. Note that the pilot's "paraphrase ≈ real edits" headline (Surprise 1) may be a metric artefact (`docs/plan/research/stats-redteam.md` F1).


Status as of 2026-11-27. Produced by an AI research workflow. **Read the limitations below before relying on any number here.**

## Recommendation
**Build I6, "Signal or Noise?"** The question: when you change a frontier-AI facility's architecture (remove the data diode, add a colocation operator, drop dual authorisation), do LLM threat models change more than when you only reword the description?

Why this one:
- **It looks new.** Our searches found no prior metamorphic test of LLM threat modellers. Existing evaluations score coverage on fixed inputs (ACSE-Eval 2505.11565, Pourhanifeh 2605.10808, Adamov et al. 2605.23695).
- **It is falsifiable.** Expected deltas are pre-registered, and null edits give a noise floor.
- **It is mostly automatable**, and it ranked first with the panel, the tournament and the independent reviewer.
- **It absorbs two weaker ideas:** a decoy judge-calibration set (from I8) and a confidential-computing "false-assurance" edit (from I9).

**Safer alternative: I10**, a precondition audit of GPU and accelerator attacks against SL5. It has lower variance, a concrete defender deliverable and modest novelty. Choose it if the team is weaker on statistics and harness work.

**Third: I4, rescoped.** It becomes a Fireworks case study plus a hash-committed prospective prediction set. It is fragile, so **I3** (an actor-swap audit of SL5 controls against an AI-agent insider) is the plan B.

Details: [`ideas-ranked.md`](ideas-ranked.md).

## Surprises
1. **Paraphrase noise matches real architecture edits.** In the I6 pilot, rewording the description moved 8–12 RAND vector priorities. That is as much as or more than real edits moved them. Edit signal-to-noise was about 0.7–1.4 everywhere, including the network edit. If this survives a better judge, it is the headline.
2. **SL5 never says "single-tenant".** The architecture page and profile contain 0 instances of "tenant". SL5 isolates accelerators through signed-code approval (SI-7(15)) and itself names "composition attacks" as unsolved. So "the dedicated enclave negates co-tenant GPU attacks" is an assumption, not SL5 text.
3. **Two residual attack classes had no owning SL5 control in the I10 pilot:** grid workload-synchronisation, which appears only as an SL5 open question, and runtime rowhammer integrity of weights, where SL5 never mentions ECC or bit flips.
4. **The post-cutoff incident corpus barely exists.** CISA AA26-281A has no AI content. The Fireworks bulletins give about 6–10 attack steps.
5. **Citation errors were caught.** See [`analysis/citation-check.md`](analysis/citation-check.md).

## Pilot outcomes (tiny pilots; both ADJUST)

**I6: 7 variants × 3 runs × 3 models (qwen partial)**
- The pipeline works after fixes.
- Non-cyber signal-to-noise was 0.73–1.07, and the diode edit 1.22–1.44, so the predicted cyber/non-cyber split did not appear.
- The false-assurance edit showed no effect.
- Judge precision was about 67%.
- It cannot yet separate model insensitivity from instrument noise.

**I10: 6 papers (abstracts only) × 3 models × 3 runs**
- Strict negation 0/6, partial 5/6.
- 2 residuals had no owner.
- LLM extraction was accurate on easy fields (0.87–1.0). All 9 outputs miscoded the operator-versus-co-tenant attacker.
- The frozen arXiv query recalled 0 of 5 seed papers, so it must be rebuilt.

**Infrastructure:** mistral-large-4 and glm-5.3-flash (NIM) and Gemini were unusable in the pilots. Plan on nemotron (thinking off), gpt-oss-120b, qwen3.8, and Claude via headless Claude Code.

## Decisions you need to make
1. **I6 or I10 as the main project.** I6 has the higher ceiling and more measurement risk; I10 is safer, with modest novelty. Team size and statistics experience should decide this.
2. **Disclosure of I10's "no owning control" rows** (or any similar gap list): publish them at class level, or send them to the SL5 maintainers as a coordinated note? See [`human-checks.md`](human-checks.md) §2.
3. **Slot 3: rescoped I4 or I3.** Rescoped I4 needs a blind teammate; I3 needs none and has no corpus risk.

Also before Dec 4:
- Post the Discord prior-work questions.
- Recheck the RAND Table 5.1 counts against the PDF.
- Read arXiv 2408.11601 Table 3.
- Read the SL5 Threat Model and Open Questions pages in full.

## Limitations (please read)
- **Every rubric score is an AI estimate.** They come from LLM panels and an LLM reviewer. No human judge or domain expert has scored anything.
- **Novelty is relative to what we could find.** It was checked against web-searchable work, mostly from abstracts. Unpublished, paywalled or very recent work, and work in other communities, may exist. The Discord questions are meant to catch that.
- **The pilots were tiny:** n=3 runs or 6 papers. Claude was the only annotator, it designed the schemas and expected deltas, and no human kappa exists. Treat the pilot numbers as signs of feasibility, not findings.
- **The citation check was one automated pass**, at abstract level for papers. The RAND table and 2408.11601 Table 3 have not been checked against the full PDFs.
- **Some prior work was not re-verified.** Prior work named for the dropped ideas (Trail of Bits, CIS CDM, PERSEREC, the Comer & Young deck, etc.) came from gauntlet web searches.

## File index

**Top-level files**

| File | What it is |
|---|---|
| [`ideas-ranked.md`](ideas-ranked.md) | Top 3 in full: pitch, hypotheses, verified prior work, ground truth, method, metrics, pilot, 48-hour plan, AI-estimated scores, critique, risks, dual-use notes |
| [`human-checks.md`](human-checks.md) | Discord questions, dual-use decisions, facts to recheck |
| [`_context.md`](_context.md) | Shared brief and ground rules for the research agents |

**Analysis**

| File | What it is |
|---|---|
| [`analysis/ideas-all.md`](analysis/ideas-all.md) | All 10 ideas plus 3 early drops, with gate results and fates |
| [`analysis/citation-check.md`](analysis/citation-check.md) | Verification log for every reference |
| [`analysis/gap-map.md`](analysis/gap-map.md) | Gaps G1–G11 (SL5 needs × literature silence × data availability) |
| [`analysis/independent-review.md`](analysis/independent-review.md) | Outside-style review of the top 3 |

**Recon**

| File | What it is |
|---|---|
| [`recon/`](recon/) | SL5 standard and activity, incidents, field agendas, last-30-days scan, past Apart winners, judges |

**Pilots**

| File | What it is |
|---|---|
| [`pilots/idea-1/`](pilots/idea-1/) | I6 pilot: code, inputs, pre-registration, raw outputs, `verdict.md` |
| [`pilots/idea-2/`](pilots/idea-2/) | I10 pilot: frozen query, SL5 hashes, extraction runs, `verdict.md` |
