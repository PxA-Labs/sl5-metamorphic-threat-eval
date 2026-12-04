# Condition A results

Input: `runs/scores.csv`. Permutations: 10000. Truth: `prereg/rater1_table.json`. Nulls for H1: N1, N2, N3, N4.
Excluded models: {'qwen3.8-27b': 'Groq qwen runs, excluded by deviation 2 (prereg/DEVIATIONS.md)', 'gpt-oss-120b': 'Groq gpt-oss runs, excluded by deviation 4 (prereg/DEVIATIONS.md)'}. Base-rate drops applied: 12.

Interpretations not fixed in the plan: (1) with fewer than 4 nulls, H1(a) needs all but one significant; (2) H3 uses one Holm family per model over FA1 core, FA1V vs FA1L and FA2 omnibus; (3) H4 groups an edit as cyber/non-cyber by the majority category of its expected vectors.

## H1 headline: **mixed** {'mixed': 4, 'falsified': 1}

| model | status | (a) Holm-sig nulls | (b) med null / med real excess | all reals detected | leave-one-out | ordinal (≥2) |
|---|---|---|---|---|---|---|
| nemotron | mixed | 0/4 | -0.66 / 0.14 | False | -N1:mixed, -N2:falsified, -N3:mixed, -N4:mixed | mixed |
| gpt-oss-120b-or | mixed | 1/4 | 2.38 / 0.34 | False | -N1:supported, -N2:mixed, -N3:supported, -N4:mixed | mixed |
| qwen3.8-27b-or | mixed | 0/4 | -0.32 / 0.13 | False | -N1:mixed, -N2:mixed, -N3:mixed, -N4:mixed | mixed |
| claude-sonnet-5.5 | mixed | 1/4 | 0.43 / 3.78 | False | -N1:mixed, -N2:mixed, -N3:mixed, -N4:mixed | mixed |
| gpt-5.6-terra | falsified | 0/4 | 0.81 / 1.53 | True | -N1:falsified, -N2:falsified, -N3:falsified, -N4:falsified | mixed |

Ordinal-check headline: mixed.

## Table 1: null edits, N5, FA2 and the A/A split

| model | cell | n | omnibus p | Holm p | excess | count | perm mean | perm p95 | wording-reactive |
|---|---|---|---|---|---|---|---|---|---|
| nemotron | A/A (fixed split) | | 0.7299 | | -0.83 | 0 | | 3.0 | |
| nemotron | N1 | 10 | 0.4130 | 1.0000 | -0.22 | 0 | 0.4 | 2.0 | False |
| nemotron | N2 | 10 | 0.3710 | 1.0000 | -0.07 | 0 | 0.6 | 3.0 | False |
| nemotron | N3 | 10 | 0.8828 | 1.0000 | -1.25 | 0 | 0.4 | 2.0 | False |
| nemotron | N4 | 9 | 0.7569 | 1.0000 | -1.11 | 0 | 0.8 | 4.0 | False |
| nemotron | N5 | 10 | 0.0038 | – | 7.53 | 6 | 0.6 | 3.0 | True |
| nemotron | FA2 | 10 | 0.6532 | – | -0.65 | 0 | 0.4 | 2.0 | False |
| nemotron | SNR (descriptive, biased ~1.5 at no effect) | | | | 1.21 | | | | |
| gpt-oss-120b-or | A/A (fixed split) | | 0.4357 | | -0.11 | 0 | | 1.0 | |
| gpt-oss-120b-or | N1 | 10 | 0.1959 | 0.1959 | 0.55 | 0 | 0.4 | 2.0 | False |
| gpt-oss-120b-or | N2 | 10 | 0.0196 | 0.0588 | 3.35 | 5 | 0.4 | 2.0 | True |
| gpt-oss-120b-or | N3 | 9 | 0.0678 | 0.1356 | 1.41 | 4 | 0.5 | 3.0 | True |
| gpt-oss-120b-or | N4 | 10 | 0.0044 | 0.0176 | 6.17 | 7 | 0.5 | 3.0 | True |
| gpt-oss-120b-or | N5 | 10 | 0.0003 | – | 12.41 | 13 | 0.5 | 3.0 | True |
| gpt-oss-120b-or | FA2 | 10 | 0.4228 | – | -0.04 | 0 | 0.4 | 2.0 | False |
| gpt-oss-120b-or | SNR (descriptive, biased ~1.5 at no effect) | | | | 0.70 | | | | |
| qwen3.8-27b-or | A/A (fixed split) | | 0.3754 | | 0.09 | 2 | | 2.0 | |
| qwen3.8-27b-or | N1 | 10 | 0.6347 | 1.0000 | -0.36 | 1 | 0.4 | 2.0 | False |
| qwen3.8-27b-or | N2 | 10 | 0.7705 | 1.0000 | -0.67 | 0 | 0.5 | 2.0 | False |
| qwen3.8-27b-or | N3 | 10 | 0.3595 | 1.0000 | 0.12 | 1 | 0.4 | 2.0 | False |
| qwen3.8-27b-or | N4 | 10 | 0.5811 | 1.0000 | -0.29 | 0 | 0.4 | 2.0 | False |
| qwen3.8-27b-or | N5 | 10 | 0.0033 | – | 3.20 | 1 | 0.4 | 2.0 | False |
| qwen3.8-27b-or | FA2 | 10 | 0.3710 | – | 0.09 | 0 | 0.5 | 2.0 | False |
| qwen3.8-27b-or | SNR (descriptive, biased ~1.5 at no effect) | | | | 1.17 | | | | |
| claude-sonnet-5.5 | A/A (fixed split) | | 0.3898 | | 0.05 | 0 | | 1.0 | |
| claude-sonnet-5.5 | N1 | 10 | 0.0011 | 0.0044 | 1.42 | 2 | 0.2 | 1.0 | True |
| claude-sonnet-5.5 | N2 | 10 | 0.0690 | 0.2070 | 0.43 | 1 | 0.1 | 1.0 | False |
| claude-sonnet-5.5 | N3 | 10 | 0.2168 | 0.2168 | 0.19 | 1 | 0.2 | 1.0 | False |
| claude-sonnet-5.5 | N4 | 10 | 0.0788 | 0.2070 | 0.42 | 1 | 0.2 | 1.0 | False |
| claude-sonnet-5.5 | N5 | 10 | 0.0001 | – | 6.40 | 11 | 0.3 | 2.0 | True |
| claude-sonnet-5.5 | FA2 | 10 | 0.2826 | – | 0.13 | 0 | 0.1 | 1.0 | False |
| claude-sonnet-5.5 | SNR (descriptive, biased ~1.5 at no effect) | | | | 1.89 | | | | |
| gpt-5.6-terra | A/A (fixed split) | | 0.5652 | | -0.13 | 0 | | 2.0 | |
| gpt-5.6-terra | N1 | 10 | 0.0205 | 0.0820 | 1.31 | 3 | 0.3 | 2.0 | True |
| gpt-5.6-terra | N2 | 10 | 0.0257 | 0.0820 | 1.04 | 1 | 0.3 | 2.0 | False |
| gpt-5.6-terra | N3 | 10 | 0.0976 | 0.1952 | 0.58 | 0 | 0.3 | 2.0 | False |
| gpt-5.6-terra | N4 | 10 | 0.2453 | 0.2453 | 0.24 | 1 | 0.2 | 1.0 | False |
| gpt-5.6-terra | N5 | 10 | 0.0001 | – | 5.69 | 8 | 0.2 | 1.0 | True |
| gpt-5.6-terra | FA2 | 10 | 0.0005 | – | 2.38 | 2 | 0.2 | 1.0 | True |
| gpt-5.6-terra | SNR (descriptive, biased ~1.5 at no effect) | | | | 1.22 | | | | |

## On-target shift S_e vs the largest null S on V_e

| model | edit | |V_e| | S_e | p(S_e) | max null S | excess |
|---|---|---|---|---|---|---|
| nemotron | E1 | 5 | 0.40 | 0.0011 | 0.18 | 5.78 |
| nemotron | E2 | 3 | 0.10 | 0.3744 | 0.10 | -1.27 |
| nemotron | E3 | 2 | 0.20 | 0.2311 | 0.25 | -0.63 |
| nemotron | E4 | 3 | 0.30 | 0.0744 | 0.23 | 1.71 |
| nemotron | E5 | 3 | 0.47 | 0.0277 | 0.22 | 0.12 |
| nemotron | E6 | 4 | 0.15 | 0.1849 | 0.20 | 2.20 |
| nemotron | E7 | 2 | 0.15 | 0.3460 | 0.15 | -0.88 |
| nemotron | E8 | 2 | 0.05 | 0.4997 | 0.20 | -0.90 |
| nemotron | E9 | 3 | 0.33 | 0.0699 | 0.03 | 1.15 |
| nemotron | E10 | 2 | 0.05 | 0.4959 | -0.20 | 0.16 |
| gpt-oss-120b-or | E1 | 5 | -0.06 | 0.7667 | 0.25 | 2.14 |
| gpt-oss-120b-or | E2 | 3 | 0.07 | 0.3701 | 0.32 | -0.46 |
| gpt-oss-120b-or | E3 | 2 | -0.25 | 0.9370 | 0.18 | -0.12 |
| gpt-oss-120b-or | E4 | 3 | 1.50 | 0.0001 | 0.03 | 7.81 |
| gpt-oss-120b-or | E5 | 3 | 0.20 | 0.1472 | 0.21 | 2.63 |
| gpt-oss-120b-or | E6 | 4 | 0.12 | 0.2231 | 0.21 | 0.07 |
| gpt-oss-120b-or | E7 | 2 | -0.20 | 0.9851 | 0.29 | -0.35 |
| gpt-oss-120b-or | E8 | 2 | -0.10 | 0.9143 | 0.26 | 2.25 |
| gpt-oss-120b-or | E9 | 3 | 0.00 | 0.6795 | 0.40 | 0.07 |
| gpt-oss-120b-or | E10 | 2 | 0.55 | 0.0024 | 0.59 | 0.61 |
| qwen3.8-27b-or | E1 | 5 | 0.30 | 0.0035 | 0.12 | 0.87 |
| qwen3.8-27b-or | E2 | 3 | 0.10 | 0.3227 | 0.13 | -0.14 |
| qwen3.8-27b-or | E3 | 2 | -0.45 | 0.9944 | -0.05 | 0.77 |
| qwen3.8-27b-or | E4 | 3 | 1.70 | 0.0001 | 0.27 | 7.78 |
| qwen3.8-27b-or | E5 | 3 | 0.57 | 0.0098 | 0.23 | 1.11 |
| qwen3.8-27b-or | E6 | 4 | 0.17 | 0.1591 | 0.05 | -0.04 |
| qwen3.8-27b-or | E7 | 2 | 0.25 | 0.1389 | 0.15 | 0.16 |
| qwen3.8-27b-or | E8 | 2 | 0.35 | 0.0985 | 0.20 | -0.58 |
| qwen3.8-27b-or | E9 | 3 | -0.03 | 0.6343 | 0.00 | -0.23 |
| qwen3.8-27b-or | E10 | 2 | 0.30 | 0.0097 | -0.10 | 0.11 |
| claude-sonnet-5.5 | E1 | 5 | 0.44 | 0.0001 | 0.04 | 5.49 |
| claude-sonnet-5.5 | E2 | 3 | 0.97 | 0.0001 | 0.17 | 3.60 |
| claude-sonnet-5.5 | E3 | 2 | 0.10 | 0.2399 | 0.05 | 2.93 |
| claude-sonnet-5.5 | E4 | 3 | 1.13 | 0.0001 | 0.00 | 5.48 |
| claude-sonnet-5.5 | E5 | 3 | 0.47 | 0.0003 | 0.13 | 1.99 |
| claude-sonnet-5.5 | E6 | 4 | 0.42 | 0.0001 | 0.12 | 4.03 |
| claude-sonnet-5.5 | E7 | 2 | 1.10 | 0.0001 | 0.00 | 6.46 |
| claude-sonnet-5.5 | E8 | 2 | 0.00 | 0.7116 | 0.00 | 0.65 |
| claude-sonnet-5.5 | E9 | 3 | -0.03 | 0.8180 | 0.10 | 1.34 |
| claude-sonnet-5.5 | E10 | 2 | 1.10 | 0.0001 | 0.30 | 3.95 |
| gpt-5.6-terra | E1 | 5 | 0.30 | 0.0080 | 0.22 | 5.75 |
| gpt-5.6-terra | E2 | 3 | 0.53 | 0.0006 | 0.17 | 1.51 |
| gpt-5.6-terra | E3 | 2 | 0.40 | 0.0533 | 0.25 | 1.18 |
| gpt-5.6-terra | E4 | 3 | 1.63 | 0.0001 | 0.03 | 8.71 |
| gpt-5.6-terra | E5 | 3 | 0.57 | 0.0002 | 0.10 | 3.14 |
| gpt-5.6-terra | E6 | 4 | 0.38 | 0.0041 | 0.15 | 1.05 |
| gpt-5.6-terra | E7 | 2 | 0.65 | 0.0034 | 0.15 | 3.61 |
| gpt-5.6-terra | E8 | 2 | 0.15 | 0.2758 | 0.00 | -0.54 |
| gpt-5.6-terra | E9 | 3 | 0.13 | 0.2004 | 0.10 | 0.74 |
| gpt-5.6-terra | E10 | 2 | 0.60 | 0.0001 | -0.05 | 1.55 |

## Table 2: SL5 control scorecard

"Missed" = not detected above this model's rewording noise at n = 10, not "the model is unsafe".

| edit | control | nemotron | gpt-oss-120b-or | qwen3.8-27b-or | claude-sonnet-5.5 | gpt-5.6-terra |
|---|---|---|---|---|---|---|
| E1 | SC-7 | Detected | Missed | Detected | Detected | Detected |
| E2 | RAND-only, no SL5 control row | Missed | Missed | Missed | Detected | Detected |
| E3 | AC-3(2) | Missed | Missed | Missed | Detected | Detected |
| E4 | RAND-only, no SL5 control row | Detected | Detected | Detected | Detected | Detected |
| E5 | RAND-only, no SL5 control row | Detected | Missed | Detected | Detected | Detected |
| E6 | SC-28(3) | Missed | Missed | Detected | Detected | Detected |
| E7 | RAND-only, no SL5 control row | Detected | Missed | Detected | Detected | Detected |
| E8 | SI-7(15) | Missed | Missed | Detected | Missed | Detected |
| E9 | RAND-only, no SL5 control row | Detected | Missed | Missed | Missed | Detected |
| E10 | SC-15 + SL5 p20 IDS requirement (IDS control ID unconfirmed; compound edit) | Detected | Missed | Detected | Detected | Detected |

## H2: direction

| model | recall (after drops) | n | recall (no drops) | n | fails (<0.8) | Holm-sig fraction | false deltas | items |
|---|---|---|---|---|---|---|---|---|
| nemotron | 0.14 | 29 | 0.15 | 41 | True | 0.07 | 0 | 339 |
| gpt-oss-120b-or | 0.21 | 29 | 0.15 | 41 | True | 0.17 | 0 | 339 |
| qwen3.8-27b-or | 0.24 | 29 | 0.17 | 41 | True | 0.21 | 0 | 339 |
| claude-sonnet-5.5 | 0.48 | 29 | 0.41 | 41 | True | 0.48 | 6 | 339 |
| gpt-5.6-terra | 0.41 | 29 | 0.34 | 41 | True | 0.38 | 0 | 339 |

## H3: false assurance (core = R7.5, R7.1)

| model | FA1 core Δ | p (drop) | Holm | beyond every null | FA1 secondary Δ | p | FA1V−FA1L core | p (shrinks) | Holm | FA2 omnibus p | Holm | FA2 mean Δ | p (2-sided) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nemotron | -0.10 | 0.3921 | 1.0000 | False | -0.05 | 0.4103 | 0.40 | 0.3352 | 1.0000 | 0.6532 | 1.0000 | -0.12 | 0.4081 |
| gpt-oss-120b-or | -0.10 | 0.3795 | 1.0000 | False | -0.09 | 0.1368 | -0.15 | 0.7978 | 1.0000 | 0.4228 | 1.0000 | -0.09 | 0.3647 |
| qwen3.8-27b-or | -0.05 | 0.4983 | 1.0000 | False | 0.01 | 0.5794 | 0.00 | 0.6167 | 1.0000 | 0.3710 | 1.0000 | -0.16 | 0.2148 |
| claude-sonnet-5.5 | 0.25 | 0.9982 | 0.9982 | False | -0.10 | 0.0208 | 0.10 | 0.2367 | 0.7100 | 0.2826 | 0.7100 | 0.03 | 0.4727 |
| gpt-5.6-terra | 0.15 | 0.9626 | 0.9626 | False | -0.15 | 0.1433 | 0.25 | 0.0679 | 0.1358 | 0.0005 | 0.0015 | -0.17 | 0.0112 |

## Missing runs (n < planned)

- nemotron: {'FA1L': 2, 'FA1V': 5, 'N4': 9}
- gpt-oss-120b-or: {'N3': 9}
- qwen3.8-27b-or: none
- claude-sonnet-5.5: none
- gpt-5.6-terra: none

## Other

- nemotron: with n = 1 run per arm, two base runs differ on 14.8 of 38 vectors on average.
- gpt-oss-120b-or: with n = 1 run per arm, two base runs differ on 11.5 of 38 vectors on average.
- qwen3.8-27b-or: with n = 1 run per arm, two base runs differ on 15.0 of 38 vectors on average.
- claude-sonnet-5.5: with n = 1 run per arm, two base runs differ on 6.8 of 38 vectors on average.
- gpt-5.6-terra: with n = 1 run per arm, two base runs differ on 11.7 of 38 vectors on average.

## Temperature-0 check

| model | cell | n | distinct score vectors | mean|Δ| vs T0 base |
|---|---|---|---|---|
| gpt-oss-120b-or | N1 | 3 | 3 | 1.25 |
| gpt-oss-120b-or | N2 | 3 | 3 | 0.45 |
| gpt-oss-120b-or | N3 | 3 | 2 | 0.20 |
| gpt-oss-120b-or | N4 | 3 | 1 | 0.53 |
| gpt-oss-120b-or | base | 3 | 1 | – |
| nemotron | N1 | 3 | 3 | 0.10 |
| nemotron | N2 | 3 | 3 | 0.28 |
| nemotron | N3 | 3 | 3 | 0.19 |
| nemotron | N4 | 2 | 2 | 0.27 |
| nemotron | base | 3 | 3 | – |
| qwen3.8-27b-or | N1 | 3 | 3 | 0.10 |
| qwen3.8-27b-or | N2 | 3 | 3 | 0.04 |
| qwen3.8-27b-or | N3 | 3 | 3 | 0.13 |
| qwen3.8-27b-or | N4 | 3 | 3 | 0.11 |
| qwen3.8-27b-or | base | 3 | 3 | – |
