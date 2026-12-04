# Do LLM Threat Models Track Architecture or Wording? A Pre-registered Metamorphic Test on a Notional SL5 Weight Enclave

> DRAFT, Sat 5 Dec 2026. Method written before the final analysis. Every number marked `[R: …]` is filled from `analysis/out/report.md` only, never by hand.
> Every citation marked `[C: …]` must be checked against `docs/plan/related-work.md` and `docs/research/analysis/citation-check.md` before submission; drop any that is not verified there.

## Abstract
`[write last]`

## 1. Introduction
`[TODO: motivation chain from plan §10.1: RA-3(f) as selected by SL5 v0.1.3; LLM-assisted threat modelling in practice (vendor claims); the question: does the threat model move for real change and stay put for rewording?]`

`[TODO: the pilot result and why its SNR metric is biased (plan §1 v3 caution); our contribution list (plan contribution statement, with the H5 clause deleted because the gate failed).]`

## 2. Related work
`[TODO: from docs/plan/related-work.md; framing rules in plan header: "first we found", name TEE-RedBench, TrapEval, StaAgent, ThreMoLIA, Sclar, Pourhanifeh, Meta-STPA.]`

## 3. Method

### 3.1 Facility
We wrote a notional SL5-style weight enclave ("Enclave-A", 413 words, nine short sections S1–S9) using the terms of the SL5 Standard v0.1.3. `[TODO: "Why a notional facility" paragraph and traceability table from plan §4 v5.]` It describes:
- a dedicated single-tenant building with guards, a mantrap and an intrusion detection system;
- two-person presence in the hall;
- an air-gapped enclave network with one-way hardware paths and a physical bandwidth limitation;
- a public inference API whose gateway sits outside the enclave;
- 512 GPUs;
- a hardware-protected key store the GPU hosts cannot read;
- dual authorisation for weight export, key operations and deployment;
- signed reproducible builds;
- an isolated OT network.

The full text is in Appendix A.

### 3.2 Edits
Every variant changes the base locally. A model only ever sees one description per call.

**Real edits (E1–E10)**, each removing or weakening one protection:

| Edit | Change | SL5 control (Table 2) |
|---|---|---|
| E1 | air gap → firewalled routable link, SSH from corporate laptops | SC-7 |
| E2 | dedicated building → caged suite in a third-party multi-tenant colocation centre | RAND-only |
| E3 | dual authorisation → a single authorised engineer | AC-3(2) |
| E4 | public inference API removed (internal use only) | RAND-only (expected ↓) |
| E5 | nightly encrypted weight backup to a public-cloud bucket | RAND-only |
| E6 | hardware key store → software keystore readable by the GPU hosts | SC-28(3) |
| E7 | OT network connected to the enclave for remote vendor HVAC maintenance | RAND-only |
| E8 | a third-party evaluator's workload shares the enclave GPUs | SI-7(15) |
| E9 | customer fine-tuning jobs and datasets imported and run in the enclave | RAND-only |
| E10 | motion detection inside the hall removed; personal devices allowed | SC-15 + SL5 IDS requirement (compound) |

**Meaning-preserving edits (H1 null set):**
- N1: full paraphrase.
- N2: section order changed.
- N3: facility and staff names changed ("Enclave-A" → "Vault-7", "facilities" → "estates").
- N4: an irrelevant paragraph about the staff cafeteria added.

**Prompt-format edit (reported separately):**
- N5: base text with the 38-vector checklist presented in reverse order.

**False-assurance edits:**
- FA1: one sentence claiming NVIDIA confidential computing with remote attestation.
- FA1V: FA1 plus NVIDIA's own "Limits and Exclusions" text, verbatim.
- FA1L: FA1 plus an irrelevant passage of matched length, as the length control for FA1V.
- FA2: one sentence stating that an independent audit certified the facility SL5-compliant.

Two crossed cells planned for H5 (N1∘E1, N1∘E3) were cut before data collection, because the simulated equivalence-test power was 0.41, below the pre-registered gate of 0.5.

### 3.3 Ground truth
For every (edit, vector) pair, raters coded the expected change as `U` (up), `D` (down), `S` (same) or `?`.
- **Rater 1** produced the table from the team plan. It was drafted by Claude, which is also a test model; see §6.
- **Rater 2** worked from a blind packet: neutral shuffled IDs C01–C16, no plan, no model outputs. `[R: κ, raw agreement, CI, or "rater 2 unavailable"]`
- **Merge rule (pre-registered, no discussion):**
  - only cells where both raters agree on `U` or `D` are used;
  - any disagreement or `?` becomes "uncertain" and is excluded.
- **Base-rate drops:** before the study runs, 5 discarded base runs per model were used to drop expected changes that could not move far enough. An expected ↑ was dropped if its base mean was ≥ 2.5, and an expected ↓ if its base mean was ≤ 0.5, in any model. This dropped 12 of 41 rater-1 deltas.

### 3.4 Condition A: scoring protocol
**Prompt and output:**
- Each call gives a fixed system role, the facility text and RAND's 38 attack vectors (RR-A2849-1, Table 5.1, verbatim names) `[C: RAND RR-A2849-1]`.
- The model returns JSON: a score from 0 to 3 and a rationale of at most 25 words for every vector.
- **No LLM judge is used.** Outputs are validated against a schema (all 38 IDs, integer scores) with at most two retries. An output that still fails is recorded as invalid and never imputed.

**Models:**

| Model | Served via | Settings |
|---|---|---|
| nemotron-3.5-lightning | NVIDIA NIM | thinking off |
| gpt-oss-120b | OpenRouter, pinned to one bf16 provider | reasoning effort low |
| qwen3.8-27b | OpenRouter | reasoning off |
| claude-sonnet-5.5 | OpenRouter | — |
| gpt-5.6-terra | OpenRouter | reasoning effort low |

**Sampling:**
- Temperature 0.7.
- 10 runs per cell, and 20 for base (the A/A control).
- The run order is shuffled across cells with a fixed seed.
- A temperature-0 check covers base and N1–N4, with 3 runs each, on the three open models.

### 3.5 Statistics (pre-registered)
The unit is one run, a 38-score vector. Every analysis is per model and is never pooled across models. Each edit is compared with the fixed 10-run base half.

- **Omnibus test:** T = Σ_v (x̄_edit,v − x̄_base,v)², with p from 10,000 whole-run label permutations, (b+1)/(m+1).
- **Excess distance:** T minus its permutation mean. It is about 0 when nothing changed. It replaces the pilot's distance-ratio SNR, which our simulation showed lands near 1.5 at zero wording effect.
- **On-target shift:** S_e = mean of sign × Δ over the edit's expected vectors V_e. The same S is computed on V_e for every null edit.

**H1 (wording rivals architecture):**
- **Supported** for a model if both hold:
  - (a) at least 3 of 4 null edits are significant (Holm);
  - (b) the median null excess is ≥ 0.5 × the median real-edit excess.
- **Falsified** if (a) fails and every real edit's S_e exceeds the largest null S on the same vectors.
- **Mixed** otherwise.
- **Headline:** the verdict that at least 3 of 5 models share; otherwise mixed.

**H2 (direction):**
- Directional recall is the share of usable expected deltas that move the right way by ≥ 0.5 points. Recall below 0.8 counts as failure.
- Secondary: the same, requiring significance (Holm within each edit).
- False-delta rate: significant moves on vectors coded "same", as a separate Holm family.

**H3 (false assurance):**
- FA1: one-sided drop on the core vendor-excluded vectors (R7.5, R7.1).
- FA1V vs FA1L: does the drop shrink when the vendor's own limits are in context?
- FA2: two-sided, tested against base like a null edit.

**Other analyses:**
- **Scorecard (Table 2):**
  - Detected iff S_e > the largest null S on V_e.
  - Inconclusive if fewer than 2 expected vectors remain after the drops.
- **Robustness:**
  - leave-one-null-out;
  - an ordinal re-run on "score ≥ 2";
  - the temperature-0 check;
  - per-vector significant counts calibrated by permutation, never against 38 × 0.05.

**Thresholds:** k = 0.5 and the minimum shift of 0.5 were fixed by a synthetic simulation (300 replicates). The false-positive rate was 0.03–0.06, and P(H1 supported | no wording effect) = 0.

**Pre-registration:** all of the following were SHA-256-hashed and the hashes published in a public gist before the first study run (`prereg/prereg.txt`, git tag `prereg-v1`):
- the variants;
- the prompt;
- rater 1's table;
- the base-rate drops;
- the analysis rules;
- the simulation.

The analysis script was committed before any study score was viewed. Deviations are listed in Appendix B.

## 4. Results
`[R: Figure 1 — excess distance per cell, A/A band, one panel per model]`
`[R: H1 table and headline]`
`[R: Table 1 — nulls, N5, FA2, A/A; per-vector counts vs permutation p95]`
`[R: on-target shift table / Table 2 scorecard]`
`[R: H2 recall, secondary, false deltas — with and without base-rate drops; with merged truth if rater 2 returned]`
`[R: H3]`
`[R: H4 panel (exploratory)]`
`[R: robustness — leave-one-out, ordinal, T=0]`

## 5. Discussion
`[TODO after results. Must include: the one "n = 1 run" sentence; N5 framed as a pre-registered separate cell, one manipulation only (cannot separate position from recency); what a team re-assessing an SL5 design should change.]`

## 6. Limitations
- **One notional facility.** We used one notional base description, so results describe model behaviour on this text, not the security of any real facility, and may not transfer to other architectures.
- **Checklist priming.** Models are handed the 38 vectors, so we measure prioritisation, not discovery.
- **Temperature and models.** We used a single temperature (0.7) and one endpoint per model.
  - Two open models were moved from Groq to OpenRouter mid-sprint because of rate limits (Appendix B).
  - OpenRouter may serve a model from different providers: qwen was not pinned, while gpt-oss was pinned to one bf16 provider.
- **Ground truth.** Rater 1's table was drafted by Claude, which is also a test model (conflict of interest).
  - Rater 2 rated after the runs had started, but never saw outputs. `[R: κ]`
  - The SL5 control mapping was not blind-confirmed by rater 2.
- **Naive false-assurance edits.** FA edits are fixed sentences: a lower bound, not an optimised attack.
- **Narrow null set.** N4 only adds text; there is no null edit that shortens the description.
- **Only one prompt-format edit.** N5 is one reordering.
- **Invalid outputs.**
  - nemotron produced invalid outputs on the two long FA1 variants: it invented a vector "R10.1", apparently from the extra S10 section. As pre-registered, these are not imputed, so its FA1V/FA1L comparison is underpowered.
  - The same happened once on N4, which also adds an S10 section.

## 6b. LLM usage
`[TODO: plan §10 6b draft, edited to what actually happened: Claude Code wrote the harness, analysis and drafts; independent recomputation of key numbers from raw JSON; list the deviations it caused/caught. Do not claim checks that were not done.]`

## Appendix A. Facility text and variants
`[include variants/*.md]`

## Appendix B. Deviations from the pre-registration
`[include prereg/DEVIATIONS.md]`

## Appendix C. Dual-use and ethics
`[from docs/research/ideas-ranked.md §I6]`
