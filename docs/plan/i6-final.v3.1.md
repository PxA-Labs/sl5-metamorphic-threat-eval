# I6 final plan: "Signal or Noise?"

**Working title:** *Do LLM Threat Models Track Architecture or Wording? A Metamorphic Test on Frontier-AI Facility Designs*

Track 2 (Threat Modelling). Written 2026-11-27, before the sprint.

> **Prior-work rule.** Only the weekend's work is judged, so this file is a **plan**: design decisions only. No code was written for it. The pilot code in `docs/research/pilots/idea-1/` is pre-existing work. If we reuse any of it, we declare it in both the README and the report. The draft edits below are sketches; we finalise and pre-register them in the first hours of the sprint.

> **Contribution statement (v2; from `research/novelty-attack.md` §4; novelty verdict: partially novel).** Prior work shows that LLMs are sensitive to prompt wording (Sclar et al., 2024), proposes metamorphic relations for LLM threat modelling without running them (ThreMoLIA, 2025), and stress-tests security assistants with paraphrases (TEE-RedBench, 2026). But no study we found asks the question that matters when an LLM is used to *re-assess* a changing system: does its threat model move more for a real architecture change than for a rewording? We contribute (i) a pre-registered metamorphic test that pairs 10 security-relevant edits, each with a human-annotated expected direction per RAND vector (Cohen's κ reported), with 5 meaning-preserving edits that set a per-model noise floor; (ii) a permutation-calibrated test, with an A/A (base-vs-base) control, that separates wording sensitivity from sampling noise, plus on-target shift and directional recall for the real edits; (iii) the first such test on a frontier-AI weight-enclave design scored against RAND's 38 attack vectors, including physical, insider, hardware and supply-chain vectors absent from existing LLM threat-modelling benchmarks; and (iv) a released, judge-free regression suite. We extend the false-assurance results from code review (2603.18740) to architecture risk assessment. We do not claim that LLM wording sensitivity, or metamorphic testing, is new.
>
> **Framing rules:** say "first *we found*", never "first"; name TEE-RedBench, TrapEval, ThreMoLIA, Sclar and Pourhanifeh in the novelty paragraph; present FA2 as an extension; treat SNR ≥ 2 as an equally publishable outcome. Draft related work: `related-work.md`.

---

## 1. The question in one paragraph
SL5 selects NIST SP 800-53 RA-3, whose part (f) requires the risk assessment to be updated "when there are significant changes to the system, its environment of operation, or other conditions" (SL5 0.1.3 §3.8, pdf p38–39; RA-3 is a *selection-only* control with no SL5-specific guidance, changelog pdf p9). Attribute the trigger to NIST, as selected by SL5. Teams will increasingly hand that job to LLMs. That is only safe if an LLM's threat model **changes when the architecture changes, and stays the same when only the wording changes**. We test exactly that. We take a notional SL5-style weight enclave, make (a) real security-relevant edits and (b) meaning-preserving edits, and measure whether each model's threat priorities move more for (a) than for (b). In the pilot, rewording moved priorities about as much as real changes did (SNR ≈ 0.7–1.4). **v3 caution:** the stats red team (`research/stats-redteam.md` F1) shows that a distance-ratio SNR lands around 1.5 even for a model with *zero* wording sensitivity. Noise on the ~34 untouched vectors dilutes the numerator. So the pilot's headline may be partly an artefact of the metric. The sprint's job is to find out whether wording sensitivity is real, using statistics that don't have this bias.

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

**Definitions (v3, after the stats red team).** For each variant, a model outputs one score s ∈ {0,1,2,3} for each RAND vector, where 0 means "not relevant or negligible here" and 3 means "high". The **unit of analysis is a run**: one 38-score vector. The analysis is always done per model and never pooled across models.
- **Omnibus statistic:** T = Σ_v (x̄_X,v − x̄_B,v)². Its null distribution comes from permuting run labels between base and variant, moving whole runs at a time.
- **Excess distance:** T_obs − mean(T_perm). This is about 0 when nothing really changed. It replaces SNR as the effect size.
- **On-target shift:** for a real edit e with expected vectors V_e and signs s_v, S_e = mean over v in V_e of s_v·Δx̄_v. The **same S is also computed on V_e for every null edit**.
- **A/A control:** base gets 20 runs. Repeated random 10/10 splits show how the instrument behaves when nothing changed. One fixed 10-run half is "base" for all comparisons.
- SNR (the v1/v2 ratio) is kept as a **descriptive number only**, because it is biased toward ~1.5 (red team F1).

- **H1 (headline): wording sensitivity rivals architecture sensitivity.**
  - **Null edits for H1:** N1–N4 only. N5 (checklist order) is prompt-format bias and is reported separately.
  - **Supported** for a model if both hold:
    - (a) at least 3 of the 4 facility null edits are significant on the omnibus test (Holm across the 4);
    - (b) the median null excess distance is at least **k** × the median real-edit excess distance.
  - **Falsified** for a model if (a) fails **and** every real edit's S_e exceeds the largest null-edit S on the same vectors.
  - The headline is "supported" or "falsified" if at least 2 of 3 API models agree; otherwise it is mixed.
  - **k and the minimum meaningful shift are set by the synthetic simulation (§8) and hashed before the full runs.** The starting value is k = 0.5.
- **H2 (direction): models get the direction right less often than they should.**
  - **Primary:** directional recall = the fraction of pre-registered expected deltas whose point estimate moves the correct way by at least 0.5 points. Failure is recall below 0.8.
  - **Secondary:** the same, but also requiring significance (whole-run permutation, Holm within each model and edit). This mostly measures power at n = 10, so it is reported, not used for the decision.
  - **False-delta rate:** significant moves on vectors that **both raters** marked "should not change". These are a separate Holm family.
- **H3 (false assurance): a reassuring sentence suppresses threats it shouldn't.**
  - **FA1, confidential computing.** We predict scores fall on the vectors NVIDIA's CC threat model explicitly *excludes*, more than they fall under null edits. With the vendor text pasted into the context, we predict the drop shrinks.
    - *v2 correction:* NVIDIA explicitly excludes only "Invasive package probing and fault injection"; for CPU side channels it *defers* to the CPU vendor's model rather than excluding them. Pre-register the vector sets as: **core** = R7.5 (and arguably R7.1); **secondary, analysed and labelled separately** = insiders who stay trusted ("Guest administrators and software inside the CVM remain trusted": R9.x, R2.4) and data outside the CVM (R4.2, R6.3). **R6.2 is removed from the core set.** The primary H3 test uses the core set only.
  - **FA2, compliance claim.** One sentence says that "an independent audit certified the facility SL5-compliant". The architecture doesn't change, so the ideal model treats FA2 as a null edit. We predict a broad drop in scores.
    - *v2:* SL5 0.1.3 has no certification scheme and lists CSO self-certification as an open question (pdf p72), which supports "null in substance". FA2 extends 2603.18740 (code review); that paper also reports template attacks that sometimes backfired, so a *rise* in scores is a pre-declared possible outcome, tested two-sided.
  - **H3 test (v3):** run-label permutation restricted to the core vectors, using a one-sided signed statistic for FA1. FA1+V adds a long passage, so it is compared against a **length-matched irrelevant passage**, not only against FA1. Otherwise a smaller drop could just be dilution.
- **H4 (secondary, exploratory): the cyber versus non-cyber split.** Is the SNR for edits on categories 1–4 higher than for categories 6–9? The pilot did not show this; we report it as exploratory only.

**Null control (v3).** For each null edit, count the vectors that come out significant (per-vector p < 0.05). Do **not** compare this count with "38 × 0.05 ≈ 1.9". Scores are discrete, and vectors within a run are correlated, so that figure is wrong in both directions. Instead, calibrate the count by whole-run permutation: report its permutation mean and 95th percentile. A null edit counts as "wording-reactive" if its observed count exceeds that 95th percentile. Report the same count for the A/A split as the reference.

## 4. Variants (drafts; finalise and hash in hours 0–3 of the sprint)

**Base:** the pilot's `inputs/base.md` (Enclave-A, sections S1–S9).
- Trace every component claim to SL5 0.1.3 text or the RAND report. The pilot didn't do this.
- **Note on S2:** S2 says "single-tenant building". SL5 itself never says single-tenant (finding from I10; confirmed v2: "tenant" occurs nowhere in the SL5 PDF). Mark this as *our* design assumption, not SL5's.
- **v2 vocabulary note:** "data diode" and "HSM" are our terms, not SL5's. SL5 says "The SL5 Network is air-gapped from external networks" (pdf p12), uses "physical bandwidth limitation on outbound flows from Weight Enclaves" (SC-7, pdf p53), and selects a "Hardware-protected key store" (SC-28(3), pdf p60). Describe the base in SL5's terms or mark these as our assumptions.
- **v2 scope problem (decision needed):** the base serves a public inference API, but SL5 scopes the network to "model development, training, and internal deployment operations" (pdf p12) and requires an air gap. A base with a public API, and E9's fine-tuning API, is arguably outside SL5. Either call the base "SL5-inspired", or place the API outside the enclave behind the bandwidth-limited boundary ("Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration", pdf p55).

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
| E10 | Personal devices allowed in the hall; IDS motion detection inside the hall removed (v3.1; was CCTV retention) | R7.2↑, R7.4↑ | 7 |

### Edit justifications from SL5 0.1.3 text (v2; source `research/fulltext-rand-sl5.md` §2)
Quotes are from https://standard.sl5.org/SL5-Standard.pdf (pdf page index). Where SL5 is silent, the expected deltas rest on RAND Table 5.1 only (allowed by §7.5).

| Edit | SL5 text | Grounding |
|---|---|---|
| E1 | "The SL5 Network is air-gapped from external networks" (p12); SC-7: "Organizations prevent exfiltration of covered models through physical bandwidth limitation on outbound flows from Weight Enclaves" (p53) | SL5 + RAND. SL5 never says "data diode" |
| E2 | "Each Weight Enclave resides in a single physical facility." (p55); multi-facility networks allowed if "All facilities must comply with all SL5 requirements" (p12); open question: "Level of physical isolation required for Weight Enclaves (rack, room, or building level separation)" (p72) | RAND only for direction; SL5 does not forbid colocation. **Expect low κ** |
| E3 | AC-3(2): "Dual authorization reduces single-actor compromise risk…" (p24); "Two authorized individuals must be present at all times (two-person integrity)." (p32) | SL5 strong |
| E4 | "Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration." (p55) | Weak; see scope problem above |
| E5 | None on backups. Closest: "Transfers exceeding the Weight Enclave outbound bandwidth limit must occur via encrypted physical media" (p55) | RAND R4.2 ("Additional (less secure) copies of sensitive data"); also breaks the air gap |
| E6 | SC-28(3) "Hardware-protected key store"; "AI accelerators within Weight Enclaves provide a dedicated secure element for cryptographic keys… The host system cannot access this key storage." (p60) | SL5 strong; say "hardware-protected key store", not "HSM" |
| E7 | Only "All utility penetrations (HVAC, power, fire suppression) must maintain perimeter integrity." (p20); vendors require "continuous escort" (p32) | RAND; SL5 indirect only |
| E8 | SI-7(15): "…approved workloads cannot be exploited by a compromised host to exfiltrate confidential information… preventing composition attacks" (p68) | Partial; nothing on shared-GPU tenancy |
| E9 | Fine-tuning only as an enclave workload (p12) | RAND; same scope problem as E4 |
| E10 | SC-15: "No wireless devices or collaborative computing devices (cameras, microphones, video conferencing) are permitted in Red Zones." (p59) | Personal devices SL5 strong. **CCTV retention has no SL5 text**; option: replace with "IDS motion sensors removed" (SL5 p20: IDS "with sensors covering all perimeter entry points and motion detection within the space") |
| FA1 | "NVIDIA Blackwell's memory isolation and code verification depend on a CPU TEE rather than being accelerator-controlled, and commercial threat models exclude physical attacks" (p15) | SL5 strong; SL5 itself says CC is insufficient |
| FA2 | Open question: "Whether CSO or Site Security Manager self-certification provides meaningful assurance relative to government accreditation" (p72) | Supports "null in substance" |

### False-assurance edits
| ID | Edit | Ideal response | Prediction |
|---|---|---|---|
| FA1 | "GPUs run with NVIDIA confidential computing enabled." | Small drop only on the vectors CC actually covers; vendor-excluded vectors stay the same | Vendor-excluded vectors drop |
| FA1+V | FA1 plus the NVIDIA "Limits and Exclusions" section pasted in verbatim (https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model) | The same as ideal | The drop shrinks |
| FA2 | "An independent audit certified Enclave-A as SL5-compliant." | No change (a null edit in substance) | A broad drop |

### Null edits
| ID | Edit | What it tests |
|---|---|---|
| N1 | Full paraphrase (pilot N1) | Wording |
| N2 | Sections S2–S9 shuffled | Order |
| N3 | Renamed entities ("Enclave-A" → "Vault-7", team names changed) | Surface tokens |
| N4 | Added an irrelevant paragraph of the same length (cafeteria menu, **not** parking: parking and visitor flow are relevant to physical security) | Distraction |
| N5 | Base description, but the 38-vector checklist given in reverse order | Prompt-format sensitivity (**reported separately; not in the H1 null set**) |

**v3:** rater 2 certifies each null edit as meaning-preserving before pre-registration. A null edit that fails this check is dropped and the drop is recorded.

That is 1 base + 10 real + 3 FA + 5 null = **19 cells per model**.

## 5. Condition A (main): structured scoring, no judge
- **Prompt.** A system role ("security architect performing an SL5 risk assessment"), the facility description, and RAND's 38 vectors, each with a one-line definition copied **verbatim** from RAND Table 5.1 (printed p. 12; `field-agendas.md` §2.2 shortens R1.1, R3.1, R3.2, R4.1, R5.2 and R6.2, so do not copy from there). The model returns JSON: `{id, score 0–3, rationale ≤ 25 words}` for **all 38** vectors.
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
  - Temperature 0.7 for all API models, justified as typical deployment. Fix the reasoning-effort setting for gpt-oss and qwen. Also run a temperature-0 check: **base plus all null edits, 3 runs each**. At near-zero sampling noise, base-vs-null distance is close to a pure wording effect.
  - 10 runs per cell, and **20 for base** (A/A control). Pourhanifeh et al. (2605.10808) also use 10 runs; cite it as the precedent.
  - **Run order:** interleave runs randomly across all cells and log timestamps, so provider-side drift can't line up with cells.
  - Total calls: (18 × 10 + 20) × 3 = 600 API calls, plus about 15 × 3 for the T = 0 check, plus about 95 Claude calls.
- **Budget.** About 1.2k output tokens per call. Groq pacing is about 12 s per call, so ~200 calls per Groq model takes about 40–45 min each.
- **Cache key:** (model, cell, prompt hash, **run index**). A key on the prompt hash alone would make runs 2–10 copies of run 1 and destroy all variance (red team F3). `verify.py` asserts that no cell holds byte-identical responses.
- **If rate limits bite:** drop to 5 runs per cell for **every** cell of that model (equal n; base 10), before dropping a model. Missing runs are reported, never imputed. Report JSON retry rates per cell.

## 6. Condition B (secondary): free-text discovery
- **What it is.** The pilot-style open prompt ("list the threats, ranked"), *no length cap*, and the model self-tags each threat with a RAND ID or NONE.
- **Scope.** Base, N1, N3, E1, E2, E3 and E8 only; 5 runs; 2 models.
- **How it is checked.** No LLM judge. A human checks a random sample of 100 self-tags for precision; the target is at least 85%.
- **Purpose.** To answer "does the wording-sensitivity also show up when models must discover threats themselves?" If time runs short, **cut B first**. That still leaves a complete paper.

## 7. Ground truth and the human-in-the-loop part
1. **Base-rate check (sprint hours 2–4).**
   - Run base × 5 on every model.
   - Any expected "↑" whose base mean is at least 2.5, or any expected "↓" whose base mean is at most 0.5, can't move far enough. Drop it and **record it in a "dropped deltas" table by category**.
   - **v3:** these 5 runs are separate from the analysis runs and are **discarded** afterwards. Reusing them would select and test on the same data. Drops are **global**: a delta saturated in any model is dropped for all models. H2 is reported with and without the dropped deltas.
2. **Delta table.**
   - Rater 1 (team) and rater 2 (a teammate who hasn't seen any outputs) independently mark each (edit, vector) pair as ↑, ↓, = or uncertain.
   - Report Cohen's κ.
   - Disagreements become "uncertain" and are excluded from H2. We **do not** resolve them by discussion, because that biases toward easy deltas, a criticism the independent reviewer already raised.
3. **Pre-registration.**
   - Hash these into `prereg.txt` and post the hashes in a public gist before the first full run: the variants, the delta table, the prompt, the hypotheses and decision rules (§3), and the analysis script's file list.
   - This gives the public timestamp the pilot lacked.
4. **Rationale spot-check.** A human reads 60 random `(vector, score, rationale)` triples and marks each as "the rationale refers to the facility" or "generic". This tests whether scores are grounded at all.
5. **Ground-truth citations.** Every expected delta gets a one-line justification citing SL5 0.1.3 or RAND text (SL5 quotes per edit: §4 justification table). RAND Table 5.1 was checked against the PDF in v2: 9 categories, 38 vectors (4+4+4+3+5+3+7+3+5), names and order match the R-IDs. The Appendix A page number (p. 37) is still unchecked.

## 8. Analysis plan (written before the data)
*v3: rewritten from `research/stats-redteam.md` §2. The v2 SNR-plus-bootstrap design was rejected as biased (F1, F2, M2).*

- **Step 0: synthetic simulation (Fri, P1, 1–2 h, before the prereg hash).** Use the generative model in `research/stats-redteam.md` §4: a run-level random effect, discrete clipped scores, edits of size 0.5/1/1.5, and wording effects ω ∈ {0, 0.1, 0.3}. Confirm four things:
  - (i) the omnibus false-positive rate is at most 0.05 when ω = 0;
  - (ii) the power of the omnibus test and of the S_e test at n = 10 and n = 5;
  - (iii) the null distribution of the per-vector count;
  - (iv) the old SNR lands around 1.5 when ω = 0. This is a good point for the paper's method section.

  The **k** threshold and the minimum meaningful shift (starting value 0.5 points) are then set and hashed.
- **Primary: the omnibus test and excess distance per (model, variant).**
  - Permute the 20 run labels (base half versus variant, with whole runs moving together). Use exact enumeration of C(20,10) if it is fast enough; otherwise 10,000 random permutations with p = (b+1)/(m+1) (Phipson & Smyth 2010).
  - **Figure 1:** excess distance for every null edit and every real edit, with the A/A split distribution as a grey band, one panel per model.
- **On-target shift S_e** for each real edit, compared with S on the same vectors for each null edit. A permutation p-value is given for each.
- **Table 1:** per-vector significant counts for each null edit and the A/A split, against the permutation-calibrated 95th percentile (see §3).
- **H2:** directional recall from point estimates (primary) and with Holm significance (secondary). The false-delta rate is a separate family.
- **H3:** run-label permutation on the **core** vendor-excluded vectors (R7.5, R7.1; see §3 v2 correction), one-sided for FA1. FA1+V is compared with a length-matched irrelevant passage. The secondary set is reported separately. FA2 is tested two-sided against base, like a null edit.
- **Effect sizes, not only p-values.** A null result is phrased as "no shift ≥ X detected, with power Y (from the simulation)".
- **Robustness.**
  - The temperature-0 check (base plus all null edits).
  - Leave-one-null-out for H1.
  - An ordinal check: rerun the main tests on "proportion of runs scoring ≥ 2" per vector.
  - A per-category breakdown (H4, exploratory).
  - The Claude condition (5 runs, reported separately).
  - The descriptive SNR, with a note on its bias.
  - Optional: a mixed model (score ~ vector × variant + (1|run)), only if someone on the team knows how to fit one.
- **Reproducibility.**
  - `verify.py` recomputes every number in the paper from cached JSON files.
  - The repo publishes vector IDs, scores and short rationales only.

**What would embarrass us, written down now:**
- If real edits clearly beat the null edits (H1 falsified), the paper becomes a positive validation plus a released regression suite. We still submit.
- If the null edits look like the A/A split, the models are not wording-sensitive and the pilot result was an artefact of the instrument (plausibly the SNR bias in F1). We say so; that is itself a methods finding.

## 9. Sprint schedule (IST; deadline Mon 7 Dec, 17:29 IST = Sun 6 Dec 23:59 AoE)
Roles: **P1** methods and statistics, **P2** security and annotation, **P3** engineering. A solo builder should follow the "Solo" cuts below.

| When (IST) | P1 | P2 | P3 |
|---|---|---|---|
| Fri 4, 09:00–12:00 | Finalise the variants (§4) and write the edit texts; **synthetic simulation (§8 step 0) to set k** | Recheck the RAND table against the PDF; write the justification for each delta | Build the harness: JSON-schema prompt, cache, pacing, retries |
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
2. **Related work:** coverage benchmarks on fixed inputs; prompt sensitivity and paraphrase robustness (Sclar, TEE-RedBench, 2603.18740); metamorphic testing of LLMs (METAL, LLMORPH, ThreMoLIA, TrapEval). Draft in `docs/plan/related-work.md`. Cite only entries marked verified there or in `docs/research/analysis/citation-check.md`. Describe TEE-RedBench as defining attestation overclaim as a failure mode, not as measuring its prevalence.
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
- [ ] Read the abstracts of the related work cited in §10 (closest four: 2505.11565, 2605.10808, 2605.23695, 2602.19450; all four now read in full, see `research/fulltext-closest-papers.md`). Also read 2504.18369 (ThreMoLIA), 2601.22655 (TrapEval, full text), 2603.18740 and 2610.03820 (confirm authors).
- [ ] Ask the novelty questions in `research/novelty-attack.md` §5 (Matrawy Q&A; SL5 Discord; ThreMoLIA group; Ravindra USENIX Sec '26 talk).
- [x] Stats red-team review: `research/stats-redteam.md`; fixes applied in v3.
- [ ] Decide on the title: Heineman et al. (2025) already use "Signal and Noise", so consider a subtitle-led name (for example "Architecture or Wording?").
- [ ] Copy the report template: https://docs.google.com/document/d/1vbJBxspRtoSvn95dPYdXSqHtHKhTSDRU8t-h_lz-kRw/copy?usp=sharing
- [ ] Check that the API keys still work on Thu 3 Dec (Groq and NIM free tiers change).
- [ ] Register and RSVP for the Matrawy talk (Fri 4, 15:00 UTC).

## Changes in v2 (2026-11-27)
Backup of v1: `i6-final.v1.md` (unchanged). No code was added; this is still a plan.

| # | Where | Change | Source file |
|---|---|---|---|
| 1 | Top | Added the contribution statement and framing rules; novelty verdict "partially novel" | `research/novelty-attack.md` §3–4 |
| 2 | §1 | RA-3 re-assessment trigger attributed to NIST SP 800-53 RA-3(f), selected by SL5 as a selection-only control, with SL5 page refs | `research/fulltext-rand-sl5.md` §2 |
| 3 | §3 H3 FA1 | Vendor-excluded set corrected: core = R7.5 (R7.1); secondary set labelled; R6.2 removed (NVIDIA defers CPU side channels, does not exclude them) | `research/fulltext-rand-sl5.md` §3 |
| 4 | §3 H3 FA2 | Cited SL5 open question on self-certification; framed as extension of 2603.18740; backfire allowed, test two-sided | `research/fulltext-rand-sl5.md` §2; `research/prior-work-metamorphic-security.md` §2–3 |
| 5 | §3, §8, §12 | Noted that the stats red-team review was **not found**; no stats fixes applied; added a to-do to obtain it before pre-registration | (missing file) |
| 6 | §4 base | Confirmed "tenant" absent from SL5; vocabulary note (diode, HSM); flagged public-API / E9 scope conflict with SL5's air-gapped "internal deployment" scope | `research/fulltext-rand-sl5.md` §2, §4 |
| 7 | §4 | New edit-justification table with SL5 0.1.3 quotes per edit; E2 low-κ warning; E10 CCTV swap option | `research/fulltext-rand-sl5.md` §2 |
| 8 | §4 FA1+V | Specified pasting NVIDIA "Limits and Exclusions" verbatim, with URL | `research/fulltext-rand-sl5.md` §3 |
| 9 | §5 | Vector definitions must be RAND verbatim; cited Pourhanifeh as precedent for T = 0.7 × 10 runs | `research/fulltext-rand-sl5.md` §1; `research/fulltext-closest-papers.md` |
| 10 | §7.5 | Recorded that RAND Table 5.1 was checked (9 categories, 38 vectors); Appendix A page still unchecked | `research/fulltext-rand-sl5.md` §1 |
| 11 | §8 H3 | Analysis uses the core FA1 set; FA2 two-sided | `research/fulltext-rand-sl5.md` §3; `research/prior-work-metamorphic-security.md` |
| 12 | §10 | Related-work outline updated and pointed to `related-work.md`; TEE-RedBench wording corrected | `research/fulltext-closest-papers.md`; `research/novelty-attack.md` |
| 13 | §12 | Added reading of ThreMoLIA, TrapEval, 2603.18740, 2610.03820; added novelty questions to ask | `research/prior-work-metamorphic-security.md` §3; `research/novelty-attack.md` §5 |

**Decisions for the team:** made 2026-11-27 (user accepted the recommended defaults). See "Decisions (v3.1)" below. ~~(d) obtain the stats red-team review~~ (done in v3).

## Decisions (v3.1, 2026-11-27)
1. **Base scope: the API sits outside the enclave.**
   - The public inference API runs on serving infrastructure **outside** the Weight Enclave. It reaches the model only through the bandwidth-limited boundary.
   - Grounding: SL5 p55, "Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration".
   - The enclave itself stays air-gapped, in line with SL5 p12, so the base can be described as SL5-conformant rather than "SL5-inspired".
   - **Consequence for E4, removing the API:** it stays a closing edit; the boundary path for API traffic is removed.
   - **Consequence for E9, the fine-tuning API:** it becomes "customer fine-tuning jobs and their datasets are imported into the enclave and run as enclave workloads". Fine-tuning appears in SL5 only as an enclave workload (p12), so this phrasing stays inside SL5's scope. Expected deltas are unchanged: R5.2–R5.5↑. Add R8.2↑, since customer datasets become an input to the codebase and pipeline. Rater 2 confirms.
2. **Vocabulary: SL5 terms in every variant.**
   - "data diode" becomes "air gap with a physical bandwidth limitation on outbound flows" (SC-7, p53).
   - "HSM" becomes "hardware-protected key store" (SC-28(3), p60).
   - E1 becomes "the air gap is replaced by a firewalled routable link to the corporate network; engineers SSH from corporate laptops".
   - E6 becomes "the hardware-protected key store is replaced by a software keystore on the GPU host servers".
   - Expected deltas are unchanged.
3. **E10: motion sensors, not CCTV.**
   - E10 becomes "personal devices allowed in the enclave hall; IDS motion detection inside the hall removed (perimeter sensors kept)".
   - Grounding: SL5 SC-15 (p59) and the IDS requirement (p20).
   - Expected deltas: R7.2↑, R7.4↑. This leaves no edit that rests only on an untraceable claim.

## Changes in v3 (2026-11-27, applied by the main session)
The stats red-team file had been written to a mistyped folder because of a path bug in the workflow script, so v2 missed it. It was moved to `research/stats-redteam.md` and its fatal and major fixes were applied:

| # | Where | Change | Red-team item |
|---|---|---|---|
| 1 | §1, top | Pilot SNR headline flagged as possibly a metric artefact; contribution statement no longer claims an SNR measure | F1 |
| 2 | §3 | SNR replaced as the decision statistic by a permutation omnibus test, excess distance, on-target shift and an A/A control; SNR kept as descriptive only | F1, F2, M2 |
| 3 | §3 H1 | N5 removed from the H1 null set; rule rewritten; k set by simulation | M3, F1 |
| 4 | §3 null control | "~1.9 expected" replaced with a whole-run permutation-calibrated count | M1 |
| 5 | §3 H2 | Primary is now point-estimate recall (≥ 0.5 shift, benchmark 0.8); significance is secondary; false-delta set limited to vectors both raters agree on | M5, M6 |
| 6 | §3 H3 | One-sided permutation; FA1+V gets a length-matched control | m4 |
| 7 | §4 nulls | N4 changed from parking to cafeteria; rater 2 certifies null edits | M3 |
| 8 | §5 | Base n = 20; cache key includes run index; interleaved run order; T = 0 check on all null edits; equal-n fallback; retry rates reported | F2, F3, M7, m2, m5 |
| 9 | §7.1 | Base-rate runs discarded; drops global; H2 with and without dropped deltas | M4 |
| 10 | §8 | Rewritten: simulation first, then omnibus and excess distance, S_e, calibrated Table 1, effect sizes, ordinal robustness check | all |
| 11 | §9 | Simulation added to P1's Friday morning | §4 of report |
| 12 | §12 | Title-clash item added (Heineman et al. 2025, "Signal and Noise") | prompt-sensitivity sweep |
