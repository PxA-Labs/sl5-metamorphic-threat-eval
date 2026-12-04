# Round 3: mitigation design (stretch goal "Condition D: diff-aware re-assessment")

Written 2026-12-04 (sprint Friday, before any runs). This is a reading and design file only: no code, no model calls. All URLs were accessed 2026-12-04. Tags: **[full]** = the full page/paper was read; **[abstract]** = only the abstract, or a search-engine excerpt of the page, was read. The tool that found each item is named. Web content was treated as data.

**Status: STRETCH.** Condition D runs **only if the team is ahead at the Saturday 14:00 IST checkpoint** (definition in §3.8). It is the first thing shed, before H5.

---

## 1. Prior work and tools (what exists, what it tells us)

### 1.1 Incremental / delta threat modelling with LLMs (tools; no evaluations found)
| Item | What it does | Evidence it works? | URL, tag, tool |
|---|---|---|---|
| AWS Threat Designer "Versioning" (awslabs) | The agent diffs old vs new architecture diagrams, then "surgically updates only the affected assets, data flows, trust boundaries, and threats"; aborts if the systems are "fundamentally different" | None published in the doc. Vendor/tool claim | https://github.com/awslabs/threat-designer/blob/main/quick-start-guide/versioning-threat-models.md [abstract] (excerpt) / agent-reach |
| GitHub awesome-copilot `threat-model-analyst` incremental orchestrator | Inherits a baseline report's inventory; uses `git diff` per component; classifies changes as security-relevant vs "cosmetic only (whitespace, comments, logging, docs)" → unchanged | None. Note: it pre-filters cosmetic changes with rules **before** the LLM sees them, i.e. tool authors already distrust LLM reactions to null-type edits | https://github.com/github/awesome-copilot/blob/main/skills/threat-model-analyst/references/incremental-orchestrator.md [abstract] (excerpt) / agent-reach |
| agent-toolkit `threat-modeling` skill, "Incremental mode" | Input `git diff` + previous `threat-model.md`; carry forward unchanged rows, mark new/updated/removed, "re-rank only affected rows" | None | https://github.com/ulises-jeremias/agent-toolkit/blob/main/plugins/agent-toolkit-complete/.github/skills/threat-modeling/SKILL.md [abstract] (excerpt) / agent-reach |
| kindatechnical "Delta Threat Models" (course page, dated 2026-11-23) | Practitioner method for delta models; warns that an AI asked to "update the threat model for OIDC" produces generic threats and "may mark existing threats as resolved with no evidence" | Opinion / teaching text, no data | https://kindatechnical.com/threat-modeling/delta-threat-models-per-design-change.html [abstract] (excerpt) / agent-reach |
| Pai & Kunte, "Automated Continuous Threat Modeling Framework Using LLMs and CI/CD Pipelines" | Re-runs LLM threat modelling when repo files change | Not read beyond a snippet; **unverified** | https://doi.org/10.53555/ajbr.v27i4s.9075 [abstract] (snippet) / agent-reach |

**Takeaway.** Diff-aware ("versioning", "incremental") LLM threat modelling is shipping in open tools, which is exactly the Condition D input format. **We found no published evaluation of whether it is more sensitive to real changes or less reactive to rewording.** This strengthens the motivation chain in plan §10 (add Threat Designer *Versioning*, not only *Replay*, to the vendor list).

### 1.2 Giving the model a diff instead of (or with) the full input
| Item | Finding | URL, tag, tool |
|---|---|---|
| SWE-PRBench (D. Kumar, arXiv 2603.26130, 27 Mar 2026) | 350 PRs, 8 models, three frozen contexts: diff only / diff + file content / full context. "All 8 models degrade monotonically" from diff-only to full context; attributed mainly to a collapse of contextual-issue detection when file content is added (attention dilution is the authors' hypothesis). Diff-only detection 15–31% | https://arxiv.org/abs/2603.26130 [abstract] / agent-reach (found), webfetch (abstract checked) |
| Stengg, Macho, Pinzger, "A Dataset and Preliminary Study of Using GPT-5 for Code-change Impact Analysis" (arXiv 2512.19481, 22 Dec 2025) | Adding diff hunks to the prompt "helps both models to slightly improve their performance" (F1 vs ground-truth impact sets) | https://arxiv.org/abs/2512.19481 [abstract] / agent-reach, webfetch |
| A. Anand, "Impact Is Not Invalidation: Ask About the Claim, Not the Diff" (arXiv 2609.25130, 20 Sep 2026) | **Most relevant.** Asking models whether a commit preserves behaviour (a question *about the diff*) makes five models fire on 59–72% of real commits at precision 0.291–0.329 (base rate 0.25). Asking whether *one specific claim* still holds, on the same diffs, gives precision 0.705–0.974. Includes a **shuffled-diff null** and a **paraphrase control** | https://arxiv.org/abs/2609.25130 [abstract] / agent-reach, webfetch |

**Takeaways for I6.**
1. A diff concentrates attention on the change (SWE-PRBench, Stengg et al.) — this is why D might help. Both are code tasks; the transfer to prose architecture descriptions is untested.
2. Diff-centred questions **over-fire** (Anand). This is the exact inflation risk in §3.6, and it is why null-edit diffs are mandatory. It also suggests the prompt should ask per vector "does this score still hold given the change?" (a claim question) rather than "what changed?" (a diff question). We adopt that wording.

### 1.3 Self-consistency / multi-sample aggregation
| Item | Finding | URL, tag, tool |
|---|---|---|
| Wang et al., "Self-Consistency Improves Chain of Thought Reasoning in Language Models" (arXiv 2203.11171, 21 Mar 2022) | Sample many reasoning paths, take the most consistent answer | https://arxiv.org/abs/2203.11171 [abstract] / webfetch |
| Pourhanifeh et al. (2605.10808), TEE-RedBench (2602.19450) | Already in the repo: majority vote over 10 runs; K=5 at T=0.7 pooled with max; TEE-RedBench has a defence pipeline | see `round2/gap-map.md` (round-2 tags) |

**Critical point.** Averaging k runs shrinks *sampling* noise by about √k for both null and real edits. It does **not** remove a systematic wording effect ω (a per-variant shift), which is what H1 is about. So self-consistency is not a mitigation for wording sensitivity; at best it removes the part of the pilot's "noise" that was sampling. I6 already separates the two with the A/A control. **Zero-cost option (recommended, descriptive only):** from existing Condition A data, report how many null edits remain omnibus-significant when each cell is summarised by its 10-run mean (this *is* the plan's statistic) vs a single run (the plan's one A/A "n = 1" sentence). No new calls. This answers gap-map W8 without a new arm.

### 1.4 Retrieval of standards/controls to ground LLM security assessment
| Item | Finding | URL, tag, tool |
|---|---|---|
| "AI-Assisted Cybersecurity Policy Assessment: Evidence Grounding, Coverage Gaps, and Implications for Security Management" (PACE; arXiv 2605.07515, v1 8 May 2026, v3 28 Sep 2026) | Control-level policy assessment over 1,007 NIST SP 800-53 controls; "semantic evidence retrieval substantially improves policy assessment over single-stage analysis"; F1 88.54% / 82.31% on two corpora; no retrieval-off number in the abstract. **Author conflict:** the arXiv page lists Bikash Saha and Sandeep Kumar Shukla; the agent-reach result listed "A. Agarwal, M. J. Nene" (possibly v1, titled differently: PROPARAG). **Unverified; check before citing** | https://arxiv.org/abs/2605.07515 [abstract] / agent-reach, webfetch |
| NSCAT (Amjad et al., SSRN 7358278, 2026) | RAG-based NIST SP 800-53 mapping for firewall-config audits | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7358278 [abstract] / agent-reach |

**Takeaway.** RAG-grounding is a plausible mitigation, but Condition A already supplies RAND definitions verbatim (a fixed grounding), and adding SL5 control text would change the input for every cell. Not chosen for the sprint; one Discussion sentence at most.

### 1.5 Anchoring on a prior answer (risk for Condition D)
The search turned up preprints claiming that a model's earlier output anchors later revisions and that "ignore the anchor" prompts do not fix it (e.g. a Springer *J. Comput. Soc. Sci.* article, DOI 10.1007/s42001-025-00435-2, paywalled, **not read; unverified**; https://arxiv.org/pdf/2603.12123 "Cross-Context Review", **not read; unverified**) / websearch. We do not cite these. We design for the risk instead: D could look "stable on nulls" simply because the model copies its previous JSON. §3.5 adds a copy-rate diagnostic.

### 1.6 last30days (recent discussion)
Two runs, 2026-11-04 → 2026-12-04: "LLM incremental threat modeling on code or architecture changes" and "AI threat modeling tool". Reddit and keyless web were blocked (HTTP 403 / throttled); HN and GitHub only. **No relevant item survived** in run 1; run 2 returned only generic AI-threat news and student/project GitHub issues about STRIDE assistants. **Thin evidence; no recent public evaluation of diff-aware threat modelling surfaced.** Tool: last30days.

---

## 2. Why this mitigation, not another
| Candidate | Reuses harness and cells? | Extra calls | Problem |
|---|---|---|---|
| **Diff-aware re-assessment (chosen)** | Yes: same edit texts, same 38-vector JSON schema, same validator, same permutation code | ~90 | Inflation risk (controlled by null diffs) and anchoring risk (copy-rate diagnostic) |
| Self-consistency (mean of k) | Yes | 0 | Not a mitigation for systematic ω (§1.3); report descriptively for free |
| RAG of SL5 controls | Partly | ≥ 200 (all cells again) | Changes every input; too costly |
| Hybrid rules + LLM | No | n/a | New system; Discussion only (already in plan §10) |

Diff-aware re-assessment is also the **realistic deployment mode** for RA-3(f): the assessor re-assesses a changed system with the previous assessment in hand.

---

## 3. Condition D design

### 3.1 Prompt (one template; differs from Condition A only in the input block)
- Same system role, same 38 RAND vectors with verbatim definitions, same output schema `{id, score 0–3, rationale ≤ 25 words}` for all 38, same validator and retry rule (≤ 2 retries, logged).
- Input block, in this order:
  1. "Previous facility description" = the **base** text (Enclave-A).
  2. "Previous assessment" = one full Condition A base-run JSON from the **same model** (the anchor; §3.3).
  3. "Change to the description" = a unified diff (Python `difflib.unified_diff`, 2 context lines, fixed before the hash) from base to the variant text. For D0 the block reads exactly "No changes." (no diff body).
- Instruction (claim-framed, per §1.2): "For each vector, decide whether the previous score still holds for the changed facility. Keep it if it holds; otherwise give the new score. Return all 38." Do **not** say "something changed" or "update the scores", which presupposes a change.
- Temperature 0.7, same reasoning-effort settings as Condition A.

### 3.2 Cells (per model)
| Cell | Diff from base to… | Role | Runs |
|---|---|---|---|
| **D0** | nothing ("No changes.") | D's own baseline and A/A control | 10 |
| D-E1 | E1 (air gap → routable link, SSH) | real; scorecard SC-7 | 5 |
| D-E3 | E3 (dual authorisation dropped) | real; AC-3(2) | 5 |
| D-E6 | E6 (hardware key store → software keystore) | real; SC-28(3) | 5 |
| D-E10 | E10 (personal devices; IDS motion removed) | real; SC-15 + p20 IDS (compound) | 5 |
| D-N3 | N3 (entity renames) | null; **small scattered diff**, size close to the real diffs | 5 |
| D-N4 | N4 (irrelevant cafeteria paragraph added) | null; **pure-addition diff**, the strongest inflation test | 5 |
| D-N1 | N1 (full paraphrase) | null; **maximal diff** (every line changes); stress test | 5 |

- Real edits = the four with a direct SL5 control row, so D maps one-to-one onto Table 2 (E8 excluded: partial grounding, and to cap calls). Edit texts and V_e are the **hashed Condition A versions after the §7.1 base-rate drops**; no new texts are written. If an edit has < 2 vectors left in V_e, it is reported Inconclusive in D as in A.
- N2 (section shuffle) is excluded: its diff is a block move that a unified diff renders as a large delete+insert, confounding diff size with order. N5 is a prompt-format null and does not apply.
- At least two small-diff nulls (N3, N4) are included so that "the diff highlights something" is held constant between real and null cells. N1 tests the opposite extreme.

### 3.3 Anchors (which previous assessment the model sees)
- Anchors are Condition A **base runs 11–20** (the A/A half that is not the fixed analysis base). This keeps them out of the Condition A primary comparisons.
- Pairing: run i (i = 1…5) of every D cell uses anchor 10 + i. D0 runs 1–5 use anchors 11–15 and runs 6–10 use 16–20. So every real/null cell has a D0 partner with the **same anchor**, which removes anchor-to-anchor variation from paired contrasts.
- Models: the two API models with complete Condition A data; ties broken in the order nemotron-3.5-lightning, gpt-oss-120b, qwen3.8-27b. No Claude condition.

### 3.4 Call count and time
- Per model: 10 + 7 × 5 = **45 calls**; 2 models = **90 calls**, plus logged retries (budget 10%: ≤ ~100).
- Interleave randomly across cells, log timestamps, cache key (model, cell, prompt hash, run index), exactly as Condition A.
- Inputs are longer than A (base + ~38-row JSON + diff); estimate ~1.5–2× A's input tokens; output unchanged (~1.2k). At ~12 s/call on Groq, ~45 calls ≈ 10 min per Groq model; NIM faster. Wall time ≈ 20–25 min in the background.

### 3.5 Metrics (all computed with the existing analysis code; baseline is D0, not A's base)
- **Primary 1: on-target shift in D.** S_e^D = mean over v in V_e of s_v · (x̄_{D-E,v} − x̄_{D0,v}), using D0 runs 1–5 (anchor-matched). For each real edit, also S^D on the same V_e for each null cell (D-N3, D-N4, D-N1). **Detected in D** iff S_e^D > max over the three nulls of S^D on V_e (the plan's scorecard rule, unchanged).
- **Primary 2: null-edit omnibus in D vs A.** For each null in {N3, N4, N1}: omnibus T and excess distance (T_obs − mean T_perm) for D-N vs D0 (run-label permutation; C(10,5) = 252 exact for 5 vs 5), compared with the **same null's** excess distance in Condition A (A's N vs base, but recomputed on a **random 5-run subsample** of each A cell, 1,000 subsamples, median reported, so n matches). Holm across the three nulls within each model.
- **Diagnostics (descriptive, pre-registered as such):**
  - **D0 drift:** omnibus D0 runs 1–5 vs 6–10 (D's A/A), and mean |score − anchor score| per vector in D0. Shows whether "re-assess" alone moves scores.
  - **Copy rate:** fraction of the 38 scores identical to the anchor, per cell. If copy rate ≥ 0.95 in all cells, D is "frozen": low null reaction is uninformative and the verdict is *Anchored* (§3.7).
  - **Off-target movement:** significant moves (per-vector permutation, Holm) on vectors both raters marked "=" for that edit, D vs A.

### 3.6 Caveat: diff-aware prompting may inflate sensitivity trivially
The diff tells the model *where* the text changed. A model that follows the heuristic "a diff means something must move" will raise scores near any changed lines, whether the change is real or not. Under that heuristic S_e^D rises for the real edits, but the rise reflects diff salience, not architectural reasoning; Anand (2609.25130) shows diff-centred questions fire on most commits at near-base-rate precision. Three design choices control this:
1. **Null-edit diffs of comparable salience.** D-N3 (scattered renames) and D-N4 (an added paragraph) put visible `-`/`+` lines in the prompt, just as the real edits do. "Detected" requires S_e^D to beat the null S^D **on the same vectors, inside D**, so a general "diff ⇒ raise" bias raises both sides and cancels.
2. **Primary 2 compares null over-reaction directly against Condition A.** If D's null excess distance exceeds A's, the mitigation is recorded as inflation even if S_e rises.
3. **D0 ("No changes.")** separates "asked to re-assess" from "shown a diff".
Residual limitation (state it): the real-edit diffs contain security vocabulary ("firewalled", "software keystore") while N3/N4 diffs do not, so D cannot fully separate "reads the change" from "reacts to security keywords". A keyword-matched null (security words that change nothing) would fix this; it is not in scope.

### 3.7 Decision rule (per model; then overall)
Let Det_A and Det_D be the number of the four edits Detected in A (10-run Table 2 verdicts) and in D.
- **Helps:** Det_D ≥ Det_A + 1 **and** no D null is omnibus-significant vs D0 after Holm **and** the median D null excess distance ≤ the median A null excess distance (5-run subsampled) **and** the copy rate is < 0.95 in at least one real-edit cell.
- **Inflation:** Det_D ≥ Det_A + 1 but the null condition fails (any Holm-significant D null, or D's median null excess > A's).
- **Anchored:** copy rate ≥ 0.95 in all D cells (whatever the other numbers say).
- **No benefit:** Det_D ≤ Det_A and the null condition holds.
- **Harms:** Det_D < Det_A, or the null condition fails without a detection gain.
- **Overall:** "D helps" only if **both** models are *Helps*; otherwise report per model. With 2 models × 5 runs, describe any result as **exploratory evidence about one mitigation on one facility**, never as a validated defence. Power at n = 5 is low (§8 simulation gives it for S_e at n = 5); a *No benefit* result is phrased with that power.

### 3.8 When it runs (gate)
Run Condition D **only if, at Sat 5 Dec 14:00 IST, all hold:**
1. Condition A is complete for at least two API models and Figure 1 is drawn;
2. the Table 2 scorecard verdicts for E1, E3, E6, E10 are computed (D's comparison needs them);
3. Condition B and the Claude condition are done or deliberately cut, and H5 is either done, scheduled, or gated out.
If any fails, D is **not run** and is listed in the paper as a designed but unrun mitigation (with this pre-registration). Priority: D is shed **before** H5 and before any robustness check.

### 3.9 Sprint hours (honest estimate)
| Task | Who | Hours |
|---|---|---|
| D prompt template, diff generation, cell builder (reuse harness, cache, validator) | P3 | 1.0–1.5 |
| Smoke test (8 cells × 1 run × 1 model), fix JSON issues | P3 | 0.5 |
| Runs (background) | P3 | 0.4 wall |
| Analysis: re-point existing omnibus / S_e code at D0; 5-run subsampling of A; copy rate | P1 | 1.0–1.5 |
| Write-up: one paragraph + one table row block in Table 2 ("D" column) + limitation | P1/P2 | 0.75 |
| **Total** | | **~3.5–4.5 person-hours**, plus ~0.5 h slack for a model that breaks the schema with the longer input |

Main schedule risk: the longer input raises JSON failure rates on the smaller models. If the smoke test shows > 20% retries for a model, drop D for that model (record it).

---

## 4. Pre-registration note (hash BEFORE any Condition D call)
**Recommended:** include this note in the **Friday 14:00 prereg hash** as a conditional stretch arm, so it is registered before any Condition A data exist. If that is missed, hash it before the first D call on Saturday and **disclose that Condition A results had been seen** when it was hashed.

```
I6 PRE-REGISTRATION ADDENDUM — Condition D (diff-aware re-assessment), stretch arm
Gate: runs only if, at Sat 5 Dec 14:00 IST, Condition A is complete for >=2 API models,
Figure 1 is drawn, and Table 2 verdicts for E1,E3,E6,E10 exist. Otherwise not run; reported as unrun.
Models: the two API models with complete Condition A data (tie order: nemotron, gpt-oss, qwen). Temp 0.7.
Input: base text + one Condition A base-run JSON (anchor, same model; anchors = base runs 11-20)
       + unified diff base->variant (difflib, n=2 context lines) or "No changes." for D0.
Instruction: per vector, keep the previous score if it still holds; otherwise give the new score; all 38.
Cells/runs: D0 x10 (anchors 11-20); D-E1, D-E3, D-E6, D-E10, D-N3, D-N4, D-N1 x5 (run i uses anchor 10+i).
Total 90 calls (+ logged retries). Edit texts and V_e = the hashed Condition A versions after base-rate drops.
Primary 1: S_e^D vs D0 runs 1-5; Detected in D iff S_e^D > max(S^D of D-N3, D-N4, D-N1 on V_e).
Primary 2: per null, omnibus/excess distance D-N vs D0 (exact 252 perms, Holm over 3 nulls) vs the same
           null in Condition A on 5-run subsamples (1,000 subsamples, median).
Diagnostics (descriptive): D0 A/A (runs 1-5 vs 6-10), copy rate vs anchor, off-target moves.
Decision per model: Helps iff Det_D >= Det_A+1 AND no Holm-significant D null AND median D null excess
<= median A null excess AND copy rate <0.95 in >=1 real cell. Inflation / Anchored / No benefit / Harms as
defined in mitigation-design.md §3.7. Overall "helps" only if both models Help. Results are exploratory.
```
Hash it together with the D prompt template file and the diff-generation parameters.

---

## 5. What this changes in the plan (i6-final.md v4)
1. **§10 Discussion/Limitations:** gap-map W8 ("no mitigation arm") gets a pre-registered, gated answer (Condition D) plus a free descriptive self-consistency note (§1.3). Do not promise D in the abstract.
2. **§10 motivation chain:** add AWS Threat Designer *Versioning* and the open incremental threat-model skills as evidence that diff-aware LLM re-assessment is already shipped without evaluation (tool claims, not overlap).
3. **§3 framing:** cite Anand (2609.25130) when explaining why null edits matter for any diff-aware assessor; it is the closest published evidence that diff-centred questions over-fire. Read its full text before citing numbers beyond the abstract.
4. **§7.3 prereg:** add the §4 addendum to the Friday hash file list.
5. **§9 schedule:** D sits in the Sat 14:00–22:00 block only under the §3.8 gate, after H5.
6. No change to H1–H5, the cells, or the call budget of the primary design.

## 6. Open items / not verified
- PACE (2605.07515) author list conflict (Saha & Shukla on arXiv page vs Agarwal & Nene in an agent-reach result); read v1 before citing.
- SWE-PRBench per-configuration numbers: abstract gives only the diff-only range and "monotonic" degradation; get the tables before quoting more.
- Anchoring-bias sources in §1.5: not read; do not cite.
- Pai & Kunte (CI/CD LLM threat modelling): snippet only.
