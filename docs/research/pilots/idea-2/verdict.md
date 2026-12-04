# Pilot verdict: I10, precondition audit of GPU and accelerator attacks against SL5

Date: 2026-11-27. This is a small feasibility pilot, not the paper experiment.

**Verdict: ADJUST** (confidence: moderate on the direction of the change, low on any effect size)

## What was run
| Step | File | Result |
|---|---|---|
| Frozen arXiv query (cs.CR × GPU/accelerator × side-channel/rowhammer/fault/TEE, 2023-01-01 to 2026-11-26) | `fetch_arxiv.py`, `raw/frozen_query.json` (has query string, timestamp, ID list) | 165 hits. **0 of the 5 seed papers were retrieved** |
| Seed + survey metadata | `raw/seeds.json` | All 7 IDs resolve; the titles match the proposal's descriptions |
| SL5 sources pinned | `raw/sl5_security-architecture.raw` sha256 `1f7fc952…8f9005`; `raw/sl5_sl5-profile.json.raw` sha256 `a09766b4…280379` (profile v0.1.3, last-modified 2026-11-13) | 60 control IDs confirmed, including ia-3, si-7.9, si-7.10, si-7.15 and sr-5.2 |
| Reference extraction + SL5 coding (6 papers, **abstracts only**) | `gold_and_coding.json` | Claude acted as a human-proxy annotator. No second annotator, so **no kappa** |
| LLM extractor (6 papers × 3 runs) | `run_extract.py`, `prompts/extract_prompt.txt`, `raw/llm_outputs.json`, `raw/run_log*.txt` | Nemotron 18/18 parsed, gpt-oss-120b 18/18, qwen3.8-27b 17/18 (one HTTP 429). Mistral-large-4 and GLM-5.3-flash timed out every time (60 s) and were aborted. Gemini returned HTTP 503 on its single attempt and was skipped. About 85 HTTP calls in total |
| Scoring | `score.py` → `scores.json` | Deterministic field match against the reference. No LLM was used as judge |

Papers: 2611.27115, 2611.23022, 2611.16158, 2611.24276, 2611.23666 (the seeds) and 2507.08166 (GPUHammer, taken from the frozen query to cover rowhammer and weight integrity).

## Findings
1. **The pipeline runs end to end**, but with only 3 working extractor models, below the proposal's "3 models" margin. The NIM large models timed out at 60 s, and Nemotron needed `max_tokens` of 8000 because its reasoning tokens filled a 2000-token budget.
2. **H1 as worded is not supported by SL5's own text.** The words "tenant" and "single-tenant" appear **0 times** in the architecture page and in the profile. The only "tenan" match is inside another word. SL5 does not claim a single-tenant enclave. It claims *"strict allow-by-exception code execution; all code must complete testing and signing before deployment"* and *"Only authorized, cryptographically signed code executes on Weight Enclave accelerators (see SI-7(15))"*. So the coding came out as follows:
   - Strictly "negates": 0 of 6 (Wilson 95% CI 0 to 0.39)
   - "Partially negates": 5 of 6 (0.44 to 0.97)
   - "Does not address": 1 of 6

   The co-located-process precondition is only *moved*: an approved but malicious or compromised signed workload still meets it. SL5 itself names this gap as "composition attacks" in the SI-7(15) guidance.
3. **H1b shows a signal.** Two of the six residual items have no owning control:
   - The grid workload-synchronisation attack (2611.23666) maps only to the Open Question *"Shared infrastructure isolation (power, cooling, fire suppression) between distributed Red Zones"*.
   - Runtime integrity of weights against rowhammer by a signed workload has no owner. The SL5 texts never mention ECC, bit flips or runtime memory integrity, and SR-9 tamper protection covers physical tampering.
4. **H2 (naive baseline) shows the expected direction.** The category mapping covers 6 of 6, against 0 of 6 fully negated under precondition-level coding: an overstatement of 100 points, or 16.7 points if "partial" counts as covered. With n=6 this is anecdotal.
5. **LLM extraction is easy on abstracts and fails exactly where it matters.**
   - On fields the reference marked unambiguous, accuracy was 0.87 to 1.0 per field for all 3 models.
   - Run-to-run consistency was 0.91 for Nemotron, 0.95 for gpt-oss and 0.98 for qwen.
   - Every miss was on an ambiguous field. In particular, **all 9 parsed outputs coded the KV-cache paper (2611.24276) as same-GPU co-tenant**. The reference coded it as infrastructure operator, because the abstract says *"exposing token-level representations to infrastructure operators and co-tenants"*.
   - That operator-versus-co-tenant split is the exact H0 question (insider-satisfiable preconditions). If the LLMs default to "co-tenant", they would inflate the negated share.
6. **Baseline survey overlap (WebFetch summary of the first ~100k characters only; [partial], 2026-11-27):**
   - arXiv 2408.11601 Table 3, "Comparison of different attacks on heterogeneous systems", already has "Threat Model (Model, Permissions)" and "Physical" columns. That partly covers the proposed schema. It has no shared-resource or co-location column.
   - arXiv 2607.04055 has no precondition table. It treats adversary access in prose (Section 2.3).
7. **Frozen-query recall is 0 of 5 seeds.** The seeds use phrases like "timing channel", "shared-GPU", "co-resident", "KV cache" and "workload synchronization" instead of the query keywords. Many of the 165 hits are defences or TEE-performance papers, not attacks.

## Adjustments recommended
- Change H1 from "the enclave negates co-tenancy" to "**SL5 negates co-tenancy only conditionally**: through code approval (SI-7(15) and CM-7(5)), not through tenancy". Add a coding level, "negated only if approved workloads are benign", and make the composition-attack clause the focus.
- Add attacker classes "approved in-enclave workload" and "insider operator" to the schema. Make annotators record the paper's *alternative* attacker statements, such as "operators and co-tenants", instead of choosing one.
- Extract from the full threat-model sections, not abstracts. Abstracts made the LLM task look easier than it will be, and the hard fields were underdetermined.
- Rebuild the query. Add the terms "timing channel", "covert channel", "contention", "co-located", "co-resident", "multi-tenant", "KV cache", "power"/"grid" and "bit-flip". Report recall against the seeds as a query-validity check. Expect screening to remove most hits.
- Cite and position against 2408.11601 Table 3 explicitly. The novelty claim is the SL5 mapping and the residual ownership, not the precondition table.
- Budget for model unavailability. Use the Groq models plus Nemotron, or raise timeouts for the NIM large models.
- Get a real second human annotator for kappa. Claude's reference is not a human gold standard.

## What would change the verdict
- **Toward GO:**
  - On full texts of 20 or more papers, at least 2 residual classes still map to no SL5 control.
  - Two humans reach kappa of 0.6 or more on the location and privilege fields.
  - LLM accuracy on those fields stays measurably below human agreement, which keeps H2 informative.
- **Toward DROP:**
  - A careful SL5 reading (including the Threat Model and Open Questions pages, which were not fully coded here) shows SL5 already discusses co-located approved workloads and runtime weight integrity, so the residual set is empty.
  - Or 2408.11601 and later surveys already map preconditions to a dedicated or attested deployment model.

## Caveats
- The sample is tiny (n=6, abstracts only). All CIs are very wide.
- The reference coder (Claude) designed the schema and wrote the SL5 coding. That biases it toward the hypotheses, and there is no independent check.
- A false GO is possible: the LLMs' high accuracy reflects easy abstracts. A false DROP is also possible: "partially negates" could become "negates" if SL5 text not read here (the Threat Model page and the controls section) states enclave exclusivity.
- Survey checks rely on an automated summary of part of each page, not a full read.
- The two failed NIM models may have failed because of transient load rather than incompatibility.
- Dual use: only attacker preconditions were summarised. Nothing was reproduced.
