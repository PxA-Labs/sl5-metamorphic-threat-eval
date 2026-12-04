# TrapEval (arXiv 2601.22655): full-text check against I6

**Source [full]:** arXiv HTML v3 (https://arxiv.org/html/2601.22655v3). Fetched with curl and converted to text locally; the first part was also read with `agent-reach read`, and WebFetch was used to cross-check. Accessed 2026-12-04. I read the whole body: Sections I–V, including threats to validity. The PDF (16 pp) was downloaded but could not be text-extracted because no PDF tools were installed. Some table cells and inline math were lost in the HTML conversion, so a few ρ values are missing below.

## Bibliographic
- **Title:** "Do Fine-Tuned LLMs Understand Vulnerabilities? An Investigation into the Semantic Trap"
- **Authors:** Feiyang Huang, Yuqiang Sun, Fan Zhang (corresponding author), Ziqi Yang, Han Liu, Yang Liu. Affiliations: Zhejiang University, NTU Singapore and Nankai University.
- **Venue:** arXiv preprint, cs.CR, v3 dated 21 May 2026. The text names no venue. The layout looks like an IEEE journal, but that is a guess. Cite it as an arXiv preprint.

## What it does
- **Inputs:** single C/C++ **functions**, taken from a merge of DiverseVul, PrimeVul and CVEFixes (436,489 samples). The prompt is "Please review the code. Please find out if it is vulnerable." and the code sits in a ```C++ block. Inputs are never whole systems or design descriptions.
- **"Real change":** the V2P dataset pairs each vulnerable function with its patched version (24,747 vulnerable / 19,418 patched). V2N pairs the same vulnerable functions with unrelated normal functions. The real change is tested as **binary classification accuracy** (is the patched version labelled safe?), not as a measured shift in the output.
- **Meaning-preserving perturbations:** seven of them. Random parameter renaming, random function renaming, unreachable code (`if (0)`), comment injection, whitespace, an added unused function, and extra line breaks. Each test case gets all seven, which expands the test set 7×.
- **Models:** five **LoRA-fine-tuned** 7–8B open models: Qwen3-8B, Qwen2.5-Coder-7B-Instruct, Llama-3.1-8B, DeepSeek-LLM-7B-Chat and DeepSeek-Coder-6.7B-Instruct. Each was trained with and without distilled CoT (GPT-5.4 teacher). These are fine-tuned classifiers, not prompted frontier LLMs. The only zero-shot baseline is base Qwen3-8B, pre- vs post-SFT. Qwen3.5-plus labels the failure taxonomy.
- **Decoding:** "For inference, we used the vLLM inference engine with the temperature set to 0, while other parameters set to default, to ensure deterministic generation and reproducible results."
- **Statistics:** Acc, Pre, Rec, F1 and FPR; Spearman ρ with 95% CIs over CodeBLEU strata; a Fisher z-test between paradigms.

## Key numbers
- Without CoT: V2N→V2N F1 is 83.65% but V2P→V2P F1 is 66.06% (Qwen3-8B). Llama-3.1-8B (wo.) on V2N→V2P has recall 96.98% and **FPR 94.38%**, which falls to 64.60% with CoT.
- Perturbations: F1 drops by **3.86–7.21 pp** without CoT and by about **≤1.12 pp** with CoT.
- CodeBLEU gap: ρ < 0 and p < 0.05 for all five no-CoT models, with |ρ| < 0.1 (abstract). Qwen3-8B F1 goes from 50.41% at CodeBLEU >0.95 to 63.07% at 0.75–0.80.
- Qwen3-8B before vs after SFT: V2N F1 goes from 37.92% to 67.43%, and V2P F1 from 38.43% to 54.33%.

## Noise floor, magnitude comparison, pre-registration
- **Run-to-run sampling variance / A/A control: none.** Temperature is 0 and a single run is used. No seeds and no repeated runs or training replicates are reported. The only mention of noise is about the statistics: a paradigm difference may be "partly driven by sampling variation" (this means sample size, not decoding).
- **Real vs preserving on one scale: no.** The real change is scored as V2P detection metrics (FPR, F1). The perturbation effect is scored as an F1 drop on a different, augmented test set. The paper never compares the size of the model's response to a real edit against its response to a null edit.
- **Pre-registration: none.** The paper does not mention it.
- **Expected direction per item:** only implicitly, through the binary label (vulnerable or safe). There are no multi-dimensional, per-item, human-annotated expected directions.

## Does TrapEval already do I6's claimed-new elements?

| I6 element | TrapEval? | Deciding text |
|---|---|---|
| System-level description input | **No** | Functions only: "we extracted C and C++ samples… hash-based deduplication at the function level." |
| LLM assessor with a sampling-noise floor | **No** | "temperature set to 0… to ensure deterministic generation"; no repeated runs. The assessors are fine-tuned classifiers, not prompted LLMs. |
| Per-item pre-registered expected direction | **No** | No pre-registration. The direction is the binary ground-truth label from datasets with "label accuracy exceeding 50%." |
| Real-edit vs null-edit response magnitude on one scale | **No** (both families present, never placed on one scale) | Real change: "forces models to distinguish near-identical code that differs only in subtle security logic" (accuracy). Null: "F1-scores… drop by between 3.86 and 7.21 percentage points" (a separate metric). |

TrapEval does confirm the precedent I6 already concedes. It contrasts real changes (patches) with semantically equivalent changes at code level, and its own novelty claim is narrower: "no prior study jointly (i) targets fine-tuned decoder-only LLMs… (ii) statistically quantifies how the semantic gap… (iii)… taxonomy." Its Table I credits PrimeVul and SV-TrustEval-C with paired vulnerable–patch evaluation, and Risse et al. with semantic-preserving perturbations, as earlier work.

## Impact on I6
**MINOR WORDING CHANGE.** The core claim survives. The current phrase "contrasts real with semantically equivalent changes at code level (TrapEval, 2026…)" is accurate, but it should be made precise so reviewers can see the gap. Proposed replacement in the contribution statement:

> "…and contrasts real with semantically equivalent changes at function level for fine-tuned vulnerability classifiers, scored as separate accuracy metrics at temperature 0 without a run-to-run noise floor (TrapEval, 2026; StaAgent, 2025)."

Also cite TrapEval as an **arXiv preprint (v3, May 2026)**, not as a venue paper. Optional: in related work, name PrimeVul and SV-TrustEval-C (from TrapEval's Table I) as earlier vulnerable/patch pairing work. They are code-level, so they do not threaten I6.
