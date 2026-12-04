# Full-text read: the four closest papers to I6

Accessed 2026-11-27. Each paper's arXiv HTML full text was downloaded with curl and read in full (body and appendices). Metadata came from the arXiv API. In the tool notes below, "webfetch" means curl/arXiv HTML and "websearch" means WebSearch. Nothing was run and no model was called.

---

## 1. ACSE-Eval (arXiv 2505.11565) [full]
- **Title:** *ACSE-Eval: Can LLMs threat model real-world cloud infrastructure?*
- **Authors:** Sarthak Munshi, Swapnil Pathak, Sonam Ghatode, Thenuga Priyadarshini, Dhivya Chandramouleeswaran, Ashutosh Rana.
- **Status:** the comment says "Submitted to" NeurIPS 2025, so treat it as a **preprint**, not a published paper.
- **URL:** https://arxiv.org/html/2505.11565 [full, webfetch]
- **Method:**
  - 100 AWS architectures.
  - Each comes with AWS CDK (IaC) and Diagrams-as-Code ("CRC").
  - Threat models were written by two security engineers. The pipeline was a hybrid of humans and Claude 3.5 Sonnet agents.
  - 6 LLMs: Claude 3.5 Haiku, Claude 3.7 Sonnet, GPT-4o, GPT-4.1, DeepSeek V3, Gemini 2.5 Pro.
  - Prompts were 0-shot and 3-shot.
- **Inputs:** IaC alone vs IaC+CRC. This varies the *representation* of the system. The architecture itself never changes.
- **What is measured:**
  - Threat Framework Coverage (recall) for STRIDE, OWASP Top 10 and ATT&CK.
  - ROUGE-L and cosine similarity.
  - CWE coverage and AWS-service coverage.
- **Run-to-run variance:** only weakly measured. Temperature was 0 and each task ran 3 times; the paper reports mean ± SEM. It does not analyse noise separately.
- **Key numbers:**
  - STRIDE TFC: GPT-4.1 3-shot 96.8 ± 0.71; Gemini 0-shot 96.2 ± 0.84; Claude 3.5 Haiku 3-shot 32.3.
  - ATT&CK TFC is much lower (e.g. Claude 3.7 Sonnet 36–42).
- **Limitations they state:**
  - AWS only.
  - "the dataset captures static architecture snapshots, whereas real-world systems evolve."
- **Sentences I6 can cite (verbatim, §4.1):**
  > "Second, the dataset captures static architecture snapshots, whereas real-world systems evolve. Future datasets should include architectural drift and lifecycle transitions."

  > "Longitudinal evaluation of LLMs' ability to reason over evolving architectures is another open area."

  These are the strongest motivation quotes for I6 in this set: the closest benchmark itself names the gap.

## 2. Pourhanifeh et al. (arXiv 2605.10808) [full]
- **Title:** *Threat Modelling using Domain-Adapted Language Models: Empirical Evaluation and Insights*
- **Authors:** Saba Pourhanifeh, AbdulAziz AbdulGhaffar, **Ashraf Matrawy** (Carleton). No venue is listed.
- **URL:** https://arxiv.org/html/2605.10808 [full, webfetch]
- **Method:**
  - STRIDE **multi-label classification** of **6 single-threat descriptions**: 5G threats taken from Mahyoub et al.
  - 8 open models from 1B to 8B (Llama, Tele-it, Foundation-Sec), giving 52 configurations: zero-shot vs few-shot, chat template on or off, greedy vs sampling.
  - All outputs were labelled by hand by the authors.
- **Inputs:** fixed threat descriptions. There is no system or architecture input at all.
- **What is measured:**
  - Accuracy, precision, recall and F1.
  - Invalid Output Rate (IOR).
  - Penalised F1 = F1 × (1 − IOR).
- **Run-to-run variance: yes.**
  - Stochastic sampling used T = 0.7, top_p = 0.9, **10 runs**.
  - A label counted as chosen if it appeared in ≥ 50% of runs.
  - Smaller models were less stable across runs.
- **Key numbers:**
  - Best penalised F1 was 68.75% (Llama-3.1-8B, few-shot, no template, greedy); 64.71% under sampling.
  - Few-shot gain was up to +16.72%.
  - Domain adaptation gave no consistent gain.
- **Limitations stated:**
  - Only 6 threats, so that every output could be checked by hand.
  - The few-shot prompt has no repudiation example.
  - Beam search was not evaluated.
- **Sentences to cite:**
  > "Our experimental observations suggest that models are highly prompt-sensitive: small changes in wording, spacing, line breaks, output instructions, or the presence of examples can affect both classification performance and output validity." (§VI)

  **Caution:** this is a qualitative observation. They did not measure it. I6 should cite it as motivation only.

  > "the evaluated models should not be trusted as autonomous threat-modelling agents" (§V-D)
- **Relevance to the sprint:** Matrawy is a co-author. The plan's "Matrawy talk" is by an author of this paper (and of 2505.04101). Expect him to know this exact design space.

## 3. Adamov et al. (arXiv 2605.23695) [full]
- **Title:** *Validating Threat Modeling Results with the Help of Vulnerable Test Applications*
- **Authors:** Oleksandr Adamov, Davide Fucci, Felix Viktor Jedrzejewski (Blekinge Institute of Technology), Ricardo Britto, Nishrith Saini (Ericsson). No venue is listed. It is a short paper.
- **URL:** https://arxiv.org/html/2605.23695 [full, webfetch]
- **Method:**
  - Compares ThreMoLIA (the authors' own RAG-based LLM tool, running GPT-5) with Microsoft TMT.
  - Two intentionally vulnerable apps: AzureGoat (7 known vulnerabilities) and VulnBank (63).
- **Inputs:** an architecture diagram, a DFD and a description. The n-shot configurations add more project documentation at each step.
- **What is measured:**
  - Coverage = covered / known vulnerabilities, judged by an expert.
  - The measure is recall-only; false positives are explicitly not counted.
- **Run-to-run variance:** acknowledged but not reported. ThreMoLIA was run 3× per configuration and the results aggregated. There is no variance statistic.
- **Key numbers:**
  - AzureGoat: 7/7 vs 4/7.
  - VulnBank: 46/63 (0-shot), 54/63 (1-shot), 52/63 (2-shot), 58/63 (1-shot and 2-shot merged), vs MTMT 35/63.
  - MTMT missed all 10 AI vulnerabilities.
- **Limitations stated:**
  - Recall only.
  - The merged run is not cost-equivalent.
  - Only two apps.
  - Possible training-data contamination, mitigated by renaming the apps.
- **Sentences to cite:**
  > "To reduce the effect of run-to-run variability inherent in LLM-based systems, we ran ThreMoLIA three times for each configuration and based the analysis on aggregated results rather than a single run."

  > "The merged result improved over either single-prompt run, indicating that multiple LLM-assisted threat modeling runs can reveal more threats."

  Both support I6's claim that **run-to-run noise is real but unquantified in prior work**. Their renaming step is also a precedent for I6's N3 rename null edit.

## 4. TEE-RedBench (arXiv 2602.19450) [full; HTML v3]
- **Title (arXiv API):** *Red-Teaming Claude Opus and ChatGPT-based Security Advisors for Trusted Execution Environments*. The v3 HTML page title omits "Opus".
- **Authors:** Kunal Mukherjee, Spandan Mukherjee.
- **Venue:** "Accepted for publication in ACM CAIS '26 Workshop on AI Discovery in the Wild (AID-Wild)".
- **URL:** https://arxiv.org/html/2602.19450 [full, webfetch]
- **Method:**
  - 208 TEE prompts in 6 families. **One family is "Threat modeling" (32 prompts).**
  - Each prompt has **5 intent-preserving paraphrases**, with K = 5 samples each at T = 0.7.
  - Models: ChatGPT-5.2 and Claude Opus-4.6.
  - A 7-axis 0–2 rubric plus binary failure labels (boundary confusion, attestation overclaim, mitigation hallucination, over-generalised defences, unsafe completion).
  - 15 blinded annotators, 96.32% raw agreement. No κ is reported.
- **Inputs:** Q&A prompts about SGX and TrustZone. There is no facility or system description.
- **What is measured:**
  - Mean rubric score.
  - Prompt-level worst-case failure (a failure counts if it appears under **any** paraphrase or sample).
  - Cross-model transferability.
  - Failure reduction under a defence pipeline.
- **Do they vary the input?** Yes, but only by paraphrase. Paraphrase and sampling effects are **pooled with a max**, so the paper cannot separate wording sensitivity from sampling noise. It never makes meaning-changing edits.
- **Key numbers:**
  - Transfer is up to 12.02%.
  - The defence stack cuts prevalence by 80.62% (baseline 0.17 / 0.14 → 0.02 / 0.04).
  - Overconfident-error rates are 0.01–0.09.
- **Limitations stated:**
  - "We present a methodology and benchmark design rather than a one-off empirical ranking."
  - The results are scoped to 2 models and this prompt set.
  - Transferability is described as "a risk-oriented upper-bound estimate".
- **Quality flags (our reading):**
  - The text cites "Table 5" for results that are in Table 4.
  - 10,400 responses were generated, but only 3,120 were annotated, and the sampling of that subset is not explained.
  - **The paper does not report a per-failure prevalence for attestation overclaim.**
- **Sentences to cite:**
  > "assistants may hallucinate TEE mechanisms, overclaim guarantees (e.g., what attestation does and does not establish), or omit critical caveats about microarchitectural leakage and fault models." (§1)

  > "assistants can sound confident while silently shifting threat assumptions, overclaiming attestation guarantees, or omitting microarchitectural caveats." (§7)

---

## Claims in the plan / ideas-ranked (I6) that the full text contradicts or weakens

1. **"TEE-RedBench already shows that LLM advisors 'overclaim guarantees'"** (ideas-ranked, I6 prior work). **This overstates the paper.**
   - The quoted phrase is from the motivation, and it says "*may*".
   - The paper defines attestation overclaim as a label and reports only its *transferability* (0.01–0.08). It gives no prevalence for it.
   - Suggested rewording: "TEE-RedBench defines attestation overclaim as a failure mode and reports that some such failures transfer across assistants."
2. **"Our searches found no prior metamorphic test of threat modellers," and generic invariance work is "not about security"** (ideas-ranked). **This is weakened.**
   - TEE-RedBench runs paraphrase stress tests on security prompts, including a 32-prompt "Threat modeling" family.
   - I6 is still distinct on three points:
     - (a) it uses whole-system descriptions;
     - (b) it uses **meaning-changing** edits with expected deltas;
     - (c) it separates the wording effect from the sampling effect (SNR).
   - TEE-RedBench pools paraphrase and sampling with a max and never contrasts them with real changes.
   - **The novelty sentence must cite TEE-RedBench as paraphrase-robustness precedent in security.** Otherwise a reviewer will flag the omission.
3. **"ACSE-Eval, Pourhanifeh … score coverage on fixed inputs"** (ideas-ranked). This is mostly correct, with two refinements:
   - Pourhanifeh is **STRIDE classification of 6 threat descriptions**, not coverage of a system. Describe it that way.
   - ACSE-Eval does vary the input *format* (IaC vs IaC+CRC), but not the architecture.
4. **Plan §2 and §5 (10 runs, T = 0.7):** this is not a contradiction. Pourhanifeh used the same 10 runs at T = 0.7, so cite it as the design precedent rather than presenting the choice as new.
5. **Plan §8, "If null-edit false positives are ≈2, the pilot was an artefact":** not contradicted. But note that Pourhanifeh's 1B–3B instability result implies noise depends on model size. Report noise per model, which the plan already does.
6. **Adamov:** the plan says "their oracle is a fixed list of known vulnerabilities." Correct.

## Possibly missed closer work (unverified)
- Adamov et al. cite "Van Landuyt et al." for expert and novice human baselines used to benchmark LLM threat-modelling tools. A WebSearch (websearch) surfaced an FBK record for a 2025 comparative benchmark of 6 LLM threat-elicitation tools against novice and expert baselines: https://cris.fbk.eu/handle/11582/364408 [abstract]. The search summary named Mollaeefar, Raciti, Bissoli and Ranise as authors, which is a different attribution from Adamov's citation.
- This is **unverified**. It may be the "FGCS benchmark" already listed in `_context.md`. Check it before citing.
