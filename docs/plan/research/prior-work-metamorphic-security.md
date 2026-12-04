# Prior work: metamorphic and invariance testing of LLMs in security tasks

Written 2026-11-27, for the I6 plan (`docs/plan/i6-final.md`). Every source was accessed on 2026-11-27.

**Tags.**
- **[full]** means the whole HTML page was read through WebFetch. WebFetch passes the page through a summariser, so the exact wording should still be checked before quoting.
- **[abstract]** means only the arXiv abstract page was read.
- Tool names: **websearch** and **webfetch**. agent-reach was not used.

Numbers are copied from abstracts or from the paper pages and have not been checked against the PDFs.

## 1. Re-check of the items the plan cites

All five arXiv IDs exist, and their titles and topics match how the plan uses them.

| ID | Verified title, authors and venue | Status |
|---|---|---|
| 2312.06056 | *METAL: Metamorphic Testing Framework for Analyzing Large-Language Model Qualities*. Hyun, Guo, Babar. arXiv comment says ICST 2024. | Verified [abstract] (webfetch) |
| 2603.23611 | *LLMORPH: Automated Metamorphic Testing of Large Language Models*. Cho, Ruberto, Terragni. The page lists ASE 2025 (DOI 10.1109/ASE63991.2025.00385), but it was posted on arXiv in Mar 2026. **Cite it as ASE 2025.** | Verified [abstract] (webfetch) |
| 2603.13173 | *Semantic Invariance in Agentic AI*. de Zarzà, de Curtò, Cabot, Manzoni, Calafate. AMSTA 2026. This is general scientific reasoning, **not security**. | Verified [abstract] (webfetch) |
| 2607.12089 | *Cross-Cutting Security Analysis of LLM-Generated Code via Metamorphic Testing and Association Rule Mining*. Peng, Wang, Zhu. IEEE IRI (accepted). It tests generated *code*, not risk assessment, and uses an LLM judge. | Verified [abstract] (webfetch) |
| 2602.19450 | *Red-Teaming Claude Opus and ChatGPT-based Security Advisors for Trusted Execution Environments* (TEE-RedBench). Mukherjee and Mukherjee. ACM CAIS '26 AID-Wild workshop. This is about overclaiming and correctness; it is **not metamorphic**. | Verified [abstract] (webfetch) |

None of the five tests LLM threat models under input edits. The plan's related-work section should say that METAL, LLMORPH and 2603.13173 are *method* precedents from outside security, and that 2607.12089 is metamorphic testing in security but applied to generated code.

## 2. The most relevant prior work (13 items)

Items 1 to 3 are the ones that most threaten the plan's novelty claims. The rest follow in rough order of closeness.

**1. Jedrzejewski, Fucci, Adamov. *ThreMoLIA: Threat Modeling of LLM-Integrated Applications*. EASE 2025, arXiv 2504.18369.** [full] https://arxiv.org/html/2504.18369 (websearch, then webfetch)
- **Finding.** The paper proposes a quality-assurance step for LLM threat modelling that would "validate metamorphic relationships". It says the threat-model quality metrics needed "to derive metamorphic relationships specific to the task of threat modeling" do not exist yet.
- **Status of that idea.** It is proposed only. The paper defines no relations, reports no results, and suggests no architecture edits.
- **How I6 differs.** I6 actually builds and runs such relations, in two families: real architecture edits versus meaning-preserving edits. **This paper must be cited.** I6 cannot claim to be the first to *propose* metamorphic testing for LLM threat modelling. It can claim to be the first to *run* it (as far as we found).

**2. Huang, Sun, Zhang, Yang, Liu, Liu. *Do Fine-Tuned LLMs Understand Vulnerabilities? An Investigation into the Semantic Trap* (TrapEval). arXiv 2601.22655.** [abstract] https://arxiv.org/abs/2601.22655 (websearch, then webfetch)
- **Finding.** Vulnerable code is paired with its patched version (a real, security-relevant change) and also given semantics-preserving perturbations. Fine-tuned models perform well on unrelated pairs, but produce many false positives on vulnerable/patched pairs and break down under the perturbations.
- **How I6 differs.** This is the closest *structural* precedent: real edits versus meaning-preserving edits. But it works on code-level vulnerability detection with fine-tuned classifiers. I6 works on system-level risk prioritisation from prose descriptions, and summarises both edit types in one signal-to-noise ratio (SNR). Cite it as the code-level analogue.

**3. Alexopoulos, Alexopoulos, Spinellis, Mitropoulos. *When AI Agrees Too Much: Manipulating Automated Code Review via Bias Injection*. ICSE 2027 (accepted), arXiv 2603.18740.** [abstract] https://arxiv.org/abs/2603.18740 (websearch, then webfetch)
- **Finding.** The study reports a systematic framing effect across 6 LLMs and 5 framing conditions. In the excerpt that websearch returned, describing a change as "bug-free" cut detection by 16–93%, and it mostly added false negatives. An attack refined with LLM help hid 32 of 33 CVEs from Claude Code and CodeRabbit. A plain template attack sometimes backfired.
- **How I6 differs.** This is direct precedent for **H3/FA2**: a reassuring claim suppresses findings. I6 moves the test from code review to architecture risk assessment, and the claim from "bug-free" to "certified SL5-compliant". **Present FA2 as an extension of this result, not as a new phenomenon.** The finding that template attacks can backfire is also a real risk for FA2's predicted "broad drop".

**4. Pourhanifeh, AbdulGhaffar, Matrawy. *Threat Modelling using Domain-Adapted Language Models*. arXiv 2605.10808.** [abstract] https://arxiv.org/abs/2605.10808 (websearch, then webfetch)
- **Finding.** 52 configurations and 8 models were tested on STRIDE classification for 5G. Decoding strategy "significantly affect[s] model behavior and output validity". The websearch summary also mentions prompt sensitivity.
- **How I6 differs.** That study varies the decoding and prompting *settings*, not the *system description*. It also classifies threats rather than prioritising them. Matrawy is giving the hackathon talk. Expect the audience to know this work.

**5. Mezzi, Massacci, Tuma. *Large Language Models Are Unreliable for Cyber Threat Intelligence*. arXiv 2503.23175 (v4).** [abstract] https://arxiv.org/abs/2503.23175 (websearch, then webfetch)
- **Finding.** Three LLMs were tested on 350 CTI reports. They underperform on full-length reports and are "inconsistent and overconfident". The consistency metric could not be seen in the abstract.
- **How I6 differs.** Mezzi et al. measure consistency on repeated queries about a *fixed* input. I6 adds controlled input edits, with a ground-truth direction for each.

**6. Authors not captured. *From Requirements to Attack Trees: Grounded LLM Agents for Design-Time Security Review*. arXiv 2610.03820.** [full] https://arxiv.org/html/2610.03820 (websearch, then webfetch)
- **Finding.** The paper shows an original and a revised architecture, but the revised one is "only treated as a structured recommendation for human security review". The pipeline is **not re-run** on it. The experiment uses 3 runs per configuration, ablations change pipeline components only, and there are no paraphrase or null edits.
- **How I6 differs.** I6 tests the exact thing this paper leaves untested: whether the output changes correctly after a design change.
- **Missing details.** Authors and venue were not captured. Check them before citing.

**7. Pi, Lee, Lee, Kim. *GARAGE: Characterizing the Automation Boundary in LLM-based Attack Graph Generation*. arXiv 2607.18108.** [abstract] https://arxiv.org/abs/2607.18108 (websearch, then webfetch)
- **Finding.** Attack graphs are generated with retrieval-augmented generation (RAG) for vehicle threat and risk assessment (TARA), using 320 leave-one-out runs on unseen architectures. A websearch snippet said there were 10 repeats with a coefficient of variation of about 33% for proprietary models and about 50% for open-weight models. That figure is **unverified**: the abstract does not show it.
- **How I6 differs.** GARAGE tests generalisation to new architectures, not paired minimal edits with expected deltas, and it has no null edits.

**8. Pinto, Labaki, Miani. *Evaluating the Reliability of Multiple LLMs in Risk Assessment: A CIS Controls Based Approach*. arXiv 2605.05424 (under review).** [abstract] https://arxiv.org/abs/2605.05424 (websearch, then webfetch)
- **Finding.** Five LLMs were compared with 50 human experts on risk scenarios, and the LLMs "consistently underestimated" risk. A websearch snippet gave means of 1.94 versus 3.60; that figure is unverified.
- **How I6 differs.** That study measures accuracy against experts, with no edits. Its underestimation finding gives some support to I6's prediction for FA2, the compliance claim.

**9. Peng, Wang, Zhu. 2607.12089** (see §1). [abstract]
- **Finding.** 68.8% of 3,700 generated code snippets violated at least one security metamorphic relation.
- **How I6 differs.** It tests code *generation* and relies on an LLM judge. I6 tests *assessment* and uses no judge.

**10. Mukherjee and Mukherjee, TEE-RedBench. 2602.19450** (see §1). [abstract]
- **Finding.** Assistants overclaim TEE guarantees. A pipeline with retrieval and verification reduced failures by 80.62% (self-reported).
- **How I6 differs.** I6 *measures* overclaiming as a shift in the threat profile (FA1) and tests vendor text in the context (FA1+V). This works like the retrieval-grounding fix in that paper. So I6's prediction that the drop shrinks with FA1+V is consistent with it.

**11. Cho, Ruberto, Terragni. LLMORPH. 2603.23611** (see §1). [abstract]
- **Finding.** 36 metamorphic relations, 4 NLP benchmarks and more than 561k test executions.
- **How I6 differs.** I6 takes the method and adds *signal-carrying* edits with expected directions, not only invariance relations.

**12. Hyun, Guo, Babar. METAL. 2312.06056** (see §1). [abstract]
- **How I6 differs.** METAL generates relations from templates for general NLP tasks. I6 hand-builds relations for one security domain and pre-registers them.

**13. de Zarzà et al. *Semantic Invariance in Agentic AI*. 2603.13173** (see §1). [abstract]
- **Finding.** 8 meaning-preserving transformations were applied to 19 reasoning problems across 7 models. Larger models were not more invariant.
- **How I6 differs.** Its "null edit" design is close to I6's N1–N4, but it has no meaning-changing edits and is not about security.

**Searched for but not found** (websearch, 2026-11-27):
- Metamorphic tests of LLMs for infrastructure-as-code or Kubernetes configuration review.
- Rewording sensitivity of LLM CVSS scoring. The closest is 2512.06781, which gives accuracy only. This paper was not opened.
- Run-to-run consistency of LLM-generated attack *trees*.

## 3. What this means for the plan

- **Novelty claim, to be reworded.** Say: "the first empirical metamorphic test of LLM threat models that pairs architecture edits with meaning-preserving edits". **Do not** say "first to propose metamorphic testing for threat modelling", because ThreMoLIA proposed it in 2025.
- **H3/FA2 is not novel as a phenomenon.** Framing and authority suppression of security findings is shown for code review (2603.18740). What is new in I6 is that it is tested at the architecture level, and that the measurement controls against null edits. The paper's discussion should allow for the possibility that FA2 backfires and raises scores.
- **Related work must cite** 2504.18369, 2601.22655, 2603.18740 and 2610.03820 in addition to the plan's current list. The first three are not in the plan's "closest four".
- **Supporting positioning.** 2610.03820 states that re-running on the revised architecture is outside its scope. That gives I6 a clean sentence of motivation.

## 4. Verdict: has the exact I6 test been done?

**Not found. Adjacent fields have done parts of it.**

- No source we found runs LLM threat models or risk assessments on a system description under (a) security-relevant architecture edits and (b) meaning-preserving edits, and compares the two.
- **The idea has been proposed** but not run: ThreMoLIA, 2504.18369 [full].
- **The real-versus-preserving design has been run** for code vulnerability detection: TrapEval, 2601.22655 [abstract].
- **The false-assurance half has been run** for code review: 2603.18740 [abstract].
- **The closest threat-modelling system** shows a revised architecture but explicitly does not re-run its pipeline on it: 2610.03820 [full].

**Caveats.**
- Searches covered websearch and arXiv only. Google Scholar, IEEE Xplore and ACM Digital Library were not searched directly, and workshop papers or non-English papers may have been missed.
- Asking in the hackathon Discord, as the plan's human-checks list already suggests, is still worthwhile.
