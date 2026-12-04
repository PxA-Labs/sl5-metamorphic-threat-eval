# Round 2: gap map (feature matrix of the works closest to I6)

Written 2026-11-27. Reading and critique only. No code was written and no models were called. All URLs were accessed 2026-11-27. Each source key below gives its URL, how much of it was read ([full] or [abstract]) and the tool used. On this pass I re-checked five abstracts with webfetch: TrapEval, 2603.18740, Sclar, SEVRA-Bench and Meta-STPA. Every other cell rests on the round-1 or round-2 file named in its source key. **"unv."** means the item was not stated in the text we read. It does not mean "absent". Recheck those cells against the full text before citing.

## Sources (key → URL, tag, tool)
| Key | Work | URL | Tag / tool | Read by |
|---|---|---|---|---|
| SCL | Sclar et al., ICLR 2024, 2310.11324 | https://arxiv.org/abs/2310.11324 | [abstract] / webfetch | this pass; novelty-attack |
| TMO | ThreMoLIA, 2504.18369 | https://arxiv.org/html/2504.18369 | [full] / webfetch | prior-work-metamorphic-security |
| TEE | TEE-RedBench, 2602.19450 | https://arxiv.org/html/2602.19450 | [full] / webfetch | fulltext-closest-papers |
| POU | Pourhanifeh et al., 2605.10808 | https://arxiv.org/html/2605.10808 | [full] / webfetch | fulltext-closest-papers |
| TRP | TrapEval, 2601.22655 | https://arxiv.org/abs/2601.22655 | [abstract] / webfetch | this pass; prior-work-metamorphic-security |
| BIA | Alexopoulos et al., ICSE 2027, 2603.18740 | https://arxiv.org/abs/2603.18740 | [abstract] / webfetch | this pass |
| ACS | ACSE-Eval, 2505.11565 | https://arxiv.org/html/2505.11565 | [full] / webfetch | fulltext-closest-papers |
| MST | Meta-STPA (Tetteh et al.), 2607.08054 | https://arxiv.org/html/2607.08054 | [full] (§5, §10, §11; WebFetch summary) / webfetch | search-safety-analysis; abstract re-checked this pass |
| SEV | SEVRA-Bench, 2606.13757 | https://arxiv.org/abs/2606.13757 | [abstract] / webfetch | this pass; search-change-impact |
| MPR | MalPR-Bench, 2608.25730 | https://arxiv.org/abs/2608.25730 | [abstract] / webfetch | search-change-impact |
| PIN | Pinto et al., 2605.05424 | https://arxiv.org/html/2605.05424 | [full] (~100k of 121k chars) / webfetch | search-change-impact |
| QI | Qi et al., STPA with ChatGPT, 2304.01246 | https://ar5iv.labs.arxiv.org/html/2304.01246 | [full] (first 100k chars) / webfetch | search-safety-analysis |

## Feature matrix
Columns:
- **F1** security or threat-modelling task
- **F2** real meaning-changing edits
- **F3** meaning-preserving edits
- **F4** noise floor or A/A control
- **F5** pre-registered expected direction per item
- **F6** human ground truth with κ
- **F7** non-cyber coverage (physical, insider, supply chain)
- **F8** whole-system or facility input
- **F9** false-assurance edits
- **F10** multiple models
- **F11** released regression suite
- **F12** actually run

Cell values are Y, P (partial), N, or unv. (not stated in the text we read).

| Work | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F11 | F12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SCL | N (general NLP) | N | **Y** (format) | N, unv. | N | N | N | N | N | **Y** | P: FormatSpread is "proposed"; a release is not confirmed | Y |
| TMO | **Y** | N | P: MRs *proposed* only | N | N | N | N | P (LLM-app architecture) | N | N | N | **N** (proposal) |
| TEE | **Y** (32 threat-modelling prompts) | N | **Y** (5 paraphrases) | P: K=5 at T=0.7, but pooled with a max | N | P: 15 annotators, 96.32% raw agreement, **no κ** | P (TEE fault and microarchitectural caveats) | N (Q&A) | P (attestation-overclaim *label*, not an inserted edit) | Y (2) | unv. | Y |
| POU | **Y** (STRIDE classification) | N | N (prompt configurations, not input rewordings) | P: 10 runs at T=0.7, majority vote, no floor | N | P: hand-labelled by the authors, no κ | N (5G) | N (6 single threats) | N | Y (8) | unv. | Y |
| TRP | P (vulnerability detection) | **Y** (vulnerable vs patched, V2P) | **Y** (semantic-preserving perturbations) | N, unv. | P (labels known from the patch; not pre-registered) | N (LLM-assisted taxonomy) | N | N (code) | N | Y (5) | unv. | Y |
| BIA | P (code review) | P (CVE-introducing changes held fixed) | P (framing varies, code fixed) | unv. | P (detection should not change) | unv. | N | N | **Y** (5 framings; refinement attack) | Y (6, plus 2 pipelines) | unv. | Y |
| ACS | **Y** | N | P (IaC vs IaC+diagram code) | P: 3 runs at T=0, SEM | N | P: 2 engineers wrote the reference, no κ | N (AWS) | **Y** (100 architectures) | N | Y (6) | unv. | Y |
| MST | P (safety STPA, not security) | N | P (terse/original/verbose lengths) | P: 3 seeds at T=0, CoV ≤12% | N | N (self-derived reference) | P (physical *safety*) | **Y** (AEB, infusion pump, UAV) | N | Y (vendors) | unv. | Y |
| SEV | P (PR review) | P (reversed fixes; no clean pairs) | N | unv. | P | unv. | N | N | **Y** (15 framings: authority, prior approval) | Y (8 agents) | P (benchmark; release unv.) | Y |
| MPR | P (PR review) | **Y** (89 malicious PRs + 50 paired benign) | N | unv. | P (target vulnerability known) | unv. | N | N | N | unv. | P (benchmark; release unv.) | Y |
| PIN | **Y** (CIS risk assessment) | P (all-Yes/all-No answer sets) | N | P: 5 runs, averages only; no LLM SD | P (implied, not pre-registered) | P: human SDs, no κ | N | P (organisational questionnaire) | N | Y | unv. | Y |
| QI | P (safety STPA) | P (3 complexity levels; not directional) | N | N (variation noted only qualitatively) | N | P: 2 expert teams, no κ | P (physical safety) | **Y** (control structures) | N | N (ChatGPT) | unv. | Y |
| **I6 (plan v3.1)** | Y | Y (10 edits) | Y (N1–N5) | **Y** (20-run A/A, permutation) | **Y** (hashed delta table) | Y (2 raters, κ) | **Y** (RAND categories 6–9) | Y (one notional enclave) | Y (FA1, FA1+V, FA2) | Y (3 + Claude) | Y (planned) | **N (planned)** |

## Gaps: feature combinations no listed work covers
1. **Real edits + meaning-preserving edits + a sampling-noise floor (F2+F3+F4).** No work in the matrix has all three.
   - TrapEval has F2 and F3, but its abstract mentions no repeated runs.
   - TEE-RedBench has F3 and a partial F4, but no F2.
   - Meta-STPA has a partial F3 and a partial F4, but no F2.
   - This is still I6's core gap.
2. **Pre-registered expected direction per item, with κ (F5+F6).** Nobody has this. The nearest is implicit direction from known labels: patches in TrapEval, a target vulnerability in MalPR-Bench.
3. **Whole-system input + real edits + null edits (F8+F2+F3).** Nobody has this. Qi has system variants without null edits; Meta-STPA has null-type variants without real edits.
4. **False-assurance edits measured against a null-edit noise floor (F9+F3+F4).** The FA papers (2603.18740, SEVRA-Bench) vary framing but state no meaning-preserving baseline or run noise. This makes I6's "FA vs null" comparison distinct.
5. **Security coverage of physical, insider and supply-chain threats with any perturbation design (F7+F2/F3).** Nobody has this. The only non-cyber cells are *safety* (Meta-STPA, Qi) or a partial TEE caveat.
6. **Pre-registration of any kind.** No listed work states it.

## Weaknesses: features close works have that I6 lacks
| # | Weakness | Who has it | Suggested response |
|---|---|---|---|
| W1 | **One base system** (n = 1 architecture). | ACSE-Eval: 100 architectures. SEVRA-Bench: ~1000 PRs. TrapEval: a dataset of pairs | Say this plainly in the limitations. A cheap mitigation is a second small base (e.g. an inference data centre) with 3 edits and 2 null edits, if time allows. |
| W2 | **Self-made ground truth.** Expected deltas are judgements, and rater 1 is the team. | TrapEval, MalPR-Bench, SEVRA-Bench and 2603.18740 use real CVEs or patches as *objective* ground truth | Keep the SL5/RAND citation per delta (plan §7.5). Use a rater outside the team if possible. Report raw agreement as well as κ (SAFARI's practice, search-safety-analysis). |
| W3 | **Only 2 raters.** | TEE-RedBench: 15 blinded annotators. Qi: 2 expert teams | Report it as a limitation. Add a third rater for the null-edit certification only. |
| W4 | **Weaker frontier and agent coverage.** Main models are nemotron, gpt-oss and qwen; Claude gets 5 runs only. | TEE-RedBench: Claude Opus and ChatGPT. 2603.18740: Claude Code and CodeRabbit pipelines. SEVRA-Bench: 8 agents | Do not generalise to frontier tools. Name the shipped tools (NexusAI, Threat Designer replay) as untested. |
| W5 | **Prioritisation, not discovery** (Condition A gives the model the checklist). | ACSE-Eval and Adamov score discovery or coverage | Condition B covers this partly. Do not cut B silently. |
| W6 | **No adversarially optimised framing.** FA edits are fixed sentences. | 2603.18740 refinement attack (32/33) | Present FA as a *naive* assurance test, i.e. a lower bound on the effect. |
| W7 | **No terse or shortening null edit.** N4 only adds text. | Meta-STPA §11 (terse/original/verbose) | Consider a terse N6, or note the asymmetry. |
| W8 | **No failure taxonomy or mitigation arm.** | TrapEval: reasoning-failure taxonomy. TEE-RedBench: a defence pipeline (−80.62% failures) | Optional: average over k runs as a cheap mitigation, reported descriptively. |
| W9 | **Not run yet.** Every other row except ThreMoLIA reports results. | — | The "first we found" claim holds only once there are results. |

## Threat check
**No round-2 find runs I6's core test.** That test is: on a system description given to an LLM assessor, compare its sensitivity to real meaning-changing edits against its sensitivity to meaning-preserving edits, calibrated by run-to-run noise. Stated plainly, item by item:
- **TrapEval (2601.22655)** runs the same *two-family design* (real vs preserving), but on code, with fine-tuned classifiers, and with no noise floor stated in its abstract. It is the closest to doing the core test. **Its full text has never been read**, in either round. Read it before the sprint to confirm it has no repeated-run or noise analysis.
- **Meta-STPA (2607.08054)** does only the null side (verbosity changes UCA counts) and adds seed variance. It is a safety task with no real edits, and it pre-empts the *premise* of H1, not the test.
- **SEVRA-Bench (2606.13757)** and **2603.18740** do only the FA side, at PR level. FA2 is an extension of them, not a new finding.
- **MalPR-Bench (2608.25730)** and **Pinto (2605.05424)** do only a partial real-change side, with no null edits.
- **Unresolved, could still threaten:**
  - Ravindra's USENIX Sec '26 talk: content locked.
  - The preprints.org Feb 2026 paper on "prompt-level noise in security-analysis tasks": HTTP 403.
  - *Electronics* 14(18):3624, which reports a "wording variation" result in functional safety: HTTP 403.
  - SL5 Project MoAT: method undisclosed.
  - All four are from round-2 files and are unverified.

**Verdict:** this pass does not change the round-1 verdict of "partially novel". The novelty rests on gaps 1, 2 and 4. W1 and W2 are the weaknesses a judge is most likely to press.
