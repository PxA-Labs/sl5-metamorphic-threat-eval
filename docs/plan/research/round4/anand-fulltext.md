# Anand (arXiv 2609.25130): full-text notes for I6

**Source.** A. Anand, "Impact Is Not Invalidation: Ask About the Claim, Not the Diff", arXiv 2609.25130v1, 20 Sep 2026, CC BY 4.0. https://arxiv.org/pdf/2609.25130 and https://arxiv.org/html/2609.25130. Accessed 2026-12-04.
**Tag: [full], read in two parts.** I read the abstract through §V-E (Tables I–VI) as text via agent-reach (`read`, exa backend). For §V-E onward (§V-F to §IX and Appendix A), I used two WebFetch queries on the arXiv HTML. That tool answers through a summarising model, so the later sections are *extracted answers, not text I read line by line*. Check the short quotes below against the PDF before quoting them in the paper.

## What it does
- **Task.** A coding agent's memory has to decide whether a stored claim about a repository is still true after commit t→t+1. Ground truth comes from execution: a claim is a test function that passes deterministically at t (10 runs). It has "flipped" if the parent's assertion text fails at t+1 (10 runs). The model sees a diff of the source only, with no test files.
- **Corpus.** 23 Python libraries, 187 commits, 10,369 claims and 184 flips (1.8%). Commits were mined by the number of assertion lines deleted from test files. The paper's own finding: on a CI-gated mainline, the naive construction gives **zero** flips (0 of 1,005). The split is by repository. Prompts were developed on boltons and arrow. The held-out set has 604 claims and 151 flips from 17 repositories, stratified to a 25% flip rate. (Table II's text says "244 claims, 61 flips" but its caption says 604/151, which is an internal inconsistency.)
- **Arms.** A0/A1: always or never invalidate. A3: file anchor. A4: symbol anchor. A4b: pytest-testmon. **A5**: diff only, asking "does it preserve behaviour?" ("strict" version: "Say false ONLY when pre-existing callers would observe"; it was tightened because the first version over-fired). **A5C**: claim plus diff, same behaviour question. **A6**: claim plus diff, asking "does this claim still hold?" The plain A6 wording asks whether the assertions "would still pass". The "risk-framed" A6 adds "If there is ANY plausible way the diff makes the claim's assertions fail, say flipped". That version was chosen on the dev split, and the plain A6 numbers are not reported.
- **Models.** gemini-3.1-flash-lite, gemini-2.5-flash, claude-haiku-4.5, claude-sonnet-5 and claude-opus-5 (a "40× price range"). There is no few-shot, no chain of thought and no retries. A5 is called once per commit. **No temperature or number of samples per item is given.** The paper mentions run-to-run variance it measured but **reports no value**.

## Key numbers (held-out set; base rate 0.25)
- **A5** fires on 59–72% of claims at precision 0.291–0.329 across all five models. **A6** fires on 17–29% at precision 0.705–0.974 (Table VIII).
- **Question vs information (Table IV).** Adding the claim to the behaviour question (A5→A5C) adds +0.01 to +0.02 precision. Changing the question (A5C→A6) adds +0.49 (flash-lite) and +0.65 (opus-5). The result replicates on a post-cutoff split (730 claims, 22 flips): A6 reaches 0.750 and 0.913, while A5 stays at about 0.3. A5C still fires on 70% of claims for the frontier model.
- **A6 vs A4.** Precision 0.79 vs 0.39, recall 0.72 vs 0.54, McNemar p = 1e-20. Leave-one-repository-out over all 17 repositories gives a worst-case gap of +34.4 points, against a pre-registered threshold of +15.
- **testmon.** Recall 0.868 at precision 0.415: knowing what a change can reach does not tell you what it falsifies. Neither A6 nor testmon dominates on cost vs staleness.
- **At the natural 1.78% flip rate,** A6 precision is 0.174 and every other arm is ≤ 0.037.

## The two controls, as designed
- **Shuffled-diff null (§V-H).** Each claim is "paired with a diff from a different commit, preferring a different repository". A6 fires on 15% of claims with the real diff and 0% with the shuffled diff, at 100% coverage. The extraction gives no split, n or model, and **no A5 result is reported** for this control.
- **Paraphrase control (§V-H).** The **claims** (not the diffs) are rewritten by an AST pass (local names, docstrings, whitespace; API names kept), "so no model is involved". A6 agrees with its original verdict on 430/450 claims (95.6%), with precision 0.816 vs 0.794. The extraction also mentions "175 rewritten held-out claims", and the denominators do not match. This is a **single-pass stability check with no run-to-run baseline**. The extraction does not say whether 4.4% disagreement is more than resampling the same input would give.
- **Pre-registration.** There were two criteria: (1) A6 beats A4 by ≥ 15 precision points at matched recall, which was met; (2) rename-class recall, which was "not evaluable" because n = 1.

## Limitations (author's and mine)
Author's: the claims are executable tests only (a lower bound on claim diversity); there are few positives (151 held-out, 22 post-cutoff) and wide CIs; two repositories supply 84 of the 151 held-out positives; the base rate is low; only small Python libraries; only Gemini and Claude; the risk-framed prompt was tuned on dev.
Mine: (i) the outputs are binary and sampled once, with no noise floor reported; (ii) every arm sees a diff, so the paper says **nothing about whether showing a diff beats not showing one** (the question Condition D asks); (iii) its null is "irrelevant change", not "meaning-preserving change to the system"; (iv) it is a single-author preprint with no venue.

## (a) Is it a precedent for I6's main design?
**Partly, and only at code level.** It has a real-vs-null contrast (real vs shuffled diff) and a meaning-preserving perturbation (claim paraphrase, checked for verdict stability). But:
- the perturbation is applied to the *claim*, not to the system or change description;
- there are no graded per-item scores, no expected directions and no A/A or sampling noise floor;
- the shuffled-diff null is an *unrelated real change*, which is closer to I6's N4 (irrelevant addition) than to N1–N3.

The I6 sentence "no study we found asks whether a threat model moves more for a real architecture change than for a rewording, against a noise floor" **still holds**. Anand can join TrapEval and StaAgent as a code-level precedent for the real-vs-null contrast with a paraphrase control.

## (b) Improvements to Condition D (§8b)
1. **Keep the claim framing; do not use the risk-framed variant.** Anand's evidence supports a per-item "does X still hold?" question. Its recall-oriented "ANY plausible way… say flipped" wording was tuned for recall, and in D it would push toward the inflation outcome. Proposed per-vector wording, with each anchor score rendered as an explicit claim:
   > "Previous assessment: vector {id} '{name}' was scored {s} ({label}) for the facility before the change. Does this score still hold for the facility after the change shown? A change to the description does not by itself make a score wrong. If it still holds, return {s}; if not, return the new score."
   Optionally output `{"holds": bool, "score": int}` per vector, which gives a direct fire rate. Anand's A5-strict result is a warning here: telling the model what does *not* count did not stop over-firing (still 59%). Only changing the question did. So the sentence "a change … does not by itself" is not a fix on its own; the null cells remain the real test.
2. **Add a zero-cost shuffled-diff analogue.** Using the existing D-E cells, compute a cross-edit specificity matrix: S of edit e's diff on V_{e'} for every e' ≠ e. This is Anand's "diff paired with an unrelated claim". Pre-register it as descriptive. It needs no new calls and partly addresses the stated security-keyword confound: a real-edit diff full of security words should not raise vectors it does not target.
3. **Report fire rate per cell** (1 − copy rate vs the anchor) next to S, for D-E, D-N and D0. This is Anand's headline diagnostic, and it makes "inflation" visible directly.
4. **A real shuffled-diff cell** (for example, the E3 diff shown with a base whose S-section does not match) would cost 5 calls per model. I do not recommend it: the diff would not apply to the shown text, so it measures incoherence, not relevance. Item 2 covers the same question at no cost.

## Impact on I6
**MINOR WORDING CHANGE** (no change to H1–H5, cells or call budget).
- §8b Input: replace the instruction with the item 1 wording (render each anchor score as a claim; neutral, not risk-framed).
- §8b Diagnostics and addendum: add "per-cell fire rate (1 − copy rate); cross-edit specificity matrix S(diff_e, V_{e'}) for e ≠ e' (descriptive, no new calls)".
- §8b Discussion fallback: replace "questions framed around a diff fire on most commits at near-base-rate precision (Anand, arXiv 2609.25130 [abstract])" with "a diff-level 'does this preserve behaviour?' question fired on 59–72% of held-out cases at precision 0.29–0.33 (base rate 0.25), whereas asking whether one specific claim still holds reached 0.71–0.97 on the same diffs (Anand, arXiv 2609.25130 [full])".
- Related work: add Anand as a code-level precedent for real-vs-null contrasts (a shuffled-diff null and a claim-paraphrase stability check), noting that it reports no run-to-run noise floor.
