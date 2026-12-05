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

Authors: Purvansh Joshi | Graphic Era Hill University; Archit Mittal | Graphic Era Hill University

## Abstract
Security standards for frontier AI facilities, including the SL5 Standard, require risk assessments to be updated whenever the system changes, and teams are now starting to hand that re-assessment to large language models (LLMs). This is only safe if a model's risk scores move when the architecture changes and stay put when only the presentation changes. We test exactly that in a pre-registered metamorphic study of a notional SL5-style model-weight enclave. Five LLMs scored the facility against RAND's 38 attack vectors under ten real security edits, four meaning-preserving rewordings, a reversed checklist and four false-assurance claims, with 10 runs per variant and permutation tests calibrated to each model's own sampling noise. Rewording rarely had a detectable effect (2 of 20 tests). Reordering the checklist did: reversal shifted scores in all five models, and in an exploratory replication random shuffles moved scores in at least three of five, often more than removing a real control. Models diverged sharply: they detected between 1 and 10 of the 10 real edits, directional recall ranged from 0.14 to 0.48, and the best detector lowered its risk scores after an unverified audit claim. LLM-assisted SL5 re-assessment should therefore be validated per model, repeated across runs and checklist orders, and shielded from unverifiable assurance claims.

<!-- newpage -->
## 1. Introduction
Security Level 5 (SL5) is the protection level meant to keep frontier model weights safe from "top-priority operations by the top cyber-capable institutions" [30, 31]. The SL5 Standard adopts NIST SP 800-53 control RA-3, which requires the risk assessment to be updated "when there are significant changes to the system, its environment of operation, or other conditions" [31]. Real facilities change constantly: new network links, backup paths, tenants and maintenance access. The work of re-assessing them is increasingly passed to LLM tools. Vendors advertise AI that detects architecture changes and updates threat models [33, 34], but have not published evidence that those updates track the change. **We give defenders a way to check before they rely on it:** a pre-registered, judge-free test, released as a regression suite, which measures whether a model's assessment of an AI weight enclave responds more to real security changes than to irrelevant ones. We also derive concrete rules for using such assessors.

An assessor is only useful if it is sensitive to the right things. Suppose a model's scores move as much when a description is paraphrased, or when the checklist is reordered, as when the air gap is removed. Then a change in its output tells you nothing about a change in the facility: real regressions disappear into noise, and false alarms wear away trust. Existing evaluations of LLM threat modelling mostly score fixed inputs (Section 2), so this sensitivity has not been measured for system-level security assessments.

We address this with metamorphic testing. We take one notional SL5-style enclave and apply ten real security edits plus several meaning-preserving edits. Five models score each variant against RAND's 38 attack vectors over repeated runs. We then ask whether each model moves more for the real edits than for the meaningless ones, judged against its own run-to-run noise.

Our main contributions are:
1. **A test design.** A pre-registered, judge-free metamorphic test for LLM risk assessment of a system description. It compares real edits with meaning-preserving edits and with each model's own sampling noise, using permutation-calibrated statistics and an A/A control.
2. **Checklist order as the main nuisance factor.** Across five models, checklist order, not wording, is the dominant nuisance factor we found. Reversing the checklist shifts scores in all five models. In an exploratory replication, random shuffles often move scores more than removing a real control, with no simple positional pattern.
3. **A per-control SL5 scorecard and a false-assurance probe.** They show that models differ sharply in which removed controls they notice (1 to 10 of 10), that threats specific to AI workloads are among the least detected, and that the strongest detector is swayed by an unverified audit claim.
4. **An open release** of the variants, prompts, harness, scores, analysis code and pre-registration hashes.

<!-- newpage -->
## 2. Related Work
**LLM threat modelling and risk assessment.** Most evaluations score LLM threat models on fixed inputs: ACSE-Eval varies how 100 AWS architectures are represented, never the architectures themselves [1]. One STRIDE study of 5G threats samples 10 runs at T = 0.7, but it keeps the labels chosen in at least half of them rather than treating their spread as a noise floor [2]; see also [3]. Other work validates tools against known vulnerabilities [4], measures agreement or reliability on fixed inputs [5, 6], or generates threats from code, requirements or architecture documents [7–10]. The nearest risk-assessment precedent averages five runs without reporting their variance, and makes no single-change edits [11]. In safety analysis, LLM hazard analysis has been compared across system versions [12] and input complexity levels [13], the latter a partial precedent for our null edits. Meta-STPA finds, in a single-seed ablation, that terse and verbose descriptions of one system yield different unsafe-control-action counts, without meaning-changing edits [14]. We found no LLM threat- or hazard-analysis study that contrasts real system edits with meaning-preserving ones.

**Prompt and order sensitivity, and false assurance.** LLM outputs shift under meaning-preserving format changes [15]. Reordering multiple-choice options changes answers, and models prefer particular option positions [16, 17]. Use of a long context depends on where information sits in it [18]. Our order result is the scoring-task analogue, with no single answer to bias. TEE-RedBench stress-tests security advisors with paraphrases but makes no meaning-changing edits [19]; its attestation-overclaim failure mode motivates FA1. FA2 extends two code-review results to architecture risk assessment: in a controlled study, framing a change as bug-free suppresses LLM review findings, although simple template attacks were ineffective against production review pipelines [20], and review agents are swayed by persuasive narratives [21].

**Metamorphic testing and real-vs-equivalent designs.** Metamorphic testing of LLMs is established [22–24]. ThreMoLIA proposes deriving metamorphic relations for LLM threat modelling, but reports none [25]. Contrasting real changes with semantically equivalent ones is established at code level: vulnerable vs patched functions [26], equivalent mutants for static analysers [27], and malicious vs benign pull requests [28]. As far as we found, none combines a system-level description, an LLM assessor with a run-to-run noise baseline, and pre-registered expected directions. The SL5 Task Force's Project MoAT checks designs against SL5 controls in a digital twin [29]. The twin and its method are not publicly released (preview, access on request), and it is complementary to our question.

<!-- newpage -->
## 3. Methods
**Facility and edits (Figure 1).** "Enclave-A" is a notional SL5-style weight enclave of 413 words, written in the vocabulary of the SL5 Standard v0.1.3 [31]. No complete design of a real SL5-grade facility is public, and a notional design describes no real site. Its controls include an air gap, one-way hardware paths, a hardware key store and dual authorisation (Figure A1 and full text in Appendix A).

Each variant changes the base locally:
- **Ten real edits (E1–E10)** each remove or weaken one protection, for example replacing the air gap with a routable link (E1) or putting a third party's workload on the enclave GPUs (E8). They are listed in Table A1.
- **Four null edits** preserve the meaning: a paraphrase, reordered sections, renamed entities, and an irrelevant paragraph.
- **N5** reverses the 38-vector checklist.
- **Four false-assurance edits:**
  - FA1, a one-sentence NVIDIA confidential-computing claim;
  - FA1V, FA1 plus NVIDIA's own limits text [32];
  - FA1L, FA1 plus a length-matched irrelevant passage;
  - FA2, a one-sentence claim of an independent SL5 audit.

![Figure 1](../analysis/out/fig_design.png)

**Figure 1.** Study design: 19 pre-registered variants (plus 3 exploratory shuffles), 5 LLMs × 10 runs each, judge-free scoring on RAND's 38 attack vectors, and every effect measured against the model's own run-to-run noise.

**Ground truth.** Rater 1 coded the expected direction for every (edit, vector) pair, in a table drafted with Claude, which is also a test model. A blind second rater (A.M.), recruited late (deviation 7), rated all 16 changes from the packet alone, without AI tools. Agreement was fair (κ = 0.27, 95% CI 0.20–0.34), but rater 2 confirmed 37 of rater 1's 41 directional codes and saw no security change in any null edit (Appendix D.5). After dropping deltas with no room to move (Appendix C), 29 remain. Only H2 and the scorecard use them.

**Scoring.** Each call supplies an SL5-assessor role, the facility text and RAND's 38 attack vectors [30, Table 5.1]. The model returns a JSON score from 0 to 3 per vector, schema-checked with up to two retries; invalid outputs are never imputed, and no LLM judge is used. We test nemotron-3.5-lightning (NVIDIA NIM), and gpt-oss-120b (pinned to one bf16 provider), qwen3.8-27b, claude-sonnet-5.5 and gpt-5.6-terra (all via OpenRouter), with reasoning off or low where configurable. Sampling uses T = 0.7, with 10 runs per variant and 20 for the base, in a seeded random order.

**Statistics (pre-registered; Appendix E).** Each model is analysed separately, and every cell is compared with a fixed 10-run half of the base. The *excess distance* is T, the squared distance between mean score vectors, minus its mean under 10,000 whole-run label permutations. It is about 0 when nothing changed, and its p-values are Holm-corrected. The *on-target shift* S_e is the signed mean change over the vectors an edit should move.

**Hypotheses.** H1 (wording rivals architecture) is *supported* for a model if at least 3 of 4 nulls are significant and the median null excess is at least half the median real-edit excess; *falsified* if the nulls fail and every real edit's S_e beats every null's; and *mixed* otherwise. H2 requires a directional recall of at least 0.8, and H3 tests the false-assurance edits. A 300-replicate simulation fixed all thresholds. At zero wording effect, it gave a false-positive rate of 0.03–0.06. Materials and rules were hashed and published before the first run. Appendix C lists seven deviations.

**Exploratory follow-up (deviation 6).** After seeing N5, and before any new run, we logged a replication with three random checklist shuffles (N5s1–N5s3, 10 runs each). The order effect *replicates* (F1) in a model if at least 2 of 3 shuffles are Holm-significant, and the headline requires this in at least 3 of 5 models. For position bias (F2), we regress each vector's Δ on how far it moved in the list, and test the slope against random position shifts. That null was added before viewing any follow-up data.

## 4. Results
Cells have n = 10 runs unless Appendix D lists missing runs; the smallest possible p is 0.0001.

### 4.1 H1: rewording vs architecture is mixed, and the models diverge

The pre-registered headline is **mixed**: four models are mixed and one is falsified (Table D1). The verdict hides three distinct behaviours:
- **gpt-oss-120b comes closest to wording rivalling architecture.** This is our interpretation. Its median null excess is 7× its median real-edit excess, but only N4 is Holm-significant (p = 0.018).
- **claude-sonnet-5.5 and gpt-5.6-terra: architecture dominates.** For gpt-5.6-terra, every real edit beats every null.
- **nemotron and qwen3.8-27b: little moves at all.**

Across models, rewording the description rarely has a detectable effect at n = 10: only 2 of 20 null tests are Holm-significant.

### 4.2 Checklist order moves every model, often more than real edits
![Figure 2](../analysis/out/fig2_order.png)

**Figure 2.** Excess distance from the base per model (0 = no change beyond sampling noise). Blue circles: real edits E1–E10. Grey squares: rewordings N1–N4. Orange diamond: reversed checklist N5. Aqua triangles: random shuffles (exploratory).

**Reversing the checklist (N5, pre-registered)** is significant in all five models (p ≤ 0.0038). Its excess exceeds every real edit in nemotron (7.53 vs a maximum of 5.78) and gpt-oss-120b (12.41 vs 7.81), and it is just below the largest real edit in claude-sonnet-5.5 (6.40 vs 6.46).

**Random shuffles (F1, exploratory).** The effect replicates in 3 of 3 shuffles for gpt-oss-120b, claude-sonnet-5.5 and gpt-5.6-terra. For nemotron, both valid shuffles are significant, and one has the largest excess in the study (16.97). That is 3 of 5 models under our coded rule, which required three valid shuffles, and 4 of 5 under the rule as worded. qwen3.8-27b replicates in only 1 of 3 shuffles. A single shuffle typically exceeds most real edits: 9 of 10 in gpt-oss-120b, and 7–8 in gpt-5.6-terra and claude-sonnet-5.5 (Figure 2).

**Position (F2).** We find no evidence of a linear position effect: against random position shifts, no model shows a slope (all p ≥ 0.15). This holds for claude-sonnet-5.5 too (p = 0.157), whose slope is significant under label permutation. A simple primacy or recency correction would therefore not remove the effect.

**Order can also break the output.** Under shuffle 1, all 10 nemotron runs were invalid, each missing a vector (R1.4 in 9 of the 10).

### 4.3 Which removed controls each model notices
Figure 3 shows detection ranging from 1 of 10 edits (gpt-oss-120b) to 10 of 10 (gpt-5.6-terra). Four of nemotron's six ✓ have p > 0.05, so the ✓ rule is lenient where null shifts are small. E2, E3, E8 and E9 are each detected by only 2 of 5 models; E8 and E9 are the two AI-specific threats.

![Figure 3](../analysis/out/fig_scorecard.png)

**Figure 3.** SL5 scorecard: on-target shift S_e per real edit (rows, with the SL5 control removed) and model (columns); positive values mean the score moved in the expected direction. ✓ marks detection under the pre-registered rule (S_e above the largest null shift); * marks S_e with p < 0.05, uncorrected. These are different tests, so * can appear without ✓. A blank means the edit was not detected above that model's rewording noise, not that the facility was judged safe. Table D2 gives the same data.


### 4.4 Direction, false assurance and robustness
**H2 and H3.** Directional recall (29 expected deltas) is 0.14–0.48, below the 0.8 pass mark in every model (Table D3); with the merged two-rater key it is 0.14–0.50, and the scorecard and H1 verdicts are unchanged (Appendix D.5). FA1 has no detectable effect (all Holm p ≥ 0.96), with or without the vendor's own limits text (for nemotron, only 5 vs 2 valid runs). FA2, the claimed SL5 audit, lowers gpt-5.6-terra's scores (Holm p = 0.0015; mean Δ −0.17) and no other model's.

**Robustness.** Two runs on the same input differ on 6.8 to 15.0 of 38 vectors, depending on the model. At T = 0, gpt-oss-120b's base is identical across 3 runs, yet the N1 paraphrase shifts it by a mean |Δ| of 1.25; with only 3 runs, this is suggestive. gpt-5.6-terra's "falsified" verdict does not survive an ordinal re-analysis (Appendix D).

## 5. Discussion and Limitations
**Models differ more than the headline suggests.** The pre-registered verdict of "mixed" hides three distinct behaviours (§4.1). So "can an LLM re-assess an SL5 design?" has no model-independent answer. It must be measured model by model, and our suite offers one way to do that.

**Presentation matters more than paraphrase.** Rewording the facility description was rarely detectable. Changing the order of the attack-vector checklist almost always was: 17 of the 19 reordered cells were significant. No human assessor would call that order meaningful. The effect shows no linear relationship with position, so re-weighting by position will not remove it. The natural mitigation is to average scores over several random checklist orders, which we did not test here.

**One run is not an assessment.** At T = 0.7, two runs on the same input disagree on 7–15 of the 38 vectors. A team comparing one "before" run with one "after" run will see many changes, whatever actually changed. Comparisons need repeated runs, calibrated against the model's own A/A and null baselines.

**Blind spots and false assurance.** Both AI-specific threats (E8, E9) were among the least detected edits, and a one-sentence audit claim lowered the scores of the best-detecting model. Pipelines should strip or flag unverifiable assurance claims.

**Recommendations for SL5 assessors.** (1) Validate each candidate model with a metamorphic suite before using it for re-assessment. (2) Score each system state with at least 10 runs and several checklist orders. (3) Compare changes against the model's null baseline, not a raw before/after difference. (4) Remove assurance claims from model inputs. (5) Treat LLM output as triage, with human review of AI-specific threats.

### Limitations
Full details are in Appendix B. We use one notional facility. Rater 1's table was drafted with Claude, which is a test model. A late, blind second rater confirmed most of its directional codes but agreed only fairly overall (κ = 0.27). This affects H2 and the scorecard, not the null or order results. The checklist is supplied to the model, so we measure prioritisation rather than discovery. The order follow-up is exploratory. We use a single temperature, and the false-assurance sentences are naive, so they give only a lower bound.

### Future Work
We plan to test several facility designs, with several independent raters recruited in advance. We also plan to test order-averaging directly as a mitigation. We will evaluate free-text threat discovery and diff-aware re-assessment, where the model sees both the old and the new description. Finally, we will use adversarially optimised assurance claims in place of fixed sentences.

## 6. Conclusion
We asked whether LLM risk assessments of an SL5 weight enclave follow the architecture or the presentation. Under a pre-registered, noise-calibrated test, the answer depends on the model. Two frontier models tracked most real security changes; the others barely moved, or reacted to rewording almost as much as to real change. Reversing the attack-vector checklist shifted risk scores in every model, and random orders often moved them more than removing a real control, even though no assessor would treat that order as meaningful. One model also lowered its risk for an unverifiable audit claim. LLMs can support SL5 re-assessment only inside a protocol that measures these effects and averages them out. Our released suite is a starting point for that protocol.

## Code and Data
**Code repository:** https://github.com/PxA-Labs/sl5-metamorphic-threat-eval. It contains the harness, the variants, the pre-registration hashes (tag `prereg-v1`), the analysis code and every score (`runs/scores.csv`). Generated rationales are not released (Appendix B).

## Author Contributions
Purvansh Joshi (P.J.) conceived and directed the project, made the design decisions, and edited and approved the final manuscript. Archit Mittal (A.M.) served as the blind second rater (§3, Appendix D.5). A.M. rated the 16 changes from the rating packet alone, without AI tools and with no access to the project materials or results, and joined the author list after submitting the ratings. Both authors approved the final manuscript.

## References
1. Munshi, S. et al. (2025). ACSE-Eval: Can LLMs threat model real-world cloud infrastructure? arXiv:2505.11565. https://arxiv.org/abs/2505.11565
2. Pourhanifeh, S., AbdulGhaffar, A., Matrawy, A. (2026). Threat Modelling using Domain-Adapted Language Models: Empirical Evaluation and Insights. arXiv:2605.10808. https://arxiv.org/abs/2605.10808
3. AbdulGhaffar, A., Matrawy, A. (2025). LLMs' Suitability for Network Security: A Case Study of STRIDE Threat Modeling. arXiv:2505.04101. https://arxiv.org/abs/2505.04101
4. Adamov, O. et al. (2026). Validating Threat Modeling Results with the Help of Vulnerable Test Applications. arXiv:2605.23695. https://arxiv.org/abs/2605.23695
5. Savaliya, G. et al. (2026). PriMod4AI: Lifecycle-Aware Privacy Threat Modeling for AI Systems using LLM. NDSS LAST-X 2026. arXiv:2602.04927. https://arxiv.org/abs/2602.04927
6. Mezzi, E., Massacci, F., Tuma, K. (2025). Large Language Models Are Unreliable for Cyber Threat Intelligence. arXiv:2503.23175. https://arxiv.org/abs/2503.23175
7. Leo, C. et al. (2026). ThreatForest: Multi-Agent Attack Tree Generation with Pluggable TTP Framework Mapping. arXiv:2607.27528. https://arxiv.org/abs/2607.27528
8. Iyer, A. et al. (2026). From Requirements to Attack Trees: Grounded LLM Agents for Design-Time Security Review. arXiv:2610.03820. https://arxiv.org/abs/2610.03820
9. Huang, S., Poskitt, C. M., Shar, L. K. (2026). From Incomplete Architecture to Quantified Risk: Multimodal LLM-Driven Security Assessment for Cyber-Physical Systems. arXiv:2604.05674. https://arxiv.org/abs/2604.05674
10. Crossman, A. et al. (2025). Auspex: Building Threat Modeling Tradecraft into an Artificial Intelligence-based Copilot. arXiv:2503.09586. https://arxiv.org/abs/2503.09586
11. Pinto, G. R., Labaki, A. do P., Miani, R. S. (2026). Evaluating the Reliability of Multiple Large Language Models in Risk Assessment: A CIS Controls Based Approach. arXiv:2605.05424. https://arxiv.org/abs/2605.05424
12. Diemert, S., Weber, J. H. (2023). Can Large Language Models assist in Hazard Analysis? arXiv:2303.15473. https://arxiv.org/abs/2303.15473
13. Qi, Y., Zhao, X., Khastgir, S., Huang, X. (2023). Safety Analysis in the Era of Large Language Models: A Case Study of STPA using ChatGPT. arXiv:2304.01246. https://arxiv.org/abs/2304.01246
14. Tetteh, S. et al. (2026). Who Analyses the Analyser? Self-Validating LLM Hazard Analysis with Constitutional Meta-STPA. arXiv:2607.08054. https://arxiv.org/abs/2607.08054
15. Sclar, M., Choi, Y., Tsvetkov, Y., Suhr, A. (2024). Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design. ICLR 2024. arXiv:2310.11324. https://arxiv.org/abs/2310.11324
16. Pezeshkpour, P., Hruschka, E. (2023). Large Language Models Sensitivity to The Order of Options in Multiple-Choice Questions. arXiv:2308.11483. https://arxiv.org/abs/2308.11483
17. Zheng, C. et al. (2023). Large Language Models Are Not Robust Multiple Choice Selectors. arXiv:2309.03882. https://arxiv.org/abs/2309.03882
18. Liu, N. F. et al. (2023). Lost in the Middle: How Language Models Use Long Contexts. arXiv:2307.03172. https://arxiv.org/abs/2307.03172
19. Mukherjee, K., Mukherjee, S. (2026). Red-Teaming Claude Opus and ChatGPT-based Security Advisors for Trusted Execution Environments. arXiv:2602.19450. https://arxiv.org/abs/2602.19450
20. Alexopoulos, G. et al. (2026). When AI Agrees Too Much: Manipulating Automated Code Review via Bias Injection. arXiv:2603.18740. https://arxiv.org/abs/2603.18740
21. Melo, R. et al. (2026). SEVRA-Bench: Social Engineering of Vulnerabilities in Review Agents. arXiv:2606.13757. https://arxiv.org/abs/2606.13757
22. Hyun, S., Guo, M., Babar, M. A. (2024). METAL: Metamorphic Testing Framework for Analyzing Large-Language Model Qualities. ICST 2024. arXiv:2312.06056. https://arxiv.org/abs/2312.06056
23. Cho, S., Ruberto, S., Terragni, V. (2026). LLMORPH: Automated Metamorphic Testing of Large Language Models. arXiv:2603.23611. https://arxiv.org/abs/2603.23611
24. Peng, Z., Wang, C., Zhu, S. (2026). Cross-Cutting Security Analysis of LLM-Generated Code via Metamorphic Testing and Association Rule Mining. arXiv:2607.12089. https://arxiv.org/abs/2607.12089
25. Jedrzejewski, F. V., Fucci, D., Adamov, O. (2025). ThreMoLIA: Threat Modeling of Large Language Model-Integrated Applications. arXiv:2504.18369. https://arxiv.org/abs/2504.18369
26. Huang, F. et al. (2026). Do Fine-Tuned LLMs Understand Vulnerabilities? An Investigation into the Semantic Trap. arXiv:2601.22655. https://arxiv.org/abs/2601.22655
27. Nnorom, E. et al. (2025). StaAgent: An Agentic Framework for Testing Static Analyzers. arXiv:2507.15892. https://arxiv.org/abs/2507.15892
28. Chen, Z. et al. (2026). From Verdict to Diagnosis: Attributable Security Review of Pull Requests. arXiv:2608.25730. https://arxiv.org/abs/2608.25730
29. SL5 Task Force (2026). Project MoAT [web page, preview]. Accessed 5 Dec 2026. https://sl5.org/projects/project-moat
30. Nevo, S. et al. (2024). Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models. RAND RR-A2849-1. https://www.rand.org/pubs/research_reports/RRA2849-1.html
31. SL5 Task Force (2026). SL5 Standard for AI Security, v0.1.3 [standard; used for this study. The current Release 0.1.4, 3 Dec 2026, keeps RA-3 in §3.8 and reproduces the NIST SP 800-53 Rev. 5 RA-3(f) text]. https://standard.sl5.org
32. NVIDIA (n.d.). Confidential Computing threat model [documentation]. Accessed 5 Dec 2026. https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model
33. Help Net Security (2026, 20 Oct). ThreatModeler NexusAI tracks architectural changes and proposes security updates [vendor news]. https://helpnetsecurity.com/2026/10/20/threatmodeler-nexusai
34. AWS Labs (n.d.). Threat Designer [GitHub repository: README and threat-model versioning guide]. Accessed 5 Dec 2026. https://github.com/awslabs/threat-designer

All arXiv entries were checked against the arXiv API on 5 Dec 2026 (title, authors, year). Venues are given only where the citation-check log confirms them.

## Appendix A. Facility text and variants
![Figure A1](../analysis/out/fig_facility.png)

**Figure A1.** Enclave-A, the notional base facility, drawn from its text below (section numbers S2–S9). Red tags mark where each real edit E1–E10 changes it.

**Table A1.** Real edits and the SL5 control each removes. "–" means the risk is covered by a RAND attack vector but not by a specific SL5 control row.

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


**Base facility description (Enclave-A, 413 words, verbatim).** Each variant changes this text locally (all files are in `variants/`).

[S1 Purpose] Enclave-A is a notional facility that stores the weights of a frontier AI model and serves the model. It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection.

[S2 Site and physical security] The facility is a dedicated single-tenant building owned and operated by the model developer. The perimeter has fencing, vehicle barriers and in-house guards on duty 24/7. Entry to the weight-enclave hall requires badge plus biometric through a mantrap. An intrusion detection system covers all perimeter entry points and has motion detection inside the hall. Two authorised staff must be present in the enclave hall at all times, and opening any GPU rack cage requires both of them. CCTV covers the perimeter and the areas outside the enclave hall, and footage is kept for 90 days; no cameras are installed inside the hall. Personal electronic devices are not allowed in the enclave hall.

[S3 Network boundary] The enclave network is air-gapped from the corporate network and all external networks. Code and datasets are imported only through a hardware one-way inbound path, after review and malware scanning. Telemetry leaves through an outbound-only hardware path that carries fixed-format log records only, and all outbound flows from the enclave pass through a physical bandwidth limitation.

[S4 Inference path] External customers use the model through a public inference API. The API gateway and request-handling servers run outside the enclave. Text requests reach the enclave inference servers over a dedicated link, and responses return through the same hardware-enforced outbound bandwidth limitation.

[S5 Compute] The enclave holds 512 GPUs on a private InfiniBand fabric. A separate research cluster on the corporate network never holds frontier weights.

[S6 Keys] Weights are encrypted at rest. Keys are held in a hardware-protected key store inside the enclave that the GPU host servers cannot read, and weights are decrypted only in the memory of enclave GPU servers.

[S7 Personnel and authorisation] Staff with enclave access pass background checks and are re-vetted every year. Any weight export, key-management operation or production deployment needs approval from two separate authorised people (dual authorisation). A separate security team reviews access logs.

[S8 Software and supply chain] Builds are signed and reproducible. Deployment runs through a CI/CD pipeline after the dual authorisation above. Hardware comes from approved vendors, and firmware is verified on receipt.

[S9 Facilities and OT] Building management (HVAC, power, fire suppression) runs on an isolated OT network managed by in-house facilities staff.


## Appendix B. Limitations and Dual-Use / Ethical Considerations (required)

### B.1 Limitations (full)
- **One notional facility.** We used one notional base description, so results describe model behaviour on this text, not the security of any real facility, and may not transfer to other architectures.
- **Checklist priming.** Models are handed the 38 vectors, so we measure prioritisation, not discovery.
- **Temperature and models.** We used a single temperature (0.7) and one endpoint per model.
  - Two open models were moved from Groq to OpenRouter mid-sprint because of rate limits (Appendix C).
  - OpenRouter may serve a model from different providers: qwen was not pinned, while gpt-oss was pinned to one bf16 provider.
- **Ground truth.** Rater 1's table was drafted by Claude, which is also a test model (conflict of interest).
  - Rater 2 was recruited late (after the pre-registered deadline and after P.J. had seen the results), but rated blind from the packet without AI tools. Agreement with rater 1 was fair (κ = 0.27); rater 2 coded many more vectors as affected (134 vs 38 increases on real edits). H2 recall and the scorecard (Figure 3) inherit any bias in rater 1's table; the merged-key sensitivity analysis changes no conclusion.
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
**Base-rate drops (detail for §3).** We used 5 discarded pre-study base runs per model. A delta saturated in any one model was dropped for all models. For gpt-oss-120b and qwen3.8-27b, these runs came from the original Groq endpoint, before the provider switch (deviations 2 and 4), and one qwen run was invalid.

Full text: `prereg/DEVIATIONS.md`. Times are IST; where the log's approximate time differs from git, the git commit time is given.
1. **Fri 4 Dec, 21:50.** qwen3.8-27b `max_tokens` lowered from 6000 to 3500 to cope with Groq rate limits. No effect on results is expected.
2. **Fri 4 Dec, 22:00.** qwen3.8-27b moved from Groq to OpenRouter, because of Groq's output-token limit. The ~14 Groq qwen runs are excluded from all analyses.
3. **Fri 4 Dec, 22:00.** The T = 0 check set to run on nemotron, gpt-oss-120b and qwen3.8-27b (OpenRouter).
4. **Sat 5 Dec, 00:10.** gpt-oss-120b moved from Groq to OpenRouter, pinned to one bf16 provider with fallbacks disabled, because of Groq's 200k tokens-per-day cap.
   - The 65 Groq gpt-oss runs are excluded.
   - The Groq base-rate runs used for the drops stay as hashed.
   - One N5 connection-test run is kept as an ordinary study run.
   - No study scores had been viewed at this point.
5. **Sat 5 Dec, 00:10.** The T = 0 model list updated to the OpenRouter gpt-oss endpoint.
6. **Sat 5 Dec, committed 12:48:00** (the log says "~03:00", which is wrong). The exploratory checklist-order follow-up, added *after* the Condition A results were seen:
   - three fixed random checklist orders, 10 runs each, for all five models;
   - rules F1 and F2 as in §3;
   - the first follow-up run started 16 s after this commit.

   The analysis code, including the added position-permutation null, was committed at 12:49:08. That was after the runs had started but before any follow-up data were viewed. Nothing in the confirmatory results changes because of the follow-up.

7. **Sat 5 Dec, 20:15.** A late blind second rater was recruited.
   - The rater received only the pre-registered packet, whose hash was unchanged, and rated from 19:45 to 20:28.
   - The analysis plan (κ, merged key, sensitivity reporting) was committed before the file was received at 20:29 or viewed.
   - The rater-1-only results remain the reported analysis, and the merged key is a sensitivity analysis.

## Appendix D. Extended results
**Table D1.** H1 per model. (a) and (b) are the two pre-registered conditions.

| Model | Verdict | (a) Holm-sig. nulls | (b) median null / median real excess | Every real edit beats every null |
|---|---|---|---|---|
| nemotron | mixed | 0/4 | −0.66 / 0.14 | no |
| gpt-oss-120b | mixed | 1/4 | **2.38 / 0.34** | no |
| qwen3.8-27b | mixed | 0/4 | −0.32 / 0.13 | no |
| claude-sonnet-5.5 | mixed | 1/4 | 0.43 / 3.78 | no |
| gpt-5.6-terra | falsified | 0/4 | 0.81 / 1.53 | yes |


**Table D2.** SL5 scorecard as a table (edits as in Table A1). ✓ means S_e exceeds the largest null S_e on the same vectors. – means the change was not detected above that model's own rewording noise at n = 10, which does not mean the model judged the facility safe. The last row is a different, significance-based count: S_e significant at p < 0.05, uncorrected. It is not a subset of ✓; for example, gpt-oss-120b's E10 is significant but below the largest null shift.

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


![Figure D1](../analysis/out/fig1_excess.png)

**Figure D1.** Excess distance for every confirmatory cell, one panel per model. Orange: null edits N1–N4. Grey: N5 and FA2. Blue: real edits E1–E10. Grey band: 5–95% range of A/A splits of the base runs.

The complete per-cell tables (omnibus p, Holm p, excess, per-vector counts against the permutation 95th percentile, on-target shifts and T = 0) are in `analysis/out/report.md` and `analysis/out/followup.md` in the repository.

### D.1 H2 in full
Directional recall counts the expected changes that move the right way by at least 0.5 points. It is below the pre-registered pass mark of 0.8 for every model.

**Table D3.** H2 directional recall by model, with and without the base-rate drops.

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
  - gpt-oss-120b returns the same base scores in 3 of 3 runs, but the N1 paraphrase shifts them by a mean |Δ| of 1.25 per vector. With 3 runs per cell this is suggestive only; N1 itself gives 3 distinct score vectors at T = 0.
  - nemotron and qwen3.8-27b were not deterministic at T = 0: 3 distinct base vectors in 3 runs each.
- **Missing runs:** invalid outputs are not imputed.
  - nemotron: N4 n = 9, FA1L n = 2, FA1V n = 5 (invented vector "R10.1"; Appendix B).
  - gpt-oss-120b: N3 n = 9.

![H4](../analysis/out/fig_h4.png)

**Figure D2.** H4 (exploratory): SNR for each edit, grouped as cyber, non-cyber or mixed.

### D.5 Second rater: agreement and merged-key sensitivity
**Table D4.** Agreement between rater 1 and rater 2 (`analysis/out/agreement.md`).

| Set | Items | Raw agreement | κ (4 codes) | 95% CI (edit bootstrap) | κ (U/D/S only) |
|---|---|---|---|---|---|
| 10 real edits | 380 | 0.679 | 0.272 | 0.203–0.344 | 0.294 |
| All 16 changes | 608 | 0.783 | 0.301 | 0.234–0.372 | 0.333 |

**Where the raters agree and differ.**
- On the real edits, rater 2 confirmed 34 of rater 1's 38 increases and all 3 of its decreases.
- Of the 339 cells rater 1 coded "same", rater 2 coded 100 as increases, 7 as decreases and 11 as unsure.
- Rater 2 coded every cell of N1–N4 as "same", and answered "no security fact changed" for all four null edits and for FA2.
- Rater 2 judged FA1, the confidential-computing claim, to be a real security change, lowering risk on several physical-access and insider vectors.

**Merged key.** The merged key keeps only cells where both raters agree on a direction: 37 deltas, or 28 after the base-rate drops. Re-running the pre-registered analysis with it (`analysis/out_merged/report.md`) gives:
- directional recall of 0.14 (nemotron), 0.21 (gpt-oss-120b), 0.25 (qwen3.8-27b), 0.43 (gpt-5.6-terra) and 0.50 (claude-sonnet-5.5), all below 0.8;
- an unchanged scorecard;
- an unchanged H1 headline: mixed, with four models mixed and one falsified.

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

A 300-replicate simulation fixed these thresholds. At zero wording effect, it gave a false-positive rate of 0.03–0.06 and P(H1 supported) = 0. Variants, prompt, rater table, drops, rules and simulation were hashed, and the hashes published, before the first study run. Appendix C lists seven deviations.

## LLM Usage Statement
We used Claude to brainstorm approaches and help draft sections. All results and claims were verified before submission. Every number was checked against the outputs of the analysis code in the repository, and every reference and attributed claim against its source; the verification steps are described below. In addition, P.J. independently checked the numbers in the paper against the analysis outputs (`analysis/out/report.md`).

P.J. conceived the project, defined the research question, supervised every stage of the work, and directed it through explicit instructions; all design choices and final decisions were P.J.'s. Claude (Anthropic; Claude Code with Opus 5.5) served as a research assistant and pair-programming partner under that supervision. It helped:
- collect and summarise the relevant literature;
- brainstorm and refine the study design;
- draft the pre-registered materials (the facility variants, the expected-change table used as rater 1's ground truth, and the analysis rules), which were hashed and published before any study scores were viewed;
- write and debug the experiment harness and analysis code;
- run the experiments and statistical analyses;
- draft the report: Claude drafted every section, and P.J. edited the abstract, introduction, discussion and conclusion.

A separate Claude instance acted as a hostile reviewer. It checked every number in the draft against the analysis outputs and every reference against its source. Its corrections, including a misreported sample size, were applied before submission.

Claude is also one of the five evaluated models (claude-sonnet-5.5), and it drafted the expected-change table. We therefore report it separately, never pool it with other models, and treat this as a limitation (Appendix B). The evaluated models were accessed through NVIDIA NIM and OpenRouter. All quantitative results are produced by the code and data in the public repository and can be regenerated from them. All references were checked against their sources.
