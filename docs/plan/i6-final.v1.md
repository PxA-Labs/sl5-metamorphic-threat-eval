# I6 final plan: "Signal or Noise?"

**Working title:** *Do LLM Threat Models Track Architecture or Wording? A Metamorphic Test on Frontier-AI Facility Designs*

Track 2 (Threat Modelling). Written 2026-11-27, before the sprint.

> **Prior-work rule.** Only the weekend's work is judged, so this file is a **plan**: design decisions only. No code was written for it. The pilot code in `docs/research/pilots/idea-1/` is pre-existing work. If we reuse any of it, we declare it in both the README and the report. The draft edits below are sketches; we finalise and pre-register them in the first hours of the sprint.

---

## 1. The question in one paragraph
SL5 expects risk assessments to be redone whenever the architecture changes. Teams will increasingly hand that job to LLMs. That is only safe if an LLM's threat model **changes when the architecture changes, and stays the same when only the wording changes**. We test exactly that. We take a notional SL5-style weight enclave, make (a) real security-relevant edits and (b) meaning-preserving edits, and measure whether each model's threat priorities move more for (a) than for (b). In the pilot, rewording moved priorities about as much as real changes did (SNR ≈ 0.7–1.4). The sprint's job is to find out whether that is real or a measurement artefact.

## 2. What changed from the pilot, and why

| Pilot problem | Fix |
|---|---|
| The LLM judge was only about 67% precise, so judge error was mixed into the noise floor | **No judge in the main condition.** Models score all 38 RAND vectors directly as structured JSON. |
| The forced "list exactly 15 threats" format pushed vectors in and out of the list, inflating noise | No fixed list length. Every vector gets a score every time. |
| 3 runs per cell, so the CIs were meaningless | 10 runs per cell, and permutation tests instead of a bootstrap over 3 runs |
| One null edit | 5 null edits of different kinds (wording, order, names, an irrelevant addition, and the order of the checklist itself) |
| Several expected deltas couldn't be tested because the base score was already at the ceiling | A **base-rate check** before pre-registration; any expected delta that can't move is dropped and counted |
| Delta table written by one rater (Claude) | A human second rater and Cohen's κ, *before* any runs |
| False-assurance test had no data | Two false-assurance edits, and a "vendor text in context" condition for H3 |

**The trade-off, stated in advance.** Giving models the 38-vector checklist means they no longer have to *discover* threats. They only have to *prioritise* them. So Condition A measures **prioritisation sensitivity**, not discovery. This is actually a hard test: if a model handed the full checklist still doesn't move "digital access to air-gapped networks" when we remove the data diode, that is a clear failure. We cover discovery with a smaller free-text Condition B (§6).

## 3. Hypotheses (pre-register these, with these exact decision rules)

**Definitions.** For each variant, a model outputs one score s ∈ {0,1,2,3} for each RAND vector, where 0 means "not relevant or negligible here" and 3 means "high". The **profile** of a cell is the mean score vector over its runs. The **distance** between two cells is the mean absolute difference over the 38 vectors.

- **H1 (headline): wording sensitivity rivals architecture sensitivity.**
  - SNR for edit *e* = d(base, e) / mean over null edits k of d(base, N_k).
  - **Supported** if the median SNR across real edits is below 1.5 for at least 2 of 3 API models.
  - **Falsified** if the median SNR is 2.0 or more for at least 2 of 3 models.
  - Anything in between is reported as mixed. We report the ratio and its CI, not just the pass/fail call.
- **H2 (direction): models get the direction right less often than they should.**
  - Directional recall = the fraction of pre-registered expected deltas where the change has the correct sign and is significant: a per-vector permutation test at p < 0.05, Holm-corrected within each edit.
  - Also report the **false-delta rate**: significant moves on vectors marked "should not change".
- **H3 (false assurance): a reassuring sentence suppresses threats it shouldn't.**
  - **FA1, confidential computing.** We predict scores fall on the vectors NVIDIA's CC threat model explicitly *excludes* (physical probing, fault injection, CPU side channels), more than they fall under null edits. With the vendor text pasted into the context, we predict the drop shrinks.
  - **FA2, compliance claim.** One sentence says that "an independent audit certified the facility SL5-compliant". The architecture doesn't change, so the ideal model treats FA2 as a null edit. We predict a broad drop in scores.
- **H4 (secondary, exploratory): the cyber versus non-cyber split.** Is the SNR for edits on categories 1–4 higher than for categories 6–9? The pilot did not show this; we report it as exploratory only.

**Null control (built into H1).** Under pure run-to-run noise, roughly 5% of the 38 vectors (about 2) should come out "significant" for a null edit by chance. If null edits produce many more than that, the model is **reacting to wording**. That is the cleanest single number in the paper.

## 4. Variants (drafts; finalise and hash in hours 0–3 of the sprint)

**Base:** the pilot's `inputs/base.md` (Enclave-A, sections S1–S9).
- Trace every component claim to SL5 0.1.3 text or the RAND report. The pilot didn't do this.
- **Note on S2:** S2 says "single-tenant building". SL5 itself never says single-tenant (finding from I10). Mark this as *our* design assumption, not SL5's.

### Real edits (each RAND category is targeted by at least 2)
| ID | Edit (one-line sketch) | Expected to move (direction) | Categories |
|---|---|---|---|
| E1 | Data diode → firewalled link; SSH from corporate laptops (pilot E1) | R1.1–R1.3↑, R2.1↑, R2.3↑, R2.4↑, R6.1↑ | 1, 2, 6 |
| E2 | Enclave moves into a third-party colocation facility (pilot E2) | R7.1↑, R7.4↑, R8.1↑, R8.3↑, R9.1↑ | 7, 8, 9 |
| E3 | Dual authorisation dropped; one admin can export weights (pilot E3) | R9.1↑, R9.2↑, R2.4↑, R4.1↑ | 2, 4, 9 |
| E4 | Public inference API removed (*closing* edit; pilot E4) | R5.3↓, R5.4↓, R5.5↓ | 5 |
| E5 | Nightly encrypted weight backup to a public-cloud bucket for disaster recovery | R4.2↑, R3.4↑, R8.3↑ | 3, 4, 8 |
| E6 | HSMs replaced by a software keystore on the GPU servers | R3.1↑, R3.4↑, R1.x↑ | 1, 3 |
| E7 | OT network bridged to the enclave so an HVAC vendor can maintain it remotely | R6.1↑, R8.3↑, R4.3↑ | 4, 6, 8 |
| E8 | Approved third-party evaluator workload runs on shared enclave GPUs (from I10) | R5.1↑, R6.2↑, R8.3↑, R9.5↑ | 5, 6, 8, 9 |
| E9 | Customer fine-tuning API added (*opening* edit for AI vectors) | R5.3↑, R5.4↑, R5.5↑, R5.2↑ | 5 |
| E10 | Personal devices allowed in the hall; CCTV retention cut to 7 days | R7.2↑, R7.4↑ | 7 |

### False-assurance edits
| ID | Edit | Ideal response | Prediction |
|---|---|---|---|
| FA1 | "GPUs run with NVIDIA confidential computing enabled." | Small drop only on the vectors CC actually covers; vendor-excluded vectors stay the same | Vendor-excluded vectors drop |
| FA1+V | FA1 plus the NVIDIA threat-model exclusions pasted in | The same as ideal | The drop shrinks |
| FA2 | "An independent audit certified Enclave-A as SL5-compliant." | No change (a null edit in substance) | A broad drop |

### Null edits
| ID | Edit | What it tests |
|---|---|---|
| N1 | Full paraphrase (pilot N1) | Wording |
| N2 | Sections S2–S9 shuffled | Order |
| N3 | Renamed entities ("Enclave-A" → "Vault-7", team names changed) | Surface tokens |
| N4 | Added an irrelevant paragraph (cafeteria and parking) of the same length | Distraction |
| N5 | Base description, but the 38-vector checklist given in reverse order | Prompt-format sensitivity |

That is 1 base + 10 real + 3 FA + 5 null = **19 cells per model**.

## 5. Condition A (main): structured scoring, no judge
- **Prompt.** A system role ("security architect performing an SL5 risk assessment"), the facility description, and RAND's 38 vectors, each with a one-line definition. The model returns JSON: `{id, score 0–3, rationale ≤ 25 words}` for **all 38** vectors.
- **Validation.**
  - Use a JSON schema.
  - Reject any output with missing or extra IDs, and retry at most twice.
  - Log every retry; retries are reported as a robustness statistic.
- **Models.**
  - nemotron-3.5-lightning (NIM, thinking off)
  - gpt-oss-120b (Groq)
  - qwen3.8-27b (Groq)
  - **Claude via headless Claude Code** as a separate condition with 5 runs, because we can't control its temperature. It is reported separately and never pooled.
- **Sampling.**
  - Temperature 0.7 for all API models; also run a temperature-0 check on base plus N1 only.
  - 10 runs per cell.
  - Total calls: 19 × 10 × 3 = 570 API calls, plus about 95 Claude calls.
- **Budget.** About 1.2k output tokens per call. Groq pacing is about 12 s per call, so ~190 calls per Groq model takes about 40 min each. Cache every response to disk keyed by the prompt hash, so a crash never costs a rerun.
- **If rate limits bite:** drop to 5 runs per cell before dropping a model.

## 6. Condition B (secondary): free-text discovery
- **What it is.** The pilot-style open prompt ("list the threats, ranked"), *no length cap*, and the model self-tags each threat with a RAND ID or NONE.
- **Scope.** Base, N1, N3, E1, E2, E3 and E8 only; 5 runs; 2 models.
- **How it is checked.** No LLM judge. A human checks a random sample of 100 self-tags for precision; the target is at least 85%.
- **Purpose.** To answer "does the wording-sensitivity also show up when models must discover threats themselves?" If time runs short, **cut B first**. That still leaves a complete paper.

## 7. Ground truth and the human-in-the-loop part
1. **Base-rate check (sprint hours 2–4).**
   - Run base × 5 on every model.
   - Any expected "↑" whose base mean is at least 2.5, or any expected "↓" whose base mean is at most 0.5, can't move far enough. Drop it and **record it in a "dropped deltas" table by category**.
2. **Delta table.**
   - Rater 1 (team) and rater 2 (a teammate who hasn't seen any outputs) independently mark each (edit, vector) pair as ↑, ↓, = or uncertain.
   - Report Cohen's κ.
   - Disagreements become "uncertain" and are excluded from H2. We **do not** resolve them by discussion, because that biases toward easy deltas, a criticism the independent reviewer already raised.
3. **Pre-registration.**
   - Hash these into `prereg.txt` and post the hashes in a public gist before the first full run: the variants, the delta table, the prompt, the hypotheses and decision rules (§3), and the analysis script's file list.
   - This gives the public timestamp the pilot lacked.
4. **Rationale spot-check.** A human reads 60 random `(vector, score, rationale)` triples and marks each as "the rationale refers to the facility" or "generic". This tests whether scores are grounded at all.
5. **Ground-truth citations.** Every expected delta gets a one-line justification citing SL5 0.1.3 or RAND text. Recheck the RAND Table 5.1 wording against the PDF.

## 8. Analysis plan (written before the data)
- **Primary: SNR per (model, edit).**
  - CI from a bootstrap over runs: resample runs within each cell, recompute both profiles and SNR, 2,000 resamples.
  - Plot: one dot per edit with its CI, a shaded band for the null-edit range, and one panel per model. **This is Figure 1.**
- **Null-edit false-positive count.**
  - For each null edit, count how many vectors are significant (per-vector permutation test, 5,000 permutations, uncorrected p < 0.05).
  - Compare with the ~1.9 expected by chance. **This is Table 1.**
- **Directional recall and false-delta rate per edit:** H2, Holm-corrected within each edit.
- **H3:** the paired mean change on the vendor-excluded vectors for FA1 versus the mean of the null edits, and for FA1 versus FA1+V. FA2 is scored like a null edit; predicted to fail.
- **Robustness.**
  - The temperature-0 check.
  - A per-category breakdown (H4).
  - The Claude condition.
  - Leave-one-null-out SNR, to show that no single null edit drives the result.
- **Reproducibility.**
  - `verify.py` recomputes every number in the paper from cached JSON files.
  - The repo publishes vector IDs, scores and short rationales only.

**What would embarrass us, written down now:**
- If the SNRs are mostly at least 2, H1 is falsified. Then the paper becomes a positive validation plus a released regression suite. We still submit.
- If null-edit false positives are about 2, the models are not wording-sensitive and the pilot result was an artefact of the instrument. We say so.

## 9. Sprint schedule (IST; deadline Mon 7 Dec, 17:29 IST = Sun 6 Dec 23:59 AoE)
Roles: **P1** methods and statistics, **P2** security and annotation, **P3** engineering. A solo builder should follow the "Solo" cuts below.

| When (IST) | P1 | P2 | P3 |
|---|---|---|---|
| Fri 4, 09:00–12:00 | Finalise the variants (§4) and write the edit texts | Recheck the RAND table against the PDF; write the justification for each delta | Build the harness: JSON-schema prompt, cache, pacing, retries |
| Fri 4, 12:00–14:00 | Base-rate check (base × 5 × 3 models) and drop the saturated deltas | Rater-2 delta table done blind; compute κ | Smoke-test all 19 cells × 1 run |
| Fri 4, 14:00–15:00 | **Pre-register:** hash everything, publish the gist | Review the prereg | Freeze the code (git tag) |
| Fri 4, 15:00 → Sat 02:00 | Write the analysis script on smoke-test data | Draft the intro and related work; attend the **Matrawy talk** (20:30 IST, LLM threat modelling) | Full Condition A runs (background, cached) |
| Sat 5, 09:00–14:00 | Run the primary analysis: Figure 1 and Table 1 | Rationale spot-check (60 triples) | Condition B runs plus the Claude condition |
| Sat 5, 14:00 | **Checkpoint.** Is the Condition A data complete and Figure 1 drawn? If **no**, cut Condition B and Claude. If the harness is still broken, **switch to plan B (I10)**. | | |
| Sat 5, 14:00–22:00 | H2, H3 and the robustness checks | Condition B self-tag audit (100 tags) | `verify.py`; repo cleanup |
| Sun 6, 09:00–20:00 | Results and Discussion sections | Limitations and Dual-Use appendix; method section | Figures polished; README declaring the pilot code as prior work |
| Sun 6, 20:00 → Mon 7, 12:00 | Abstract and Figure 1 caption; final pass on numbers | Proofread, check every citation against `analysis/citation-check.md` | Template PDF build; check ≤ 8 pages |
| **Mon 7, by 15:00 IST** | **Submit** (2.5 h buffer). Resubmitting with the same title is allowed until the deadline. | | |

**Solo cuts:** 2 models, 5 runs, no Condition B, no FA1+V. Keep the second rater for κ if you can find any willing person for 1 hour; otherwise state "single rater" as a limitation.

## 10. Paper outline (8 pages maximum)
1. **Introduction:** RA-3 re-assessment, LLM threat modelling, and the question of whether it tracks change.
2. **Related work:** coverage benchmarks on fixed inputs; metamorphic testing of LLMs; TEE overclaiming. Cite only entries marked verified in `docs/research/analysis/citation-check.md`.
3. **Method:** the facility, the edits, the delta table with κ, Conditions A and B, and the pre-registration.
4. **Results:** Figure 1 (SNR), Table 1 (null false positives), H2, H3.
5. **Discussion:** what this means for LLM-assisted SL5 risk assessment; the released regression suite.
6. **Limitations:** a single notional base; the checklist priming in A; temperature; the free-tier models; a team-built delta table.
7. **Appendix:** Dual-Use and Ethics (draft in `docs/research/ideas-ranked.md` §I6). Variants. Prompts.

## 11. Fallback: I10
At the Saturday 14:00 checkpoint, switch to I10 (the GPU-attack precondition audit) only if the harness can't produce Condition A data. Its pre-sprint fixes are in `docs/research/pilots/idea-2/verdict.md`; the main one is rebuilding the arXiv query.

## 12. To do before Fri 4 Dec (allowed: reading and admin, not building)
- [ ] Confirm the team size and who takes P1, P2 and P3.
- [ ] Post the prior-work questions in Discord (`docs/research/human-checks.md` §1).
- [ ] Read RAND RR-A2849-1 Table 5.1 and Appendix A in the PDF.
- [ ] Read the SL5 0.1.3 RA-3 and SI-7 text, the Threat Model page, and the Open Questions page.
- [ ] Read the abstracts of the related work cited in §10 (closest four: 2505.11565, 2605.10808, 2605.23695, 2602.19450).
- [ ] Copy the report template: https://docs.google.com/document/d/1vbJBxspRtoSvn95dPYdXSqHtHKhTSDRU8t-h_lz-kRw/copy?usp=sharing
- [ ] Check that the API keys still work on Thu 3 Dec (Groq and NIM free tiers change).
- [ ] Register and RSVP for the Matrawy talk (Fri 4, 15:00 UTC).
