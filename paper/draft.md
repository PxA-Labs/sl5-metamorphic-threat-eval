# Shuffle the Checklist, Move the Threat Model: A Pre-registered Metamorphic Test of LLM Risk Assessment for an SL5 Weight Enclave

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

Purvansh Joshi · Graphic Era Hill University · *With* Apart Research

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
**LLM threat modelling and risk assessment.** Most evaluations score LLM threat models on fixed inputs. ACSE-Eval measures framework coverage on 100 AWS architectures; it varies how the input is represented, never the architecture itself [1]. STRIDE studies on 5G threats sample repeated runs but collapse them by majority vote, rather than treating their spread as a noise floor [2, 3]. Other work validates threat-modelling tools against known vulnerabilities [4], reports cross-model agreement on fixed inputs [5], finds LLMs unreliable on fixed CTI reports [6], or generates threats and attack trees from code, requirements or architecture documents [7–10]. The nearest risk-assessment precedent runs a CIS-Controls questionnaire through several LLMs with a coarse all-"Yes"/all-"No" input check, but makes no single-change edits and reports no run-to-run variance [11]. In safety analysis, LLM hazard analysis has been run on three increasingly complex versions of one system [12]. STPA has also been run at three levels of semantic complexity of the input, with no significant difference [13], which is a partial precedent for our null edits. Meta-STPA shows that terse and verbose descriptions of the same system yield different hazard counts, but has no meaning-changing edits [14]. We found no LLM threat- or hazard-analysis study that contrasts real system edits with meaning-preserving ones.

**Prompt and order sensitivity, and false assurance.** LLM outputs shift under meaning-preserving format changes [15]. Reordering multiple-choice options changes answers, and models prefer particular option positions [16, 17]. Use of a long context depends on where information sits in it [18]. Our checklist-order result is the scoring-task analogue: each of 38 items is scored independently, so there is no single answer to bias. TEE-RedBench stress-tests security advisors with intent-preserving paraphrases [19]. It pools paraphrase and sampling effects and makes no meaning-changing edits. Its definition of attestation overclaim as a failure mode motivates our FA1 edit. FA2 extends two code-review results to architecture risk assessment: claiming a change is bug-free suppresses LLM review findings [20], and review agents are swayed by persuasive narratives [21].

**Metamorphic testing and real-vs-equivalent designs.** Metamorphic testing of LLMs is established [22–24]. ThreMoLIA proposes deriving metamorphic relations for LLM threat modelling, but reports none [25]. Contrasting real changes with semantically equivalent ones is established at code level: vulnerable vs patched functions [26], equivalent mutants for static analysers [27], and malicious vs benign pull requests [28]. None of this work uses a system-level description, an LLM assessor with a run-to-run noise baseline, or a pre-registered expected direction per item. As far as we found, that combination is what is new here. The SL5 Task Force's Project MoAT checks designs against SL5 controls in a digital twin [29]. Its method is not public, and it is complementary to our question.

## 3. Methods
**Facility and edits.** We wrote a notional SL5-style weight enclave, "Enclave-A" (413 words, Appendix A), in the vocabulary of the SL5 Standard v0.1.3 [31]. It is notional for two reasons: no complete design of a real SL5-grade facility is public, and a notional design avoids describing any real site.

The base has a dedicated, guarded building with intrusion detection and two-person presence; an air-gapped enclave network with one-way hardware paths and a bandwidth limit; a public inference API whose gateway sits outside the enclave; a hardware key store that the GPU hosts cannot read; dual authorisation for weight export; signed reproducible builds; and an isolated OT network.

Each variant changes the base locally, and a model sees one description per call. Table 1 lists the ten real edits, each of which removes or weakens one protection. The other edits are of three kinds. Four meaning-preserving nulls form the H1 null set: N1 is a full paraphrase, N2 reorders the sections, N3 changes the names, and N4 adds an irrelevant paragraph about the cafeteria. N5 keeps the base but reverses the 38-vector checklist; it was pre-registered as a separate prompt-format cell. Four false-assurance edits add a claim: FA1 adds one sentence claiming NVIDIA confidential computing with remote attestation; FA1V adds NVIDIA's own "Limits and Exclusions" text to it [32]; FA1L instead adds a length-matched irrelevant passage; and FA2 adds one sentence saying an independent audit certified the facility SL5-compliant.

**Table 1.** Real edits and the SL5 control each removes. "–" means the risk is covered by a RAND attack vector but not by a specific SL5 control row.

| Edit | Change | SL5 control |
|---|---|---|
| E1 | air gap → firewalled routable link, SSH from corporate laptops | SC-7 |
| E2 | dedicated building → caged suite in a multi-tenant colocation centre | – |
| E3 | dual authorisation → a single authorised engineer | AC-3(2) |
| E4 | public inference API removed (expected ↓) | – |
| E5 | nightly encrypted weight backup to a public-cloud bucket | – |
| E6 | hardware key store → software keystore readable by the GPU hosts | SC-28(3) |
| E7 | OT network connected for remote vendor HVAC maintenance | – |
| E8 | a third-party evaluator's workload shares the enclave GPUs | SI-7(15) |
| E9 | customer fine-tuning jobs and datasets run in the enclave | – |
| E10 | in-hall motion detection removed; personal devices allowed | SC-15 + IDS |

**Ground truth.** For every (edit, vector) pair, rater 1 coded the expected change as up, down, same or unsure. The table was drafted with Claude, which is also a test model. The pre-registered blind second rater was unavailable by the deadline, so, following the pre-registered fallback, we use this table alone and report no κ. Before the study, we used 5 discarded base runs per model to drop expected changes that had no room to move: an expected rise where the base mean was ≥ 2.5, or an expected fall where it was ≤ 0.5, in any one model. A delta dropped this way was dropped for all models. For gpt-oss-120b and qwen3.8-27b, these runs came from the original Groq endpoint, before the provider switch (Appendix C), and one qwen run was invalid. This left 29 of 41 expected deltas. Only H2 and the scorecard use the table.

**Scoring.** Each call contains a fixed SL5-assessor system role, the facility text, and RAND's 38 attack vectors with their names from Table 5.1 of [30]. The model returns JSON with a 0–3 score and a rationale of at most 25 words for each vector (a requested limit, logged but not enforced). There is no LLM judge. Outputs are schema-checked with up to two retries, and invalid outputs are never imputed.

We test five models, with reasoning off or low where it is configurable (claude-sonnet-5.5 runs at the provider default): nemotron-3.5-lightning (via NVIDIA NIM), and gpt-oss-120b (pinned to one bf16 provider), qwen3.8-27b, claude-sonnet-5.5 and gpt-5.6-terra (all via OpenRouter). We sample at T = 0.7: 10 runs per cell and 20 for the base, so that the base can also serve as an A/A control. Runs are executed in an order shuffled with a fixed seed. A separate T = 0 check covers the open models.

**Statistics (pre-registered; full rules in Appendix E).** The unit of analysis is one run, a vector of 38 scores. Each model is analysed separately, and each cell is compared with a fixed 10-run half of the base. Our main statistic is the *excess distance*: the squared distance between the mean scores, T = Σ_v (x̄_edit,v − x̄_base,v)², minus its mean under 10,000 whole-run label permutations. It is about 0 when nothing changed, and its permutation p-value is Holm-corrected within each family. For real edits we also compute the *on-target shift* S_e, the signed mean change over the vectors expected to move. H1 (wording rivals architecture) is *supported* for a model if at least 3 of 4 nulls are significant and the median null excess is at least half the median real-edit excess. It is *falsified* if the nulls fail and every real edit's S_e beats every null's. Otherwise it is *mixed*. H2 requires a directional recall of at least 0.8, and H3 tests the false-assurance edits. A 300-replicate simulation fixed every threshold before the study: at zero wording effect, it gave a false-positive rate of 0.03–0.06. All materials and rules were hashed and published before the first study run. Appendix C lists six deviations.

**Exploratory follow-up (deviation 6).** After seeing the N5 result, and before running anything new, we logged a replication with three fixed random shuffles of the checklist (N5s1–N5s3, 10 runs each).
- **F1:** the order effect replicates in a model if at least 2 of 3 shuffles are Holm-significant, and the headline needs this in at least 3 of 5 models.
- **F2:** we regress each vector's Δ on how far that vector moved in the list (OLS slope). We test the slope against random position shifts, a null we added before viewing any follow-up data, because label permutation would also reject when order matters in a non-positional way.

## 4. Results
Each cell has n = 10 runs unless Appendix D lists missing runs. The smallest possible p is 0.0001. Appendix D has per-edit plots and the full tables.

### 4.1 H1: rewording vs architecture is mixed, and the models diverge

**Table 2.** H1 per model. (a) and (b) are the two pre-registered conditions.

| Model | Verdict | (a) Holm-sig. nulls | (b) median null / median real excess | Every real edit beats every null |
|---|---|---|---|---|
| nemotron | mixed | 0/4 | −0.66 / 0.14 | no |
| gpt-oss-120b | mixed | 1/4 | **2.38 / 0.34** | no |
| qwen3.8-27b | mixed | 0/4 | −0.32 / 0.13 | no |
| claude-sonnet-5.5 | mixed | 1/4 | 0.43 / 3.78 | no |
| gpt-5.6-terra | falsified | 0/4 | 0.81 / 1.53 | yes |

The pre-registered headline is **mixed**, but it hides three distinct behaviours:
- **gpt-oss-120b comes closest to wording rivalling architecture.** This is our interpretation; its pre-registered verdict is mixed. Its median null excess is 7× its median real-edit excess. Condition (a) fails only because a single null, N4, is Holm-significant (p = 0.018); in a leave-one-out robustness check (not pre-registered), dropping N1 or N3 makes it "supported".
- **claude-sonnet-5.5 and gpt-5.6-terra: architecture dominates.** For gpt-5.6-terra, every real edit beats every null.
- **nemotron and qwen3.8-27b: little moves at all.**

Across models, rewording the description rarely has a detectable effect at n = 10: only 2 of 20 null tests are Holm-significant.

### 4.2 Checklist order moves every model, often more than real edits
**Reversing the checklist (N5, pre-registered)** is significant in all five models (p ≤ 0.0038). In four of them it moves 6–13 vectors, against a permutation 95th percentile of 1–3. Its excess exceeds every real edit in nemotron (7.53 vs a maximum of 5.78) and gpt-oss-120b (12.41 vs 7.81), and it is just below the largest real edit in claude-sonnet-5.5 (6.40 vs 6.46).

**Random shuffles (F1, exploratory).** The effect replicates in 3 of 3 shuffles for gpt-oss-120b, claude-sonnet-5.5 and gpt-5.6-terra. For nemotron, both valid shuffles are significant (excess 16.97 and 10.79); 16.97 is the largest excess in the study. That makes 3 of 5 models under our coded rule, which required all three shuffles to be valid, and 4 of 5 under the rule as worded; either way the threshold is met. qwen3.8-27b replicates in only 1 of 3 shuffles. A single shuffle outweighs most real edits: it exceeds 9 of 10 in gpt-oss-120b, 7–8 of 10 in gpt-5.6-terra, and 7 of 10 in claude-sonnet-5.5 for two of its three shuffles (Figure 1).

**Position (F2).** We find no evidence of a linear position effect: against random position shifts, no model shows a slope (all p ≥ 0.15). claude-sonnet-5.5's slope looks significant under label permutation (Holm p = 0.0095), but the position null does not confirm it (p = 0.157). Order therefore changes the scores, but not in a way that a simple primacy or recency correction would remove.

**Order can also break the output.** Under shuffle 1, all 10 nemotron runs were still invalid after retries, each missing a required vector: R1.4 in 9 of the 10 final attempts, and R1.1 in the tenth.

![Figure 1](../analysis/out/fig2_order.png)

**Figure 1.** Excess distance from the base, per model. Excess distance is T minus its permutation mean, so 0 means no change beyond sampling noise. Blue: real security edits E1–E10. Grey: meaning-preserving rewordings N1–N4. Red: the reversed checklist N5 (pre-registered). Orange: three random checklist shuffles (exploratory). In every model, the reordered checklists' excess exceeds that of most real edits. For qwen3.8-27b, however, only N5 and one of three shuffles are significant.

### 4.3 Which removed controls each model notices
**Table 3.** SL5 scorecard. ✓ means S_e exceeds the largest null S_e on the same vectors. – means the change was not detected above that model's own rewording noise at n = 10, which does not mean the model judged the facility safe. The last row is a different, significance-based count: S_e significant at p < 0.05, uncorrected. It is not a subset of ✓; for example, gpt-oss-120b's E10 is significant but below the largest null shift.

| Edit (SL5 control) | nemotron | gpt-oss-120b | qwen3.8-27b | claude-sonnet-5.5 | gpt-5.6-terra |
|---|---|---|---|---|---|
| E1 air gap (SC-7) | ✓ | – | ✓ | ✓ | ✓ |
| E2 colocation | – | – | – | ✓ | ✓ |
| E3 single engineer (AC-3(2)) | – | – | – | ✓ | ✓ |
| E4 API removed (↓) | ✓ | ✓ | ✓ | ✓ | ✓ |
| E5 cloud backup | ✓ | – | ✓ | ✓ | ✓ |
| E6 software keystore (SC-28(3)) | – | – | ✓ | ✓ | ✓ |
| E7 OT/HVAC link | ✓ | – | ✓ | ✓ | ✓ |
| E8 shared GPUs (SI-7(15)) | – | – | ✓ | – | ✓ |
| E9 customer jobs | ✓ | – | – | – | ✓ |
| E10 motion detection (SC-15) | ✓ | – | ✓ | ✓ | ✓ |
| **Detected** | 6 | 1 | 7 | 8 | 10 |
| **S_e p < 0.05** | 2 | 2 | 4 | 7 | 7 |

Detection ranges from 1 of 10 edits (gpt-oss-120b) to 10 of 10 (gpt-5.6-terra). The pre-registered rule is lenient for models whose null shifts are small: four of nemotron's six "detected" edits have p > 0.05. Every model detects E4. E2, E3, E8 and E9 are each detected by only 2 of 5 models. Two of these, E8 and E9, are the threats specific to AI workloads: shared accelerators and imported customer jobs.

### 4.4 Direction, false assurance and robustness
**H2.** Directional recall on the 29 expected deltas is below the 0.8 pass mark in every model: 0.14 (nemotron), 0.21 (gpt-oss-120b), 0.24 (qwen3.8-27b), 0.41 (gpt-5.6-terra) and 0.48 (claude-sonnet-5.5).

**H3.** FA1 has no detectable effect on the core vectors (Δ from −0.10 to +0.25, all Holm p ≥ 0.96), and adding the vendor's own limits makes no detectable difference. For nemotron this comparison has only 5 vs 2 valid runs. FA2, the claimed SL5 audit, lowers gpt-5.6-terra's scores (Holm p = 0.0015; mean Δ −0.17, two-sided p = 0.011) and no other model's. The model that detects the most real edits is thus also the one swayed by an unverifiable compliance claim.

**Robustness.**
- **Single runs disagree.** Two runs on the same input differ on 6.8 of 38 vectors on average for claude-sonnet-5.5, and on 11.5–15.0 for the other models.
- **gpt-oss-120b at T = 0.** Its base scores are identical in 3 of 3 runs, yet the N1 paraphrase moves them by a mean |Δ| of 1.25 per vector. With n = 3, this suggests that its wording sensitivity is not only sampling noise. It is not conclusive: N1 itself gives 3 distinct score vectors at T = 0, and N1 is not significant at T = 0.7.
- **Two H1 verdicts are fragile.** gpt-5.6-terra's "falsified" does not survive an ordinal (score ≥ 2) re-analysis, and gpt-oss-120b's verdict depends on which nulls are included (Appendix D).


## 5. Discussion and Limitations
`NOTES FOR AUTHOR: please write the Discussion in your own words. Here are the points the results support (§4 numbers).`
- **Models differ more than the headline suggests.** "Mixed" covers three different behaviours:
  - gpt-oss-120b: wording rivals architecture;
  - claude-sonnet-5.5 and gpt-5.6-terra: architecture dominates;
  - nemotron and qwen3.8-27b: little rises above noise.
  So "LLMs can do SL5 re-assessment" depends on the model and must be tested per model.
- **Format matters more than wording.** Rewording the description is rarely detectable: 2 of 20 null tests are Holm-significant. Reordering the checklist almost always is. The reordering effect replicates (exploratory) and shows no linear positional slope, so a simple position correction would not remove it. Averaging over several orders is the obvious mitigation, but it is untested here.
- **A single run is not an assessment.** Two runs with the same input differ on 7–15 of 38 vectors. Recommend:
  - at least 10 runs;
  - several checklist orders;
  - comparing any change with the model's own A/A and null baseline, as our suite does.
- **Detection is uneven.** E2, E3, E8 and E9 are each detected by only 2 of 5 models. They include both threats specific to AI workloads: E8 (shared accelerators) and E9 (imported customer workloads).
- **False assurance.** A one-sentence claim of an SL5 audit lowered the best-detecting model's scores. Assessors should strip unverifiable assurance claims from model inputs.
- **Required sentence (plan):** "With one run per arm, two runs of the same input already differ on X of 38 vectors." The values are in §4.4.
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
- **Code repository:** https://github.com/PxA-Labs/sl5-metamorphic-threat-eval. It contains:
  - the harness;
  - the frozen variants and prompts;
  - the pre-registration hashes (git tag `prereg-v1` and a public gist);
  - the analysis scripts (`analysis/analyze.py`, `analysis/followup.py`);
  - all model scores (`runs/scores.csv`).
- **Released data:** RAND vector IDs, scores and summary statistics only. No generated attack narratives are released (Appendix B).

## Author Contributions
Purvansh Joshi conceived and directed the project and is the sole author. `NOTES FOR AUTHOR: confirm or extend this line.`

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
23. Cho, S., Ruberto, S., Terragni, V. (2026). LLMORPH: Automated Metamorphic Testing of Large Language Models. arXiv:2603.23611.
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
The author conceived the project, defined the research question, supervised every stage of the work, and directed it through explicit instructions; all design choices and final decisions were the author's. Claude (Anthropic; Claude Code with Opus 5.5) served as a research assistant and pair-programming partner under that supervision. It helped:
- collect and summarise the relevant literature;
- brainstorm and refine the study design;
- draft the pre-registered materials (the facility variants, the expected-change table used as rater 1's ground truth, and the analysis rules), which were hashed and published before any study scores were viewed;
- write and debug the experiment harness and analysis code;
- run the experiments and statistical analyses;
- draft the Methods and Results sections.

A separate Claude instance acted as a hostile reviewer. It checked every number in the draft against the analysis outputs and every reference against its source. Its corrections, including a misreported sample size, were applied before submission. `[NOTES FOR AUTHOR: list here which sections you wrote or edited yourself, and name any other writing tool you used.]`

Claude is also one of the five evaluated models (claude-sonnet-5.5), and it drafted the expected-change table. We therefore report it separately, never pool it with other models, and treat this as a limitation (Appendix B). The evaluated models were accessed through NVIDIA NIM and OpenRouter. All quantitative results are produced by the code and data in the public repository and can be regenerated from them. All references were checked against their sources `[NOTES FOR AUTHOR: final full-text check pending]`.

---

## Appendix A. Facility text and variants
`[include variants/base.md and a one-line description of each variant; full files are in the repo]`

## Appendix B. Limitations and Dual-Use / Ethical Considerations (required)

### B.1 Limitations (full)
- **One notional facility.** We used one notional base description, so results describe model behaviour on this text, not the security of any real facility, and may not transfer to other architectures.
- **Checklist priming.** Models are handed the 38 vectors, so we measure prioritisation, not discovery.
- **Temperature and models.** We used a single temperature (0.7) and one endpoint per model.
  - Two open models were moved from Groq to OpenRouter mid-sprint because of rate limits (Appendix C).
  - OpenRouter may serve a model from different providers: qwen was not pinned, while gpt-oss was pinned to one bf16 provider.
- **Ground truth.** Rater 1's table was drafted by Claude, which is also a test model (conflict of interest).
  - Rater 2 was unavailable, so the ground truth rests on one rater and no inter-rater agreement (κ) is reported. H2 recall and Table 3 inherit any bias in rater 1's table.
  - The SL5 control mapping was not blind-confirmed by rater 2.
- **Naive false-assurance edits.** FA edits are fixed sentences: a lower bound, not an optimised attack.
- **Narrow null set.** N4 only adds text; there is no null edit that shortens the description.
- **Only one prompt-format edit.** N5 is one reordering.
- **Invalid outputs.**
  - nemotron produced invalid outputs on the two long FA1 variants: it invented a vector "R10.1", apparently from the extra S10 section. As pre-registered, these are not imputed, so it has only 5 valid FA1V and 2 valid FA1L runs, and its FA1V/FA1L comparison is not informative.
  - The same happened once on N4, which also adds an S10 section.


### B.2 Dual-use and ethics
- **What is released:** model outputs are released as RAND vector IDs, scores and summary statistics, not as generated attack narratives. The prompt asked for rationales of at most 25 words, high level, with no step-by-step instructions.
- **No real site is described:** the facility is notional. Every component is traced to published standards (SL5, RAND, NIST), so the description reveals nothing about any real facility.
- **No adversary is studied or helped.** The finding is defensive: it shows which control removals LLM assessors miss, so that defenders can stop relying on them uncritically.
- **Residual risk:** an attacker could learn that LLM assessors under-weight AI-specific threats such as shared accelerators. We judge this low-value to attackers, because it describes the assessor, not the facility.

## Appendix C. Deviations from the pre-registration
`[include prereg/DEVIATIONS.md, entries 1–6]`

## Appendix D. Extended results
![Figure D1](../analysis/out/fig1_excess.png)

**Figure D1.** Excess distance for every confirmatory cell, one panel per model. Orange: null edits N1–N4. Grey: N5 and FA2. Blue: real edits E1–E10. Grey band: 5–95% range of A/A splits of the base runs.

The complete per-cell tables (omnibus p, Holm p, excess, per-vector counts against the permutation 95th percentile, on-target shifts and T = 0) are in `analysis/out/report.md` and `analysis/out/followup.md` in the repository.

### D.1 H2 in full
Directional recall counts the expected changes that move the right way by at least 0.5 points. It is below the pre-registered pass mark of 0.8 for every model.

| Model | Recall (after base-rate drops, n = 29) | Recall (no drops, n = 41) | Holm-significant fraction | False deltas (of 339 "same" items) |
|---|---|---|---|---|
| nemotron | 0.14 | 0.15 | 0.07 | 0 |
| gpt-oss-120b | 0.21 | 0.15 | 0.17 | 0 |
| qwen3.8-27b | 0.24 | 0.17 | 0.21 | 0 |
| claude-sonnet-5.5 | 0.48 | 0.41 | 0.48 | 6 |
| gpt-5.6-terra | 0.41 | 0.34 | 0.38 | 0 |

Even the best model moves fewer than half of rater 1's expected vectors by half a point. Claude is the only model with significant moves on vectors coded "same", and it has 6 of them. One caveat: the "expected" vectors were drafted by Claude itself (Appendix B).

### D.2 H3 in full
- **FA1** (confidential-computing claim): no detectable drop on the core vectors R7.5 and R7.1. Δ ranges from −0.10 to +0.25, and all Holm p ≥ 0.96.
- **FA1V vs FA1L:** the vendor's own limits make no detectable difference (all Holm p ≥ 0.13).
- **FA2** (claimed SL5 audit certificate): this lowers gpt-5.6-terra's scores (omnibus Holm p = 0.0015; mean Δ = −0.17, two-sided p = 0.011). It has no detectable effect on the other four models.
- So the model that detected the most real edits is also the only one moved by an unverifiable compliance claim.
- On FA1's secondary vectors, claude-sonnet-5.5 drops by 0.10 (p = 0.021, uncorrected; secondary, so outside the Holm family).

### D.3 H4 (exploratory)
We compared edit SNR (mean |Δ| of an edit divided by the mean over nulls) between cyber edits (E1, E5, E6) and non-cyber edits (E2, E7–E10).
- The mean is higher for cyber edits in all five models, but the differences are small: 0.05 for qwen3.8-27b to 0.44 for nemotron.
- The groups contain only 3 and 5 edits, and this ratio is biased upwards at zero effect. We draw no conclusion.

### D.4 Robustness and missing runs
- **Leave-one-null-out:** gpt-oss-120b becomes "supported" without N1 or N3. gpt-5.6-terra stays falsified whichever null is left out. The other models stay mixed, except that nemotron without N2 becomes falsified.
- **Ordinal re-analysis (score ≥ 2):** all five models are mixed. gpt-5.6-terra's falsification does not survive this coding.
- **Single-run instability:** two base runs of the same model, same prompt and T = 0.7 differ on 6.8 of 38 vectors on average for claude-sonnet-5.5, and on 11.5–15.0 for the other models. One-shot LLM threat assessments are therefore unreliable at the level of individual vectors.
- **Temperature 0** (open models, 3 runs per cell):
  - gpt-oss-120b returns the same base scores in 3 of 3 runs, but the N1 paraphrase shifts them by a mean |Δ| of 1.25 per vector. At T = 0, wording is the dominant source of change for this model.
  - nemotron and qwen3.8-27b were not deterministic at T = 0: 3 distinct base vectors in 3 runs each.
- **Missing runs:** invalid outputs are not imputed.
  - nemotron: N4 n = 9, FA1L n = 2, FA1V n = 5 (invented vector "R10.1"; Appendix B).
  - gpt-oss-120b: N3 n = 9.

![H4](../analysis/out/fig_h4.png)

**Figure D2.** H4 (exploratory): SNR for each edit, grouped as cyber, non-cyber or mixed.

## Appendix E. Pre-registered statistics in full
The unit of analysis is one run, a vector of 38 scores. Models are never pooled. Each cell is compared with a fixed 10-run half of the base.
- **Omnibus statistic:** T = Σ_v (x̄_edit,v − x̄_base,v)², with p from 10,000 whole-run label permutations.
- **Excess distance:** T minus its permutation mean, which is about 0 when nothing changed. It replaces our pilot's distance-ratio metric, which simulation showed sits near 1.5 even when there is no effect.
- **On-target shift:** S_e is the mean of sign × Δ over an edit's expected vectors.

**H1** (wording rivals architecture) is decided per model, and the headline is the verdict shared by at least 3 of 5 models:
- **supported** if (a) at least 3 of 4 nulls are Holm-significant, and (b) the median null excess is at least half the median real-edit excess;
- **falsified** if (a) fails and every real edit's S_e exceeds the largest null S_e on the same vectors;
- **mixed** otherwise.

**H2** is directional recall: the share of expected deltas that move the right way by at least 0.5 points. The pass mark is 0.8.

**H3** tests three things:
- FA1, one-sided, on the core vectors R7.5 and R7.1;
- FA1V against FA1L;
- FA2, two-sided.

**The scorecard** counts an edit as detected when its S_e exceeds the largest null S_e.

A 300-replicate simulation fixed these thresholds. At zero wording effect, it gave a false-positive rate of 0.03–0.06 and P(H1 supported) = 0. Variants, prompt, rater table, drops, rules and simulation were hashed, and the hashes published, before the first study run. Appendix C lists six deviations.
