# Round 2 filter decision: which proposals go into I6

Written 2026-11-27. Reading and critique only. No code, no experiments, no model calls, no web tools: this is a judgement on internal documents. Inputs: `../../i6-final.md` (v3.1), `proposals-a.md`, `proposals-b.md`, `gap-map.md`, `../novelty-attack.md` §3–4, `../../../hackathon/06-judging-and-rubric.md`. External items named below (StaAgent 2507.15892, Inspect, Giarimpampa 2608.16893) come from the round-2 files with the tags given there; **I did not re-verify them**.

## Filter rules applied
- **Cost:** reject anything over ~3 sprint hours, counting the Friday 09:00–14:00 pre-registration block at double weight because it is already full.
- **Primary safety:** reject anything that can delay the prereg hash, shrink the primary run count (the §5 equal-n fallback), or add a test to the H1/H2 families.
- **Novelty:** does it change what the paper can *claim* (a real gap in `gap-map.md`), or is it a relabel?
- **Rubric:** Impact & Innovation (a 4 needs "genuinely new"; "others could build on it"), Execution (needs validation, variance and limitations), Presentation (the main claim in the abstract and Figure 1).

## Scores
Scale: + good, 0 neutral, − bad. Hours are my estimate, not the proposer's.

| ID | Proposal | Novelty gain | Hours (mine) | Calls | Stat risk | Rubric fit | Verdict |
|---|---|---|---|---|---|---|---|
| A-P1 | HAZOP dose ladder on E1 | + (graded edits not found) | 3+ (the HAZOP definitions are unverified, so they need citation work) | 60 | − (the L1 step is likely below 0.5; ceiling on R1.x) | Innovation + / Execution − | **Reject** |
| A-P2 | Decompose E1/E10, test additivity | 0 (additivity is mechanically sub-additive under clipping) | ~2 | 60–90 | − (SE of the 4-cell contrast is ~2×) | Execution 0 | **Reject** |
| A-P3 | 2×2 wording × architecture factorial | **++** (the only proposal that changes the core claim; gap 1 crossed, not side by side) | ~2.5 at full size; ~2 reduced | 90 → **60 reduced** | moderate (TOST power unknown) | Innovation ++ / Execution + | **Adopt, reduced and gated** |
| A-P4 | Cross-model Δ correlation | − (null Δ̄ ≈ 0, so the null-edit correlation is uninterpretable; consensus-vs-human is circular) | ~1.5 | 0 | − | Presentation − (one more number to explain) | **Reject** |
| B-P1 | SL5 per-control scorecard | 0 for science, **+ for impact** (it is a relabel of the per-edit S_e test, but it speaks SL5's language; gap 5/F8) | ~2 | 0 | low | Impact +, Presentation ++ | **Adopt, as a presentation of existing tests** |
| B-P2 | Trust rule and run-budget curve | + (W8) | 3–4 | 0 | moderate (same-data optimism, overlapping subsamples) | Impact + | **Reject** (over budget) |
| B-P3 | CSV-in suite (+ Inspect) | 0 (contribution (iv) already promises a released suite; others' releases are "unv.", not absent) | 1.5–2 (+3–4 for Inspect) | 0 (+19) | none | Impact 0 | **Reject as an addition** |
| B-P4 | Human anchor (4–6 people) | + (F6) | 2–3 + recruiting | 0 | high (n ≈ 2–3 per arm) | Execution − if over-read | **Reject** |

## Rejected, one line each
- **A-P1 dose ladder:** an underpowered trend test across a probable ceiling, plus a new test family and unverified HAZOP citations, all in the full Friday block.
- **A-P2 decomposition:** sub-additivity is predicted by score clipping, so additivity cannot be interpreted, and "specificity" mostly duplicates H2.
- **A-P4 cross-model Δ:** if the null edits really are noise, their delta correlation is undefined noise, so the prediction cannot be falsified. Its free "kill rate" vocabulary is absorbed into B-P1's "Detected" label.
- **B-P2 run-budget curve:** over 3 h, and its honest version (calibrate on one base half) duplicates the A/A analysis. Allow at most one Discussion sentence: "with n = 1 run, an A/A split flags X vectors", from the existing A/A data.
- **B-P3 CSV-in suite:** this is the implementation of (iv), not a new contribution. If `verify.py` takes a CSV, that is good engineering, but it earns no novelty claim. Inspect parity is a post-submission task.
- **B-P4 human anchor:** recruiting, consent and ethics overhead, with n too small to say anything a judge will not over-read.

## Adopted item 1: SL5 control scorecard (B-P1), as a relabel only
**Rules that keep it cheap and safe.**
- No new statistic. Per real edit and model, the verdict is a pre-registered function of tests already in §3/§8:
  - **Detected:** S_e > the largest null-edit S on V_e (H1's per-edit "falsified" criterion).
  - **Missed:** not Detected.
  - **Inconclusive:** fewer than 2 expected vectors remain after the §7.1 base-rate drops.
- I replaced proposals-b's "power < 0.8" rule with this drop-count rule. The power version would need a per-edit simulation, which costs hours and has its own researcher degrees of freedom.
- Only edits with direct SL5 text get a control row: E1 → SC-7, E3 → AC-3(2), E6 → SC-28(3), E8 → SI-7(15), E10 → SC-15 plus the p20 IDS requirement (**control ID unconfirmed; do not guess**).
  - E10 is compound, so its row names two controls and says so.
  - E2, E4, E5, E7 and E9 are listed as "RAND-only, no SL5 control row".
- Rater 2 confirms the mapping blind. It goes into the prereg hash.

**Where it goes in the plan.**
- §4 justification table: add an "SL5 control" column.
- §3: add a short paragraph after H2, "Control scorecard (descriptive; no new tests)".
- §7.2–7.3: rater 2 confirms the mapping; the mapping is hashed.
- §8: add **Table 2** = the scorecard (controls × models).
- §10: Results, plus one sentence in the abstract.
- §12: none.

## Adopted item 2: crossed wording × architecture cells (A-P3), reduced to E1 and E3
**Why this one.** It is the only proposal that answers the hostile argument in `novelty-attack.md` §3 with a *new* result: whether a model's response to a real change survives rewording. That matters for RA-3 re-assessments written by different people. E1 and E3 have the strongest SL5 grounding (κ is likely highest); E2 is dropped because of its low-κ warning.

**Containment rules (all pre-registered).**
1. Two new cells, N1∘E1 and N1∘E3: the edit applied to the N1 paraphrased base. That is 2 × 10 runs × 3 models = **60 calls** (21 cells per model, 660 calls in total).
2. A **separate family, "H5 (secondary)"**, never part of H1/H2. Interaction = (N1∘E − N1) − (E − B) on V_e after the drops. TOST with a margin equal to the §8 minimum meaningful shift (0.5). Run-label permutation. Holm across the 2 edits.
3. **Simulation gate.** §8 step 0 adds the interaction contrast. If simulated TOST power at n = 10 is below 0.5, **both cells are cut before the hash**. They are never run, and the cut is recorded. My rough arithmetic: the interaction SE ≈ 2σ/√10 ≈ 0.63σ, where σ is the run-level SD of the V_e mean. So σ ≳ 0.6 probably fails the gate. This is an estimate to check, not a result.
4. **Shed first.** If rate limits bite, these cells are dropped *before* any model falls to 5 runs under §5. They can never reduce the primary n.
5. **Prereg deadline.** If rater 2 has not certified the N1∘E texts (edit meaning intact, not softened) by Fri 13:30, drop them. The hash is not delayed.
6. They are interleaved with all other cells (§5 run order), so drift cannot confound the interaction.

**Where it goes in the plan.**
- §3: new H5 block.
- §4: a "Crossed cells" table, with the cell count updated to 21.
- §5: calls updated to 660, plus the shed-first rule.
- §7.2: rater 2 certification of N1∘E1 and N1∘E3.
- §8: step 0 gate; **Figure 2** = a 2×2 interaction plot per model; robustness unchanged.
- §10: Results.
- Solo cuts: drop H5 entirely.

## What gets cut to pay (~4 h total: ~2 h for the scorecard, ~2 h for H5)
| Cut | Saves | Who |
|---|---|---|
| **Condition B shrunk** from 7 cells to 4 (base, N1, E1, E3); 2 models × 5 runs (70 → 40 calls); self-tag audit cut from 100 to 60 tags (95% CI on 85% precision widens from ≈ ±7 to ≈ ±9 pp; state this) | ~1.5 h of P2, plus ~10 min of P3 run time | P2, P3 |
| The **RAND table recheck** in Fri 09:00–12:00 is already done (§7.5 v2); keep only the Appendix A page check | ~0.75 h of P2 on Friday, which funds the mapping and the N1∘E texts | P2 |
| **Optional mixed model** removed from §8 robustness; descriptive SNR becomes one column of Table 1, not its own analysis | ~1 h of P1 on Saturday | P1 |
| H4 stays, but as one figure panel with no prose subsection | ~0.5 h of P1 on Sunday | P1 |

I deliberately **shrink** B rather than cut it. `gap-map.md` W5 says the discovery-vs-prioritisation weakness must not be dropped silently, and B is now aligned with the H5 edits (E1, E3).

**Schedule edits (§9).**
- Fri 09–12, P2: the RAND recheck becomes "Appendix A page check + write the edit→control column + write N1∘E1/E3".
- Fri 12–14, P2: rater 2 also confirms the mapping and certifies the N1∘E texts (Fri 13:30 cutoff). P3: smoke-test 21 cells.
- Fri 09–12, P1: the simulation adds the H5 gate.
- Sat 14–22, P1: add H5 (~1.25 h). Sat 14–22, P2: the scorecard table (~1 h) replaces 40 tags of the audit.
- Sat 14:00 checkpoint: unchanged; H5 is cut together with Claude if Figure 1 is missing.

## Updated contribution statement (v3, replaces v2 at the top of the plan)
> Prior work shows that LLMs are sensitive to prompt wording (Sclar et al., 2024), proposes metamorphic relations for LLM threat modelling without running them (ThreMoLIA, 2025), stress-tests security assistants with paraphrases (TEE-RedBench, 2026), and contrasts real with semantically equivalent changes at code level (TrapEval, 2026; StaAgent, 2025). But no study we found asks the question that matters when an LLM is used to *re-assess* a changing system: does its threat model move more for a real architecture change than for a rewording? We contribute (i) a pre-registered metamorphic test that pairs 10 security-relevant edits, each with a human-annotated expected direction per RAND vector (Cohen's κ reported), with 5 meaning-preserving edits that set a per-model noise floor; (ii) a permutation-calibrated test, with an A/A control, that separates wording sensitivity from sampling noise, plus on-target shift and directional recall for the real edits, and a crossed wording × architecture check of whether the response to a real change survives rewording; (iii) the first such test we found on a frontier-AI weight-enclave design scored against RAND's 38 attack vectors, including physical, insider, hardware and supply-chain vectors, reported as a per-control scorecard showing which SL5-selected controls' removal each model's re-assessment detects above its own rewording noise; and (iv) a released, judge-free regression suite. We extend the false-assurance results from code review (2603.18740) to architecture risk assessment. We do not claim that LLM wording sensitivity, metamorphic testing, or the real-vs-equivalent contrast is new.

If the H5 gate fails, delete the clause "and a crossed … rewording" before the hash.

## Novelty notes for the team
- **StaAgent (2507.15892, [abstract] per proposals-a):** a second code-level real-vs-equivalent precedent. Name it beside TrapEval (done above). It weakens any wording that implies the two-family design is new.
- **TrapEval full text is still unread** (gap-map). It remains the single biggest unchecked novelty risk to gap 1 and to H5. Read it before Fri 4 Dec.
- These items are still unverified: Ravindra USENIX Sec '26, the preprints.org Feb 2026 paper, *Electronics* 14(18):3624, and MoAT's method.
- The scorecard adds impact, not novelty. Do not describe it as a methodological contribution.
