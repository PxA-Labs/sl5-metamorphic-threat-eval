# Simulation summary (plan §8 step 0), run 2026-12-04 ~21:00 IST

`sim/simulate.py --reps 300 --perms 500 --seed 20261204`; raw numbers in `results.json`, log in `run.log`.
Synthetic data only. μ_v = per-vector mean of the 5-model smoke test on the pilot base. Sweep: σ ∈ {0.2, 0.5, 0.8}, run effect τ ∈ {0, 0.3}, n ∈ {5, 10}, wording effect ω ∈ {0, 0.1, 0.3}; 4 null edits, 3 real edits (Δ = 0.5, 1, 1.5 on 4 vectors each).

| Check | Result | Consequence |
|---|---|---|
| (i) Omnibus false-positive rate at ω = 0 (unadjusted, per null edit) | 0.033–0.062 across 12 settings (Monte Carlo SE ≈ 0.006) | Test is calibrated; keep it |
| (ii) Power, omnibus, Δ = 1 on 4 vectors, n = 10 | 0.98 (σ 0.5, τ 0) → 0.61 (σ 0.5, τ 0.3) → 0.44 (σ 0.8, τ 0.3) | The omnibus test is diluted by 34 untouched vectors; the on-target S test is the stronger one: S power at Δ = 0.5, n = 10 is 0.54–1.00 |
| (ii) n = 5 vs n = 10 | Power roughly halves at n = 5 under τ = 0.3 | Keep n = 10; the "drop to 5 runs" fallback costs a lot of power, so shed crossed cells first (already the rule) |
| (iii) Per-vector significant count under the null | Mean 0.15–0.95 (not 1.9 = 38 × 0.05); A/A 95th percentile 1–3 | Confirms the plan: calibrate by permutation, never compare with 1.9 |
| (iv) Old SNR when wording has zero effect | 1.09–1.94 (mean of real-edit d ÷ null d) | Confirms red-team F1: a perfect model lands near the old 1.5 threshold; SNR is descriptive only |
| H1 threshold k | P(H1 "supported" \| ω = 0) = 0.00 for every k ∈ {0.25, 0.5, 0.75, 1}; at ω = 0.1 it is ≤ 0.01 for k ≥ 0.5; at ω = 0.3 the n = 10 mean is 0.52 for k = 0.5 vs 0.34 for k = 1 | **Keep k = 0.5** (no false "supported"; sensitive to strong wording effects) |
| H1 "falsified" when ω = 0 | 0.77–1.00 | The design can produce the falsifying result; it is not stacked toward "supported" |
| Minimum meaningful shift | 0.5 points kept | Detected rate at Δ = 0.5 ≈ 0.99 at n = 10 |
| (v) H5 gate: TOST power for the interaction (true 0, margin 0.5), n = 10 | 1.00 at σ 0.2, τ 0; **0.41 at σ 0.5, τ 0.3**; 0.27 at σ 0.8, τ 0.3 | Fails (< 0.5) at the reference setting σ = 0.5, τ = 0.3 → **cut both crossed cells before the hash** (pre-declared outcome) |

Reference setting for gate decisions: σ = 0.5, τ = 0.3 (mid-range; chosen before any study data, because real σ and τ are unknown until the base runs exist).

Limitations: synthetic model assumes equal σ across vectors, Gaussian run effects and no per-vector wording × edit interaction; 300 repetitions per setting; edits move only upwards.
