# Novelty attack on I6 (hostile-reviewer pass)

Written 2026-11-27. Reading and critique only: no code, no model calls. All sources accessed 2026-11-27.
Tags: **[full]** = full text read; **[abstract]** = abstract or landing page only; **snippet** = search-result text only. Tool: websearch or webfetch. agent-reach was not used. Items marked "(sweep)" come from the three prior-work files in this folder. I re-checked only the items I name as mine.

## 1. The prosecution: "I6 is not novel"

A hostile judge would make four arguments.

**A. "Trivially implied": LLMs are already known to be sensitive to wording.**
- Sclar, Choi, Tsvetkov, Suhr, *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design*, ICLR 2024, arXiv 2310.11324. https://arxiv.org/abs/2310.11324 [abstract] (webfetch). Meaning-preserving format changes moved LLaMA-2-13B accuracy by up to 76 points (a peak, not a typical value).
- The metamorphic-testing frameworks METAL (2312.06056) and LLMORPH (2603.23611), and *Semantic Invariance in Agentic AI* (2603.13173), already turn paraphrase, reordering and renaming into standard test relations [abstract] (sweep).
- Pourhanifeh, AbdulGhaffar and Matrawy (2605.10808, §VI) already *state* that threat-modelling LLMs are "highly prompt-sensitive" (sweep, [full]). Matrawy gives the sprint talk.
- **The attack:** "Of course a paraphrase moves the output. Finding SNR ≈ 1 just applies Sclar et al. to a new prompt."

**B. "Already done in security": paraphrase stress tests of LLM threat modelling exist.**
- TEE-RedBench (Mukherjee & Mukherjee, 2602.19450, ACM CAIS '26 AID-Wild) (sweep, [full]):
  - It has a 32-prompt **"Threat modeling" family**.
  - Each prompt has **5 intent-preserving paraphrases**, with K=5 samples at T=0.7.
  - It reports worst-case failures across the paraphrases.
- This is the **single most damaging in-domain precedent**. It is security work, it explicitly covers threat modelling, and it uses paraphrase variants at the same temperature I6 uses.

**C. "Already done structurally": real edits contrasted with meaning-preserving edits.**
- TrapEval, *Do Fine-Tuned LLMs Understand Vulnerabilities? An Investigation into the Semantic Trap* (Huang, Sun, Zhang, Yang, Liu, Liu), arXiv 2601.22655 v3. https://arxiv.org/abs/2601.22655 [abstract] (webfetch, re-checked by me). It does three things:
  - pairs vulnerable code with its patch, a real security-relevant change;
  - applies semantics-preserving perturbations;
  - finds that models fail on the real pairs and are fragile to the perturbations.
- This is I6's two-family design, applied at code level.

**D. "Already proposed for threat modelling, and the H3 effect is known."**
- ThreMoLIA (Jedrzejewski, Fucci, Adamov, EASE 2025, 2504.18369) proposes deriving metamorphic relations for LLM threat modelling (sweep, [full]).
- *When AI Agrees Too Much* (2603.18740, ICSE 2027 accepted) shows that a "bug-free" framing suppresses findings in LLM code review (sweep, [abstract]). That is the FA2 phenomenon.
- Continuous or diff-based threat modelling is an active topic:
  - Ravindra, *Detecting Security Posture Drift … via Continuous Threat Modeling*, USENIX Security '26. https://www.usenix.org/conference/usenixsecurity26/presentation/ravindra [abstract] (websearch, then webfetch). The abstract does not say whether an LLM is used or how the approach is evaluated.
  - ThreatModeler NexusAI, a vendor product that "tracks architectural changes". https://helpnetsecurity.com/2026/10/20/threatmodeler-nexusai (snippet only, websearch). Unverified vendor claim.

**The prosecution's summary:** "The method is metamorphic testing (known). The phenomenon is prompt sensitivity (known). The domain twist, a data-centre description, is a change of input, not a contribution. The real-versus-null contrast exists in TrapEval. The false-assurance effect exists in 2603.18740. And the checklist in Condition A turns the task into 38-way scoring, which is close to Pourhanifeh-style classification."

## 2. Searches I ran myself (websearch, 2026-11-27)

I ran 7 targeted queries:
- architecture-change sensitivity in LLM threat models;
- counterfactual and invariance tests of LLM risk assessment;
- STRIDE repeatability with DFD modification;
- CVSS paraphrase sensitivity;
- minimal-pair or counterfactual architecture security benchmarks;
- incremental threat-model drift;
- paraphrased system descriptions.

**None returned a study that applies both (a) security-relevant architecture edits and (b) meaning-preserving edits to a system description given to an LLM threat modeller, and compares the two.**

Near misses I checked:

| Item | Tag / tool | Why it is not I6 |
|---|---|---|
| Huang, Poskitt, Shar, ASTRAL, 2604.05674 | [abstract], webfetch | Reconstructs cyber-physical architectures and quantifies risk. The abstract mentions no paraphrase or architecture-edit test and no repeated runs. The full text is unverified. |
| Zelenskiy & Sadovykh, ICTSS 2025, *Extracting Threats from System Descriptions with LLMs* | [abstract], webfetch | 24 fixed descriptions and 745 threats. No variation of the descriptions is stated. |
| Jafarikhah et al., 2512.06781 (CVSS from description text) | snippet, websearch | Blames ambiguous wording for errors but runs no paraphrase test. |
| Ravindra, USENIX Sec '26 | [abstract], webfetch | Tracks threat-model drift over time. The method and the LLM's role are unstated, and no noise floor is mentioned. **Unverified: watch it.** |

**Coverage caveat.** I did not search Google Scholar, IEEE Xplore or the ACM Digital Library, nor read non-English work or vendor white papers. Absence of evidence is weak here.

## 3. Fair verdict: **partially novel**

**What is not novel, and must not be claimed:**
- that LLMs are prompt- or wording-sensitive (Sclar; Pourhanifeh §VI);
- metamorphic testing of LLMs as a method (METAL, LLMORPH);
- *proposing* metamorphic relations for LLM threat modelling (ThreMoLIA);
- paraphrase robustness on security or threat-modelling prompts (TEE-RedBench);
- the real-versus-preserving contrast as a design idea (TrapEval, at code level);
- authority or false-assurance suppression as a phenomenon (2603.18740);
- the choice of T=0.7 with 10 runs (Pourhanifeh).

**What survives (as far as we found):**
1. **The ratio, not the sensitivity.** I6 measures wording sensitivity *relative to* architecture sensitivity on the same system, and it separates out sampling noise. No prior item scales paraphrase effects against meaning-changing edits that have pre-registered expected directions:
   - TEE-RedBench pools paraphrase and sampling with a max and has no real edits.
   - TrapEval works on code, with fine-tuned classifiers and no sampling floor.
2. **A decision-relevant use case that prior work names as open.** ACSE-Eval (2505.11565, [full], sweep) states that "the dataset captures static architecture snapshots, whereas real-world systems evolve". The SL5 re-assessment requirement (RA-3) makes this an operational question, not an academic one.
3. **Domain coverage.** The physical, hardware, insider and supply-chain vectors (RAND's 38) against a frontier-AI weight enclave. Every LLM threat-modelling benchmark found covers software, cloud or 5G.
4. **The artefact.** A pre-registered, released regression suite of edits paired with expected deltas, scored without an LLM judge.

**The strongest counter-argument, which the paper must answer head-on:**
> "If SNR ≈ 1, you have rediscovered prompt sensitivity. If SNR ≥ 2, you have shown that models read the input. Either way, nothing new."

**The answer:**
- Neither outcome follows from Sclar-type results, because those never measure sensitivity *to meaning*.
- The decision rule (§3, H1) yields a number a practitioner can act on: "Is an LLM re-assessment after this kind of change distinguishable from re-running it on a reworded document?"
- H2 (directional recall) is the part no prior work touches: whether the *right* vectors move in the *right* direction.

**Weak points a judge will still press:**
- There is **one notional base** system (n=1 architecture).
- The edits and the delta table are team-built, so the **ground truth is self-made**.
- Condition A primes the models with the checklist.
- **The physical-domain claim is only as strong as the subset of edits in categories 6–9.** If H4 shows no difference, the "domain" novelty weakens to "a new input".

## 4. Contribution statement (use this framing to survive)

> Prior work shows that LLMs are sensitive to prompt wording (Sclar et al., 2024), proposes metamorphic relations for LLM threat modelling without running them (ThreMoLIA, 2025), and stress-tests security assistants with paraphrases (TEE-RedBench, 2026). But no study we found asks the question that matters when an LLM is used to *re-assess* a changing system: does its threat model move more for a real architecture change than for a rewording? We contribute (i) a pre-registered metamorphic test that pairs 10 security-relevant edits, each with a human-annotated expected direction per RAND vector (Cohen's κ reported), with 5 meaning-preserving edits that set a per-model noise floor; (ii) a signal-to-noise measure and a null-edit false-positive count that separate wording sensitivity from sampling noise, plus directional recall for the real edits; (iii) the first such test on a frontier-AI weight-enclave design scored against RAND's 38 attack vectors, including physical, insider, hardware and supply-chain vectors absent from existing LLM threat-modelling benchmarks; and (iv) a released, judge-free regression suite. We extend the false-assurance results from code review (2603.18740) to architecture risk assessment. We do not claim that LLM wording sensitivity, or metamorphic testing, is new.

**Framing rules:**
- Say "first *we found*", never "first".
- Cite TEE-RedBench, TrapEval, ThreMoLIA, Sclar and Pourhanifeh in related work, **by name, in the novelty paragraph**, not buried later.
- Present FA2 as an extension, not a discovery.
- Present SNR ≥ 2 as an equally publishable outcome (validation plus a suite), so the novelty never depends on the sign of the result.

## 5. Questions to close the remaining uncertainty

1. **To Matrawy (talk Q&A):** "Your 2605.10808 paper notes that threat-modelling LLMs are highly prompt-sensitive. Has your group, or anyone you know of, measured that sensitivity against changes to the *system being modelled*? That means real architecture edits versus rewording, with a run-to-run noise floor. Is there unpublished or in-review work we should cite?"
2. **To the SL5 organisers and judges (Discord):** "Is anyone at SL5, RAND or a frontier lab already using or evaluating LLMs to redo RA-3 risk assessments after an architecture change? Is there an internal or public evaluation of whether those re-assessments track the change? We want to avoid duplicating it and to cite it correctly."
3. **To the Discord in general (or by email to the ThreMoLIA and Adamov group at Blekinge Institute of Technology and Ericsson):** "Has anyone published results on the metamorphic relations ThreMoLIA proposed, or on paired architecture edits in a threat-modelling benchmark? For example, ACSE-Eval-style scenarios with 'architectural drift'. Also, the USENIX Sec '26 posture-drift talk (Ravindra): does it use LLMs, and does it evaluate the stability of the diffs?"

## Sources added by this pass (all accessed 2026-11-27)
- https://arxiv.org/abs/2310.11324 [abstract] (webfetch)
- https://arxiv.org/abs/2601.22655 [abstract] (webfetch)
- https://arxiv.org/abs/2604.05674 [abstract] (webfetch)
- https://www.usenix.org/conference/usenixsecurity26/presentation/ravindra [abstract] (webfetch)
- https://conf.researchr.org/details/ictss-2025/ictss-2025-general-track/10/Extracting-Threats-from-System-Descriptions-with-LLMs-Comparing-One-and-Two-Agents- [abstract] (webfetch)
- https://arxiv.org/abs/2512.06781 (snippet, websearch)
- https://helpnetsecurity.com/2026/10/20/threatmodeler-nexusai (snippet, websearch; vendor claim, unverified)
