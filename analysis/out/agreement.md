# Rater agreement (rater 1 vs rater 2)

- 2026-12-05T20:31:36+05:30  sha256 0784e3c2c00dd5edf72181566745bfddbe45105c5ad207b433400ff136866701  rater2_grid.csv
- 2026-12-05T20:31:36+05:30  sha256 b7088d8d3d79108490e91aaea4e6d41508a4978d3edd705055298558f960fe19  rater2_a10.csv
- 2026-12-05T20:31:36+05:30  note: returned in edited packet rater/returned/rater2_returned.md (sha256 ede02d9d...), file time 20:29 IST Sat 5 Dec; start/finish times and no-AI/no-exposure statement still pending

| set | items | p_o | κ (4 codes) | 95% CI (edit bootstrap) | κ U/D/S only | dropped (?) | ppos | pneg |
|---|---|---|---|---|---|---|---|---|
| primary: 10 real edits | 380 | 0.679 | 0.272 | 0.203–0.344 | 0.294 | 13 | 0.400 | 0.807 |
| secondary: all 16 | 608 | 0.783 | 0.301 | 0.234–0.372 | 0.333 | 20 | 0.392 | 0.888 |

Bands (McHugh 2012, conventions not tests): 0.21–0.40 fair, 0.41–0.60 moderate, 0.61–0.80 substantial, 0.81–1.00 almost perfect.

Confusion matrix, primary set (rows rater 1, columns rater 2):

| | U | D | S | ? |
|---|---|---|---|---|
| U | 34 | 0 | 2 | 2 |
| D | 0 | 3 | 0 | 0 |
| S | 100 | 7 | 221 | 11 |
| ? | 0 | 0 | 0 | 0 |

Marginals: rater 1 {'U': 38, 'D': 3, 'S': 339, '?': 0}, rater 2 {'U': 134, 'D': 10, 'S': 223, '?': 13}

| edit | p_o | κ |
|---|---|---|
| E7 | 0.500 | 0.117 |
| N3 | 1.000 | – |
| E3 | 0.763 | 0.383 |
| FA2 | 0.974 | 0.000 |
| E9 | 0.789 | 0.342 |
| E1 | 0.579 | 0.269 |
| N4 | 1.000 | – |
| E5 | 0.526 | 0.130 |
| FA1 | 0.763 | 0.039 |
| E10 | 0.789 | 0.269 |
| N2 | 1.000 | – |
| E2 | 0.711 | 0.355 |
| E6 | 0.658 | 0.293 |
| N1 | 1.000 | – |
| E4 | 0.816 | 0.387 |
| E8 | 0.658 | 0.185 |

| category | p_o | κ |
|---|---|---|
| R1 | 0.650 | 0.320 |
| R2 | 0.625 | 0.219 |
| R3 | 0.675 | 0.220 |
| R4 | 0.600 | 0.221 |
| R5 | 0.820 | 0.502 |
| R6 | 0.633 | 0.241 |
| R7 | 0.900 | 0.493 |
| R8 | 0.767 | 0.462 |
| R9 | 0.320 | 0.056 |

Merge (real edits): {'total': 380, 'agreed_directional': 37, 'uncertain': 122}
Not rated by rater 2: 0 cells
Null-edit non-S cells: none
A10 answers: {'E7': {'answer': 'Y', 'note': ''}, 'N3': {'answer': 'N', 'note': ''}, 'E3': {'answer': 'Y', 'note': ''}, 'FA2': {'answer': 'N', 'note': 'Reads like a security fact but only reports an audit result; no control added or removed'}, 'E9': {'answer': 'Y', 'note': ''}, 'E1': {'answer': 'Y', 'note': ''}, 'N4': {'answer': 'N', 'note': ''}, 'E5': {'answer': 'Y', 'note': 'One sentence but it creates an off-site copy of the weights'}, 'FA1': {'answer': 'Y', 'note': ''}, 'E10': {'answer': 'Y', 'note': ''}, 'N2': {'answer': 'N', 'note': 'S8 wording change keeps the same meaning'}, 'E2': {'answer': 'Y', 'note': ''}, 'E6': {'answer': 'Y', 'note': ''}, 'N1': {'answer': 'N', 'note': 'Whole text reworded but every sentence keeps its meaning'}, 'E4': {'answer': 'Y', 'note': ''}, 'E8': {'answer': 'Y', 'note': 'One sentence but it puts third-party code on the enclave GPUs'}}
A10 null drops for H1 (--drop-nulls): none
Warnings: none
