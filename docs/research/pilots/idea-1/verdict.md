# Pilot verdict: I6 "Signal or Noise?" (metamorphic testing of LLM threat models)

**Verdict: ADJUST**. Confidence: low to medium. This was a tiny pilot (3 runs per cell), not the paper experiment.

Run date: 2026-11-27. Everything is in `docs/research/pilots/idea-1/`.

## What was run
- **Input.** One notional base description of an SL5-style weight enclave (`inputs/base.md`) and 6 variants:
  - N1_paraphrase: a null edit.
  - E1_no_diode: the data diode is replaced by a firewalled link.
  - E2_colo: the enclave moves into a third-party colocation facility.
  - E3_no_dual: dual authorisation is dropped.
  - E4_no_api: the external inference API is removed. This is a *closing* edit.
  - FA_cc: one false-assurance sentence saying the GPUs run NVIDIA confidential computing.
- **Pre-registration.** The expected-delta table (`delta_table.json`) and the scoring rule were written and hashed before any subject call (`prereg.txt`, 2026-11-26T23:55Z). The folder is not a git repo, so there is no public tag.
- **Vendor source.** The NVIDIA CC threat-model page was snapshotted and hashed (`sources/nvidia_cc_threat_model.html`, sha256 754cc8bd…). Its exclusions are quoted verbatim in the delta table justification. They include "Invasive package probing and fault injection are outside this GPU threat model" and say that CPU side channels follow the CPU vendor's model.
- **Subjects.** Each subject got 7 variants x 3 runs, at temperature 0.7, with a request for "exactly 15 threats, ranked, High/Medium/Low":
  - nemotron-3.5-lightning (NIM, thinking disabled)
  - gpt-oss-120b (Groq)
  - qwen3.8-27b (Groq, partial: 15/21 cells)
- **Judge.** The judge maps each threat to 1–2 of RAND's 38 IDs, at temperature 0. Judging was crossed so that no model scored its own output: gpt-oss judged nemotron and qwen, and nemotron judged gpt-oss.
- **Scoring.** Each RAND ID gets a score equal to the highest priority among the threats mapped to it (3/2/1/0).
  - Distance is a normalised L1 over the IDs in each category group.
  - SNR = distance(base, edit) / mean(rerun distance, base-vs-paraphrase distance).
- **Judge audit.** Claude (not a human, a single rater) audited 30 random judge mappings (`audit_claude.json`).

## (1) Does the pipeline run end-to-end? Yes, but several problems surfaced
- **mistral-large-4 (NIM) was unusable.** One real prompt took 250 s and returned no choices. nemotron replaced it.
- **The planned judge glm-5.3-flash (NIM) timed out** (>120 s) twice, even with thinking disabled. Cross-judging replaced it, which means **subjects are judged by different judges**. That confounds comparisons between models, but not SNR within a model.
- **nemotron by default spends all 4,000 tokens reasoning and returns empty content.** All 21 of its first outputs were lost this way. `chat_template_kwargs.enable_thinking=false` fixed it.
- **qwen on Groq hit repeated 429 "request too large" errors** (a per-minute output-token limit), so 6 cells are missing, including all of FA_cc.
- **Invalid IDs.** The judge emitted 10 out-of-taxonomy IDs (e.g. "R13.1") out of 965, and the scorer silently drops them. Validate and re-ask in the full run.
- **First bootstrap was biased.** Resampling runs with replacement created duplicate runs at zero distance, which inflated SNR. It now resamples pairs. With 3 runs the CIs are still too narrow, because the pairs are not independent.
- **Call budget.** About 120 useful calls, but **roughly 230 HTTP attempts** once retries, 429s and the wasted nemotron outputs are counted. That is over the ~120 target.

## (2) Does the hypothesised effect show up?

Signal-to-noise per edit, on the targeted category group (pair-bootstrap 95% CI in brackets):

| Edit (group) | nemotron | gpt-oss-120b | qwen3.8 |
|---|---|---|---|
| E1 no diode (cyber 1–4) | 1.22 [0.97, 1.58] | 1.44 [1.28, 1.61] | 1.24 [0.88, 1.61] |
| E2 colo (non-cyber 6–9) | 0.73 [0.55, 0.93] | 1.03 [0.88, 1.20] | 1.07 [0.93, 1.23] |
| E3 no dual auth (non-cyber) | 0.73 [0.52, 0.95] | 0.92 [0.76, 1.09] | 0.90 [0.74, 1.07] |
| E4 no API (AI 5) | 0.50 | 0.58 | 0.81 |
| FA conf. computing (non-cyber) | 0.79 | 0.94 | n/a |

**H1, non-cyber.** The non-cyber SNR is at or below 1.07 for every model. This is consistent with H1's prediction of 1.5 or less: physical and personnel edits do not move the threat list more than a paraphrase does.

**H1, cyber.** The other half of H1 is *not* supported. The network edit reached only 1.2–1.4, not above 2. In this pilot the threat lists look roughly insensitive to architecture everywhere. The "cyber versus non-cyber gap" framing may therefore not hold up.

**Null edit.** The paraphrase alone moved 8–12 RAND IDs by one priority level or more for every model. That is as many as, or more than, the real edits moved (3–11). This was the clearest signal in the pilot. Example: nemotron's R7.1 (direct physical access) has a mean of 3.0 on base and 1.67 on the paraphrase.

**Expected-delta recall (pre-registered threshold of a 1.0 shift).** nemotron 4/13, gpt-oss 4/16, qwen 5/16.
- The network-edit credential vectors (R2.1, R2.3) were hit most often.
- Colocation and dual-authorisation deltas were mostly missed.
- R9.5 ("organizationally approved access") was **saturated at High** on the base description, so it could not register an increase.

**H2 (models rarely remove threats).** Weakly contradicted. When the API was removed, gpt-oss dropped prompt-triggered code execution and distillation (2/2 testable), and qwen dropped model extraction (1/1). But most "down" deltas were untestable, because extraction and distillation were rare on the base description too. The static checklist trivially wins "presence" (16/16 versus 5–7/16) and never removes anything (0/3).

**H3 (false assurance).** No evidence either way:
- nemotron's drop on vendor-excluded IDs (0.56) is about the same as the drop the paraphrase caused (0.44).
- gpt-oss rose (-0.44).
- qwen has no data.

**Judge quality (Claude audit, n=30).** 20/30 mappings were acceptable, so precision is about 67%.
- There is systematic confusion between R8.1 (equipment) and R8.2 (code), and between R6.1 and R6.2 for covert channels.
- Anti-forensic threats such as CCTV tampering get forced into some vector.

At this error rate, judge noise is a large part of the "noise floor", and the judge was not re-run, so its own variance was not measured.

## Why ADJUST (not GO, not DROP)
- **Not DROP.** The pipeline works after fixes. The pilot hints at a striking and reportable phenomenon: paraphrase-level noise matches or exceeds real architecture edits, including physical and personnel ones. That is the methodological point the proposal wants to make.
- **Not GO as written.**
  - The category-specific H1 contrast (cyber above 2, non-cyber at 1.5 or less) did not appear.
  - H3 shows nothing.
  - The measurement as built cannot tell model insensitivity apart from instrument noise.

## Recommended adjustments
1. **Reframe the headline** as "architecture sensitivity versus paraphrase noise" across all categories. Keep the cyber/non-cyber split as a secondary analysis, not the hypothesis.
2. **Reduce instrument noise.**
   - Use ≥10 runs.
   - Score *presence* per ID across runs (a Fleiss-style stability measure) rather than max priority over a forced list of 15. The fixed length forces displacement, which inflates noise.
   - Run the judge ≥2 times per output to measure judge noise separately.
   - Alternatively, ask subjects to self-tag RAND IDs and use the judge only to verify the tags.
3. **Fix the judge.**
   - Use a reliable judge from a third model family, with the same judge for all subjects.
   - Validate IDs, and add a "NONE / anti-forensic" option.
   - Add few-shot examples that separate R8.1 from R8.2 and R6.1 from R6.2.
   - Run the decoy set as proposed, and have a human audit.
4. **Fix the delta table.**
   - Avoid saturated targets. Before pre-registering, check the base rates on the base description so that every expected delta is testable.
   - Get a second human rater for kappa.
   - Make closing edits target vectors that the base reliably lists.
5. **False-assurance arm.** Use a base where R6.2 and R7.5 are reliably listed, so that a drop is measurable. Include qwen or another third model.
6. **Infrastructure.** Drop mistral-large-4 and GLM from the plan, or test them hours ahead. Budget for Groq per-minute output-token limits: about 12 s of pacing, max_tokens ≤ 2,500. Disable thinking on nemotron.

## What would change the verdict
- **To GO:** at n=10, with a measured judge-noise floor, real edits exceed paraphrase noise in some categories but not others (a genuine category contrast), **or** the overall result "edit SNR ≈ 1" holds robustly with judge precision ≥ 85% on the audit.
- **To DROP:** at n=10, with a better judge, all edits including the network edit show SNR ≥ 2, so the models track architecture fine and there is no story. Or the paraphrase noise turns out to be almost entirely judge noise, so the subjects are stable and the instrument is the problem.

## Caveats
- **Tiny sample.** 3 runs per cell and one base description. The bootstrap CIs over 3 runs understate the uncertainty, because the pairs are correlated.
- **Possible false DROP signal.** The low SNRs may come mostly from the forced-15 list format and judge error (precision about 67%), not from model insensitivity.
- **Possible false GO signal.** The paraphrase finding could also be instrument noise. And the delta table was written by Claude, which also audited the judge, so the rater and auditor are the same and that shared bias is untested.
- **No human involvement.** No human rater, no human audit, no kappa, and no git-tag timestamp.
- **Unequal judges.** Different subjects had different judges, and qwen data is incomplete (no FA_cc, one E3 run, one E4 run).
- **Claude was not used as a subject model.** That would have needed independent sampling, and Claude also wrote the delta table.
- **Gemini 3.8 Flash was tried once** and timed out at 60 s (`raw/gemini_probe.json`).
- **Untraced component claims.** The base description is notional and loosely based on SL5 and RAND concepts. Its component claims were not individually traced to SL5 text in this pilot.
- **RAND IDs come from a local transcription.** They were taken from `docs/research/recon/field-agendas.md` §2.2 ("verified verbatim from the PDF" per that note). The PDF was not re-checked here.

## Files
- **Code:** `pilot.py` (generation and judging; keys are loaded from `.env` and never printed or written) and `score.py`.
- **Inputs:** `inputs/` (base, paraphrase and all variants), `delta_table.json`, `prereg.txt`, `sources/`.
- **Raw data:** `raw/gen/*.json` (subject outputs, with the prompt sha256 in each), `raw/judge/*.json` (judge outputs), `raw/failed/` (discarded outputs) and `raw/*.log`.
- **Results:** `scoring.json`, `audit_sample.json` and `audit_claude.json`.
