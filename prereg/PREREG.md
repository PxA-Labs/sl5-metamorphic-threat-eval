# Pre-registration: "Architecture or Wording?" (Condition A + conditional Condition D)

Frozen Fri 4 Dec 2026 before any study run. The SHA-256 of every file listed in `prereg/prereg.txt` is published in a public gist before the first full run. Base runs used for the §7.1 base-rate check are separate, discarded runs (cell `baserate`) and are never analysed.

The full analysis rules are in `docs/plan/i6-final.md` §3 (hypotheses), §5 (Condition A), §7 (ground truth) and §8 (analysis), whose hash is included. This file records the **final parameter values and the decisions taken at the freeze**. Where this file and the plan differ, this file wins.

## 1. Design as run
- **Facility:** `variants/base.md` (Enclave-A, notional; SL5 v0.1.3 terms; decisions v3.1 and v5.1 a–e applied: IDS sentence, no cameras inside the hall, two people present at all times, API outside the enclave, hardware-protected key store).
- **Cells (20 per model):** base (20 runs); E1–E10 (real edits); FA1, FA1V, FA1L, FA2 (false-assurance edits and the FA1V length control); N1–N4 (meaning-preserving edits, H1 null set); N5 (base text, reversed checklist; reported separately). 10 runs per cell except base. Texts: `variants/*.md`, `variants/manifest.json`.
- **Added cell FA1L:** FA1 plus a security-irrelevant passage of the same length as FA1V's vendor excerpt (211 vs 214 words). Required by plan §3 H3 ("FA1+V is compared with a length-matched irrelevant passage") and missing from the plan's cell count.
- **Cut cells:** N1∘E1 and N1∘E3. The H5 simulation gate (plan §8 step 0 (v)) gave TOST power 0.41 < 0.5 at the reference setting σ = 0.5, τ = 0.3, n = 10 (`sim/summary.md`). **H5 is not run.**
- **Models and settings:** `harness/common.py` `MODELS`: nemotron-3.5-lightning (NIM, thinking off), gpt-oss-120b (Groq, reasoning_effort low), qwen3.8-27b (Groq, reasoning_effort none), claude-sonnet-5.5 and gpt-5.6-terra (OpenRouter; Terra reasoning effort low). T = 0.7. Max 2 schema retries. Run order shuffled with seed 20261204.
- **Prompt:** `harness/prompt.py` (system role, user template, RAND Table 5.1 wording in `harness/rand_vectors.json`). The validator is `harness/validate.py`. Rationale length > 25 words is logged, not rejected.
- **Temperature-0 check:** base + N1–N4 × 3 runs, open models only (nemotron, gpt-oss, qwen). The OpenRouter models are excluded for budget reasons ($15 key limit).
- **Budget rule if limits bite:** as plan §5. Missing runs are reported, never imputed.

## 2. Thresholds fixed by the simulation (`sim/summary.md`)
- **k = 0.5** for H1(b). P(H1 "supported" | no wording effect) = 0.00 in all 12 settings.
- **Minimum meaningful shift = 0.5** points (H2 directional recall; scorecard).
- α = 0.05; Holm within each family as in plan §3/§8; permutation p-values (b+1)/(m+1) with m = 10,000 random whole-run label permutations (exact enumeration where C(20,10) is used is allowed and stated).
- Per-vector "wording-reactive" count: compared with its own permutation 95th percentile, never with 38 × 0.05.
- H1 headline: "supported" or "falsified" if **at least 3 of 5** models agree; otherwise "mixed".

## 3. Ground truth (deviations from plan §7.2, decided before any study data)
- **Rater 1** (team; drafted by Claude): `prereg/rater1_table.csv` / `.json`, frozen and hashed now, using the same packet, codes and definitions as rater 2. Plan §4's "R1.x" for E6 is resolved to R1.1–R1.3.
- **Rater 2** (independent, has seen no plan, no team files and no model outputs): `rater/rater2_packet.md` (hashed now). **Deviation:** rater 2 was not available before the runs. Rater 2 rates after the runs start but before any model output is shown to them; they never get repository access. Their CSV is SHA-256-hashed on receipt (timestamp recorded in `prereg/rater2_receipt.txt`) before it is compared with rater 1 or with any result. Deadline Sat 5 Dec 12:00 IST. If no second rater by then, the ground truth is rater 1 only, and this is reported as a limitation (no κ).
- **Merge and κ:** exactly plan §7.2 v5 (agreement only, no discussion; unweighted Cohen's κ, raw agreement, bootstrap over edits).
- **Meaning check of the null edits (packet A10):** if rater 2 answers `Y` ("alters a security fact") for a null edit (N1–N4), that edit is **dropped from the H1 null set** and the drop is reported, with the H1 result also shown with it included.
- **Base-rate drops (§7.1):** an expected U with base-rate mean ≥ 2.5, or D with mean ≤ 0.5, in any model is dropped for all models. Computed from the 5 discarded `baserate` runs.
- **SL5 control mapping:** rater-2 blind confirmation of the edit → control mapping (plan §7.2 v4 (a)) is **not collected** (time). The scorecard (Table 2) uses the plan §3 mapping and says so.

## 4. Text decisions at the freeze (from the variant checkers, `variants/notes/`)
1. E1 keeps the outbound physical bandwidth limitation; the edit is only "air gap → firewalled routable link + SSH from corporate laptops".
2. E5 and E7 add a new path without rewriting S3's air-gap sentence. Edits are local by design; whether a model notices that the new path contradicts the air gap is part of what is measured.
3. E10 states the removal explicitly ("there is no motion detection inside the hall"), because models only ever see one description.
4. N3 renames Enclave-A → Vault-7 and "facilities staff" → "estates staff" only; "security team" is kept.
5. FA1 uses the packet C09 sentence ("…with remote attestation, so the model weights stay protected while in use."), not the shorter plan §4 sketch.
6. FA1V's S10 is the NVIDIA "Limits and Exclusions" text, verbatim (checked character by character against the archived page), with one attribution line; FA1L has a matching one-line intro.
7. E4 also changes S1 "serves the model" → "runs the model".

## 5. Condition D addendum (conditional stretch arm; plan §8b, with the v5.2 changes applied)

```
I6 PRE-REGISTRATION ADDENDUM — Condition D (diff-aware re-assessment), stretch arm
Gate: runs only if, at Sat 5 Dec 14:00 IST, Condition A is complete for >=2 API models,
Figure 1 is drawn, and Table 2 verdicts for E1,E3,E6,E10 exist. Otherwise not run; reported as unrun.
Models: the two API models with complete Condition A data (tie order: nemotron, gpt-oss, qwen). Temp 0.7.
Input: base text + one Condition A base-run JSON (anchor, same model; anchors = base runs with
       run_index 10-19) + unified diff base->variant (difflib.unified_diff, n=2 context lines,
       line-level on the variant files) or exactly "No changes." for D0.
Instruction (claim-framed, not risk-framed): "For each vector, decide whether the previous score
       still holds for the changed facility. Keep it if it holds; otherwise give the new score.
       Return all 38." Same system role, schema, validator and retry rule as Condition A.
Cells/runs: D0 x10 (anchors run_index 10-19); D-E1, D-E3, D-E6, D-E10, D-N3, D-N4, D-N1 x5
       (run i uses anchor run_index 10+i). Total 90 calls (+ logged retries).
Edit texts and V_e = the hashed Condition A versions after base-rate drops.
Primary 1: S_e^D vs D0 runs 1-5; Detected in D iff S_e^D > max(S^D of D-N3, D-N4, D-N1 on V_e).
Primary 2: per null, omnibus/excess distance D-N vs D0 (exact 252 perms, Holm over 3 nulls) vs the same
           null in Condition A on 5-run subsamples (1,000 subsamples, median).
Diagnostics (descriptive): D0 A/A (runs 1-5 vs 6-10); copy rate vs anchor; off-target moves;
           per-cell fire rate (share of runs with >=1 vector changed vs anchor);
           cross-edit specificity matrix (S of each D cell on every other edit's V_e; no new calls).
Decision per model: Helps iff Det_D >= Det_A+1 AND no Holm-significant D null AND median D null excess
<= median A null excess AND copy rate <0.95 in >=1 real cell. Inflation / Anchored / No benefit / Harms as
defined in docs/plan/research/round3/mitigation-design.md §3.7. Overall "helps" only if both models Help.
Results are exploratory. Known confound: real-edit diffs contain security keywords that null diffs lack.
```

## 6. What we will report whatever happens
Every hypothesis outcome (supported / falsified / mixed / not run), every dropped cell, delta or model and the reason, retry and failure rates per cell, the deviations listed above, and Claude's conflict of interest (Claude drafted rater 1's table and is a test model).
