# Prior work: prompt sensitivity versus meaning-changing edits (for I6)

Research only. Written 2026-11-27; every source was accessed 2026-11-27. Tags: **[full]** means read in full; **[abstract]** means only the arXiv abstract page or a search summary was read. **No paper below was read in full.** Numbers are taken from the abstracts. Check the full text before citing any number in the paper.

## Answer to the key question
**Has anyone compared wording-induced variation with variation from real, meaning-changing edits on one scale?**
- **Conceptually, yes, and it is old.** CheckList (2020) defines *invariance* (INV) tests and *directional expectation* (DIR) tests. Contrast Sets (2020) are exactly "small, meaningful, label-changing edits". Together they are the INV/DIR idea I6 uses.
- **As a single ratio, I found nothing.** I did not find a paper that reports the ratio of (movement under real edits) to (movement under null edits) on a shared distance. Searching for "signal-to-noise", "semantic-preserving vs semantic-altering" and the clinical-vignette equivalents found only papers that test one side, or both sides without a common effect-size comparison in the abstract.
- **The nearest domain analogues are clinical audits.**
  - Panda et al. 2026 use 15 relevant and up to 50 irrelevant features, with 4 prompt reframings.
  - DeVisE and MedPerturb also perturb patient vignettes.
  - The PRM robustness work (Tiwari et al. 2026) tests style edits against logic corruptions.
- **Threat modelling.** In the STRIDE/LLM work I found (2505.04101, 2605.10808), none varies the wording of the system description while holding the architecture fixed. 2605.10808 studies repeated-sampling variability only.

This conclusion is a **search result, not proof of absence.** It rests on 6 searches and about 15 abstracts.

## Most relevant papers (14)

| # | Citation | URL | Read | Finding (from the abstract) | How I6 differs |
|---|---|---|---|---|---|
| 1 | Sclar, Choi, Tsvetkov, Suhr. *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design* (FormatSpread). ICLR 2024; arXiv 2310.11324 | https://arxiv.org/abs/2310.11324 | [abstract], webfetch | **Verified it exists.** Format-only changes shift few-shot accuracy by up to 76 points (LLaMA-2-13B). Larger models, more shots and instruction tuning do not remove this. | Measures noise only, on accuracy. There is no meaning-changing arm, and the domain is not security. |
| 2 | Ribeiro, Wu, Guestrin, Singh. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList*. ACL 2020; arXiv 2005.04118 | https://arxiv.org/abs/2005.04118 | [abstract], webfetch. The MFT/INV/DIR names were confirmed only through a websearch summary. | A task-agnostic behavioural-testing matrix. Practitioners using it found about 3× more bugs. | **The conceptual ancestor of I6.** I6 adds three things: a ratio of directional movement to invariance movement, generative threat-model prioritisation, and pre-registered expected deltas from domain experts. |
| 3 | Gardner et al. (26 authors). *Evaluating Models' Local Decision Boundaries via Contrast Sets*. arXiv 2004.02709 (2020) | https://arxiv.org/abs/2004.02709 | [abstract], webfetch | Small, meaningful, label-changing edits made by hand. Models drop by up to 25% on them. | Uses classification labels. I6 uses a 38-dimensional priority profile, and every real edit is paired with null controls. |
| 4 | Mizrahi, Kaplan, Malkin, Dror, Shahaf, Stanovsky. *State of What Art? A Call for Multi-Prompt LLM Evaluation*. TACL; arXiv 2401.00595 | https://arxiv.org/abs/2401.00595 | [abstract], webfetch | 6.5M instances, 20 LLMs, 39 tasks. Results from a single prompt are brittle, so evaluation should use many prompts. | Treats paraphrase as nuisance to average out. I6 treats it as the denominator of a decision-relevance test. |
| 5 | Romanou et al. *Brittlebench: Quantifying LLM Robustness via Prompt Sensitivity*. arXiv 2603.13285; journal-ref says NeurIPS 2026 | https://arxiv.org/abs/2603.13285 | [abstract], webfetch | Meaning-preserving perturbations cut accuracy by up to 12% and change model rankings in 63% of cases. They explain up to half of a model's performance variance. | Splits variance into **item difficulty** and prompt sensitivity, a "signal vs noise" split that is close to I6's. But its signal is difficulty across items, not deliberate meaning-changing edits to one input. |
| 6 | Messing. *Hidden Measurement Error in LLM Pipelines Distorts Annotation, Evaluation, and Benchmarking*. arXiv 2604.11581; comments say NeurIPS 2026 | https://arxiv.org/abs/2604.11581 | [abstract], webfetch | "Total evaluation error" includes prompt phrasing and judge choice. Naive standard errors are 53–70% too small. | Variance components for an evaluation pipeline, not for a model's sensitivity to the input. It is still the best citation for why I6 must vary prompt wording before calling a difference real. |
| 7 | Hua, Tang, Gu, Gu, Wong, Qin. *Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs*. EMNLP 2025; arXiv 2509.01790 | https://arxiv.org/abs/2509.01790 | [abstract], webfetch | Much reported prompt sensitivity comes from the scoring method (log-likelihood or strict matching). With an LLM judge, variance across prompts drops. | **A methodological threat** (see below). If I6 finds high wording sensitivity, reviewers may call it an artefact of the instrument. |
| 8 | Pezeshkpour, Hruschka. *Large Language Models Sensitivity to The Order of Options in Multiple-Choice Questions*. arXiv 2308.11483 | https://arxiv.org/abs/2308.11483 | [abstract], webfetch | Reordering the options changes performance by about 13–75%. They attribute this to position bias when the model is uncertain between its top choices. | Directly predicts that **N5 (reversed checklist)** will move scores. That makes N5 a known effect, not a finding. |
| 9 | Zheng, Zhou, Meng, Zhou, Huang. *Large Language Models Are Not Robust Multiple Choice Selectors*. ICLR 2024; arXiv 2309.03882 | https://arxiv.org/abs/2309.03882 | [abstract], webfetch | "Selection bias" toward particular option IDs across 20 LLMs, traced to token priors. They propose PriDe for debiasing. | Same point as #8. Order effects are established, so I6 should report N5 separately from content nulls. |
| 10 | Wang et al. *Large Language Models are not Fair Evaluators*. arXiv 2305.17926 (venue not verified) | https://arxiv.org/abs/2305.17926 | [abstract], webfetch | Swapping the order of the candidates flips a GPT-4/ChatGPT judge. Under ChatGPT as judge, Vicuna-13B "beats" ChatGPT on 66 of 80 queries. | Judge position bias. I6 removes the judge from Condition A, which pre-empts this. Cite it as the reason. |
| 11 | Doddapaneni, Khan, Verma, Khapra. *Finding Blind Spots in Evaluator LLMs with Interpretable Checklists* (FBI). EMNLP 2024; arXiv 2406.13439 | https://arxiv.org/abs/2406.13439 | [abstract], webfetch | 2,400 targeted quality-degrading perturbations. Evaluator LLMs miss the drop in more than 50% of cases. | The closest "real edit should move the score" design, but with directional edits only and no null-edit baseline, and it covers text quality, not architecture. |
| 12 | Ullah, Han, Pujar, Pearce, Coskun, Stringhini. *LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?)*. IEEE S&P 2024; arXiv 2312.12575 | https://arxiv.org/abs/2312.12575 | [abstract], webfetch | Renaming identifiers or adding library calls changes vulnerability verdicts: 26% wrong for PaLM 2 and 17% for GPT-4. | The closest **security** analogue, at code level. The abstract does not say whether a patched (meaning-changing) arm is compared on the same scale; this is unverified. I6 works at the architecture level, not the code level. |
| 13 | Panda, Bose, Joshi. *Reliability Auditing for Downstream LLM Tasks in Psychiatry: LLM-Generated Hospitalization Risk Scores*. arXiv 2604.22063 (2026) | https://arxiv.org/abs/2604.22063 | [abstract], webfetch | 50 synthetic profiles, 15 relevant and up to 50 irrelevant features, 4 prompt reframings. Irrelevant features raised predicted risk significantly. | **The structurally closest design** found: relevant against irrelevant inputs, plus wording. Whether it reports a common-scale ratio is unverified from the abstract. It covers clinical risk, not threat models. |
| 14 | Tiwari et al. *Reward Under Attack: Analyzing the Robustness and Hackability of Process Reward Models*. arXiv 2603.06621 (2026) | https://arxiv.org/abs/2603.06621 | [abstract], webfetch | PRMs are nearly invariant to style changes (reward change below 0.1) but inconsistent at detecting logical corruption. They call PRMs "fluency detectors". | Has both arms (style versus meaning) for reward models. The opposite failure mode from I6's hypothesis. |

**Also seen, not verified beyond search snippets (websearch):**
- de Zarzà et al., *Semantic Invariance in Agentic AI*, arXiv 2603.13173 ([abstract], webfetch). Only meaning-preserving transformations; Qwen3-30B-A3B was the most stable at 79.6% invariant responses.
- DeVisE, arXiv 2506.15339, and MedPerturb, arXiv 2506.17163. Clinical vignette perturbations; I saw search snippets only, so they are unverified.
- Heineman et al., *Signal and Noise*, arXiv 2508.13144 ([abstract], webfetch). Uses "signal" and "noise" for benchmark reliability across training checkpoints. This is a **name collision, not a competitor**; define I6's SNR explicitly to avoid confusion.

## Threats to I6 from this literature

1. **Novelty threat (strongest).** A reviewer can say: "This is CheckList INV + DIR (or contrast sets plus paraphrase invariance) applied to a new domain."
   - The INV/DIR framework and the finding that "LLMs are wording-sensitive" are both well established (#1, #2, #4, #5).
   - The clinical audits (#13, DeVisE, MedPerturb) already test relevant against irrelevant input changes in a high-stakes advisory task.
   - So I6 cannot claim to discover wording sensitivity, or to invent the method.
2. **Measurement-artefact threat (#7).**
   - High measured sensitivity can come from the scoring instrument.
   - I6's 0–3 scores at temperature 0.7 are an instrument too.
3. **Known-effect threat for N5 (#8, #9).**
   - Order sensitivity is already documented.
   - If N5 dominates the noise floor, critics will say the SNR is driven by a known position bias.
4. **A statistical threat implied by #5 and #6 (my inference, not from a paper).**
   - The distance d(base, X) between two *noisy* mean profiles is biased upward by sampling noise in both cells.
   - This pushes every SNR toward 1 when edits are small.
   - I6 should add a **base-versus-base split-half control** (two independent sets of base runs) as the floor. It could report noise-corrected distances, or else present the null-edit excess over that floor.
   - Without this, "SNR ≈ 1" could just mean "sampling noise dominates both".

## How the paper should position itself
- **Concede the lineage in the first paragraph of related work.**
  - Cite CheckList (INV/DIR), contrast sets, FormatSpread and multi-prompt evaluation.
  - Present I6 as metamorphic testing.
- **Claim three specific contributions:**
  1. **One decision-relevant ratio.** It compares wording-induced movement with architecture-induced movement on the *same* 38-vector profile and distance. As far as this search found, no prior work reports this.
  2. **Pre-registered, expert-annotated directional expectations, with κ,** for security architecture changes. CheckList DIR tests and FBI perturbations are not pre-registered against an external threat taxonomy (RAND).
  3. **The application.**
     - SL5 RA-3 re-assessment is exactly the place where "does the output track real change?" matters.
     - No LLM threat-modelling evaluation found here varies the system description under fixed architecture.
- **Answer the artefact threat explicitly.**
  - Report the base-versus-base floor.
  - Report the temperature-0 check.
  - Report the false-positive count for null edits.
  - Analyse N5 (order) separately from N1–N4 (content).
  - Cite #7 to show the team anticipated the objection.
- **Avoid the "SNR" collision.** Define the metric formally, and consider calling it a "sensitivity ratio" or "edit-to-null ratio".
