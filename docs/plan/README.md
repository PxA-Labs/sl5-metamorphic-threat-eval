# Plan folder: I6 "Architecture or Wording?"

Status: **plan v5.2 (2026-12-04)**. The sprint starts Fri 4 Dec at 17:30 IST; we participate remotely. No code has been written yet.

## Start here
| File | What it is |
|---|---|
| [`i6-final.md`](i6-final.md) | **The plan.** Contribution statement, hypotheses and decision rules (§3), variants and incident grounding (§4), models (§5), ground truth and rater 2 (§7), analysis (§8), stretch goal (§8b), schedule (§9), paper outline (§10). Decisions and changelogs at the end |
| [`related-work.md`](related-work.md) | Draft related-work section, plus the citation table with verification status and a "do not cite yet" list |

## Research behind the plan
| Folder | Round | Contents |
|---|---|---|
| [`research/`](research/) | 1 (2026-11-27) | Prior work (prompt sensitivity, metamorphic security, LLM threat modelling), novelty attack, full-text checks of RAND/SL5 and the closest papers, **stats red team** |
| [`research/round2/`](research/round2/) | 2 (2026-11-27) | Blind-spot searches (change impact, safety analysis, venues and tools, AI-facility bodies), gap map, proposals, filter decision |
| [`research/round3/`](research/round3/) | 3 (2026-12-04) | Reference designs, **real incidents per edit**, mitigation design (Condition D), **rater-2 packet** |
| [`research/round4/`](research/round4/) | 4 (2026-12-04) | Narrow checks: TrapEval full text, SL5 v0.1.4 diff, two previously blocked papers, Anand full text. All returned MINOR WORDING CHANGE |

## ⚠️ Handle with care
- **`research/round3/rater2-packet.md` must NOT be sent as is.** Part B is team-only: it holds the code key and the κ method. The edit texts are also drafts. A clean rater-only version is produced after the variants are frozen (Fri ~21:30 IST).
- Rater 2 must not see `i6-final.md` §4's "Expected to move" column, or `docs/research/pilots/idea-1/delta_table.json`.

## Backups
`i6-final.v1.md` (first plan), `i6-final.v3.1.md` (before round 2), `i6-final.v4.md` (before round 3).

## Earlier research
`docs/research/` contains the 2026-11-27 idea-selection workflow (10 ideas, the pilots). `docs/hackathon/` contains the event details.
