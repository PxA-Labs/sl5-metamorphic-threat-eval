# Independent Review: I6, I10, I4

Reviewer stance: an outside senior reviewer who has not seen how these proposals were produced. Rubric: Impact & Innovation (including whether the work is new to the field), Execution Quality and Presentation. Scores run from 1 to 5. Web checks were run on 2026-11-27, and the URLs are cited inline. Where I could not verify a claim, I say so.

---

## Ranking

| Rank | ID | Impact & Innovation | Execution Quality (likely, in 48h) | Presentation (of the proposal) | One-line verdict |
|---|---|---|---|---|---|
| 1 | **I6** Metamorphic testing of LLM threat models | 4 | 3 | 4 | The most novel and most falsifiable of the three. H2 is internally incoherent as written and must be fixed before it is committed. |
| 2 | **I10** Precondition audit of GPU attacks vs SL5 | 3 | 4 | 4 | The most useful to defenders and the easiest to get done. H1 is close to true by definition, and its "single-tenant" premise is not stated in the SL5 text. |
| 3 | **I4** Retrodiction vs prediction on post-cutoff incidents | 4 (idea) / 2 (as scoped) | 2 | 3 | The idea is the best of the three, but the corpus to test it does not exist. It is underpowered, the pre/post comparison is confounded, and one citation is misattributed. |

I6 and I10 are close. If the team is weak on statistics or judge calibration, I10 is the safer submission. If they can run a clean pre-registered harness, I6 is the stronger one.

---

## I6: Signal or Noise? Metamorphic Testing of LLM Threat Models

**Strongest point.** It asks a question that existing evaluations of LLM threat modelling do not ask: does the output change when the architecture changes? Its design is genuinely falsifiable. The expected-delta table is committed before any run, null edits act as controls, run-to-run noise sets the floor, and the judge is calibrated on decoys. The false-assurance edit, scored against the vendor's own list of threats it does not address, is the sharpest single idea across all three proposals. The knowledge-gap versus reasoning-gap split (with and without vendor text in context) is a clean ablation.

**Fatal or serious weaknesses**
1. **H2 is incoherent as written.** A static 38-vector checklist never changes, so its recall of *expected changes* is zero by construction. It cannot "match or beat" any model on that metric. The authors probably mean one of two things: (a) recall of the threats that should be *present* after each edit, or (b) the claim that models seldom *remove* threats, so their delta-recall on removal edits is about zero, the same as the checklist's. Pick one, define it formally, and commit it with the table. Otherwise a referee will call the proposal confused on first read.
2. **Circular ground truth.** The same team writes the base description, the edits and the expected deltas. Kappa from a second rater reduces idiosyncrasy but not shared framing. Dropping disputed deltas also selects for obvious deltas, which inflates model recall on exactly the categories (network/software) that H1 predicts will do well. Report how many deltas were dropped in each category. If non-cyber categories lose more, H1 is partly an artefact.
3. **The RAND 38-vector granularity is coarse for "change of priority".** Many edits (for example, moving the KMS to a cloud HSM) change mechanism and asset rather than vector ID. Set distance over RAND IDs will under-detect real sensitivity, which biases toward H1. Either add the mechanism+asset level the judge already sees, or acknowledge that H1 is tested only at vector-ID level.
4. **The H1 thresholds (1.5 and 2) are arbitrary.** Justify them, or pre-register the ratio and its CI and report it without a dichotomy. "Falsified if the non-cyber ratio is at least 2 for most models" needs "most" defined. With 3-4 models, that is 2 or 3.
5. **Single base description.** All conclusions apply to one notional enclave. A second, structurally different base description (even a short one) would separate edit sensitivity from quirks of the one description. That is probably out of scope for 48h, so state the limit plainly.
6. **Compute and judging load.** Roughly 4 models x 10 variants (plus the false-assurance edit and its with-context condition) x 10 runs is about 450 generations, then judge mapping of perhaps 15-30 threats each, which comes to over 10k judge calls. Add a 150-item human audit. This is feasible but tight on free-tier rate limits (Groq/NIM). Have a fallback of 5 runs.
7. **Temperature confound.** Claude through headless Claude Code has no temperature control while the other models run at a set temperature. This is acknowledged, but it makes cross-model noise floors not comparable. Compare SNR within each model only.

**Prior work and novelty**
- No direct prior work turned up on measuring whether LLM threat-model output tracks perturbations to the architecture. Adjacent work measures coverage or accuracy against expert threat lists, not sensitivity: ACSE-Eval (https://arxiv.org/abs/2505.11565), domain-adapted threat modelling (https://arxiv.org/abs/2605.10808), ThreatModeling-LLM (https://arxiv.org/abs/2411.17058), and ThreMoLIA, which notes there is no agreed threat-model benchmark (https://arxiv.org/abs/2504.18369).
- Metamorphic testing of LLMs is crowded in general: LLMORPH (https://arxiv.org/abs/2603.23611), a metamorphic-testing/LLM survey (https://arxiv.org/abs/2605.13898), and security metamorphic relations for LLM-generated *code* (https://arxiv.org/abs/2607.12089). The cited invariance paper (https://arxiv.org/abs/2603.13173) is benign paraphrase invariance, not security. The novelty claim, "application to architecture-sensitive threat modelling", holds up, but it is an application novelty, not a methods novelty. Cite 2607.12089 as the closest security-flavoured metamorphic work, because a reviewer will find it.
- The false-assurance sub-study overlaps with TEE-RedBench (https://arxiv.org/abs/2602.19450). That work red-teams LLM security advisors for TEE overclaims, including what attestation establishes. I6 cites it. The difference (an embedded architectural claim that silently suppresses threats, versus a direct Q&A) is real but narrow. State it explicitly.

**Falsifiability.** Mostly yes. H1 has a stated falsifier, H3 has a paired design, and the deltas are pre-committed. H2 is not falsifiable until it is rewritten (see weakness 1).

**Scores:** Impact & Innovation 4 · Execution 3 · Presentation 4.

---

## I10: What Does a Dedicated Enclave Actually Negate?

**Strongest point.** It is the most directly actionable for a defender. It turns "we have a dedicated enclave" into a cited, per-precondition argument, with a residual list mapped to SL5 controls or marked "none". Its data is public and verifiable. It does not depend on LLM-judge reliability for its main result, because the LLM extractor is a secondary H2. Its scope is honest (20-25 papers), and it uses PRISMA counts and double extraction. It has the best ratio of feasibility to value of the three.

**Fatal or serious weaknesses**
1. **H1 is close to true by definition.** The corpus query (GPU x side-channel/rowhammer/fault/TEE) selects papers from a literature that is overwhelmingly framed around multi-tenant cloud. "At least 60% require co-tenancy" is mostly a fact about where academic papers are set, not about SL5. The proposal half-admits this ("H1 may be partly predictable"). Downgrade H1 to descriptive and put H0 and H1b first. These are the risky claims.
2. **The SL5 text does not say "single-tenant".** The SL5 security-architecture page (https://standard.sl5.org/security-architecture) describes Weight Enclaves in a single physical facility, emanations protection and tamper protection for accelerator memory. It does not, as far as I could read, state tenancy or discuss co-located workloads, side channels, rowhammer or fault injection by name. "Negates co-tenancy" is therefore an inference, and coding it as "negates" against SL5 prose is weaker than the proposal implies. Code it as "negates only if X is assumed" and list those assumptions.
3. **"Co-tenancy" inside an enclave is not zero.** Within a single-lab enclave, other teams' jobs, evaluation harnesses, compromised dependencies and AI agent workloads are co-located unprivileged processes. Secondary coverage of GPU rowhammer makes this point: in single-tenant passthrough, "the attacker can be your own code" (https://labs.cloudsecurityalliance.org/research/csa-research-note-gpubreach-gddr6-rowhammer-20260408-csa-sty/). This is exactly H0, so H0 is likely to *win*, which would be the interesting result. The team should expect it and frame the paper to accommodate it.
4. **Kappa on 10 papers x 5 fields is fragile.** Report per-field agreement with raw counts, and do not over-read kappa.
5. **Dual use is moderate, not minimal.** A table of "attacks that survive SL5 controls, with no owning control" is in effect a prioritised target list for the exact facility class being defended. Keep it at class level, as planned, and consider withholding the "no owning control" rows into a coordinated-disclosure note to SL5 maintainers rather than publishing them in the main paper.

**Prior work and novelty**
- Precondition and threat-model statements already exist paper by paper. For example, GPUHammer assumes shared DRAM through time-sliced GPUs and disabled ECC (https://arxiv.org/abs/2507.08166). The NVIDIA CC security analysis states its co-location assumption explicitly (https://arxiv.org/abs/2507.02770).
- The surveys named as baselines classify attacks by attack type, by leakage source and attacker objective (https://arxiv.org/abs/2607.04055, abstract), or by architectural, microarchitectural, physical and fault categories (https://arxiv.org/abs/2408.11601). From abstracts, neither appears to tabulate attacker preconditions against a deployment profile. Confirm this on day 1 as planned. An older GPU security survey (https://arxiv.org/abs/1804.00114) classifies by component and attack type.
- I found no published applicability mapping of the accelerator-attack literature against SL5 or any other frontier-lab security profile. The novelty is real but modest: a careful systematisation of known work applied to a new standard.
- I verified that the seed paper https://arxiv.org/abs/2611.27115 exists (cross-GPU timing through shared host memory, 20 Nov 2026). Its own preconditions (an unprivileged co-tenant on a separate GPU of the same host) illustrate weakness 3: an in-enclave job meets them. I did not verify the other four seed IDs.

**Falsifiability.** H1 and H1b are falsifiable but low-risk. H0 is the genuinely uncertain hypothesis. H2 is falsifiable, but "measurable but imperfect accuracy" holds for almost any result. Set a pre-committed field-accuracy threshold.

**Scores:** Impact & Innovation 3 · Execution 4 · Presentation 4.

---

## I4: Retrodiction Is Not Prediction

**Strongest point.** It asks the right question, the one no other proposal can answer: do LLM threat models anticipate attacks they could not have memorised? The design choices are mature: knowledge probes instead of stated cutoffs, pre-incident descriptions by a blind author, units hash-committed before outputs, a ceiling condition (B4), and a prospective commit. If it worked, it would be the most cited of the three.

**Fatal or serious weaknesses**
1. **The corpus is too small and largely off-target. This is close to fatal in 48h.** I checked the sources:
   - The Fireworks update (https://fireworks.ai/security/bulletins/october-2026-security-incident-update) describes two incidents. Their disclosed steps are stolen credentials, an unnamed service vulnerability, a compromised third-party cloud environment, and environment variables captured from evaluation jobs. That is perhaps 6-10 attack-step units in total, with no CVE and no tooling. Fireworks is an inference/fine-tuning platform, not a frontier weight enclave.
   - CISA AA26-281A (https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-281a) is about China-linked actors against general critical infrastructure. It does not mention AI infrastructure. Using it as a post-cutoff "AI facility" unit is a category error.
   - The arXiv seeds are research papers, not incidents. Using them "at class level" mixes demonstrated-possible with observed-in-the-wild.
   - Realistically, the post-cutoff set is about 2 incident families and fewer than 20 units, which triggers the proposal's own fallback ("report only per-incident effect sizes"). At that point H1 (a 15-point bucket gap with a permutation test) cannot be tested meaningfully.
2. **The pre/post comparison is confounded.** Pre-cutoff incidents will differ from post-cutoff ones in type, documentation depth and attacker class, not only in contamination. "Matched categories" with this few incidents is not achievable. A 15-point gap would be uninterpretable.
3. **Category-level hits are cheap.** At RAND-category level, almost any threat model lists "credential compromise" and "third-party/supply chain". hit@10 over 38 vectors with a predicted base rate is a weak discriminator. Only the mechanism+asset level carries signal, and that is where adjudicator kappa will be lowest.
4. **Hindsight leakage into the descriptions is structural.** A "pre-incident description of Fireworks" built from public, pre-incident sources will either be too generic to score, or it will include the third-party dev-environment and evaluation-job details that make the hit easy. The blind author helps but cannot fix what sources are chosen.
5. **The citation is misattributed.** The proposal cites https://arxiv.org/abs/2512.14233 as design lineage for "cutoff splits and leakage probes". That arXiv ID is PentestEval, a stage-level LLM penetration-testing benchmark. Its abstract shows no cutoff-split or leakage-probe method. This must be corrected. Under organisation rules and any competent review, a wrong citation costs credibility. I did not verify the EACL 2026 link.
6. **The knowledge probes cannot clear contamination for 2-3 incidents.** This is acknowledged, but with so few incidents a single false-negative probe flips the bucket assignment for a large share of the data.

**Prior work and novelty**
- I found no benchmark that scores LLM threat models against incidents disclosed after the training cutoff. The closest are ACSE-Eval (https://arxiv.org/abs/2505.11565), which uses expert threat models, not dated incidents; Auspex (https://arxiv.org/abs/2503.09586), which uses SME judgement; and CyberThreat-Eval (https://arxiv.org/abs/2603.09452), which is analyst workflow, not threat modelling. The novelty claim stands, but it stands partly because the data needed to do this well does not yet exist.
- The GTIG LLMjacking post is relevant context but was not verified here.

**Falsifiability.** In form, yes (H1 to H3 have numeric criteria). In practice, H1 is not testable at the achievable sample size, and H3 rests on 2 incident families. "Every outcome is reportable" is true, but it also signals that no outcome would be very informative.

**Recommended salvage (if the team insists):** drop the pre/post bucket claim. Reframe as (a) a prospective benchmark protocol plus the hash-committed prediction set, which is the most novel deliverable, and (b) a case study on the Fireworks incidents at mechanism+asset level with two adjudicators. Remove CISA AA26-281A from the AI-facility set, or relabel it as an out-of-domain control.

**Scores:** Impact & Innovation 4 for the idea, 2 as executable · Execution 2 · Presentation 3.

---

## Cross-cutting notes
- All three rely on RAND RR-A2849-1's 38 vectors as the coding frame. That is reasonable, but the vectors are coarse. Whichever proposal is chosen should also code at mechanism+asset level for at least a subset.
- I6 and I4 both depend on an LLM judge mapping free text to RAND IDs. Only I6 commits to decoy calibration plus a human audit, and it should be the template.
- Dual-use appendices: I10 needs the most care (it produces a residual-threat list for the defended facility class). I6 needs the least.
- Hackathon fit: I10 has the lowest variance. I6 has the highest expected score if H2 is fixed and the run budget is held. I4 has the highest variance and a high chance of a null or uninterpretable headline.
