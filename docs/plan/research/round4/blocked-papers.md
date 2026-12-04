# Blocked papers: identification and overlap check (round 4)

Accessed 2026-12-04. Both items are now **identified**. Neither full text was read end to end, because the publisher HTML and PDF still return HTTP 403 to every fetch route available. Status: **[abstract + method snippets]**, not [full].

## Routes tried

| Route | Preprint (item 1) | Electronics 3624 (item 2) |
|---|---|---|
| `agent-reach web search` (exa backend) | Identified the paper. Returned the abstract and several method paragraphs | Returned the abstract plus §3.2 dataset and decoding paragraphs (snippets) |
| `agent-reach read` publisher page | preprints.org manuscript page: CRAWL_HTTP_403. DOI link: backend paused (UPSTREAM_BROKEN); not retried, per rate rules | HTML and `/pdf`: worked, but exa cut both off at about 20 KB (abstract, §1, part of §2 only) |
| WebFetch publisher HTML/PDF | 403 | `/htm` and `/pdf` both 403 |
| WebFetch Crossref API | Metadata OK | Metadata OK |
| WebFetch Semantic Scholar search | Not tried (403 on item 2) | 403 |
| WebSearch | Not needed | Found only aggregator copies (synapsesocial), abstract-level |
| curl PDF download | Not attempted | Blocked by the session permission classifier; not worked around |

No arXiv mirror or author page was found for either paper.

## Item 1: preprints.org, Feb 2026

- **Paper:** Herrera J., Martínez R., Fernández M. "Robustness of Security-Oriented LLMs under Prompt Noise and Perturbation Attacks." *Preprints* (not peer reviewed), posted 2026-02-02. DOI 10.20944/preprints202602.0010.v1, CC BY 4.0. Crossref lists no affiliations.
- **Method (from the abstract and exa snippets):**
  - 6,500 vulnerability-analysis tasks on code and configuration files.
  - 5 noise types: character typos, swapped tokens, reordered segments, extra unrelated text and distracting contextual hints. Each is applied at 9 intensity levels.
  - Outcome: detection accuracy against a known answer. Reported drops are 18–27% under moderate syntactic noise and 32% under semantic distractions.
  - Proposes a prompt-cleaning layer that cuts the degradation by up to 63%.
  - "Noise was applied only after the original prompt produced a stable answer" (snippet). This is a stability pre-filter, not a measured noise floor.
- **Measures wording sensitivity?** Partly. It uses mostly *corrupting* noise (typos, distractors) rather than clean paraphrase.
- **Meaning-changing edits?** None seen in the abstract or snippets.
- **Run-to-run noise floor or A/A control?** None seen. The models used and the statistics were not visible.
- **Quality note:** the visible text is thin. It has no named models, no affiliations, and round-number claims. Cite it as a minor precedent only, if at all.
- **How I6 differs:**
  - I6 uses clean meaning-preserving edits, not corruption.
  - It pairs them with 10 meaning-changing architecture edits that have pre-registered expected directions.
  - It calibrates against an A/A sampling-noise floor with permutation tests.
  - The target is a system or facility description scored over 38 RAND vectors, not code-level vulnerability detection.

## Item 2: *Electronics* 2025, 14(18):3624

- **Paper:** Iyenghar P. (Innotec GmbH, TÜV Austria Group). "Empirical Evaluation of Reasoning LLMs in Machinery Functional Safety Risk Assessment and the Limits of Anthropomorphized Reasoning." *Electronics* 14(18):3624, published 2025-09-12. DOI 10.3390/electronics14183624. Peer reviewed (MDPI).
- **Method:**
  - Task: estimate the Required Performance Level (PLr; ISO 13849-1 / ISO 12100) of a hazard scenario. This is a single-label classification against gold labels.
  - Models (6): Claude-opus, o3-mini, o4-mini, GPT-5-mini, Gemini-2.5-flash and DeepSeek-Reasoner.
  - 6 prompting strategies: zero-shot, chain-of-thought (CoT), rule-based, retrieval-augmented generation (RAG) and combinations.
  - Datasets (§3.2 snippet), N = 100 each:
    - Variant 1: canonical ISO-style scenarios.
    - Variant 2: engineer-authored scenarios "using the same schema and gold labels as Variant 1", with deliberate lexical shift that avoids the literal ISO tokens for severity (S), frequency (F) and possibility of avoidance (P).
  - Decoding: temperature 0, "r = 5 independent runs per condition with identical inputs", with metrics "averaged across runs" (snippet).
- **Measures wording sensitivity?** Yes, at the dataset level. It compares accuracy between Variant 1 and Variant 2. Rule-grounded prompts restore reliability under lexical variability; CoT and CoT+RAG add volatility and overprediction ("P-inflation", "F-drift").
- **Meaning-changing edits?** No paired content edits were seen. Different scenarios carry different labels, but no scenario is edited to change S, F or P while the rest is held fixed.
- **Noise floor?** It runs 5 repeats but averages them. Nothing visible uses run-to-run variance as a floor against which wording effects are judged. Not confirmed, because §4 was not read.
- **How I6 differs:**
  - I6 asks whether *changes* in a 38-vector risk profile track real architecture edits more than rewording does. Iyenghar asks whether single-label accuracy holds up under phrasing shift.
  - I6 has paired, directional ground truth per edit, a sampling-noise floor and permutation tests.
- **Relevance to the plan's safety-analysis sentence:** it is a functional-safety precedent for *wording-only* robustness. It supports, and does not contradict, the claim that we found no hazard-analysis study contrasting real system edits with meaning-preserving ones.

## Residual risk

The unread parts are item 1's results and item 2's §4. They could in principle contain a meaning-changing contrast, but both abstracts and method sections describe only wording or noise perturbation. The risk is low.

## Impact on I6

**MINOR WORDING CHANGE**

1. In §0 "Novelty status (v4)", remove both items from the unresolved list. Replace "five items are still unresolved … the preprints.org Feb 2026 … (HTTP 403), *Electronics* 14(18):3624 (HTTP 403), …" with "three items are still unresolved: the TrapEval full text, Ravindra's USENIX Sec '26 talk and SL5 Project MoAT. The preprints.org paper (Herrera et al., 2026) and *Electronics* 14(18):3624 (Iyenghar, 2025) were identified from their abstracts and method sections: both test wording or noise robustness only, with no meaning-changing edits and no noise floor."
2. In the framing rules and related work, add to the wording-sensitivity precedents: "LLM security analysis degrades under prompt noise (Herrera et al., 2026, preprint), and functional-safety risk classification degrades under lexical shift (Iyenghar, 2025)." Add Iyenghar to the list of partial safety-analysis precedents next to Meta-STPA, Qi et al. and Diemert & Weber.
3. Both papers are cited as [abstract]. Do not quote their results beyond the abstracts.
