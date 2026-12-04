# Round 2: proposals-b (IMPACT lens)

Written 2026-11-27. Reading and critique only: no code, no experiments, no model calls. All URLs accessed 2026-11-27. Tags: [full] means the page text was read; [abstract] means landing page or summary only. "Tool" names the tool used. Inputs: `i6-final.md` (v3.1), `related-work.md`, `round2/gap-map.md`, and the round-1 and round-2 reports. Points those files already make are not repeated.

**Lens.** What would make an SL5 defender, or a judge, *use* the result rather than only cite it? Every closest work reports a property of a model: coverage (ACSE-Eval), robustness failures (TEE-RedBench), agreement (Pinto, PriMod4AI) or framing effects (2603.18740, SEVRA-Bench). None of them hands a practitioner a **rule, a control-level verdict, or a harness they can run on their own tool**. The gap map lists W8 (no mitigation arm), F11 (no release confirmed in any row) and gap 5 (no non-cyber coverage) as open. The four additions below aim at those three gaps. Three of them need no new API calls.

---

## P1. A per-control scorecard for SL5 (recommended first)
**What to do.** Most real edits already remove or weaken a specific SL5-selected control (see the §4 justification table):
- E1 → SC-7 (air gap and bandwidth limit)
- E3 → AC-3(2) (dual authorisation)
- E6 → SC-28(3) (hardware-protected key store)
- E8 → SI-7(15)
- E10 → SC-15, plus the IDS requirement on p20 (**control ID still to confirm**; do not guess it)

E2, E5, E7 and E9 are labelled "RAND-only, no direct SL5 control". Add an `edit → control` column to the delta table *before* the prereg hash. Then report one row per control and model:
- **Detected**: the pre-registered S_e is above the largest null-edit S on the same vectors (the existing H1 "falsified" criterion, applied per edit).
- **Missed**: it is not.
- **Inconclusive**: power from the §8 simulation is below 0.8.

**Gap filled and separation.**
- Gap 5 (F7 with perturbation) and F8.
- Pinto (2605.05424) is built on CIS Controls but asks questionnaire items; it makes no system edits [full, per search-change-impact].
- SL5 Project MoAT "checks every design choice against SL5"; its method is undisclosed and it has no LLM evaluation (https://sl5.org/projects/project-moat [full], webfetch, per search-ai-facility).
- I6 becomes the complement: it tests whether an *LLM assessor notices* the removal of a control.

**Extra sprint hours:** 2–3 (P2: about 1 h for the mapping on Friday morning, 1–2 h for the table on Saturday evening).
**Extra API calls:** 0. It relabels the S_e tests that are already planned.
**Statistical risk:** low.
- It adds no new test family if the verdict is a pre-registered function of S_e.
- Risk 1: the mapping is subjective and many-to-one. Rater 2 should confirm it, and it must be hashed.
- Risk 2: readers may read "Missed" as "the model is unsafe" when the true cause is low power. Keep the "Inconclusive" label.

**Claim it enables:** "For *k* of the *m* SL5-selected controls whose removal we simulated, model M's re-assessment moved the expected RAND vectors by more than its own rewording noise. For the remainder, an RA-3(f) update made with M would not reliably reflect the change."

---

## P2. A decision rule for when to trust an LLM re-assessment, with a run-budget curve
**What to do.** Turn the A/A control into the rule a practitioner would actually apply: "flag vector v as changed only if |Δ mean over n runs| > τ_n, where τ_n is the 95th percentile of |Δ| across A/A splits of size n."
- Compute this for n ∈ {1, 2, 3, 5} (and 10) by subsampling the existing Condition A runs.
- For each n and model, report:
  - false flags per null edit (N1–N4) and per FA2;
  - the hit rate on the agreed expected deltas (the same set H2 uses).
- This yields one curve per model: "with n runs, you get X false alarms per rewording and catch Y% of real changes."
- It is the cheap mitigation arm the gap map suggests (W8). Pre-register the *form* of the rule and the n grid. Do not pre-register τ.

**Gap filled and separation.**
- W8 and gap 1, made operational.
- Pourhanifeh et al. (2605.10808) take a majority vote over 10 runs but never evaluate the vote [full, per fulltext-closest-papers].
- Adamov et al. aggregate 3 runs and report no variance (quote in fulltext-closest-papers).
- TEE-RedBench's defence pipeline reduces failures but has no noise floor and no real edits (gap map).
- None of them states how many runs a re-assessment needs.

**Extra sprint hours:** 3–4 (P1, Saturday 14:00–22:00, alongside H2 and H3).
**Extra API calls:** 0.

**Statistical risk:** moderate. Report the curve as exploratory.
1. **Same-data optimism.** If τ is calibrated on the same base runs used in the comparisons, the false-flag rate is optimistic. Fix: calibrate τ on 10 base runs and evaluate against the other 10 (the plan already fixes one half as "base"). Say this explicitly.
2. **Overlapping subsamples.** Subsamples of a 10-run cell overlap, so the error bars across subsamples are not independent. Show ranges, not CIs.
3. **The n = 10 endpoint is fragile.** A 10-vs-10 split exhausts the variant cell. Treat n = 10 as indicative only; n ≤ 5 is the useful range.
4. **The rule is per-vector.** It ignores correlation between vectors. That is acceptable for a practitioner rule, but state it.

**Claim it enables:** "For model M, a single-run re-assessment would flag about X vectors after a pure rewording. Averaging n runs brings this below one while keeping Y% of the expected changes, so practitioners should re-run at least n times, or not trust per-vector diffs."

---

## P3. A tool-agnostic release format others can run
**What to do.** Contribution (iv) becomes concrete when the suite accepts **any** assessor. Two tiers:
- **Minimum (CSV-in).**
  - Freeze the 19 variant texts, the 38 verbatim RAND definitions and the delta table.
  - Add a scorer that takes a CSV of `(cell, run, vector_id, score)` from any tool and prints the omnibus test, excess distance, S_e, the P1 scorecard and the P2 curve.
  - This lets the owner of STRIDE GPT or Threat Designer "replay" test their own tool. Both lack any published sensitivity evaluation (search-venues-tools T3 and T4, [full] READMEs).
- **Optional (Inspect task).** Wrap the prompt as a task for UK AISI's Inspect.
  - Inspect describes itself as "An open-source framework for large language model evaluations", "developed by the UK AI Security Institute and Meridian Labs" (https://inspect.aisi.org.uk/ [abstract], webfetch).
  - Its provider page lists "Groq" and an `openai-api/<provider>/<model>` route for OpenAI-compatible endpoints (https://inspect.aisi.org.uk/providers.html [full, first 100k of 121k chars], webfetch).
  - NVIDIA NIM is not named in the part we read, so **it is unverified**. NIM would go through the OpenAI-compatible route.

**Gap filled and separation.**
- F11: every row of the gap map has release "unv." or "P".
- The vendor tools with change-tracking claims (NexusAI, Apiiro, Threat Designer replay) publish no evaluation (search-venues-tools §3).

**Extra sprint hours:**
- CSV-in: 1.5–2 h (P3, Saturday). This is mostly `verify.py` with a different input adapter.
- Inspect: another 3–4 h. That is **not** realistic inside 30 h unless P3 finishes early; make it a stretch goal for Sunday evening, after the paper.

**Extra API calls:**
- CSV-in: 0.
- Inspect: about 19 (one smoke run per cell on one model) to show parity with the main harness.

**Statistical risk:** none to the paper's results. There is an integrity risk: numbers produced by an Inspect re-implementation must never replace harness numbers. Release notes must say the suite was built during the sprint and declare any reused pilot code (prior-work rule).

**Claim it enables:** "Any threat-modelling assistant that outputs 38 RAND scores per run can be checked against our pre-registered noise floor and SL5 control scorecard with one command, without an LLM judge."

---

## P4. A small human anchor for the noise floor (optional; only if volunteers are booked before the sprint)
**What to do.**
- Recruit 4–6 people with security background who are not raters 1 or 2, since those two have seen the delta table. Booking people is admin, which is allowed before the sprint; the data are collected during it.
- Each person scores the 38 vectors once on **either** base **or** N1. Assign the version at random, so the design is between-subjects and no one sees both. Each also scores **either** E1 **or** E3, the two edits with strong SL5 grounding. Allow about 40 minutes per person.
- Report descriptively:
  - per-vector disagreement between humans on base (SD across people);
  - LLM run-to-run SD and LLM null-edit shift on the same scale;
  - the direction humans give for E1 and E3 against the delta table.
- This answers the question a defender will ask: "is the LLM's wording noise big or small *compared with asking a different colleague*?"

**Gap filled and separation.**
- F6, and W2 and W3 (self-made ground truth, two raters).
- Pinto compares LLM risk ratings with human respondents on fixed questionnaire items (2605.05424 [full], per search-change-impact).
- Esposito and Palagiano compare a fine-tuned model with "seven human experts" on fixed inputs (https://arxiv.org/abs/2403.15756 [abstract], webfetch).
- Giarimpampa et al. report that LLMs "exhibit reduced variance" relative to experts in security surveys (https://arxiv.org/abs/2608.16893 [abstract], webfetch; method not read, unverified beyond the abstract).
- None of these places human disagreement next to an LLM's response to **edits**.

**Extra sprint hours:** 2–3 (P2: forms, collection, a descriptive table). Recruitment is the real risk. If no one is booked by Thursday 3 December, drop P4.
**Extra API calls:** 0.

**Statistical risk:** high if over-read.
- With n ≈ 2–3 per arm, there is no inferential test. Report it as descriptive only, pre-registered as such.
- Uneven expertise inflates human SD, which makes LLMs look better than they are.
- Judges may treat it as the headline. Keep it in one paragraph.
- Human participants need informed consent. Collect no personal data beyond years of experience. Check whether Graphic Era or the hackathon needs an ethics note.

**Claim it enables:** "For orientation only, model M's shift under a pure rewording was smaller than, or comparable to, the disagreement between independent human assessors scoring the same design."

---

## Summary table

| # | Addition | Main gap | Separates I6 from | Hours | API calls | Stat risk |
|---|---|---|---|---|---|---|
| P1 | SL5 per-control scorecard | Gap 5, F8 | Pinto, MoAT, ACSE-Eval | 2–3 | 0 | Low |
| P2 | Trust rule and run-budget curve | W8, gap 1 | Pourhanifeh, Adamov, TEE-RedBench | 3–4 | 0 | Moderate (exploratory) |
| P3 | CSV-in suite (+ Inspect stretch) | F11 | All rows; vendor tools | 1.5–2 (+3–4) | 0 (+~19) | None to results |
| P4 | Human anchor | F6, W2/W3 | Pinto, Esposito, Giarimpampa | 2–3 + recruiting | 0 | High if over-read |

**Recommendation.** Adopt P1 and P2. Both are pure analysis of runs I6 already plans, and together they add about 6 h. Adopt P3 at CSV-in level only. Take P4 only if volunteers are booked before the sprint.
- **Cut order if time runs short:** P4, then the Inspect part of P3, then P2.
- P1 should survive any cut, because it makes the paper speak SL5's language.
- **Budget honesty:** the plan already fills about 30 h. P1 + P2 + P3-min adds about 7–9 h, which is only workable if Condition B is cut, as §6 already allows.
- **Novelty note:** none of the sources checked for this file runs I6's core test. Giarimpampa (2608.16893) is new to this project; only its abstract was read. Add it to the "check" list, not to related work, until its method has been read.
