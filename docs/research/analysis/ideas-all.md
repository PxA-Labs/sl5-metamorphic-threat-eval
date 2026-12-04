# All ideas and what happened to them

Date: 2026-11-27.

**How the pipeline worked.** Ideas went through four steps in order:
1. Recon and the gap map (G1–G11).
2. About 20 raw ideas (R1–R20) consolidated into 10 (I1–I10), with 3 dropped at this step.
3. Four gauntlets: novelty, feasibility, dual-use and ground truth.
4. A 3-persona panel, then a tournament, then an independent review of the top 3, then pilots of #1 and #2.

**Caveats.**
- Every score below is an AI estimate.
- Prior work named for non-top-3 ideas was found by gauntlet agents through web search at snippet level. It was **not re-verified** in the final citation pass; see `citation-check.md`.

## Summary table

| Rank | ID | Title (short) | Gaps | Novelty | Feasibility | Ground truth | Dual-use | Panel mean (I/E/P) | Fate |
|---|---|---|---|---|---|---|---|---|---|
| 1 | I6 | Signal or Noise? (metamorphic test of LLM threat modellers) | G6, G7, G1 | pass 4 | pass 4 | 4 | 9 | 3.67 / 3.67 / 4.0 | **Top 1**. Piloted: ADJUST. Absorbs I8 and I9 |
| 2 | I10 | GPU/accelerator attack preconditions vs SL5 | G6, G7, G2, G3, G11 | pass 4 | pass 3 | 4 | 7 | 3.5 / 2.83 / 3.5 | **Top 2**. Piloted: ADJUST (reframe H1 → H0) |
| 3 | I4 | Retrodiction is not prediction (post-cutoff incidents) | G7, G6, G2, G8 | pass 3.5 | **fail 2.5** | 4 | 7 | 3.67 / 2.5 / 3.83 | **Top 3, rescoped** to a case study plus a prospective protocol. Not piloted |
| 4 | I3 | Can the AI reach the feedback path? (actor-swap audit) | G1, G3, G5 | pass 3.5 | pass 3.5 | 3 | 7 | 3.5 / 2.67 / 3.17 | **Plan B for slot 3** |
| 5 | I8 | Grading the graders (decoy judge-leniency audit) | G6, G3 | pass 3 | pass 4 | 4 | 9 | 2.67 / 4.0 / 3.83 | **Merged into I6** as the judge-calibration layer |
| 6 | I9 | TEE-sentence matched-pair overclaim test | G6, G7 | **fail 2** | pass 4 | 5 | 8 | 2.17 / 3.83 / 4.0 | **Merged into I6** as the false-assurance edit |
| 7 | I1 | Two keys, one window (common-mode feedback in multi-party controls) | G5, G1, G10 | **fail 2.5** | pass 3.5 | 4 | 8 | 2.5 / 2.67 / 4.0 | Not pursued |
| 8 | I5 | Would SL5 have broken the chain? (incident-to-control ledger) | G3, G8, G5, G1 | **fail 2.5** | pass 3.5 | 4 | 7 | 2.5 / 3.0 / 3.5 | Not pursued |
| 9 | I7 | Caught by whom? (insider detection sources vs vetting paths) | G10, G3, G5, G9 | pass 3 | **fail 2.5** | 3 | 7 | 3.0 / 2.0 / 3.33 | Not pursued |
| 10 | I2 | Safety vs security controllers at utility boundaries; undesignated sabotage roles | G2, G9, G5, G1 | pass 3.5 | **fail 2** | 3 | 6 (human check) | 3.17 / 2.0 / 2.67 | Not pursued; highest infohazard |

## Per-idea reasons

**I6 (top 1).**
- *Why kept:* it is the only design with a built-in noise floor (null edits plus reruns) and pre-registered expected deltas. Our searches found no prior metamorphic test of threat modellers. It is mostly automatable and won all 4 tournament matches.
- *Changes:* the reviewer found H2 incoherent, so it was rewritten. The pilot showed paraphrase noise ≈ edit signal and a judge precision of about 67%. The headline is reframed, presence scoring is added, and a fixed third-family judge is used.

**I10 (top 2).**
- *Why kept:* the deliverable (a residual-threat table mapped to controls) is useful even if the hypotheses fail. Its ground truth is external: each paper's own threat-model section.
- *Changes:* SL5 never says "single-tenant" (checked twice), so H0 becomes the headline: SL5 negates co-location only conditionally, through code approval.
- *Remaining risks:* a 2408.11601 Table 3 overlap that still needs confirming, and reading load (cap at 20–25 papers).

**I4 (top 3, rescoped).**
- *Why kept:* highest panel Impact. It answers the question judges ask most often ("how do we know what it missed?").
- *Problems:* the independent review and the citation check confirmed CISA AA26-281A has no AI content, Fireworks yields only about 6–10 units, and PentestEval was miscited. The pre/post bucket design is therefore dropped.
- *What remains:* a Fireworks case study plus a hash-committed prospective set. This is the most fragile of the three.

**I3 (plan B).**
- *Strength:* the structural rule (a control fails if an agent can reach its actuator, inputs, feedback or compliance record) is a real conceptual contribution.
- *Weaknesses:* there is no external oracle, SL5 control text is thin, the round-1/round-2 kappa comparison is confounded by learning, and a third independent rater is needed.
- *Fix:* narrow to about 25 controls with substantive guidance. Make H2 (named controls failing through a reachable feedback or record path) the headline.
- *Prior framing:* gauntlet sources found that "AI as insider" is an established framing, including Redwood Research and CSA work. Those sources are not re-verified.

**I8 (merged).**
- *Strengths:* clean execution, and the ground truth is mechanical (decoy type is known by construction).
- *Why merged:* judge leniency is an established area (2406.12624, 2603.06594 and 2609.08765, all verified to exist). As a standalone entry it is a side artefact, but it is most valuable as I6's calibration layer.

**I9 (merged).**
- *Why it failed novelty:* TEE-RedBench (2602.19450, verified) already reports LLM attestation overclaims.
- *What survives:* the matched-pair omission design and the NVIDIA vendor exclusions (quoted verbatim, verified). These live on as I6's false-assurance edit.

**I1 (dropped).**
- *Why:* the core claim, that approvers who share a UI or signing tool are not independent, is already widely published by practitioners about Bybit, WazirX and Radiant. These sources were found by the gauntlet and not re-verified: Trail of Bits, Safeheron, Cobo and Blockaid.
- *Design flaw:* H2's inclusion rule makes it nearly tautological.
- *What is salvageable:* the H1 text asymmetry. SL5's AC-3(2) guidance says "split-knowledge mechanisms or multi-party authorization workflows" with no requirement for independent feedback, whereas SC-29 requires diversity. This is a cheap side finding, or an add-on to I3.

**I5 (dropped).**
- *Why:* it reads as a variant of the tracks-page "map the controls" example. CIS Community Defense Model and CTID 800-53 mappings (not re-verified) already map attack data to controls. H1 is predictable.
- *The new piece:* SR covering service providers and registries less than hardware suppliers. The public record probably has too few hardware-supplier steps to test it.

**I7 (dropped).**
- *Why:* DOJ filings rarely state how a case was first detected, so unknowns will probably dominate. PERSEREC, Herbig and CERT may already report detection-source shares (not re-verified). Survivorship bias is fundamental, and the weights-versus-insight replay is a second project.
- *What could survive:* the SL5 vetting-path mapping is new and worth a small side note.

**I2 (dropped).**
- *Strengths:* a neglected area. The profile has no CP, no MA and no PE-9 to PE-18 (gauntlet-verified).
- *Why dropped:* it is several projects in one, and it may be pre-empted by the Comer & Young MIT STAMP 2026 deck (not re-verified; the PDF fetch failed). The H3 premise misreads PS-2's undefined phrase "security-critical infrastructure". It also has the highest infohazard of the set, because it amounts to a list of sabotage-capable roles.

## Dropped at consolidation (before the gauntlets)

| Raw idea | Reason |
|---|---|
| R7: Attribution hardening (hedged breach claims turn into "state actors stole weights") | Close to the tracks-page example "Is the summary faithful?" and to crowded LLM-CTI reliability work. The hedge-preservation check is reused to clean ground truth in I4 and I5. |
| R8: Lead time across languages (Chinese sources vs English threat intel) | Needs a fluent Chinese reader. Recon found Chinese coverage thin, so the result is likely null. |
| R16: The remote hire (DPRK IT-worker playbook vs SL5 controls) | The transfer to frontier labs is weak, the indicators are already public, and it overlaps I7. |

The remaining raw ideas (R1–R6, R9–R15, R17–R20) were merged into I1–I10 as shown in each idea's `merged_from` field in the workflow input.
