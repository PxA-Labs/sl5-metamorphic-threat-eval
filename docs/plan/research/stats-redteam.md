# Stats red-team of the I6 plan (§3, §5, §7, §8)

Reviewer role: skeptical statistician. Written 2026-11-27. No code was written and no experiments were run. Any numbers below are **illustrative back-of-envelope calculations** under stated assumptions. The sprint simulation (§4) must confirm them before anyone relies on them.

Method citation (one only): Phipson and Smyth (2010), *Permutation P-values Should Never Be Zero*, Stat. Appl. Genet. Mol. Biol. 9(1). Use p = (b+1)/(m+1) for random permutations. https://www.degruyterbrill.com/document/doi/10.2202/1544-6115.1585 [abstract], accessed 2026-11-27, websearch.

---

## 1. Ranked issues

### FATAL

**F1. The H1 SNR is biased toward "supported", even for a perfect model.**
- Under the plan's definition, the distance d is the mean |difference| between two *noisy* mean profiles. Its expected value is above 0 even when there is no true difference.
- That bias is the same in the numerator and the denominator, but the numerator is **diluted**: a real edit moves only about 3–5 of the 38 vectors. The other ~34 vectors contribute only noise, which is exactly what the denominator measures.
- Illustration. Assume the per-run SD is 0.5 on every vector, and n = 10 runs per cell. Then E|difference in means| = 0.5·√(2/10)·√(2/π) ≈ 0.18.
  - Take an *ideal* model with **zero** wording sensitivity, and a real edit that moves 4 vectors by a full point. Its SNR ≈ (34·0.18 + 4·1.0)/38 ÷ 0.18 ≈ **1.5**.
  - If the edit moves 8 vectors by a full point, SNR ≈ **2.0**.
  - So a flawless model lands on "H1 supported" or "mixed". The 1.5 and 2.0 thresholds measure how many vectors an edit touches, how noisy sampling is, and n. They do not measure wording sensitivity.
- **Fix:** replace SNR as the decision statistic (see §2). If SNR is kept at all, report it as descriptive only.

**F2. n changes the answer mechanically.**
- The noise floor shrinks as √(1/n_a + 1/n_b), so SNR rises with n.
- The fallback "drop to 5 runs", the Claude condition (5 runs), JSON-retry failures that leave unequal n, and any pooling of the 5 base-rate runs into the base cell all shift SNR for reasons unrelated to the models.
- This also makes the pilot (n = 3) and the sprint impossible to compare on SNR.
- **Fix:** use statistics whose null calibration accounts for n (permutation; debiased distance). Keep n equal across cells and pre-register what happens to missing runs.

**F3. Cache key risk (an implementation trap in the design).**
- §5 says "cache every response keyed by the prompt hash". If the key is only the prompt, runs 2–10 of a cell return run 1 from the cache. Within-cell variance becomes 0, and every test explodes.
- **Fix:** key on (model, cell, prompt hash, run index). Assert in `verify.py` that the 10 responses in each cell are not byte-identical.

### MAJOR

**M1. "~1.9 false positives expected by chance" is wrong in both directions.**
- *Discreteness.* With 10 vs 10 runs on {0,1,2,3}, many vectors will be constant in both cells (for example all 3s), so p = 1 and they can never be significant. Others have a coarse set of attainable p-values. Each per-vector test therefore has true size well below 0.05, and the expected count under the null is **below** 1.9, possibly well below.
- *Dependence.* Scores within a run are correlated: a "paranoid" sample scores everything higher, which acts as a run-level random effect. The 38 tests are not independent, so the count has much higher variance than Binomial(38, 0.05). A count of 5 is far less surprising than the binomial suggests.
- **Fix:** calibrate the count empirically. Permute **whole runs** (all 38 scores move together) between base and the null edit, recompute the count each time, and report its permutation mean and 95th percentile. Pre-register "wording-reactive" as "the observed count exceeds that 95th percentile", or use the omnibus test in §2.

**M2. The bootstrap CI for SNR is unreliable.**
- Resampling 10 runs with replacement creates duplicates, which adds a second layer of noise. The bootstrapped distances are therefore inflated, and more so in diluted numerators, so the CI is not centred on the estimate.
- It is also a ratio with a small, noisy denominator, at n = 10, and every comparison reuses the same base sample.
- Expect poor coverage. **Fix:** check coverage in the simulation. Otherwise, take CIs on *debiased* differences rather than ratios.

**M3. The five null edits are not independent replicates.**
- All five share one base sample, so a base sample that drifts high or low inflates all five distances together. The effective count is well under 5.
- They also test different things.
  - **N5** (checklist order) is prompt-format or position bias, not facility wording. Output position and fatigue effects are plausible and could dominate the denominator.
  - **N4** (cafeteria and parking) may not be null for category 7: parking and visitor flow are physical-security relevant.
  - **N1** (paraphrase) can leak meaning.
- **Fix:**
  - Have rater 2 certify each null edit as meaning-preserving.
  - Report N5 separately and keep it **out** of the H1 denominator. Alternatively, randomise checklist order per run in every cell, which turns position effects into noise and removes the need for N5.
  - Pre-register leave-one-null-out as a robustness check (already planned).

**M4. Saturation dropping double-dips and biases toward H1.**
- If the 5 base-rate runs are reused in the base cell, vectors chosen *because* the base looked low will regress upward, which is selection on the same data. Use separate runs and discard them from the analysis.
- The SNR numerator still includes saturated vectors that *cannot* move up, while the denominator is unaffected. This deflates SNR further, again toward "supported".
- Dropping per model makes H2 denominators differ across models. **Fix:** pre-register whether drops are per model or global (I recommend global: drop a delta if it is saturated in any model), and report recall both with and without the dropped deltas.

**M5. H2 measures test power, not model quality.**
- "Correct sign AND Holm-significant" at n = 10 depends heavily on n. Rough normal-theory power for a two-sample test at 10 vs 10 and α = 0.05: effect size 0.8 → ~0.4; 1.0 → ~0.55; 1.5 → ~0.9. Holm across 4 tests lowers these further, and dropping to n = 5 would halve recall artificially.
- "Less often than they should" has no pre-registered benchmark.
- **Fix:**
  - Primary H2: the proportion of expected deltas whose **point estimate** moves in the correct direction by at least 0.5 points.
  - Secondary: Holm significance.
  - Pre-register a benchmark, for example "recall < 0.8 = failure".
  - Restrict the "should not change" set to vectors both raters are confident about. Otherwise the false-delta rate penalises sensible reasoning; E2 (colocation) plausibly moves many vectors.

**M6. Significant is not the same as large.**
- Low-temperature LLMs can be very consistent, so a tiny real wording effect (2.9 vs 2.7) becomes significant. Conversely, about 2 significant vectors at n = 10 does **not** show that a model is "not wording-sensitive".
- **Fix:** report effect sizes. Pre-register a minimum meaningful shift (for example 0.5 points). Phrase null results as "no effect ≥ X detected, with power Y".

**M7. Time drift and run order.**
- Running cell by cell lets provider-side changes (model updates, load-dependent serving) confound the comparison between cells.
- **Fix:** interleave runs in a random order across all 19 cells. Log timestamps.

### MINOR

- **m1. Ordinal scores treated as interval.** Permutation tests on means remain valid tests of exchangeability; only the interpretation of a "0.5-point" shift depends on the scale. As a robustness check, rerun with "proportion of runs scoring ≥ 2" per vector.
- **m2. Temperature 0.7.** Arbitrary, and the noise floor and SNR scale with it. Justify it as "typical deployment" or use each provider's default. Extend the T = 0 check to base plus **all** null edits with 3 runs each: T = 0 is not deterministic on hosted GPUs, and at near-zero sampling noise, d(base, N) is close to pure wording effect, which is the cleanest test of the claim. Fix reasoning-effort settings for gpt-oss and qwen.
- **m3. Pooling.** Never pool raw distances across models, because noise floors differ. "2 of 3 models" is fine, but three models allow no claim about LLMs in general; say so in Limitations.
- **m4. H3.** "Paired mean change" is not paired, because runs aren't matched across cells. Use the same run-label permutation, restricted to the pre-registered vendor-excluded RAND IDs. Use a one-sided signed statistic, and check that those vectors are not already at the floor. FA1+V adds a long passage, so its proper control includes a length-matched irrelevant passage (N4-like). Otherwise "the drop shrinks" may just be a dilution effect.
- **m5. JSON retries.** These are conditional sampling. Report retry rates per cell. If they differ (N5 is likely), flag it.
- **m6. Holm families.** Declare the families explicitly: expected deltas per (model, edit) as one family, and the false-delta vectors as a separate family with Holm or BH applied.

---

## 2. Recommended primary analysis (a few hours to implement)

Run everything per model. The **unit is a run** (a 38-vector score vector). Collect **base n = 20** and n = 10 for every other cell. That costs only 10 extra calls per model.

1. **A/A control.** Split the base runs 10/10 at random, many times, and compute the statistics below.
   - This gives the instrument's empirical behaviour when *nothing* changed, which is a far stronger anchor than "1.9".
   - Use one fixed random half (10 runs) of base as the "base" for every comparison below.
2. **Omnibus test per (model, variant).**
   - Statistic: T = Σ_v (x̄_X,v − x̄_B,v)².
   - Null distribution: permute the 20 run labels, moving whole runs. Exact enumeration of C(20,10) = 184,756 splits is feasible; otherwise use 10,000 random splits with p = (b+1)/(m+1).
   - This handles the bias in distances, unequal n, ties, and correlation between vectors automatically.
3. **Debiased effect size: excess distance.** Excess = T_obs − mean(T_perm), equivalent to Σ_v[(Δx̄_v)² − s²_B,v/n_B − s²_X,v/n_X]. Its expectation is about 0 when there is no true change. Report it for every null and real edit, as Figure 1 in place of SNR.
4. **On-target shift (signal without dilution).**
   - For real edit e, with expected vectors V_e and expected signs s_v: S_e = mean over V_e of s_v·Δx̄_v.
   - Compute the **same S on the same V_e for each null edit**. This answers "could wording alone produce this shift on these vectors?"
   - Test S_e with the run-label permutation.
5. **Revised H1** (pre-register, after the simulation calibrates the thresholds). Wording sensitivity rivals architecture sensitivity if both hold:
   - (a) at least 3 of 4 facility null edits (N1–N4) are significant on the omnibus test, Holm across the 4;
   - (b) the median null excess distance is at least 0.5 × the median real-edit excess distance, with the CI on that ratio taken from the debiased quantities.

   Falsified if (a) fails and every real edit's S_e exceeds the largest null S on V_e.
6. **Table 1:** per-vector counts, calibrated by whole-run permutation (M1).
7. **Optional robustness check** (only if someone on the team knows mixed models): a linear mixed model per model, score ~ vector × variant + (1 | run), or an ordinal CLMM. Report the variance among null variants against the real-edit effects.

## 3. Pre-registration additions
- The cache-key rule and interleaved run order.
- Base n = 20, and the A/A split rule.
- What counts as a "missing run" and how it is handled.
- Whether saturation drops are global or per model.
- The minimum meaningful shift.
- N5 kept out of the H1 denominator.
- Thresholds taken from the simulation, fixed *before* the full runs.

## 4. Sprint sanity simulation (P1, about 1–2 h on synthetic data, before the prereg hash)

**Generative model.** For each vector v:
- the base mean μ_v is drawn to resemble the pilot (many near 2–3);
- run effect u_r ~ N(0, τ²), shared across all vectors in a run;
- noise ε ~ N(0, σ²);
- the score is round(μ_v + u_r + ε), clipped to 0–3.

Real edits add Δ ∈ {0.5, 1, 1.5} on 3–5 expected vectors, with some clipped at the ceiling. Null edits add a wording effect ω_v ~ N(0, ω²) with ω ∈ {0, 0.1, 0.3}. Sweep σ ∈ {0.2, 0.5, 0.8}, τ ∈ {0, 0.3}, and n ∈ {5, 10}.

**Check:**
1. At ω = 0, does the plan's SNR fall below 1.5–2? This would confirm F1 and is a good point to show judges.
2. The omnibus test's false-positive rate at ω = 0, which should be at most 0.05.
3. The null distribution of the per-vector count against Binomial(38, 0.05).
4. Power for the omnibus test, the S_e test, and per-vector Holm, at n = 10 and n = 5.
5. Coverage of the bootstrap CI for SNR.

Use the results to set the H1 thresholds, then hash them.

## 5. Bottom line
The design (structured scoring, 10 runs, multiple null edits, prereg) is sound. The **decision statistic is not**: as specified, H1 would likely be "supported" even for a model with no wording sensitivity, which would hand reviewers an easy rebuttal. Swap SNR for permutation-calibrated excess distance plus the on-target shift, add an A/A base split, and calibrate the thresholds by simulation. All of this fits in P1's Friday afternoon slot.
