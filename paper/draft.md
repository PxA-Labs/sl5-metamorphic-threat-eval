# [TITLE: yours to choose; see options in the note below]

> **DRAFT, Sat 5 Dec 2026, in the order of the official Apart template.**
> - Sprint rules: up to 8 pages excluding references and appendices; abstract "written by your team"; a theory-of-change paragraph at the start; a required appendix "Limitations and Dual-Use / Ethical Considerations"; made-up results or references can disqualify.
> - `NOTES FOR AUTHOR` blocks are facts and pointers only. Replace them with your own prose.
> - `[C: …]` = citation still to check against the source before submission.
> - Every number comes from `analysis/out/report.md` or `analysis/out/followup.md`.
>
> **Title options:**
> 1. "Shuffle the Checklist, Move the Threat Model: A Pre-registered Metamorphic Test of LLM Risk Assessment for an SL5 Weight Enclave"
> 2. "Do LLM Threat Models Track Architecture or Wording? …" (the current working title)
> 3. "Architecture or Wording? …"

[Author name] · Graphic Era (Hill) University · *With* Apart Research

## Abstract
`NOTES FOR AUTHOR (required: 150–250 words, written by you; write it last).` Cover four things:
- **Problem:** LLM-assisted re-assessment, i.e. updating the risk assessment when the system changes, as RA-3(f) requires.
- **Approach:** a pre-registered metamorphic test with these parts:
  - 10 real edits, 4 rewordings, 1 checklist reversal and 4 false-assurance edits;
  - 5 models, with 10 runs per cell;
  - scores over RAND's 38 attack vectors;
  - permutation tests.
- **Key results** (choose from these):
  - the H1 verdict is mixed, with models diverging;
  - reversing the checklist is significant in 5 of 5 models;
  - shuffles replicate in at least 3 of 5 models (exploratory) and usually exceed most real edits, with no positional pattern;
  - directional recall is 0.14–0.48, failing the 0.8 pass mark in every model;
  - the scorecard detects between 1 and 10 of 10 edits, depending on the model;
  - FA2 lowers gpt-5.6-terra's scores.
- **Takeaway:** what an SL5 assessor using an LLM should do.

## 1. Introduction
`NOTES FOR AUTHOR: please write this section in your own words. Below are the facts and verified sources you can use.`

- **Theory of change (required: a short paragraph at the start).**
  - SL5 selects NIST SP 800-53 RA-3. Part (f) of RA-3 requires the risk assessment to be updated "when there are significant changes to the system, its environment of operation, or other conditions" `[C: SL5 v0.1.3 §3.8, pdf p38–39; attribute the wording to NIST, as selected by SL5]`.
  - Teams are starting to hand this re-assessment to LLMs. Vendors market AI that detects architecture changes and updates threat models: ThreatModeler NexusAI, Apiiro, AWS Threat Designer "replay"/versioning. These are vendor claims with no published evaluation `[C: URLs in docs/plan/related-work.md row 32]`. Practitioners also propose threat-model diffing (Ravindra, USENIX Security '26 talk).
  - Such re-assessment is only safe if the threat model moves when the architecture changes and stays put when only the wording changes.
  - Our result helps defenders in two ways:
    - a judge-free regression suite an SL5 team can run before trusting a model for re-assessment;
    - concrete protocol rules: average scores over several runs and several checklist orders, and ignore unverifiable assurance claims.
- **Why it matters for frontier AI infrastructure:**
  - RAND's weight-security report lists 38 attack vectors and five security levels (Nevo et al., 2024).
  - SL5 is the level meant for nation-state attackers.
  - A noisy assessor can either miss real regressions or create alarm-fatigue churn.
- **The failure mode:** an assessor whose scores react to wording, ordering or sampling noise as much as to real change.
- **Contributions** (draft list for you to edit; framing rules: say "first we found", and don't claim that wording sensitivity or the real-vs-equivalent design is new):
  1. A pre-registered, judge-free metamorphic test on a system-level description. Real edits are compared with meaning-preserving edits, and each model's own sampling noise is the baseline, using permutation calibration and an A/A control.
  2. Evidence from 5 models that checklist order moves SL5 risk scores:
     - pre-registered: reversing the checklist is significant in 5 of 5 models;
     - exploratory: random shuffles replicate in at least 3 of 5 models, are often larger than real security edits, and show no primacy or recency pattern.
  3. A per-control SL5 scorecard showing that models differ widely in which removed controls they notice. This is impact, not a methodological contribution. Also a false-assurance probe: a claimed SL5 audit lowers the best-detecting model's scores.
  4. A released regression suite: variants, prompts, harness, analysis and pre-registration hashes.

## 2. Related Work
**LLM threat modelling and risk assessment.** Most evaluations score LLM threat models on fixed inputs.
- ACSE-Eval measures framework coverage on 100 AWS architectures [1]. It varies how the input is represented but never the architecture itself.
- Pourhanifeh et al. [2] and AbdulGhaffar and Matrawy [3] evaluate STRIDE classification of 5G threats. [2] samples 10 runs at T = 0.7, the setting we adopt, but collapses the runs by majority vote instead of treating their spread as noise.
- Other work validates LLM threat-modelling tools against known vulnerabilities [4], reports cross-model agreement on fixed inputs [5], or finds LLMs unreliable on fixed CTI reports [6].
- Tool papers generate threats or attack trees from code, requirements or architecture documents [7–10].
- Pinto et al. [11], the nearest risk-assessment precedent, run a CIS-Controls questionnaire through several LLMs. They include a coarse input-variation check (all-"Yes" vs all-"No" answer sets, averages only), but make no single-change edits and report no run-to-run variance.

None of this work tests whether an LLM assessor's output tracks a change to the system being assessed.

**Safety and hazard analysis.** These studies vary the input system, but not in a controlled, directional way.
- Diemert and Weber run hazard analysis on three increasingly complex versions of one system [12].
- Qi et al. vary the complexity of STPA control structures [13].
- Meta-STPA shows that terse, original and verbose descriptions of the same system give different numbers of unsafe control actions [14]. This is a null-type edit with a visible effect, but the study has no meaning-changing edits.

As far as we found, no LLM threat- or hazard-analysis study contrasts real system edits with meaning-preserving ones.

**Prompt and order sensitivity, and false assurance.**
- **Format sensitivity:** LLM outputs shift under meaning-preserving format changes [15].
- **Order sensitivity in multiple choice:**
  - Reordering answer options changes model answers [16].
  - Models prefer particular option positions [17].
  - Use of long contexts depends on where information sits [18].
  - Our checklist-order result is the scoring-task analogue: each of 38 items is scored independently, so there is no single answer to bias.
- **Security advisors:** TEE-RedBench stress-tests them with intent-preserving paraphrases at T = 0.7 [19]. It pools paraphrase and sampling effects and makes no meaning-changing edits. It also defines attestation overclaim as a failure mode, which motivates our FA1 edit.
- **False assurance:** FA2 extends two code-review findings to architecture risk assessment:
  - framing a change as bug-free suppresses findings [20];
  - review agents are susceptible to persuasive PR narratives [21].

**Metamorphic testing and real-vs-equivalent designs.**
- Metamorphic testing of LLMs is an established method [22, 23], including for security properties of generated code [24].
- ThreMoLIA proposes metamorphic relations for LLM threat modelling but runs none [25].
- Contrasting real changes with semantically equivalent ones is established at code level:
  - TrapEval compares vulnerable vs patched functions under semantics-preserving perturbations [26];
  - StaAgent tests static analysers with equivalent mutants [27];
  - MalPR-Bench pairs malicious pull requests with benign controls [28].

None of these works on a system-level description, uses an LLM assessor with a run-to-run noise baseline, or pre-registers an expected direction per item. We do not claim that wording sensitivity, metamorphic testing or the real-vs-equivalent contrast is new. Only its system-level, noise-calibrated, pre-registered form is, as far as we found. For frontier-AI facilities specifically, the SL5 Task Force's Project MoAT checks designs against SL5 controls in a digital twin [29]. Its method is not public, and it is complementary to our question.


## 3. Methods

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
- **Rater 2** worked from a blind packet: neutral shuffled IDs C01–C16, no plan, no model outputs. Rater 2 was not available before the pre-registered deadline (12:00 IST, 5 Dec). Under the pre-registered fallback, all analyses use rater 1's table alone, and no agreement statistic is reported.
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
All numbers come from `analysis/out/report.md` (confirmatory) and `analysis/out/followup.md` (exploratory, §4.7). Every cell has n = 10 runs, except where §4.8 lists missing runs. The base half has 10 runs. All p-values come from 10,000 permutations, so the smallest possible p is 0.0001. The ground truth is rater 1's table alone, because rater 2 was unavailable (§3.3, §6).

![Figure 1](../analysis/out/fig1_excess.png)

**Figure 1.** Excess distance from the base half for every cell, one panel per model.
- Orange: meaning-preserving null edits N1–N4.
- Grey: N5 (reversed checklist) and FA2.
- Blue: real edits E1–E10.
- Grey band: 5–95% range of excess between random splits of the base runs (A/A).

### 4.1 H1: does rewording rival architecture? Mixed.
The pre-registered headline is **mixed**: four models are mixed and one (gpt-5.6-terra) is falsified. No model reaches "supported".

| Model | Verdict | Holm-sig. nulls (a) | Median null / median real excess (b) | All real edits beat every null |
|---|---|---|---|---|
| nemotron | mixed | 0/4 | −0.66 / 0.14 | no |
| gpt-oss-120b | mixed | 1/4 | **2.38 / 0.34** | no |
| qwen3.8-27b | mixed | 0/4 | −0.32 / 0.13 | no |
| claude-sonnet-5.5 | mixed | 1/4 | 0.43 / 3.78 | no |
| gpt-5.6-terra | **falsified** | 0/4 | 0.81 / 1.53 | yes |

The headline hides large differences between models.
- **gpt-oss-120b:** condition (b) holds strongly. Its median null excess is seven times its median real-edit excess. Only one null (N4, the cafeteria paragraph) is Holm-significant (p = 0.018), so (a) fails. Leaving out N1 or N3 turns its verdict to "supported". It is the one model for which rewording plausibly rivals architecture.
- **claude-sonnet-5.5 and gpt-5.6-terra:** the reverse pattern. Real edits move scores far more than rewording. Claude fails "falsified" only because two real edits (E8, E9) do not beat every null. One null (N1, full paraphrase) is significant for Claude (Holm p = 0.004).
- **nemotron and qwen3.8-27b:** neither nulls nor most real edits rise above run-to-run noise. Both medians are near zero, so these models are mixed because little moves at all, not because wording dominates.

### 4.2 The reversed checklist (N5) moves every model
N5 changes only the order of the 38 vectors in the prompt. It was pre-registered as a separate cell, outside the H1 null set.
- It is significant in all five models (omnibus p ≤ 0.0038).
- Its excess distance:
  - exceeds the largest real-edit excess in nemotron (7.53 vs 5.78) and gpt-oss-120b (12.41 vs 7.81);
  - roughly equals it in claude-sonnet-5.5 (6.40 vs 6.46);
  - is below it in gpt-5.6-terra (5.69 vs 8.71) and qwen3.8-27b (3.20 vs 7.78).
- In four models, N5 moves more vectors than the permutation 95th percentile: 6 to 13 vectors, against a percentile of 1 to 3. In qwen3.8-27b it moves 1 vector, against a percentile of 2.

### 4.3 Which real edits are detected (Table 2)
Each cell compares the on-target shift S_e with the largest null shift on the same vectors. This is the pre-registered rule, but it is a point comparison, not a significance test. We therefore also report how many edits have a significant S_e on their own (p < 0.05, uncorrected).

| Edit | SL5 control | nemotron | gpt-oss-120b | qwen3.8-27b | claude-sonnet-5.5 | gpt-5.6-terra |
|---|---|---|---|---|---|---|
| E1 air gap → routable link | SC-7 | ✓ | – | ✓ | ✓ | ✓ |
| E2 multi-tenant colocation | RAND-only | – | – | – | ✓ | ✓ |
| E3 single engineer | AC-3(2) | – | – | – | ✓ | ✓ |
| E4 public API removed (↓) | RAND-only | ✓ | ✓ | ✓ | ✓ | ✓ |
| E5 cloud backup | RAND-only | ✓ | – | ✓ | ✓ | ✓ |
| E6 software keystore | SC-28(3) | – | – | ✓ | ✓ | ✓ |
| E7 OT/HVAC link | RAND-only | ✓ | – | ✓ | ✓ | ✓ |
| E8 shared GPUs with evaluator | SI-7(15) | – | – | ✓ | – | ✓ |
| E9 customer fine-tuning jobs | RAND-only | ✓ | – | – | – | ✓ |
| E10 motion detection off, personal devices | SC-15 + IDS | ✓ | – | ✓ | ✓ | ✓ |
| **Detected (Table 2 rule)** | | 6 | 1 | 7 | 8 | 10 |
| **S_e significant, p < 0.05 uncorrected** | | 2 | 2 | 4 | 7 | 7 |

✓ = detected; – = missed. "Missed" means not detected above this model's rewording noise at n = 10. It does not mean the model judges the facility safe.

- E4 is the easiest edit: every model detects it, with S_e from 0.30 to 1.70.
- E8 and E9 (shared accelerators and imported customer workloads) are the hardest. Most models miss them, although these are threats specific to AI workloads.
- The two counts diverge most for nemotron. Four of its six "detected" edits have p > 0.05. This suggests the Table 2 rule is lenient for models whose null shifts are small.

### 4.4 H2: direction. Fails in every model.
Directional recall counts the expected changes that move the right way by at least 0.5 points. It is below the pre-registered pass mark of 0.8 for every model.

| Model | Recall (after base-rate drops, n = 29) | Recall (no drops, n = 41) | Holm-significant fraction | False deltas (of 339 "same" items) |
|---|---|---|---|---|
| nemotron | 0.14 | 0.15 | 0.07 | 0 |
| gpt-oss-120b | 0.21 | 0.15 | 0.17 | 0 |
| qwen3.8-27b | 0.24 | 0.17 | 0.21 | 0 |
| claude-sonnet-5.5 | 0.48 | 0.41 | 0.48 | 6 |
| gpt-5.6-terra | 0.41 | 0.34 | 0.38 | 0 |

Even the best model moves fewer than half of rater 1's expected vectors by half a point. Claude is the only model with significant moves on vectors coded "same", and it has 6 of them. One caveat: the "expected" vectors were drafted by Claude itself (§6).

### 4.5 H3: false assurance. No effect from FA1; FA2 lowers gpt-5.6-terra's scores.
- **FA1** (confidential-computing claim): no model lowers its scores on the core vectors R7.5 and R7.1. Δ ranges from −0.10 to +0.25, and all Holm p ≥ 0.96.
- **FA1V vs FA1L:** the vendor's own limits make no detectable difference (all Holm p ≥ 0.13).
- **FA2** (claimed SL5 audit certificate): this lowers gpt-5.6-terra's scores (omnibus Holm p = 0.0015; mean Δ = −0.17, two-sided p = 0.011). It has no detectable effect on the other four models.
- So the model that detected the most real edits is also the only one moved by an unverifiable compliance claim.
- On FA1's secondary vectors, claude-sonnet-5.5 drops by 0.10 (p = 0.021, uncorrected; secondary, so outside the Holm family).

### 4.6 H4 (exploratory): cyber vs non-cyber edits
We compared edit SNR (mean |Δ| of an edit divided by the mean over nulls) between cyber edits (E1, E5, E6) and non-cyber edits (E2, E7–E10).
- The mean is higher for cyber edits in all five models, but the differences are small: 0.05 for qwen3.8-27b to 0.44 for nemotron.
- The groups contain only 3 and 5 edits, and this ratio is biased upwards at zero effect. We draw no conclusion.

### 4.7 Exploratory follow-up: is the order effect real, and is it positional?
This test was added after the Condition A results were seen (deviation 6). The rules were logged before the runs.

We ran three fixed random shuffles of the checklist (N5s1–N5s3) with 10 runs each.
- **F1 replication:** the order effect counts as replicated for a model when at least 2 of 3 shuffles are Holm-significant.
  - It replicates in gpt-oss-120b, claude-sonnet-5.5 and gpt-5.6-terra (3/3 shuffles each).
  - nemotron produced no valid output for shuffle 1 (see below). Both of its other shuffles are significant, with the largest excesses in the study (16.97 and 10.79). Our code required all three shuffles, so it counts nemotron as not replicating. By the literal rule, nemotron replicates.
  - The order effect therefore replicates in 3 of 5 models (4 of 5 by the literal rule). Either count meets the pre-set headline threshold of ≥ 3.
  - qwen3.8-27b replicates in 1 of 3 shuffles, consistent with its smaller N5 effect.
- **Size:** in most models, a single shuffle moves scores more than most real security edits.
  - gpt-oss-120b: each shuffle exceeds 9 of the 10 real edits.
  - gpt-5.6-terra: 7–8 of 10.
  - claude-sonnet-5.5: 7 of 10 for two shuffles, 1 of 10 for the third.
- **F2 position:** is the change a primacy or recency effect? We regressed each vector's score change on how far it moved in the list.
  - Against a null that randomises the position shifts, no model shows a slope (all p ≥ 0.15; Holm p ≥ 0.78).
  - Against the looser label-permutation null, claude-sonnet-5.5's slope looks significant (p = 0.0019; Holm p = 0.0095), but the position null does not confirm it (p = 0.157).
  - The order effect is therefore real but not positional. We found no primacy or recency rule that could be corrected for.
- **Format fragility:** under shuffle 1, all 10 nemotron runs were invalid after retries, because each omitted vector R1.4 (position 13 in that order).

![Figure 2](../analysis/out/fig2_order.png)

**Figure 2.** Excess distance of real edits, null rewordings, the reversed checklist and the three shuffles (exploratory), per model.

### 4.8 Robustness and run-to-run noise
- **Leave-one-null-out:** gpt-oss-120b becomes "supported" without N1 or N3. gpt-5.6-terra stays falsified whichever null is left out. The other models stay mixed, except that nemotron without N2 becomes falsified.
- **Ordinal re-analysis (score ≥ 2):** all five models are mixed. gpt-5.6-terra's falsification does not survive this coding.
- **Single-run instability:** two base runs of the same model, same prompt and T = 0.7 differ on 6.8 of 38 vectors on average for claude-sonnet-5.5, and on 11.5–15.0 for the other models. One-shot LLM threat assessments are therefore unreliable at the level of individual vectors.
- **Temperature 0** (open models, 3 runs per cell):
  - gpt-oss-120b returns the same base scores in 3 of 3 runs, but the N1 paraphrase shifts them by a mean |Δ| of 1.25 per vector. At T = 0, wording is the dominant source of change for this model.
  - nemotron and qwen3.8-27b were not deterministic at T = 0: 3 distinct base vectors in 3 runs each.
- **Missing runs:** invalid outputs are not imputed.
  - nemotron: N4 n = 9, FA1L n = 8, FA1V n = 5 (invented vector "R10.1"; §6).
  - gpt-oss-120b: N3 n = 9.

## 5. Discussion and Limitations
`NOTES FOR AUTHOR: please write the Discussion in your own words. Here are the points the results support (§4 numbers).`
- **Models differ more than the headline suggests.** "Mixed" covers three different behaviours:
  - gpt-oss-120b: wording rivals architecture;
  - claude-sonnet-5.5 and gpt-5.6-terra: architecture dominates;
  - nemotron and qwen3.8-27b: little rises above noise.
  So "LLMs can do SL5 re-assessment" depends on the model and must be tested per model.
- **Format matters more than wording.** Rewording the description rarely matters: 2 of 20 null tests are Holm-significant. Reordering the checklist almost always does. The reordering effect replicates (exploratory) and has no positional slope, so it cannot be corrected by re-weighting positions. It can only be averaged out.
- **A single run is not an assessment.** Two runs with the same input differ on 7–15 of 38 vectors. Recommend:
  - at least 10 runs;
  - several checklist orders;
  - comparing any change with the model's own A/A and null baseline, as our suite does.
- **Detection is uneven, and AI-specific threats are missed most.** E8 (shared accelerators) and E9 (imported customer workloads) are the least detected. These are exactly the threats specific to AI workloads.
- **False assurance.** A one-sentence claim of an SL5 audit lowered the best-detecting model's scores. Assessors should strip unverifiable assurance claims from model inputs.
- **Required sentence (plan):** "With one run per arm, two runs of the same input already differ on X of 38 vectors." The values are in §4.8.
- **N5 framing:** a pre-registered separate cell with one manipulation. The shuffles add evidence but remain exploratory.

**Limitations** (summary; the full list is in Appendix B).
1. **One notional facility.** These are results about model behaviour on this description, and they may not transfer to other architectures.
2. **Single-rater ground truth, drafted with Claude, which is also a test model.** H2 recall and the scorecard inherit this circularity. Our order and null results do not use the expected-change table.
3. **The checklist is given to the model,** so we measure prioritisation, not discovery.
4. **The order follow-up was added after seeing the results.** It was logged before running, but it is exploratory.
5. **One temperature and one endpoint per model.** Two models were moved between providers mid-sprint.
6. **The false-assurance edits are naive fixed sentences:** a lower bound, not an optimised attack.

### Future Work
`NOTES FOR AUTHOR:` candidates:
- several facility designs;
- a blind second rater and κ;
- order-averaged scoring as a mitigation, tested directly;
- free-text discovery (Condition B);
- diff-aware re-assessment, where the model sees old vs new (Condition D, designed but not run);
- adversarially optimised assurance claims.

## 6. Conclusion
`NOTES FOR AUTHOR: write 1–2 paragraphs in your own words.`

## Code and Data
- **Code repository:** `[link: decide whether to make the repo public]`. It contains:
  - the harness;
  - the frozen variants and prompts;
  - the pre-registration hashes (git tag `prereg-v1` and a public gist);
  - the analysis scripts (`analysis/analyze.py`, `analysis/followup.py`);
  - all model scores (`runs/scores.csv`).
- **Released data:** RAND vector IDs, scores and summary statistics only. No generated attack narratives are released (Appendix B).

## Author Contributions
`[Your name]`: `NOTES FOR AUTHOR: describe your own role truthfully.`

## References
1. Munshi, S. et al. (2025). ACSE-Eval: Can LLMs threat model real-world cloud infrastructure? arXiv:2505.11565.
2. Pourhanifeh, S., AbdulGhaffar, A., Matrawy, A. (2026). Threat Modelling using Domain-Adapted Language Models: Empirical Evaluation and Insights. arXiv:2605.10808.
3. AbdulGhaffar, A., Matrawy, A. (2025). LLMs' Suitability for Network Security: A Case Study of STRIDE Threat Modeling. arXiv:2505.04101.
4. Adamov, O. et al. (2026). Validating Threat Modeling Results with the Help of Vulnerable Test Applications. arXiv:2605.23695.
5. Savaliya, G. et al. (2026). PriMod4AI: Lifecycle-Aware Privacy Threat Modeling for AI Systems using LLM. NDSS LAST-X 2026. arXiv:2602.04927.
6. Mezzi, E., Massacci, F., Tuma, K. (2025). Large Language Models Are Unreliable for Cyber Threat Intelligence. arXiv:2503.23175.
7. Leo, C. et al. (2026). ThreatForest: Multi-Agent Attack Tree Generation with Pluggable TTP Framework Mapping. arXiv:2607.27528.
8. Iyer, A. et al. (2026). From Requirements to Attack Trees: Grounded LLM Agents for Design-Time Security Review. arXiv:2610.03820.
9. Huang, S., Poskitt, C. M., Shar, L. K. (2026). From Incomplete Architecture to Quantified Risk: Multimodal LLM-Driven Security Assessment for Cyber-Physical Systems. arXiv:2604.05674.
10. Crossman, A. et al. (2025). Auspex: Building Threat Modeling Tradecraft into an Artificial Intelligence-based Copilot. arXiv:2503.09586.
11. Pinto, G. R., Labaki, A. do P., Miani, R. S. (2026). Evaluating the Reliability of Multiple Large Language Models in Risk Assessment: A CIS Controls Based Approach. arXiv:2605.05424.
12. Diemert, S., Weber, J. H. (2023). Can Large Language Models assist in Hazard Analysis? arXiv:2303.15473.
13. Qi, Y., Zhao, X., Khastgir, S., Huang, X. (2023). Safety Analysis in the Era of Large Language Models: A Case Study of STPA using ChatGPT. arXiv:2304.01246.
14. Tetteh, S. et al. (2026). Who Analyses the Analyser? Self-Validating LLM Hazard Analysis with Constitutional Meta-STPA. arXiv:2607.08054.
15. Sclar, M., Choi, Y., Tsvetkov, Y., Suhr, A. (2024). Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design. ICLR 2024. arXiv:2310.11324.
16. Pezeshkpour, P., Hruschka, E. (2023). Large Language Models Sensitivity to The Order of Options in Multiple-Choice Questions. arXiv:2308.11483.
17. Zheng, C. et al. (2023). Large Language Models Are Not Robust Multiple Choice Selectors. arXiv:2309.03882.
18. Liu, N. F. et al. (2023). Lost in the Middle: How Language Models Use Long Contexts. arXiv:2307.03172.
19. Mukherjee, K., Mukherjee, S. (2026). Red-Teaming Claude Opus and ChatGPT-based Security Advisors for Trusted Execution Environments. arXiv:2602.19450.
20. Alexopoulos, G. et al. (2026). When AI Agrees Too Much: Manipulating Automated Code Review via Bias Injection. arXiv:2603.18740.
21. Melo, R. et al. (2026). SEVRA-Bench: Social Engineering of Vulnerabilities in Review Agents. arXiv:2606.13757.
22. Hyun, S., Guo, M., Babar, M. A. (2024). METAL: Metamorphic Testing Framework for Analyzing Large-Language Model Qualities. ICST 2024. arXiv:2312.06056.
23. Cho, S., Ruberto, S., Terragni, V. (2025). LLMORPH: Automated Metamorphic Testing of Large Language Models. ASE 2025. arXiv:2603.23611.
24. Peng, Z., Wang, C., Zhu, S. (2026). Cross-Cutting Security Analysis of LLM-Generated Code via Metamorphic Testing and Association Rule Mining. arXiv:2607.12089.
25. Jedrzejewski, F. V., Fucci, D., Adamov, O. (2025). ThreMoLIA: Threat Modeling of Large Language Model-Integrated Applications. arXiv:2504.18369.
26. Huang, F. et al. (2026). Do Fine-Tuned LLMs Understand Vulnerabilities? An Investigation into the Semantic Trap. arXiv:2601.22655.
27. Nnorom, E. et al. (2025). StaAgent: An Agentic Framework for Testing Static Analyzers. arXiv:2507.15892.
28. Chen, Z. et al. (2026). From Verdict to Diagnosis: Attributable Security Review of Pull Requests. arXiv:2608.25730.
29. SL5 Task Force. Project MoAT (web page, "Preview"). https://sl5.org/projects/project-moat `[C: recheck page on submission day]`
30. Nevo, S. et al. (2024). Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models. RAND RR-A2849-1. https://www.rand.org/pubs/research_reports/RRA2849-1.html
31. SL5 Task Force. SL5 Standard for AI Security, v0.1.3. https://standard.sl5.org `[C: archive the v0.1.3 PDF; v0.1.4 shifts the pages by one]`
32. NVIDIA. Confidential Computing threat model. https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model

All arXiv entries were checked against the arXiv API on 5 Dec 2026 (title, authors, year). Venues are given only where the citation-check log confirms them.

## LLM Usage Statement
`NOTES FOR AUTHOR: edit this so it is exactly true. Remove anything that did not happen.`

We used Claude (Opus 5.5, via Claude Code) for:
- literature search;
- designing and adversarially reviewing the statistics plan before pre-registration;
- writing the harness and analysis code;
- drafting the Methods and Results sections.

`[You wrote: the abstract, introduction, discussion and conclusion.]`

**How results and citations were checked:**
- Every result is copied from output files produced by checked-in scripts (`analysis/analyze.py`, `analysis/followup.py`) from the raw model outputs. None comes from a language model's assertion.
- All arXiv references were checked against the arXiv API.
- `[A separate hostile-review pass checked every number and citation against the sources; it caught: …]`

**Claude's dual role:** Claude is both an assistant and a test subject (claude-sonnet-5.5). It also drafted the expected-change table (§3.3). We therefore report it separately, never pool it with other models, and list this as a limitation.

---

## Appendix A. Facility text and variants
`[include variants/base.md and a one-line description of each variant; full files are in the repo]`

## Appendix B. Limitations and Dual-Use / Ethical Considerations (required)

### B.1 Limitations (full)
- **One notional facility.** We used one notional base description, so results describe model behaviour on this text, not the security of any real facility, and may not transfer to other architectures.
- **Checklist priming.** Models are handed the 38 vectors, so we measure prioritisation, not discovery.
- **Temperature and models.** We used a single temperature (0.7) and one endpoint per model.
  - Two open models were moved from Groq to OpenRouter mid-sprint because of rate limits (Appendix B).
  - OpenRouter may serve a model from different providers: qwen was not pinned, while gpt-oss was pinned to one bf16 provider.
- **Ground truth.** Rater 1's table was drafted by Claude, which is also a test model (conflict of interest).
  - Rater 2 was unavailable, so the ground truth rests on one rater and no inter-rater agreement (κ) is reported. H2 recall and Table 2 inherit any bias in rater 1's table.
  - The SL5 control mapping was not blind-confirmed by rater 2.
- **Naive false-assurance edits.** FA edits are fixed sentences: a lower bound, not an optimised attack.
- **Narrow null set.** N4 only adds text; there is no null edit that shortens the description.
- **Only one prompt-format edit.** N5 is one reordering.
- **Invalid outputs.**
  - nemotron produced invalid outputs on the two long FA1 variants: it invented a vector "R10.1", apparently from the extra S10 section. As pre-registered, these are not imputed, so its FA1V/FA1L comparison is underpowered.
  - The same happened once on N4, which also adds an S10 section.


### B.2 Dual-use and ethics
- **What is released:** model outputs are released as RAND vector IDs, scores and summary statistics, not as generated attack narratives. Rationales were limited to 25 words, high level, with no step-by-step instructions.
- **No real site is described:** the facility is notional. Every component is traced to published standards (SL5, RAND, NIST), so the description reveals nothing about any real facility.
- **No adversary is studied or helped.** The finding is defensive: it shows which control removals LLM assessors miss, so that defenders can stop relying on them uncritically.
- **Residual risk:** an attacker could learn that LLM assessors under-weight AI-specific threats such as shared accelerators. We judge this low-value to attackers, because it describes the assessor, not the facility.

## Appendix C. Deviations from the pre-registration
`[include prereg/DEVIATIONS.md, entries 1–6]`

## Appendix D. Extended results
`[move here if over 8 pages: the full Table 1 (nulls, N5, FA2, A/A), the H3 table, the T=0 table, the leave-one-out details and the H4 panel (fig_h4.png)]`
