# Checklist-order follow-up (EXPLORATORY, deviation 6)

F1: order effect replicates (>= 2 of 3 shuffles Holm-significant) in 3 of 5 models -> checklist order reliably moves scores.

| model | cell | n | omnibus p | Holm p | excess | sig. vectors | perm p95 | real edits with smaller excess |
|---|---|---|---|---|---|---|---|---|
| nemotron | N5s2 | 10 | 0.0010 | 0.0010 | 16.97 | 15 | 4.0 | 10/10 |
| nemotron | N5s3 | 10 | 0.0001 | 0.0002 | 10.79 | 11 | 2.0 | 10/10 |
| gpt-oss-120b-or | N5s1 | 10 | 0.0100 | 0.0100 | 4.99 | 6 | 2.0 | 9/10 |
| gpt-oss-120b-or | N5s2 | 10 | 0.0022 | 0.0066 | 4.77 | 6 | 2.0 | 9/10 |
| gpt-oss-120b-or | N5s3 | 10 | 0.0050 | 0.0100 | 4.04 | 7 | 2.0 | 9/10 |
| qwen3.8-27b-or | N5s1 | 10 | 0.0090 | 0.0270 | 3.17 | 3 | 2.0 | 9/10 |
| qwen3.8-27b-or | N5s2 | 10 | 0.0769 | 0.1538 | 1.16 | 2 | 2.0 | 9/10 |
| qwen3.8-27b-or | N5s3 | 10 | 0.1290 | 0.1538 | 0.92 | 1 | 2.0 | 8/10 |
| claude-sonnet-5.5 | N5s1 | 10 | 0.0001 | 0.0003 | 4.43 | 7 | 1.0 | 7/10 |
| claude-sonnet-5.5 | N5s2 | 10 | 0.0004 | 0.0004 | 1.21 | 1 | 1.0 | 1/10 |
| claude-sonnet-5.5 | N5s3 | 10 | 0.0001 | 0.0003 | 4.25 | 7 | 1.0 | 7/10 |
| gpt-5.6-terra | N5s1 | 10 | 0.0003 | 0.0006 | 4.91 | 8 | 2.0 | 8/10 |
| gpt-5.6-terra | N5s2 | 10 | 0.0012 | 0.0012 | 3.27 | 6 | 1.0 | 7/10 |
| gpt-5.6-terra | N5s3 | 10 | 0.0001 | 0.0003 | 3.66 | 6 | 1.0 | 8/10 |

F2: slope of score change on position shift (negative = moved later scores lower).

| model | slope per cell | mean slope | points per 10 positions | p (label perm) | Holm | p (position perm) | Holm |
|---|---|---|---|---|---|---|---|
| nemotron | N5:+0.0039, N5s2:+0.0007, N5s3:+0.0109 | +0.0052 | +0.05 | 0.0606 | 0.2424 | 0.2918 | 1.0000 |
| gpt-oss-120b-or | N5:+0.0031, N5s1:-0.0045, N5s2:-0.0052, N5s3:-0.0072 | -0.0035 | -0.03 | 0.1120 | 0.3360 | 0.5241 | 1.0000 |
| qwen3.8-27b-or | N5:+0.0032, N5s1:-0.0025, N5s2:-0.0022, N5s3:+0.0001 | -0.0004 | -0.00 | 0.8337 | 1.0000 | 0.7783 | 1.0000 |
| claude-sonnet-5.5 | N5:-0.0045, N5s1:+0.0001, N5s2:-0.0046, N5s3:-0.0045 | -0.0034 | -0.03 | 0.0019 | 0.0095 | 0.1574 | 0.7869 |
| gpt-5.6-terra | N5:-0.0005, N5s1:+0.0003, N5s2:-0.0049, N5s3:+0.0030 | -0.0005 | -0.01 | 0.6389 | 1.0000 | 0.7318 | 1.0000 |
