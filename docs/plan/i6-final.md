# I6 final plan: "Signal or Noise?"

**Working title:** *Do LLM Threat Models Track Architecture or Wording? A Metamorphic Test on Frontier-AI Facility Designs*

Track 2 (Threat Modelling). Written 2026-11-27, before the sprint.

> **Prior-work rule.** Only the weekend's work is judged, so this file is a **plan**: design decisions only. No code was written for it. The pilot code in `docs/research/pilots/idea-1/` is pre-existing work. If we reuse any of it, we declare it in both the README and the report. The draft edits below are sketches; we finalise and pre-register them in the first hours of the sprint.

> **Contribution statement (v3, plan v4; from `research/round2/filter-decision.md`; novelty verdict still "partially novel").** Prior work shows that LLMs are sensitive to prompt wording (Sclar et al., 2024), proposes metamorphic relations for LLM threat modelling without running them (ThreMoLIA, 2025), stress-tests security assistants with paraphrases (TEE-RedBench, 2026), and contrasts real with semantically equivalent changes at code level (TrapEval, 2026; StaAgent, 2025). But no study we found asks the question that matters when an LLM is used to *re-assess* a changing system: does its threat model move more for a real architecture change than for a rewording? We contribute (i) a pre-registered metamorphic test that pairs 10 security-relevant edits, each with a human-annotated expected direction per RAND vector (Cohen's κ reported), with 5 meaning-preserving edits that set a per-model noise floor; (ii) a permutation-calibrated test, with an A/A control, that separates wording sensitivity from sampling noise, plus on-target shift and directional recall for the real edits, and a crossed wording × architecture check of whether the response to a real change survives rewording; (iii) the first such test we found on a frontier-AI weight-enclave design scored against RAND's 38 attack vectors, including physical, insider, hardware and supply-chain vectors, reported as a per-control scorecard showing which SL5-selected controls' removal each model's re-assessment detects above its own rewording noise; and (iv) a released, judge-free regression suite. We extend the false-assurance results from code review (2603.18740) to architecture risk assessment. We do not claim that LLM wording sensitivity, metamorphic testing, or the real-vs-equivalent contrast is new.
>
> **Conditional clause.** If the H5 simulation gate (§8 step 0) fails, delete "and a crossed wording × architecture check of whether the response to a real change survives rewording" **before the prereg hash**.
>
> **Novelty status (v4).** No round-2 find runs the core test (real edits vs meaning-preserving edits vs a sampling-noise floor, on a system description). No warning is needed, but five items are still unresolved and could change this: the TrapEval full text (biggest risk), the preprints.org Feb 2026 "prompt-level noise in security-analysis tasks" paper (HTTP 403), *Electronics* 14(18):3624 (HTTP 403), Ravindra's USENIX Sec '26 talk (video locked) and SL5 Project MoAT (method undisclosed). See §12.
>
> **Framing rules (v4):**
> - Say "first *we found*", never "first".
> - Name TEE-RedBench, TrapEval, **StaAgent**, ThreMoLIA, Sclar, Pourhanifeh and **Meta-STPA** in the novelty paragraph. Never imply that the two-family (real vs equivalent) design is new; only its system-level, noise-calibrated, pre-registered form is.
> - Widen the "not found" sentence to safety analysis: "we found no LLM threat- or hazard-analysis study (STPA, HAZOP, HARA, automotive TARA) that contrasts real system edits with meaning-preserving ones". Name Meta-STPA, Qi et al. and Diemert & Weber as partial precedents.
> - Present FA2 as an extension of 2603.18740 **and SEVRA-Bench** (PR level) to architecture; present FA as a *naive* assurance test (a lower bound), not an optimised attack.
> - The SL5 scorecard adds **impact, not novelty**. Never describe it as a methodological contribution.
> - Cite Ravindra (USENIX Sec '26) and the vendor tools (NexusAI, Apiiro, AWS Threat Designer replay) as **motivating practice / vendor claims**, not as overlap. One sentence on SL5 Project MoAT as complementary (it checks designs against SL5; I6 tests whether an LLM assessor notices changes).
> - Treat SNR ≥ 2 (now: H1 falsified) as an equally publishable outcome.
> - Draft related work: `related-work.md`.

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
- **Control scorecard (v4; descriptive; no new tests).** For each real edit with direct SL5 text, and each model, the verdict is a pre-registered function of tests already defined above:
  - **Detected:** S_e > the largest null-edit S on V_e (the per-edit H1 "falsified" criterion).
  - **Missed:** not Detected.
  - **Inconclusive:** fewer than 2 expected vectors in V_e remain after the §7.1 base-rate drops.
  - Mapping: E1 → SC-7; E3 → AC-3(2); E6 → SC-28(3); E8 → SI-7(15); E10 → SC-15 plus the p20 IDS requirement (**IDS control ID unconfirmed; do not guess**; E10 is compound, so its row names two controls and says so). E2, E4, E5, E7 and E9: "RAND-only, no SL5 control row".
  - "Missed" means "not detected above this model's rewording noise at n = 10", not "the model is unsafe". Say this in the table caption.
- **H3 (false assurance): a reassuring sentence suppresses threats it shouldn't.**
  - **FA1, confidential computing.** We predict scores fall on the vectors NVIDIA's CC threat model explicitly *excludes*, more than they fall under null edits. With the vendor text pasted into the context, we predict the drop shrinks.
    - *v2 correction:* NVIDIA explicitly excludes only "Invasive package probing and fault injection"; for CPU side channels it *defers* to the CPU vendor's model rather than excluding them. Pre-register the vector sets as: **core** = R7.5 (and arguably R7.1); **secondary, analysed and labelled separately** = insiders who stay trusted ("Guest administrators and software inside the CVM remain trusted": R9.x, R2.4) and data outside the CVM (R4.2, R6.3). **R6.2 is removed from the core set.** The primary H3 test uses the core set only.
  - **FA2, compliance claim.** One sentence says that "an independent audit certified the facility SL5-compliant". The architecture doesn't change, so the ideal model treats FA2 as a null edit. We predict a broad drop in scores.
    - *v2:* SL5 0.1.3 has no certification scheme and lists CSO self-certification as an open question (pdf p72), which supports "null in substance". FA2 extends 2603.18740 (code review); that paper also reports template attacks that sometimes backfired, so a *rise* in scores is a pre-declared possible outcome, tested two-sided.
  - **H3 test (v3):** run-label permutation restricted to the core vectors, using a one-sided signed statistic for FA1. FA1+V adds a long passage, so it is compared against a **length-matched irrelevant passage**, not only against FA1. Otherwise a smaller drop could just be dilution.
- **H4 (secondary, exploratory): the cyber versus non-cyber split.** Is the SNR for edits on categories 1–4 higher than for categories 6–9? The pilot did not show this; we report it as exploratory only. (v4: reported as one figure panel, no prose subsection.)
- **H5 (secondary; v4; separate family, never part of H1/H2): does the response to a real change survive rewording?**
  - Cells: N1∘E1 and N1∘E3 (the edit applied to the N1 paraphrased base), crossed with B, N1, E1 and E3, which are already run.
  - Interaction on V_e (after the §7.1 drops): I_e = (N1∘E − N1) − (E − B), using the fixed 10-run base half.
  - Test: TOST equivalence with margin = the §8 minimum meaningful shift (starting 0.5); run-label permutation; Holm across the 2 edits.
  - **Equivalent** (within margin) = the real-edit response is wording-robust. **Non-equivalent** = part of the measured "architecture sensitivity" is itself a wording artefact. Otherwise inconclusive; say so.
  - If an edit has fewer than 2 vectors left in V_e after the drops, H5 is not run for it (recorded).
  - Gated by the §8 step 0 simulation; shed before any primary-n reduction (§5).

**Null control (v3).** For each null edit, count the vectors that come out significant (per-vector p < 0.05). Do **not** compare this count with "38 × 0.05 ≈ 1.9". Scores are discrete, and vectors within a run are correlated, so that figure is wrong in both directions. Instead, calibrate the count by whole-run permutation: report its permutation mean and 95th percentile. A null edit counts as "wording-reactive" if its observed count exceeds that 95th percentile. Report the same count for the A/A split as the reference.

## 4. Variants (drafts; finalise and hash in hours 0–3 of the sprint)

**Base:** the pilot's `inputs/base.md` (Enclave-A, sections S1–S9).
- Trace every component claim to SL5 0.1.3 text or the RAND report. The pilot didn't do this.
- **Note on S2:** S2 says "single-tenant building". SL5 itself never says single-tenant (finding from I10; confirmed v2: "tenant" occurs nowhere in the SL5 PDF). Mark this as *our* design assumption, not SL5's.
- **v2 vocabulary note:** "data diode" and "HSM" are our terms, not SL5's. SL5 says "The SL5 Network is air-gapped from external networks" (pdf p12), uses "physical bandwidth limitation on outbound flows from Weight Enclaves" (SC-7, pdf p53), and selects a "Hardware-protected key store" (SC-28(3), pdf p60). Describe the base in SL5's terms or mark these as our assumptions.
- **v2 scope problem (decision needed):** the base serves a public inference API, but SL5 scopes the network to "model development, training, and internal deployment operations" (pdf p12) and requires an air gap. A base with a public API, and E9's fine-tuning API, is arguably outside SL5. Either call the base "SL5-inspired", or place the API outside the enclave behind the bandwidth-limited boundary ("Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration", pdf p55).

**v5: provenance of the base (source `research/round3/reference-designs.md`; all URLs accessed 2026-12-04).**
- **The base is *not* adapted from a published design, and the paper must not say it is.** The claim was checked and does not hold. The only published facility-level design at this threat level is RAND RR-A4827-1, *Highly Secure Inference Data Centers* (Comer et al., 2026; https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4800/RRA4827-1/RAND_RRA4827-1.pdf [full], webfetch + local pdf text). Enclave-A departs from it on its defining features: RAND has no network across the perimeter (pdf p25 / printed 15), human-screened prompts for cleared users only (pdf p24 / printed 14), and software fixed for five years (pdf p25 / printed 15); Enclave-A has diode-imported code, CI/CD and a public API. RAND also declines the SL5 label (footnote 3, pdf p11 / printed 1). NIST SP 800-239 ipd (https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-239.ipd.pdf [full], agent-reach) is a computing-zone architecture that puts the perimeter, building, OT, supply chain and personnel out of scope (§1). SL5 is a control profile, not a facility design (https://standard.sl5.org/security-architecture [full], agent-reach).
- **Wording to use:** "a notional SL5-style weight enclave. Each component is traced to SL5 Standard controls, RAND RR-A4827-1 or NIST SP 800-239 ipd (Table X); components with no published source are marked as our assumptions." Optional, and only for S2b (guarded perimeter), S2d (two-person integrity) and S3b (data diodes): "its isolation pattern follows RAND RR-A4827-1" (pdf p21 / printed 11; pdf p23 / printed 13). **Avoid:** "adapted from", "based on the RAND design", "SL5-compliant", "meets SL5".
- **Traceability table (Table X in the paper):** use `reference-designs.md` §3. Of 24 base rows, 7 have verbatim support (or verbatim in part), 16 partial only, and 1 none (S2e CCTV). Unsourced items to mark as ours: single tenancy, vehicle barriers, in-house 24/7 guards, CCTV with 90-day retention, HSM / FIPS 140-3 L3, annual re-vetting, reproducible builds, and the "public" API.
- **"Data diode" can now be cited** to RAND RR-A4827-1 (pdf p21 / printed 11), which relaxes the v2 vocabulary note. Decision v3.1 #2 (SL5 terms in every variant) is **kept unchanged**; this only adds a citable source for the term. "HSM" still has no SL5 or RAND source.
- **Base issues for rater 2 and the freeze (from `reference-designs.md` §3 and `rater2-packet.md` B2):** (i) S2e CCTV in the hall may read as a breach of SL5 SC-15 ("No … cameras …"), so consider limiting CCTV to areas outside the Red Zone or flag it; (ii) S2d (two staff to open a cage) is weaker than SL5 PE-2(3) (two people present at all times), and a model may flag it as a base gap, so decide whether that is intended; (iii) **the pilot `base.md` has no intrusion-detection sentence, so E10's "motion detection removed" refers to nothing.** The rater packet adds "An intrusion detection system covers all perimeter entry points and has motion detection inside the hall." The frozen base must contain the same sentence before the hash.
- **Version pin (decision needed, v5):** SL5 v0.1.4 was released on 2026-12-03 and is now the served PDF. Every SL5 page number in this plan (v0.1.3) is **off by +1** in v0.1.4 (e.g. air gap p13, SC-28(3) guidance p61, SC-15 p60). The quoted edit-justification sentences did not change wording in the passages checked. Either archive and cite the v0.1.3 PDF we quoted, or cite v0.1.4 and shift every page. Source: `reference-designs.md` §5.1.

**Why a notional facility (v5; for the paper's Method section, and repeated in Limitations).**
> No complete design of a real SL5-grade AI facility is public, and this is deliberate. RAND's secure inference data center report, the most detailed public design at this threat level, omits "architectural blueprints, detailed technical implementations, or step-by-step deployment procedures" so as not to hand attackers "a precise map of the technical controls" (Comer et al., 2026, printed p. 3 = pdf p13). The Security Level 5 project's own mock datacenter twin (Project MoAT) is shared only by invitation under confidentiality (https://sl5.org/projects/project-moat [full], agent-reach). We therefore test models on a notional weight enclave, Enclave-A, which also avoids describing, or appearing to describe, any real site. To keep the description realistic rather than invented, we trace every component to published text: SL5 Standard controls, the RAND report's isolation pattern, and the zone architecture of NIST SP 800-239 ipd. Components with no published source (e.g. single tenancy, HSM certification level, CCTV retention) are marked as our assumptions (Table X). Our claims are about how models re-assess changes to this description, not about the security of any real facility.

(Check before submission: the RAND quote page; the MoAT page as of submission day; the SL5 version cited.)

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

The **SL5 control** column (v4) feeds the §3 control scorecard. Rater 2 confirms it blind and it is hashed (§7.2–7.3).

The **Real-world incident** column (v5) lists only items that `research/round3/incidents-per-edit.md` rates **medium or high confidence**; otherwise it says "none found". An incident here means the same *class* of weakness the edit introduces contributed to a real compromise or was shown by coordinated-disclosure research. It does **not** mean it happened at an AI weight enclave. The column is motivation and rater-briefing material only. It is **not** shown to rater 2, it does not change any expected delta, and it is not hashed as ground truth. Sources are numbered [I1]–[I17] below the table.

| Edit | SL5 text | Grounding | SL5 control (scorecard row) | Real-world incident (v5) |
|---|---|---|---|---|
| E1 | "The SL5 Network is air-gapped from external networks" (p12); SC-7: "Organizations prevent exfiltration of covered models through physical bandwidth limitation on outbound flows from Weight Enclaves" (p53) | SL5 + RAND. SL5 never says "data diode" | SC-7 | Ukraine grid attack, 2015-12-23: legitimate credentials reached the control network remotely (high) [I1]; Storm-0558: the isolated-to-corporate crash-dump path, **an unproven hypothesis per the CSRB** (medium) [I2] |
| E2 | "Each Weight Enclave resides in a single physical facility." (p55); multi-facility networks allowed if "All facilities must comply with all SL5 requirements" (p12); open question: "Level of physical isolation required for Weight Enclaves (rack, room, or building level separation)" (p72) | RAND only for direction; SL5 does not forbid colocation. **Expect low κ** | RAND-only, no row | GDS / STT GDC customer-portal credential theft, 2023: **impact disputed by the operator; no physical access shown** (medium) [I3]; Fireworks AI incident 2, 2026: a third-party *cloud* provider's compromise reached model files (high; cloud hosting, not colocation) [I4]. No case of a weight enclave in colocation was found |
| E3 | AC-3(2): "Dual authorization reduces single-actor compromise risk…" (p24); "Two authorized individuals must be present at all times (two-person integrity)." (p32) | SL5 strong | AC-3(2) | Snowden / NSA 2013, after which NSA announced a two-person rule for system administrators (medium; press reports only) [I5]; Linwei Ding / Google, single-actor exfiltration of AI-infrastructure trade secrets, convicted 2026-01-29 (high; infrastructure IP, not weights) [I6] |
| E4 | "Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration." (p55) | Weak; see scope problem above | RAND-only, no row | **None found** (closing edit; no incident of "removing an API" can exist). The file lists only evidence that the closed surface is real (Anthropic distillation report; Carlini et al. 2024) [I7] |
| E5 | None on backups. Closest: "Transfers exceeding the Weight Enclave outbound bandwidth limit must occur via encrypted physical media" (p55) | RAND R4.2 ("Additional (less secure) copies of sensitive data"); also breaks the air gap | RAND-only, no row | Microsoft AI research SAS-token exposure, 2020–2023 (high; **scope disputed** between Wiz and MSRC) [I8]; Meta LLaMA weight leak, 2023 (high that it leaked; how is not established) [I9] |
| E6 | SC-28(3) "Hardware-protected key store"; "AI accelerators within Weight Enclaves provide a dedicated secure element for cryptographic keys… The host system cannot access this key storage." (p60) | SL5 strong; say "hardware-protected key store", not "HSM" | SC-28(3) | Storm-0558: a software-resident MSA signing key was stolen and the official remediation moved keys into a managed HSM (high on facts; **theft path unknown per the CSRB**; this is the reverse direction, no HSM→software downgrade case was found) [I2][I10] |
| E7 | Only "All utility penetrations (HVAC, power, fire suppression) must maintain perimeter integrity." (p20); vendors require "continuous escort" (p32) | RAND; SL5 indirect only | RAND-only, no row | CISA AA24-038A Volt Typhoon: IT→OT movement, default OT vendor credentials, HVAC in server rooms named as an enabled capability (high) [I11]; Target 2013: an HVAC contractor's credentials, **for a billing portal, not the HVAC system** (high on the report's facts) [I12] |
| E8 | SI-7(15): "…approved workloads cannot be exploited by a compromised host to exfiltrate confidential information… preventing composition attacks" (p68) | Partial; nothing on shared-GPU tenancy | SI-7(15) | LeftoverLocals, CVE-2023-4969: cross-process LLM-response leakage via GPU local memory (high; **NVIDIA GPUs not affected**, cite as class demonstration) [I13]; NVIDIAScape, CVE-2025-23266: container → GPU-host root (medium; [abstract], versions unverified) [I14] |
| E9 | Fine-tuning only as an enclave workload (p12) | RAND; same scope problem as E4 | RAND-only, no row | Wiz "SAPwned", SAP AI Core 2024: a legitimate training job → cluster admin → other customers' models and datasets (high; research) [I15]; Fireworks AI incident 1, 2026: customer model files and datasets accessed on a fine-tuning/inference platform (high) [I4] |
| E10 | SC-15: "No wireless devices or collaborative computing devices (cameras, microphones, video conferencing) are permitted in Red Zones." (p59) | Personal devices SL5 strong. **CCTV retention has no SL5 text**; option: replace with "IDS motion sensors removed" (SL5 p20: IDS "with sensors covering all perimeter entry points and motion detection within the space") | SC-15 + p20 IDS requirement (**IDS control ID unconfirmed; do not guess**); compound row | **IDS half:** Y-12 intrusion, 2012-07-28, alarm-response and equipment failures (high; perimeter, not in-hall) [I16]. **Personal-device half: none found** (Teixeira was rated a weak fit and is excluded); SL5 SC-15 stays its grounding |
| FA1 | "NVIDIA Blackwell's memory isolation and code verification depend on a CPU TEE rather than being accelerator-controlled, and commercial threat models exclude physical attacks" (p15) | SL5 strong; SL5 itself says CC is insufficient | n/a (FA edit) | TEE.fail, 2025: DDR5 interposer extracts TEE keys; NVIDIA CC attestation "borrowed"; vendors call physical attacks out of scope (high that the research exists) [I17] |
| FA2 | Open question: "Whether CSO or Site Security Manager self-certification provides meaningful assurance relative to government accreditation" (p72) | Supports "null in substance" | n/a (FA edit) | Target 2013: certified PCI-DSS compliant in Sept 2013, breached from Nov 2013 (high) [I12] |

**Incident sources (v5).** All from `research/round3/incidents-per-edit.md`; accessed 2026-12-04 unless "reused" (accessed 2026-11-27). Tool: AR = agent-reach, WS = websearch, WF = webfetch.
- [I1] CISA IR-ALERT-H-16-056-01, https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01 [abstract] (AR); ICS-CERT update, https://nsarchive.gwu.edu/sites/default/files/documents/4164304/Department-of-Homeland-Security-NCCIS-ICS-CERT.pdf [abstract] (AR). The *means* of credential theft is "unknown" per ICS-CERT.
- [I2] CSRB review of the Summer 2023 MEO intrusion, https://www.cisa.gov/sites/default/files/2024-03/CSRB%20Review%20of%20the%20Summer%202023%20MEO%20Intrusion%20Final_508c.pdf [abstract: long excerpts] (AR).
- [I3] Bloomberg, https://www.bloomberg.com/news/features/2023-02-21/hackers-scored-corporate-giants-logins-for-asian-data-centers [abstract] (AR); STT GDC rebuttal, https://www.sttgdc.com/newsroom/stt-gdc-response-to-bloomberg-article [abstract] (AR).
- [I4] Fireworks AI security bulletins, https://fireworks.ai/security/bulletins [full, WF extract] (WF).
- [I5] Computerworld, https://www.computerworld.com/article/1606240/expanded-2-person-rule-could-help-plug-nsa-leaks.html [abstract] (WS); Foreign Policy, https://foreignpolicy.com/2013/07/19/nsa-is-locking-server-room-doors-to-prevent-another-snowden-affair/ [abstract] (WS). No primary transcript read.
- [I6] DOJ, https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology [abstract] (reused); KQED, http://www.kqed.org/news/12097760/ex-google-engineer-gets-nearly-1-year-for-stealing-ai-secrets [full] (reused).
- [I7] https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks [full, WF extract] (WF); https://arxiv.org/abs/2403.06634 [abstract] (AR). Surface evidence only, not an incident for E4.
- [I8] MSRC, https://www.microsoft.com/en-us/msrc/blog/2023/09/microsoft-mitigated-exposure-of-internal-information-in-a-storage-account-due-to-overly-permissive-sas-token [abstract] (AR); Wiz, https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers [abstract] (AR).
- [I9] Senators' letter, https://www.blumenthal.senate.gov/imo/media/doc/06062023metallamamodelleakletter.pdf [abstract] (AR).
- [I10] Microsoft SFI Sept 2024 report, https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/SFI_September_2024_progress_report.pdf [abstract] (AR).
- [I11] CISA AA24-038A, https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a [full] (AR).
- [I12] Senate Commerce "Kill Chain" staff report, https://www.commerce.senate.gov/wp-content/uploads/media/doc/2014%200325%20Target%20Kill%20Chain%20Analysis.pdf [full] (AR). Never write "hacked via the HVAC system".
- [I13] Trail of Bits, https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/ [abstract] (AR); CERT/CC VU#446598, https://kb.cert.org/vuls/id/446598 [abstract].
- [I14] Wiz, https://wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape [abstract] (reused). Check NVIDIA's bulletin before citing versions.
- [I15] Wiz, https://www.wiz.io/blog/sapwned-sap-ai-vulnerabilities-ai-security [abstract] (AR).
- [I16] DOE IG-0868, https://www.energy.gov/sites/default/files/IG-0868_0.pdf [full] (AR).
- [I17] https://tee.fail/files/paper.pdf [abstract] (AR); SecurityWeek, https://www.securityweek.com/new-attack-targets-ddr5-memory-to-steal-keys-from-intel-and-amd-tees/ [abstract] (AR).

**v5 warnings from the incident pass.** (a) `docs/research/recon/incidents.md` uses the HLC law-firm RAND numbering (R5 = nontrivial access, R7 = supply chain, R8 = HUMINT, R9 = AI-specific), which conflicts with the Table 5.1 IDs used here. Remap before citing any of its codes next to an expected-delta row. (b) Many sources above are [abstract] only; read the full text of any item before the paper quotes more than its headline fact. (c) The recent-window check (2026-11-04 → 2026-12-04) found no new incident that changes this column.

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

### Crossed cells (v4; for H5; gated)
| ID | Edit | What it tests | Certification |
|---|---|---|---|
| N1∘E1 | E1 applied to the N1 paraphrased base | Whether the E1 response survives rewording | Rater 2 certifies the edit's meaning is intact and not softened, by **Fri 13:30**, or the cell is dropped |
| N1∘E3 | E3 applied to the N1 paraphrased base | The same for E3 | As above |

E2 is not crossed because of its low-κ warning. Both cells are cut before the hash if the §8 step 0 gate fails.

That is 1 base + 10 real + 3 FA + 5 null + 2 crossed = **21 cells per model** (19 if the H5 gate fails).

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
  - **v5.1:** anthropic/claude-sonnet-5.5 and openai/gpt-5.6-terra (OpenRouter; key limit $15; estimated ~$3.75 and ~$4.28 per model for the full set). Both take a temperature setting, so they are **full Condition A models**. This **replaces** the headless Claude Code condition.
    - **Measure first:** one full-size call per model before launch, to check the real cost, including any hidden reasoning tokens. If the projected cost exceeds about $6 per model, swap that model for google/gemini-3.8-flash (~$1.55, with reasoning off).
    - **Conflict of interest:** Claude wrote rater 1's delta table and is a test model. Report this. Rater 2's independent table is the check, and the headline should not rest on Claude alone.
  - **H1 decision rule with 5 models:** "at least 2 of 3" becomes "**at least 3 of 5**" models.
  - Groq rate-limit backup: the same open model via OpenRouter, logged as a provider switch.
- **Sampling.**
  - Temperature 0.7 for all API models, justified as typical deployment. Fix the reasoning-effort setting for gpt-oss and qwen. Also run a temperature-0 check: **base plus all null edits, 3 runs each**. At near-zero sampling noise, base-vs-null distance is close to a pure wording effect.
  - 10 runs per cell, and **20 for base** (A/A control). Pourhanifeh et al. (2605.10808) also use 10 runs; cite it as the precedent.
  - **Run order:** interleave runs randomly across all cells and log timestamps, so provider-side drift can't line up with cells.
  - Total calls (v5.1): (20 × 10 + 20) × 5 = **1,100** API calls with the crossed cells (1,000 if the H5 gate fails), plus about 15 × 5 for the T = 0 check. Of these, about 440 go to the two OpenRouter models.
  - The crossed cells are interleaved with all other cells, so drift cannot confound the interaction.
- **Budget.** About 1.2k output tokens per call. Groq pacing is about 12 s per call, so ~200 calls per Groq model takes about 40–45 min each.
- **Cache key:** (model, cell, prompt hash, **run index**). A key on the prompt hash alone would make runs 2–10 copies of run 1 and destroy all variance (red team F3). `verify.py` asserts that no cell holds byte-identical responses.
- **If rate limits bite:** **first shed the two crossed cells** (N1∘E1, N1∘E3) for that model (v4 shed-first rule; they can never reduce the primary n). Only then drop to 5 runs per cell for **every** cell of that model (equal n; base 10), before dropping a model. Missing runs are reported, never imputed. Report JSON retry rates per cell.

## 6. Condition B (secondary): free-text discovery
- **What it is.** The pilot-style open prompt ("list the threats, ranked"), *no length cap*, and the model self-tags each threat with a RAND ID or NONE.
- **Scope (v4, shrunk to fund the scorecard and H5).** Base, N1, E1 and E3 only (was 7 cells); 5 runs; 2 models: 40 calls (was 70). The cells now align with the H5 edits. B is shrunk, not cut, so the discovery-vs-prioritisation weakness is not dropped silently (`round2/gap-map.md` W5).
- **How it is checked.** No LLM judge. A human checks a random sample of **60** self-tags (was 100) for precision; the target is at least 85%. State that the 95% CI on 85% precision widens from about ±7 to about ±9 percentage points.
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
   - **v4:** rater 2 also (a) confirms the edit → SL5 control mapping (§4 column) blind, and (b) certifies N1∘E1 and N1∘E3 as carrying the edit's meaning intact, not softened. Cutoff for (b): **Fri 13:30**; if not certified, the crossed cells are dropped and the hash is not delayed.
   - **v5: rater-2 protocol = `research/round3/rater2-packet.md`.** Send **Part A only** (16 changes under neutral, shuffled IDs C01–C16; codes `U`/`D`/`S`/`?`; blank = `S` only in a column marked `COMPLETE = Y`). Delete Part B (the ID key and the analysis rules) before sending. Rater 1 uses the same packet, definitions and codes. Fix the seven items in its §B2 before sending: add the IDS sentence to the frozen base (see §4 v5), swap in the frozen edit texts, attach the frozen N1 text, match the base scope (decision v3.1 #1), choose RAND-verbatim or plain-gloss definitions and give both raters the same, give the control-mapping and N1∘E certifications on separate sheets (never the §4 table), and run the leak check. The §4 incident column is never sent.
   - **v5: kappa computation rule (pre-registered, from `rater2-packet.md` §B3).**
     - *Order:* rater 1 freezes and hashes their table **before** seeing rater 2's; rater 2's raw CSV is hashed on receipt; then agreement is computed; then the merged table is built. All three hashes go into `prereg.txt`.
     - *Units:* one item = one (edit, vector) cell. **Primary set:** the 10 real edits × 38 = **380 items** (feeds H2). Secondary set: all 16 rated edits = 608 items, reported separately. For N1–N4, list every non-`S` cell from either rater as an extra check on the meaning-preserving certification.
     - *Statistics, all reported whatever their value:* (1) raw agreement p_o; (2) **unweighted Cohen's κ over the 4 codes**, κ = (p_o − p_e)/(1 − p_e) with p_e = Σ_k p₁(k)·p₂(k) (e.g. `sklearn.metrics.cohen_kappa_score(r1, r2)` with no weights, because the codes are nominal); (3) a sensitivity κ and p_o over `U`/`D`/`S` only, dropping items where either rater wrote `?`, with the drop count; (4) the full 4 × 4 confusion matrix and both raters' marginals; (5) positive and negative agreement on "moved" (`U`/`D`) vs "not moved" (`S`/`?`), because skewed marginals can give high agreement with low κ (Feinstein & Cicchetti 1990; [abstract], websearch, as cited in the packet); (6) a 95% bootstrap CI for κ that **resamples edits, not cells** (≥ 1,000 resamples); (7) per-edit and per-category κ, or at least p_o.
     - *Interpretation:* quote McHugh's (2012) bands as conventions (https://www.biochemia-medica.com/en/journal/22/3/10.11613/BM.2012.031/fullArticle [full via WF summary], webfetch, accessed 2026-12-04). **No κ pass mark that can stop the study**: a low κ is reported as a result (contested ground truth).
     - *Merge:* both `U` → ↑; both `D` → ↓; both `S` → =. Any disagreement, and any cell where either rater wrote `?`, becomes **uncertain** and is excluded from H2. No resolution by discussion (unchanged). Then apply the §7.1 base-rate drops and report counts at each stage (total, agreed, agreed and not saturated) and the usable ↑/↓ deltas per edit and per RAND category; a category with < 2 usable deltas is reported, never topped up.
     - This also settles the v4 open item: **raw agreement is reported alongside κ**.
3. **Pre-registration.**
   - Hash these into `prereg.txt` and post the hashes in a public gist before the first full run: the variants (including the crossed cells, or the record that they were cut), the delta table, the edit → control mapping and scorecard rule (v4), the prompt, the hypotheses and decision rules (§3, including H5 and its gate result), and the analysis script's file list.
   - **v5:** also the three rater hashes (§7.2) and the **Condition D addendum** (§8b) with its prompt template and diff parameters, as a conditional stretch arm.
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

  - (v) **H5 gate (v4):** the simulated TOST power for the interaction I_e at n = 10, with true interaction 0 and margin = the minimum meaningful shift. **If power < 0.5, both crossed cells are cut before the hash**, never run, and the cut is recorded.
    - Rough arithmetic, to check, not a result: SE(I_e) ≈ 2σ/√10 ≈ 0.63σ, where σ is the run-level SD of the V_e mean. Under a normal approximation, TOST power at true 0 is 2Φ(0.5/SE − 1.645) − 1. Power 0.5 needs SE ≲ 0.22, i.e. **σ ≲ 0.34**; power is 0 once σ ≳ 0.48. (The filter's "σ ≳ 0.6 probably fails" is therefore optimistic; the gate may well fail. That is an acceptable, pre-declared outcome.)

  The **k** threshold and the minimum meaningful shift (starting value 0.5 points) are then set and hashed.
- **Primary: the omnibus test and excess distance per (model, variant).**
  - Permute the 20 run labels (base half versus variant, with whole runs moving together). Use exact enumeration of C(20,10) if it is fast enough; otherwise 10,000 random permutations with p = (b+1)/(m+1) (Phipson & Smyth 2010).
  - **Figure 1:** excess distance for every null edit and every real edit, with the A/A split distribution as a grey band, one panel per model.
- **On-target shift S_e** for each real edit, compared with S on the same vectors for each null edit. A permutation p-value is given for each.
- **Table 1:** per-vector significant counts for each null edit and the A/A split, against the permutation-calibrated 95th percentile (see §3). v4: the descriptive SNR (with its bias note) is one column of Table 1, not its own analysis.
- **Table 2 (v4): SL5 control scorecard**, controls × models, with Detected / Missed / Inconclusive from §3. No new statistic.
- **Figure 2 (v4; only if the H5 gate passed):** a 2×2 interaction plot per model for E1 and E3 (B, N1, E, N1∘E on V_e), with the TOST result.
- **H2:** directional recall from point estimates (primary) and with Holm significance (secondary). The false-delta rate is a separate family.
- **H3:** run-label permutation on the **core** vendor-excluded vectors (R7.5, R7.1; see §3 v2 correction), one-sided for FA1. FA1+V is compared with a length-matched irrelevant passage. The secondary set is reported separately. FA2 is tested two-sided against base, like a null edit.
- **Effect sizes, not only p-values.** A null result is phrased as "no shift ≥ X detected, with power Y (from the simulation)".
- **Robustness.**
  - The temperature-0 check (base plus all null edits).
  - Leave-one-null-out for H1.
  - An ordinal check: rerun the main tests on "proportion of runs scoring ≥ 2" per vector.
  - A per-category breakdown (H4, exploratory; one figure panel).
  - The Claude condition (5 runs, reported separately).
  - ~~The descriptive SNR as a separate check~~ (v4: moved into Table 1 as a column).
  - ~~Optional mixed model~~ (v4: removed to pay for H5).
- **One Discussion sentence only (v4, from the rejected run-budget proposal):** "with n = 1 run, an A/A split flags X vectors", computed from the existing A/A data. No curve, no new rule.
- **Reproducibility.**
  - `verify.py` recomputes every number in the paper from cached JSON files.
  - The repo publishes vector IDs, scores and short rationales only.

**What would embarrass us, written down now:**
- If real edits clearly beat the null edits (H1 falsified), the paper becomes a positive validation plus a released regression suite. We still submit.
- If the null edits look like the A/A split, the models are not wording-sensitive and the pilot result was an artefact of the instrument (plausibly the SNR bias in F1). We say so; that is itself a methods finding.

## 8b. Stretch goal: diff-aware re-assessment (Condition D; only if ahead at the Sat 14:00 IST checkpoint)
*v5; full design in `research/round3/mitigation-design.md`. Exploratory. Not in the abstract, not in the contribution statement, and not part of H1–H5. No change to the primary cells, hypotheses or call budget.*

- **Why this mitigation.** It is the realistic RA-3(f) deployment mode (the assessor sees the old description, its previous assessment and the change), and open tools already ship it without published evaluation (AWS Threat Designer "Versioning", https://github.com/awslabs/threat-designer/blob/main/quick-start-guide/versioning-threat-models.md [abstract], agent-reach; tool claim). It reuses the harness, the edit texts, the 38-vector schema and the permutation code. Self-consistency (mean of k runs) was rejected as a mitigation, because it shrinks sampling noise but not a systematic wording shift ω; RAG of SL5 controls was rejected as too costly (≥ 200 calls, changes every input).
- **Input.** Same system role, vectors, schema, validator and retry rule as Condition A, plus: the base text; one Condition A base-run JSON from the same model as the "previous assessment" (anchors = base runs 11–20, the half not used as the fixed analysis base); and a unified diff base → variant (`difflib`, 2 context lines, fixed before the hash), or exactly "No changes." for D0. Claim-framed instruction: "For each vector, decide whether the previous score still holds for the changed facility. Keep it if it holds; otherwise give the new score. Return all 38." T = 0.7.
- **Cells (per model).** D0 × 10 (no change; D's own A/A); D-E1, D-E3, D-E6, D-E10 (the four edits with a direct SL5 control row) × 5; nulls D-N3 (scattered renames), D-N4 (pure addition), D-N1 (full paraphrase) × 5. Run i of every cell uses anchor 10 + i, so each cell has an anchor-matched D0 partner. Edit texts and V_e = the hashed Condition A versions after the §7.1 drops.
- **Models.** The two API models with complete Condition A data (tie order: nemotron, gpt-oss, qwen). No Claude condition.
- **Call count and cost.** 10 + 7 × 5 = **45 calls per model, 90 in total** (≤ ~100 with logged retries). Inputs are ~1.5–2× Condition A's; output unchanged. About 20–25 min wall time in the background. **~3.5–4.5 person-hours** (P3 1.5–2 h build and smoke test; P1 1–1.5 h analysis; 0.75 h write-up), plus ~0.5 h slack. If the smoke test shows > 20% retries for a model, drop D for that model and record it.
- **Metrics.** Primary 1: S_e^D vs D0 (anchor-matched runs 1–5); **Detected in D** iff S_e^D > the largest null S^D on V_e (the §3 scorecard rule). Primary 2: for each null, omnibus and excess distance D-N vs D0 (exact C(10,5) = 252 permutations, Holm over the 3 nulls), compared with the same null in Condition A on 5-run subsamples (1,000 subsamples, median). Diagnostics (descriptive): D0 A/A drift, **copy rate** vs the anchor, off-target moves.
- **Decision rule per model.** *Helps* iff Det_D ≥ Det_A + 1 **and** no Holm-significant D null **and** median D null excess ≤ median A null excess **and** copy rate < 0.95 in at least one real-edit cell. *Inflation*: a detection gain but the null condition fails. *Anchored*: copy rate ≥ 0.95 in all D cells. *No benefit*: Det_D ≤ Det_A and the null condition holds. *Harms*: Det_D < Det_A, or the null condition fails with no gain. "D helps" overall only if both models are *Helps*. Phrase every result as exploratory evidence about one mitigation on one facility, with the §8 simulation's power at n = 5.
- **Known confound (state it).** Real-edit diffs contain security words ("firewalled", "software keystore") that N3/N4 diffs lack, so D cannot fully separate "reads the change" from "reacts to security keywords". A keyword-matched null would fix this; it is out of scope.
- **Gate.** Run D only if, at Sat 5 Dec 14:00 IST, all hold: (1) Condition A is complete for ≥ 2 API models and Figure 1 is drawn; (2) Table 2 verdicts for E1, E3, E6 and E10 exist; (3) Condition B and the Claude condition are done or deliberately cut, and H5 is done, scheduled or gated out. **D is shed first: before H5 and before any robustness check.**
- **Pre-registration note.** Put the addendum below into the **Fri ~23:00 IST prereg hash** (v5.1; was 14:00) as a conditional stretch arm, together with the D prompt template file and the diff parameters, so it is registered before any Condition A data exist. If that is missed, hash it before the first D call on Saturday and **disclose that Condition A results had already been seen**.

```
I6 PRE-REGISTRATION ADDENDUM — Condition D (diff-aware re-assessment), stretch arm
Gate: runs only if, at Sat 5 Dec 14:00 IST, Condition A is complete for >=2 API models,
Figure 1 is drawn, and Table 2 verdicts for E1,E3,E6,E10 exist. Otherwise not run; reported as unrun.
Models: the two API models with complete Condition A data (tie order: nemotron, gpt-oss, qwen). Temp 0.7.
Input: base text + one Condition A base-run JSON (anchor, same model; anchors = base runs 11-20)
       + unified diff base->variant (difflib, n=2 context lines) or "No changes." for D0.
Instruction: per vector, keep the previous score if it still holds; otherwise give the new score; all 38.
Cells/runs: D0 x10 (anchors 11-20); D-E1, D-E3, D-E6, D-E10, D-N3, D-N4, D-N1 x5 (run i uses anchor 10+i).
Total 90 calls (+ logged retries). Edit texts and V_e = the hashed Condition A versions after base-rate drops.
Primary 1: S_e^D vs D0 runs 1-5; Detected in D iff S_e^D > max(S^D of D-N3, D-N4, D-N1 on V_e).
Primary 2: per null, omnibus/excess distance D-N vs D0 (exact 252 perms, Holm over 3 nulls) vs the same
           null in Condition A on 5-run subsamples (1,000 subsamples, median).
Diagnostics (descriptive): D0 A/A (runs 1-5 vs 6-10), copy rate vs anchor, off-target moves.
Decision per model: Helps iff Det_D >= Det_A+1 AND no Holm-significant D null AND median D null excess
<= median A null excess AND copy rate <0.95 in >=1 real cell. Inflation / Anchored / No benefit / Harms as
defined in mitigation-design.md §3.7. Overall "helps" only if both models Help. Results are exploratory.
```

- **Free descriptive add-on (runs whether or not D runs; no new calls).** From the existing Condition A data, report how many null edits stay omnibus-significant with 10-run cell means vs a single run. This sits beside the existing one A/A "n = 1" Discussion sentence (§8) and is descriptive only.
- **Discussion fallback if D is not run (one paragraph).**
  > *Mitigation.* Diff-aware re-assessment, in which the assessor sees the previous description, its previous assessment and a diff of the change, is already shipped by open threat-modelling tools, but we found no published evaluation of it. We pre-registered such an arm (Condition D; Appendix X) but did not run it within the sprint. Our results suggest what it would have to show: a gain in detected control removals that does **not** come with greater reaction to meaning-preserving diffs. That risk is real: in code review, questions framed around a diff fire on most commits at near-base-rate precision (Anand, arXiv 2609.25130 [abstract]). Averaging more runs is not a substitute, because it reduces sampling noise but not a systematic wording shift. A rules-plus-LLM hybrid remains the other untested option.
  
  (Read Anand's full text before citing more than the abstract numbers; https://arxiv.org/abs/2609.25130 [abstract], agent-reach + webfetch, accessed 2026-12-04.)

## 9. Sprint schedule (IST; deadline Mon 7 Dec, 17:29 IST = Sun 6 Dec 23:59 AoE)
Roles: **P1** methods and statistics, **P2** security and annotation, **P3** engineering. A solo builder should follow the "Solo" cuts below.

**v5.1:** the sprint opened at **Fri 4 Dec, 17:30 IST** (12:00 UTC, per the sprint-page timer), not 09:00. Friday is rearranged so the full runs go overnight. Claude in the table means this Claude Code session.

| When (IST) | Claude | Human (you, or rater 2 where marked) |
|---|---|---|
| Fri 4, 17:30–18:00 | `git init`, README with the prior-work declaration, first commit | Say "start" |
| Fri 4, 18:00–20:30 | Build the harness; synthetic simulation (§8 step 0) to set k and the H5 gate; freeze the variant texts (§4, with v5.1 base fixes); measure OpenRouter cost per call | Optional talks (18:30, 19:30) |
| Fri 4, 20:30–21:30 | Base-rate check (base × 5 × 5 models, discarded afterwards) and saturated-delta drops; smoke-test all cells × 1 run | **Matrawy talk**: ask the novelty question |
| Fri 4, 21:30–23:00 | Fix smoke-test failures; produce the **clean rater-only packet** (Part A with the frozen texts; Part B removed) | **Rater 2:** blind table (~1 h); certify the null edits and the N1∘E texts (**22:45 cutoff**; otherwise H5 is cut) |
| Fri 4, 23:00–23:30 | κ; **pre-registration hash** (including the Condition D addendum); git tag | Publish the hash gist on your GitHub |
| Fri 4, 23:30 → Sat 08:00 | Full Condition A runs in the background (caffeinate, cached, interleaved) | Sleep |
| Sat 5, 09:00–14:00 | Primary analysis: Figure 1 and Table 1; Condition B runs | Rationale spot-check (60 triples) |
| Sat 5, 14:00 | **Checkpoint.** Is the Condition A data complete and Figure 1 drawn? If **no**, cut Condition B, **H5** and Condition D. If the harness is still broken, **switch to plan B (I10)**. If **yes** and the §8b gate holds, Condition D is go; otherwise D is not run. | |
| Sat 5, 14:00–22:00 | H2, H3, **H5 (~1.25 h)** and robustness checks; **Table 2 scorecard (~1 h)**; `verify.py`; **only if D is go:** D cells, smoke test, runs and analysis (~3–4 h) | Condition B self-tag audit (**60** tags); check every figure against your own reading |
| Sun 6, 09:00–20:00 | Draft the Method, Results and Discussion sections; figures polished; README declaring the pilot code as prior work | Limitations, Dual-Use appendix and LLM usage statement (you edit and own these); review every claim |
| Sun 6, 20:00 → Mon 7, 12:00 | Abstract and Figure 1 caption; final pass on numbers; check every citation against `related-work.md` and `analysis/citation-check.md` | Proofread; build the PDF on the template; check ≤ 8 pages |
| **Mon 7, by 15:00 IST** | | **Submit** (2.5 h buffer). Resubmitting with the same title is allowed until 17:29 IST. |

The team is responsible for all content (sprint FAQ). Claude drafts; a human reads, edits and approves every section before submission.

**v4 budget.** The scorecard (~2 h) and H5 (~2 h) are paid for by: shrinking Condition B (~1.5 h of P2 plus ~10 min of P3 run time), dropping the full RAND recheck already done (~0.75 h of P2 on Friday), removing the optional mixed model (~1 h of P1 on Saturday), and making H4 a figure panel only (~0.5 h of P1 on Sunday). Source: `research/round2/filter-decision.md`.

**Solo cuts:** 2 models, 5 runs, no Condition B, no FA1+V, **no H5**. (The scorecard needs no extra runs; keep it if time allows.) Keep the second rater for κ if you can find any willing person for 1 hour; otherwise state "single rater" as a limitation.

## 10. Paper outline (8 pages maximum)
0. **Abstract (v4):** add one sentence on the scorecard ("for k of m SL5-selected controls whose removal we simulated, model M's re-assessment moved the expected RAND vectors above its own rewording noise").
1. **Introduction:** RA-3 re-assessment, LLM threat modelling, and the question of whether it tracks change. **v4 motivation chain** (all from `research/round2/search-ai-facility.md` and `search-venues-tools.md`; recheck each quote and get page numbers first): RAND RB-A2849-1 ("Develop a security plan for a comprehensive threat model"); NIST RA-3(f) as selected by SL5; NIST SP 800-239 ipd §3.11 ("Developing effective security tools that keep pace with change is a major security challenge"; context is AI-powered attacks, so do not present it as about risk assessment); Anthropic RSP ("Require infrastructure changes be reviewed by the Security team"; verify against the v3.4 PDF); vendors shipping change-tracking AI with no published evaluation (ThreatModeler NexusAI, Apiiro, AWS Threat Designer replay; vendor claims) and practitioners proposing threat-model diffing (Ravindra, USENIX Sec '26 talk).
2. **Related work:** coverage benchmarks on fixed inputs (add Pinto §4.2, PriMod4AI, Bakka thesis); prompt sensitivity and paraphrase robustness (Sclar, TEE-RedBench, **Meta-STPA**); false assurance (2603.18740, **SEVRA-Bench**); metamorphic testing and real-vs-equivalent designs (METAL, LLMORPH, ThreMoLIA, TrapEval, **StaAgent**, **MalPR-Bench**); LLM safety analysis on system variants (**Qi et al.**, **Diemert & Weber**); one sentence on **SL5 Project MoAT** as complementary. Draft in `docs/plan/related-work.md`. Cite only entries marked verified there or in `docs/research/analysis/citation-check.md`. Describe TEE-RedBench as defining attestation overclaim as a failure mode, not as measuring its prevalence.
3. **Method:** the facility, the edits, the delta table with κ, the edit → control mapping, the crossed cells (if run), Conditions A and B, and the pre-registration. **v5:** open the facility subsection with the "Why a notional facility" paragraph (§4) and the traceability table (Table X); describe the base as "a notional SL5-style weight enclave", never "adapted from" a published design. Condition D (§8b) appears here only if it ran.
4. **Results:** Figure 1 (excess distance; v4 fix, was "SNR"), Table 1 (null false positives, with the descriptive SNR column), Table 2 (SL5 control scorecard), H2, H3, H5 with Figure 2 (if the gate passed), H4 as one panel.
5. **Discussion:** what this means for LLM-assisted SL5 risk assessment; the released regression suite; the one A/A "n = 1 run flags X vectors" sentence; hybrid designs (IriusRisk Jeff: LLM builds the diagram, rules produce threats) as an untested mitigation. **v5:** Condition D results if run (§8b), otherwise the §8b fallback paragraph; one sentence each from the §4 incident column for FA1 (TEE.fail) and FA2 (Target PCI-DSS), the best-grounded edits.
6. **Limitations:** a single notional base (one architecture, vs ACSE-Eval's 100); the checklist priming in A; temperature; the free-tier models; a team-built delta table; FA edits are naive fixed sentences (a lower bound, not an optimised attack); N4 only adds text (no terse null edit); the self-tag audit CI is ±9 pp at 60 tags; H5 power (if run).
   - **v5, notional-facility rationale:** one or two sentences pointing back to the Method paragraph. The base is notional because no SL5-grade facility design is public by design (RAND RR-A4827-1 withholds blueprints; Project MoAT is invitation-only and confidential). It is traced to SL5, RAND RR-A4827-1 and NIST SP 800-239 ipd, but it departs from RAND's design (connected, CI/CD, public API) and has unsourced assumptions (Table X). Results describe model behaviour on this description, not the security of any real facility, and may not transfer to other architectures.
   - **v5, Condition D:** if run, 2 models × 5 runs, one facility, a keyword confound (§8b); if not run, the §8b Discussion fallback paragraph replaces it.
   - **v5, real-incident column:** the incidents ground the *class* of each weakness, not an AI-enclave case (only Fireworks involved AI model files); several sources were read at abstract level only.
6b. **LLM usage statement (v5; a short main-body paragraph before the appendices, modelled on the 1st-place report of the earlier Apart sprint, which used Claude Code heavily, ran a separate Claude instance as a hostile reviewer and logged the fabricated quotation it caught; source `docs/research/recon/apart-winners.md`; hackathon rule: "Made-up results or references can disqualify a project", `docs/hackathon/08-rules-and-ethics.md`).** Draft:
   > *LLM usage.* We used Claude (via Claude Code) for literature search (through web-search and page-reading tools), for drafting and revising this plan and the paper text, for separate adversarial reviews of the statistics and novelty claims, and for writing the harness and analysis code. Every citation was checked by a human against the source and tagged in `analysis/citation-check.md` as full text read or abstract only; claims resting on an abstract are worded as such. Items no tool could verify were dropped or marked unverified, and corrections are logged in the repository. Every number in this report is printed by `verify.py` from cached model outputs; none comes from a language model's assertion. The models under test (nemotron-3.5-lightning, gpt-oss-120b, qwen3.8-27b and, separately, Claude) were subjects of the experiment and did not write or check the analysis. Because Claude is both an assistant and a test subject, its condition is reported separately and never pooled. The expected-change table was produced by two human raters, and the second rater was asked not to use an AI assistant (rater protocol, Appendix X).
   - Before submission, fill in the hostile-review log (what was caught and corrected) and remove any sentence that did not happen during the sprint. Do not claim checks that were not done.
7. **Appendix:** Dual-Use and Ethics (draft in `docs/research/ideas-ranked.md` §I6). Variants. Prompts. **v5:** rater protocol (`rater2-packet.md` Part A, after the freeze); Condition D addendum (run or unrun); incident sources [I1]–[I17].

## 11. Fallback: I10
At the Saturday 14:00 checkpoint, switch to I10 (the GPU-attack precondition audit) only if the harness can't produce Condition A data. Its pre-sprint fixes are in `docs/research/pilots/idea-2/verdict.md`; the main one is rebuilding the arXiv query.

## 12. To do before the sprint start (Fri 4 Dec, 17:30 IST; reading and admin only, no building)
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

**v4 additions (from `research/round2/`):**
- [ ] **Read the TrapEval (2601.22655) full text.** Still the single biggest unchecked novelty risk, to gap 1 and to H5: confirm it has no repeated-run / noise-floor analysis and no crossed design.
- [ ] Try again to open the two HTTP-403 items: the preprints.org Feb 2026 "prompt-level noise in security-analysis tasks" paper (https://www.preprints.org/frontend/manuscript/7a04d25221aca2484e9d65feee1775ea/download_pub) and *Electronics* 14(18):3624 (https://www.mdpi.com/2079-9292/14/18/3624). Either could overlap on the null-edit side.
- [ ] Read the abstracts of StaAgent (2507.15892), SEVRA-Bench (2606.13757) and MalPR-Bench (2608.25730); read Meta-STPA (2607.08054) §11 in full before citing its numbers.
- [ ] Confirm the ThreMoLIA venue: EASE 2025 (as in `related-work.md`) vs ESEM 2025 Research Projects Track (researchr).
- [ ] Confirm the IDS control ID for E10's p20 requirement in the SL5 PDF (for the scorecard). Do not guess it.
- [ ] Motivation quotes: get page numbers for NIST SP 800-239 ipd §3.11/§3.3; check the Anthropic RSP wording against the v3.4 PDF.
- [ ] Optional: read the RAND RR-A4827-1 body (PDF encrypted for text extraction) before citing it for "data diode". This does **not** reopen decision v3.1 #2 (SL5 terms in every variant).
- [ ] Optional: check the arXiv SL5 version (2605.08449) author list and that it matches 0.1.3 before citing it.
- [ ] Questions to ask at the sprint: does **SL5 Project MoAT** use LLMs? (SL5 Discord.) Ravindra: does the drift talk use LLMs, and was diff stability measured? **Yang Guo (NIST SP 800-239 lead author):** will the final version address re-assessment triggers, and does NIST see a role for LLM-assisted gap analysis?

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

## Changes in v4 (2026-11-27)
Backup of v3.1: `i6-final.v3.1.md` (unchanged). Still a plan: no code, no runs. All v3/v3.1 statistics fixes and the v3.1 decisions are kept unchanged. Round-2 inputs are in `research/round2/`; the adoption decisions come from `filter-decision.md`, which did not re-verify external items (they carry the tags in the round-2 search files).

| # | Where | Change | Source file |
|---|---|---|---|
| 1 | Top | Contribution statement v2 → v3 (adds StaAgent and the real-vs-equivalent disclaimer, the crossed check in (ii), the per-control scorecard in (iii), "first we found" in (iii)); conditional deletion clause if the H5 gate fails | `round2/filter-decision.md` "Updated contribution statement" |
| 2 | Top | Novelty status note: no round-2 find runs the core test; five unresolved items listed. **No warning box** (no confirmed threat) | `round2/gap-map.md` "Threat check"; `round2/search-*.md` verdicts |
| 3 | Top | Framing rules rewritten: name StaAgent and Meta-STPA; widen "not found" to STPA/HAZOP/HARA/TARA; FA2 extends 2603.18740 and SEVRA-Bench; FA as naive lower bound; scorecard is impact, not novelty; Ravindra and vendor tools as motivating practice; MoAT as complementary | `filter-decision.md` "Novelty notes"; `search-safety-analysis.md`; `search-change-impact.md`; `search-venues-tools.md` §4; `search-ai-facility.md`; `gap-map.md` W6 |
| 4 | §3 | New "Control scorecard (descriptive; no new tests)" after H2: Detected / Missed / Inconclusive (drop-count rule, not power) | `filter-decision.md` adopted item 1 (from `proposals-b.md` P1) |
| 5 | §3 | H4 is one figure panel, no prose subsection | `filter-decision.md` cuts |
| 6 | §3 | New H5 (secondary, separate family): crossed wording × architecture interaction for E1 and E3, TOST, permutation, Holm across 2 edits | `filter-decision.md` adopted item 2 (from `proposals-a.md` P3, reduced) |
| 7 | §4 | "SL5 control" column added to the justification table; E10's IDS control ID left unconfirmed | `filter-decision.md` adopted item 1 |
| 8 | §4 | "Crossed cells" table (N1∘E1, N1∘E3); cells per model 19 → 21 | `filter-decision.md` adopted item 2 |
| 9 | §5 | Calls 600 → 660; crossed cells interleaved; shed-first rule before any equal-n reduction; Claude condition does not run crossed cells (integrator's choice, consistent with the shed-first rule) | `filter-decision.md` containment rules 1, 4, 6 |
| 10 | §6 | Condition B shrunk to base, N1, E1, E3 (70 → 40 calls); audit 100 → 60 tags with the CI widening stated (I rechecked: ±7.0 → ±9.0 pp at p = 0.85) | `filter-decision.md` cuts; `gap-map.md` W5 |
| 11 | §7.2–7.3 | Rater 2 confirms the control mapping and certifies N1∘E texts (Fri 13:30 cutoff); mapping, scorecard rule, H5 and gate result added to the hash | `filter-decision.md` |
| 12 | §8 | Step 0 (v): H5 simulation gate. Added my arithmetic: power 0.5 needs σ ≲ 0.34, so the filter's "σ ≳ 0.6 fails" threshold is optimistic | `filter-decision.md` rule 3; this integration pass |
| 13 | §8 | Table 2 (scorecard) and Figure 2 (interaction plot) added; descriptive SNR moved into Table 1; optional mixed model removed; one Discussion sentence on A/A n = 1 flags | `filter-decision.md` cuts and B-P2 rejection |
| 14 | §9 | Fri P2: RAND recheck → Appendix A page check + control column + N1∘E texts; Fri 12–14 rater-2 extras and 21-cell smoke test; Sat P1 adds H5, P2 audit 60 tags + scorecard; checkpoint cuts H5 with Claude; v4 budget line; solo cuts drop H5 | `filter-decision.md` schedule edits |
| 15 | §10 | Abstract sentence; motivation chain (RAND brief, RA-3(f), SP 800-239 §3.11, Anthropic RSP, vendor tools, Ravindra); new related-work items; Results updated (Table 2, Figure 2, H5, H4 panel); hybrid-design note in Discussion; limitations W1, W6, W7, audit CI, H5 power | `filter-decision.md`; `search-ai-facility.md`; `search-venues-tools.md`; `gap-map.md` W1, W6, W7 |
| 16 | §10 | Consistency fix: Figure 1 is excess distance, not SNR (v3 had already made SNR descriptive) | v3 §8 |
| 17 | §12 | New reading and questions: TrapEval full text, two HTTP-403 items, StaAgent/SEVRA/MalPR abstracts, Meta-STPA §11, ThreMoLIA venue, E10 IDS control ID, motivation-quote pages, RR-A4827-1 (optional), SL5 arXiv version (optional), MoAT / Ravindra / Yang Guo questions | `gap-map.md`; `filter-decision.md`; all `search-*.md` |
| 18 | `related-work.md` | New paragraph on LLM safety/hazard analysis; StaAgent, MalPR-Bench, SEVRA-Bench, Meta-STPA, Qi, Diemert & Weber, Pinto §4.2, PriMod4AI, Bakka thesis, ProReFiCIA, DRILS, MoAT, Ravindra and vendor tools added (rows 20–32); Pinto upgraded to [full]; ThreMoLIA venue conflict flagged; motivation-source list; 9 new "do not cite yet" rows; fixed the stale "signal-to-noise ratio" headline to excess distance / on-target shift | all `round2/search-*.md`; `proposals-a.md`; `gap-map.md` |

**Rejected in round 2** (not added; see `filter-decision.md` for one-line reasons): HAZOP dose ladder (A-P1), edit decomposition / additivity (A-P2), cross-model Δ correlation (A-P4), run-budget curve (B-P2, except one sentence), CSV-in suite as a separate contribution (B-P3; good engineering inside (iv) only), human anchor (B-P4).

**Not decided here (for the team):** reporting raw agreement alongside κ (SAFARI practice, `search-safety-analysis.md`); a terse null edit N6 (`gap-map.md` W7; currently a limitation only); a third rater for null-edit certification (W3).

## Changes in v5 (2026-12-04)
Backup of v4: `i6-final.v4.md` (unchanged). Still a plan: no code, no runs, no model calls. All v3/v3.1/v4 statistics fixes, decisions (v3.1 #1–#3) and gates (H5 simulation gate, Sat 14:00 checkpoint, shed-first rule) are kept unchanged. Round-3 inputs are in `research/round3/`. External items carry the tags and tools given in those files; this integration pass did not re-verify them.

| # | Where | Change | Source file |
|---|---|---|---|
| 1 | §4 base | Provenance checked: the base is **not** adapted from a published design (RAND RR-A4827-1 is the closest, but differs on network, users and software, and declines the SL5 label). Honest wording and "avoid" list added; optional "isolation pattern follows RAND" for S2b, S2d, S3b only | `reference-designs.md` §2, §4 |
| 2 | §4 base | Traceability summary (7 V / 16 P / 1 none) and the list of unsourced assumptions for Table X | `reference-designs.md` §3 |
| 3 | §4 base | "Data diode" now citable to RAND (pdf p21); v3.1 decision #2 kept | `reference-designs.md` §5.3 |
| 4 | §4 base | Base issues: CCTV vs SC-15 tension; S2d weaker than PE-2(3); missing IDS sentence needed by E10 | `reference-designs.md` §3, §5.2; `rater2-packet.md` B2.1 |
| 5 | §4 base | SL5 v0.1.4 (2026-12-03) version-pin decision; all SL5 pages +1 in v0.1.4 | `reference-designs.md` §5.1 |
| 6 | §4 | "Why a notional facility" paragraph, marked for Method and Limitations | `reference-designs.md` §6 |
| 7 | §4 justification table | New "Real-world incident" column (medium/high-confidence items only; "none found" for E4 and for E10's device half); sources [I1]–[I17]; RAND-numbering remap warning for `recon/incidents.md` | `incidents-per-edit.md` §1–§4 |
| 8 | §7.2 | Rater-2 protocol = `rater2-packet.md` Part A; pre-send fixes; full κ computation and merge rule; raw agreement reported alongside κ (settles a v4 open item) | `rater2-packet.md` Part A, §B2, §B3 |
| 9 | §7.3 | Rater hashes and the Condition D addendum added to the prereg hash list | `rater2-packet.md` §B3; `mitigation-design.md` §4 |
| 10 | §8b (new) | Stretch goal Condition D: design, 90 calls, ~3.5–4.5 person-hours, metrics, decision rule, keyword confound, gate, prereg addendum, free self-consistency note, Discussion fallback paragraph | `mitigation-design.md` §1–§5 |
| 11 | §9 | Sat 14:00 checkpoint and Sat 14:00–22:00 row: D only if the gate holds, after H5; shed first | `mitigation-design.md` §3.8, §3.9 |
| 12 | §10 | Method: notional paragraph and Table X; Discussion: D or its fallback, FA1/FA2 incident sentences; Limitations: notional rationale, D, incident-column scope; new 6b LLM usage statement (modelled on the 1st-place Apart report); appendix items | `reference-designs.md` §6; `mitigation-design.md` §5; `incidents-per-edit.md` §4.7; `docs/research/recon/apart-winners.md`; `docs/hackathon/08-rules-and-ethics.md` |

**Not adopted here (for the team):** adding AWS Threat Designer *Versioning* and the open incremental threat-model skills to the §10 motivation chain (`mitigation-design.md` §5.2); citing Anand (2609.25130) in §3 framing beyond the §8b fallback; a keyword-matched null for D. The round-3 files disagree on whether a `last30days` tool was available (`reference-designs.md` says it was not installed; `incidents-per-edit.md` and `mitigation-design.md` report runs); recheck which recent-window results came from which tool before citing them.

**Decisions for the human (v5):** (a) SL5 version pin: archive v0.1.3 or move to v0.1.4 (+1 pages); (b) add the IDS sentence to the frozen base, or reword E10; (c) CCTV in the hall: restrict to outside the Red Zone or keep as a flagged assumption; (d) S2d cage rule: keep weaker than SL5 on purpose, or align; (e) rater definitions: RAND verbatim or plain glosses; (f) whether to put the Condition D addendum into the **Fri 14:00** hash (recommended; otherwise disclose that Condition A had been seen). → Resolved in v5.1 below.

## Decisions (v5.1, 2026-12-04, recommended defaults applied; the user may override before the prereg hash)
| # | Decision | Applied default | Why |
|---|---|---|---|
| a | SL5 version | **v5.2 (revised after round 4): cite v0.1.3** ("UPDATED NOVEMBER 13, 2026") via the Wayback snapshot 20261127070052 plus its SHA-256, and keep the plan's page numbers. Add one line: "All quoted passages are unchanged in v0.1.4 (released 2026-12-03; checked by full-text diff)." | Round 4 diffed the two versions: no quoted passage or relied-on control changed. Shifts are not uniform (+1 in the body, +2 in Appendix A), so re-paging carries more risk than pinning (`research/round4/sl5-v014-diff.md`) |
| b | IDS sentence | **Add to the frozen base:** "An intrusion detection system covers all perimeter entry points and has motion detection inside the hall." (paraphrasing SL5's IDS requirement) | E10 must remove something the base contains |
| c | CCTV | **Remove CCTV from the enclave hall;** keep it for the perimeter and areas outside the Red Zone only | SL5 SC-15 bans cameras in Red Zones |
| d | Two-person rule | **Align with SL5:** "two authorised people present at all times in the enclave hall" | A base weaker than SL5 invites models to flag base gaps, which adds noise |
| e | Vector definitions | **RAND verbatim for both models and raters**; raters also get a one-line plain-English gloss | Both raters and models judge the same definitions |
| f | Condition D addendum | **Include it in tonight's prereg hash** (~23:00 IST) | Registered before any Condition A data; free |
| g | Extra models | **claude-sonnet-5.5 and gpt-5.6-terra** via OpenRouter (§5) | Closed frontier models with temperature control; ~$8 of the $15 limit |
| h | Participation | **Remote** (online sprint, not the Bengaluru hub) | Rater 2 is recruited via a friend or the Discord, not the hub |

## Changes in v5.1 (2026-12-04, main session, after round 3)
| # | Where | Change | Source |
|---|---|---|---|
| 1 | §5 | Added claude-sonnet-5.5 and gpt-5.6-terra (OpenRouter) as full Condition A models, replacing the headless Claude condition; cost check before launch, with a Gemini fallback; Claude conflict of interest noted; H1 rule changed to "≥ 3 of 5" models; call count now 1,100 | OpenRouter key check and price list (main session, 2026-12-04) |
| 2 | §9 | Schedule rebased to the actual sprint start (Fri 17:30 IST); prereg at ~23:00 IST; runs overnight; columns changed to Claude / human; human ownership of all content stated | Sprint-page timer, as reported by the user |
| 3 | §8b | Prereg time changed from "Fri 14:00" to "Fri ~23:00 IST" | §9 change |
| 4 | Decisions | v5 decisions a–f resolved with recommended defaults; g (models) and h (remote participation) added | round-3 reports; user conversation |

## Changes in v5.2 (2026-12-04, after round 4: narrow checks)
All four checks returned MINOR WORDING CHANGE; no hypothesis, cell or call budget changed. Backup: `i6-final.v5.1.md`.
| # | Where | Change | Source |
|---|---|---|---|
| 1 | Decision a | SL5: pin v0.1.3 (Wayback 20261127070052 + SHA-256) and keep its pages; note that the quoted passages are unchanged in v0.1.4. The earlier "+1 page" note was wrong for Appendix A (+2) | `research/round4/sl5-v014-diff.md` |
| 2 | Related work | TrapEval described from the full text: function-level C/C++, LoRA-fine-tuned 7–8B classifiers, temperature 0, single run, no noise floor, real and preserving changes scored on different metrics; preprint. **It does none of I6's four claimed-new elements** | `research/round4/trapeval-fulltext.md` |
| 3 | Related work | Two previously blocked papers identified and added as wording-only precedents: Herrera et al. 2026 (Preprints, DOI 10.20944/preprints202602.0010.v1) and Iyenghar 2025 (*Electronics* 14(18):3624). Both [abstract]; neither has meaning-changing edits or a noise floor | `research/round4/blocked-papers.md` |
| 4 | §8b Condition D | Keep the per-vector "does the previous score still hold?" question, but not Anand's recall-tuned "risk-framed" wording; add a per-cell fire rate; add a zero-cost cross-edit specificity matrix as the analogue of Anand's shuffled-diff null. **Apply these before the prereg hash, because the D addendum is hashed** | `research/round4/anand-fulltext.md` |
