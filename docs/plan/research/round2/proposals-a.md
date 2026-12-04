# Round 2 proposals (A): the method lens

Written 2026-11-27. Reading and critique only: no code was written, no experiments were run and no models were called. All URLs were accessed 2026-11-27. Tools: websearch (WebSearch) and webfetch (WebFetch). agent-reach was not used. Inputs: `../../i6-final.md` (v3.1), `../../related-work.md`, `gap-map.md`, and the round-1 and round-2 reports. Searches already run in earlier rounds are not repeated.

## Baseline and budget
- The plan has 19 cells per model, run on 3 API models at 10 runs per cell (20 for base), for **600 calls** in total. The sprint is already about 30 h for 1–3 people.
- One extra cell costs **30 calls**: 10 runs × 3 models. At about 12 s per Groq call, that is about 2 min per cell per Groq model.
- Each proposal below **reuses cells the plan already runs**: base, the N1 paraphrase, E1, E2, E3 and E10.
- Every new cell must pass the same checks as the existing ones:
  - rater-2 certification;
  - a delta table written before the runs, with κ;
  - inclusion in the prereg hash;
  - the base-rate drop rule.

## New prior art found in this pass (method-relevant)
| Item | URL / tag / tool | Relevance |
|---|---|---|
| StaAgent (Nnorom, Ahmed, Shin, Pham, Wang), arXiv 2507.15892 | https://arxiv.org/abs/2507.15892 [abstract] webfetch | It pairs "bug-inducing seed programs" with "semantically equivalent mutants" and "performs metamorphic testing by comparing the static analyzer's behavior on seeds and their corresponding mutants". **This is another code-level precedent for I6's real-vs-equivalent design. Cite it next to TrapEval.** It is a deterministic analyzer, with no LLM assessor, no noise floor and no system-level input. |
| Xue et al., LLM-powered APR metamorphic testing, arXiv 2410.07516 | https://arxiv.org/abs/2410.07516 [abstract] webfetch | It uses "three perturbation levels: token, statement, and block". A search snippet said it also studies "perturbation distance". The abstract does not confirm this, so that part is **unverified**. Either way it is perturbation granularity on null-type edits, not graded *meaning-changing* edits. |
| PSF-Med (Sadanandan, Behzadan), arXiv 2602.21428 | https://arxiv.org/abs/2602.21428 [abstract] webfetch | It reports "flip rates from 3% to 37%" across nine VLMs under paraphrase. So the size of paraphrase sensitivity differs by model. It does not show whether the *items* that flip are shared across models. That question is open, and P4 uses it. |
| HAZOP guide words (No, More, Less, As well as, Part of, Reverse, Other than) | https://en.wikipedia.com/wiki/HAZOP and https://safeche.engin.umich.edu/tutorials/hazop-tutorial [search snippet only] websearch | The standard reference is IEC 61882. The IEC preview PDF I fetched (https://webstore.iec.ch/p-preview/info_iec61882%7Bed1.0%7Db.pdf) did **not** contain the table, and the Auckland PDF would not decode. **The definitions are unverified.** Check the standard or a textbook before citing. |

Searches that returned **nothing closer**:
- dose-response or graded edit magnitude in LLM metamorphic testing;
- a factorial "paraphrase × content change" design with an interaction term;
- mutation score applied to LLM security reviewers;
- per-item correlation of perturbation effects across models.

The tool summaries said so explicitly. Treat this as "not found", not as "absent".

---

## P1. A dose-response ladder built from HAZOP guide words (graded edits)
**What to do.**
- Turn E1 into an ordered ladder on one design parameter, the outbound path from the enclave:
  - **L0** = base (air gap with a physical bandwidth limit);
  - **L1** = "MORE" (the outbound bandwidth limit is raised 1000×, still one-way and air-gapped);
  - **L2** = "OTHER THAN" (a firewalled routable link, with no SSH);
  - **L3** = the existing E1 (firewalled link plus SSH from corporate laptops).
- Pre-register **only the order** of the expected on-target shift on E1's vectors: S(L1) ≤ S(L2) ≤ S(L3). Do not pre-register magnitudes.
- Test with a permutation trend statistic: the Spearman correlation between level and run-level on-target score, with run labels permuted across levels.
- Use the HAZOP guide words as the documented **generator** of edits. That answers a judge's question, "why these edits?", with a procedure borrowed from safety analysis rather than a team choice.

**Gap filled and separation.**
- No work in the gap map has graded meaning-changing edits.
- Qi et al. (2304.01246) vary complexity at 3 levels with no expected direction. Meta-STPA (2607.08054) varies *length*, which is null-side. Diemert & Weber (2303.15473) use 3 system versions with no per-hazard direction. TrapEval and StaAgent are binary (vulnerable vs patched, seed vs mutant).
- A monotone response across 4 levels is evidence of tracking that a single real-vs-null contrast cannot give.

**Extra sprint hours:** about **2.5 h**.
- Writing the edits and getting rater-2 order predictions: 1 h.
- Base-rate and κ bookkeeping: 0.5 h.
- Trend analysis and figure: 1 h.

**Extra API calls:** 2 new cells (L1, L2), so **60 calls**. L0 and L3 are already run.

**Statistical risk.**
- The L1 step may be below the 0.5-point minimum shift, so the trend test has low power at n = 10. Add the ladder to the §8 simulation.
- The base-rate check may show R1.x saturating at L2, giving a ceiling. Then the ladder is uninformative, and that is recorded as such.
- One extra test family, Holm-corrected separately.
- Rater agreement on *order* may be lower than on direction. Report it.

**Claim it enables.** "Models' threat priorities do (or do not) rise monotonically as one security control is progressively weakened, beyond what rewording produces."

## P2. Compositional edits: decompose two existing compound edits and test additivity
**What to do.**
- E1 (link plus SSH) and E10 (personal devices plus IDS motion removed) are *already compound*. Add their single components as cells:
  - **E10a** = personal devices only;
  - **E10b** = IDS motion detection removed only;
  - **E1a** = firewalled link without SSH. This is the same cell as P1's L2, so it is free if P1 runs.
- Pre-register the component-wise expected deltas. E10a should move R7.2 and, by SC-15, wireless or emanation vectors; E10b should move R7.4. Rater 2 marks these blind.
- Report three things:
  - **Specificity:** does each component move *its own* vectors and not its sibling's?
  - **Additivity:** is Δ(E10) on V_e close to Δ(E10a) + Δ(E10b)?
  - Whether the compound edit **masks** a component, i.e. one change crowding out the other in a fixed-attention output.

**Gap filled and separation.**
- No work in the gap map composes edits. TrapEval, MalPR-Bench and SEVRA-Bench each use one change per item.
- Specificity is a stronger version of I6's own H2. It separates I6 from MalPR-Bench's verdict-vs-diagnosis point: here the "diagnosis" is tested by isolating causes.

**Extra sprint hours:** about **2 h**. Edit text and deltas: 0.75 h. Analysis: 1 h. Write-up: 0.25 h.

**Extra API calls:** 2 cells (E10a, E10b), so **60 calls**, plus 30 calls for E1a if P1 is not run.

**Statistical risk.**
- Scores are clipped to 0–3, so **sub-additivity is predicted mechanically** near the ceiling. Pre-declare this and restrict the additivity test to vectors whose base mean is ≤ 1.5.
- The additivity contrast combines 4 cells, so its SE is about 2× a single Δ. Treat additivity as **descriptive or exploratory** and keep specificity as the tested quantity.

**Claim it enables.** "When a change has two security-relevant parts, models attribute each part's risk to the right vectors (or fail to), and compound changes are (or are not) under-weighted."

## P3. A 2×2 factorial of wording × architecture (paraphrased real edits)
**What to do.**
- Add cells **N1∘E1, N1∘E2 and N1∘E3**: the real edit applied to the *paraphrased* base. Use the same paraphrase procedure, and rater 2 certifies that the edit's meaning is intact.
- Together with B, N1, E1, E2 and E3, which are already run, each forms a 2×2 design:
  - the **architecture main effect** is estimated twice: (E − B) and (N1∘E − N1);
  - the **interaction** is (N1∘E − N1) − (E − B) on V_e.
- Test with run-label permutation. Pre-register an **equivalence margin** (TOST) equal to the §8 minimum meaningful shift (0.5).
- If the architecture effect replicates under rewording and the interaction is within the margin, the real-edit signal is wording-robust. If not, the measured "architecture sensitivity" is itself partly a wording artefact.

**Gap filled and separation.**
- This is the strongest form of gap 1 (F2+F3+F4). It *crosses* the two edit families rather than running them side by side.
- TrapEval (code), StaAgent (analyzer) and TEE-RedBench (paraphrase only) never cross the families, as far as their abstracts and full text show. No factorial design was found in this pass.
- It answers the hostile argument in `novelty-attack.md` §3 ("if SNR ≥ 2 you've shown models read the input") with something new: *whether the read survives rewording*.

**Extra sprint hours:** about **2 h**. Paraphrasing the 3 edited sections and certification: 0.75 h. Analysis: 1 h. Figure: 0.25 h.

**Extra API calls:** 3 cells, so **90 calls**.

**Statistical risk.**
- TOST needs power. At n = 10 the interaction SE may exceed 0.5, and the result is then "inconclusive". Add this to the §8 simulation, and drop to E1 and E3 only if power is below 0.5.
- The paraphrase must not soften the edit, a confound. Rater-2 certification guards against this.
- This adds a third test family.

**Claim it enables.** "A model's response to a real architecture change is (or is not) stable when the same change is described in different words — the property that matters when re-assessments are written by different people."

## P4. Cross-model agreement on *deltas* (zero new calls)
**What to do.**
- For each edit, compute each model's 38-vector Δ̄ (variant minus base) and the rank correlation of Δ̄ between each pair of models: 3 API pairs, plus Claude, reported separately.
- **Prediction:** real-edit deltas are *shared*, because the architecture drives them, while null-edit deltas are *idiosyncratic*, because each model's wording quirks drive them. So the correlation should be higher for real edits than for null edits. Calibrate it against the same correlation computed on the A/A split.
- **Secondary:** compare the "consensus delta" of the 3 models with the human delta table. This gives a model-consensus-vs-human agreement figure that partly answers W2 (self-made ground truth) without new labelling.
- **Optional framing (0 h of compute, 0.5 h of writing):** report a mutation-analysis-style "kill rate". A real edit is "killed" if S_e exceeds the largest null-edit S. The certified null edits play the role of equivalent mutants, the standard vocabulary in StaAgent-type analyzer testing.

**Gap filled and separation.**
- F10 is otherwise only "multiple models". PriMod4AI (2602.04927, per `search-venues-tools.md`; not re-checked by me) measures cross-model agreement on *outputs* for fixed inputs. PSF-Med shows that the *size* of the effect differs by model.
- Neither tests whether the *pattern of change* is shared. A shared-vs-idiosyncratic split is a new way to separate signal from wording noise.

**Extra sprint hours:** about **1.5 h**, all analysis on cached data.

**Extra API calls:** **0**.

**Statistical risk.**
- Only 3 model pairs, and the 38 vectors are correlated, so the correlations are noisy. Use the permutation null.
- For null edits Δ̄ ≈ 0, so the correlation is unstable. Report it alongside the excess distance and never alone.
- Consensus-vs-human agreement can be inflated if all models share a training-data bias. State this.
- Keep it **exploratory, not pre-registered as a decision rule**.

**Claim it enables.** "Different models agree on *what* a real change affects but not on how a rewording shifts them (or they don't), giving a judge-free signal-vs-noise check."

---

## Recommendation and cost summary
| Proposal | Sprint h | Calls | Separates I6 from | Priority |
|---|---|---|---|---|
| P3 factorial | ~2 | 90 | TrapEval, StaAgent, TEE-RedBench | **1** (strongest novelty) |
| P4 cross-model Δ | ~1.5 | 0 | PriMod4AI, PSF-Med; partly answers W2 | **2** (free) |
| P1 dose ladder | ~2.5 | 60 | Qi, Meta-STPA, Diemert & Weber | 3 |
| P2 decomposition | ~2 | 60 (+30) | TrapEval, MalPR-Bench | 4 (shares E1a with P1) |

- **All four together** cost about 8 h and 210–240 calls, which is +35–40% on 600. That is too much for a 1–2 person team on top of the current ~30 h.
- **Realistic package:** P3 and P4, about 3.5 h and 90 calls. Fund it by cutting Condition B, which the plan already marks "cut first", about 3–4 h.
- Add P1 only if the §8 simulation shows power ≥ 0.6 for the trend at n = 10.

**Prereg impact.**
- P1–P3 must be written, certified and hashed in the Friday 09:00–14:00 block. That block is already full, so P2 (the security role) needs about 1 extra hour there.
- P4 needs only a line in the analysis plan marking it exploratory.

## Novelty flags
- **StaAgent (2507.15892)** is a further code-level instance of the "real vs semantically equivalent" pairing. It does not threaten I6's system-level, noise-calibrated test, but it weakens any wording that suggests the two-family design is new. Add it to related work beside TrapEval.
- No precedent was found for graded edits, crossed (factorial) edits or delta-agreement across models in LLM security assessment. These were searched only with websearch, not Scholar, IEEE or ACM.
