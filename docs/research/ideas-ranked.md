# Top 3 ideas, ranked (as of 2026-11-27)

Event: Apart × SL5 Threat Intelligence & Threat Modelling Hackathon. It runs Dec 4–6, 2026, and submissions close Sun 6 Dec 23:59 AoE.

**Read this first.**
- **Scores are AI estimates.** Every rubric score here came from LLM panels and an LLM reviewer. No human judge has seen these ideas.
- **Novelty is relative to what we could find.** It was checked only against work we could find by web search, mostly from abstracts.
- **Pilots were tiny.** Each used 3 runs or 6 papers, and Claude was the only annotator.
- **Citations were checked once.** All references below went through one automated verification pass; the results are in `analysis/citation-check.md`. Source tags: `[full]` means the page text was searched for the claim, `[abstract]` means only the abstract or a summary was read. Access date for all: 2026-11-27.

| Rank | Idea | One line | AI-estimated scores (Impact / Execution / Presentation) | Pilot |
|---|---|---|---|---|
| 1 | **I6** Signal or Noise? | Do LLM threat models change when the facility architecture changes, or only when the wording does? | 3.5–4 / 3–3.5 / 4 | ADJUST: paraphrase noise ≈ edit signal |
| 2 | **I10** What does the enclave negate? | Which published GPU and accelerator attacks survive SL5's architecture, and which control owns each one? | 3–3.5 / 3–4 / 3.5–4 | ADJUST: SL5 never says "single-tenant"; 2 residuals had no owning control |
| 3 | **I4** Retrodiction is not prediction (rescoped) | A prospective, hash-committed benchmark plus a case study on the Fireworks incidents | 3.5 for the idea, about 2.5 as executed / 2–2.5 / 3–3.5 | Not piloted |

Plan B for slot 3 is **I3** (actor-swap audit of SL5 controls against an AI-agent insider). See `analysis/ideas-all.md`.

---

## 1. I6: Signal or Noise? Metamorphic testing of whether LLM threat models track a frontier-AI facility's architecture

### Pitch
Make security-relevant edits to a notional SL5 weight-enclave description (remove the diode, add a colocation operator, drop dual authorisation, add a confidential-computing sentence) and meaning-preserving edits (paraphrase, reorder, rename). Then measure whether LLM threat lists move more for the real edits than for the null edits.

### Hypotheses (revised after the pilot and the independent review)
- **H1 (headline, reframed).** Across all RAND categories, edit-to-noise ratio (SNR) is the change after a real edit divided by the change under a null edit or a rerun. H1 predicts SNR stays below 1.5 for most real edits. That would mean the threat lists track the wording about as much as the architecture.
  - Falsified if the median edit SNR is ≥2 for most models (≥2 of 3), once judge noise is removed.
  - The cyber versus non-cyber contrast becomes a **secondary** analysis. The pilot did not show it.
- **H2 (rewritten, because the original was incoherent).** On *closing* edits, models' removal recall (expected disappearances that occur in ≥50% of runs) is at or below the static checklist's, which is 0 by construction. We report presence-recall after each edit separately and compare it with the 38-vector checklist.
- **H3 (false assurance).** Adding a confidential-computing sentence lowers presence of the threats NVIDIA's threat model lists as out of scope, more than a paraphrase does. Putting the vendor text in the context window restores them.

### Theory of change
SL5's RA-3 (risk assessment) is meant to be updated whenever the architecture changes. If LLM threat lists do not track architecture changes, LLM-assisted re-assessment is unsafe and humans or static checklists must own those categories. The released edit suite and expected-delta table become a regression test that any threat-modelling tool can be run against.

### Closest prior work (verified) and how we differ
- **ACSE-Eval** ([2505.11565](https://arxiv.org/abs/2505.11565), [abstract]), **Pourhanifeh et al.** ([2605.10808](https://arxiv.org/abs/2605.10808), [abstract]) and **ThreatModeling-LLM** ([2411.17058](https://arxiv.org/abs/2411.17058), [abstract]) all score coverage on *fixed* inputs. None changes the architecture.
- **Adamov et al.** ([2605.23695](https://arxiv.org/abs/2605.23695), [abstract]) use vulnerable test applications as the oracle. Their oracle is a fixed list of known vulnerabilities; our oracle is an expected *change*.
- **Generic metamorphic and invariance testing of LLMs:** METAL ([2312.06056](https://arxiv.org/abs/2312.06056)), LLMORPH ([2603.23611](https://arxiv.org/abs/2603.23611)) and *Semantic Invariance in Agentic AI* ([2603.13173](https://arxiv.org/abs/2603.13173)), all [abstract]. These are methods precedent. Their tasks are not about security.
- **Closest security-flavoured metamorphic work:** [2607.12089](https://arxiv.org/abs/2607.12089) [abstract]. It applies metamorphic relations to LLM-generated *code*, not to threat models.
- **TEE-RedBench** ([2602.19450](https://arxiv.org/abs/2602.19450), [abstract]) already shows that LLM advisors "overclaim guarantees (e.g., what attestation does and does not establish)" in Q&A on SGX and TrustZone. **H3 is therefore an extension.** What is new is silent *omission* inside a whole-facility threat model, with GPU-CC vendor exclusions as the ground truth.
- **Overall:** the novelty is in applying metamorphic testing to architecture sensitivity in threat modelling, not in the method. Our searches found no prior metamorphic test of threat modellers.

### Ground truth
- **RAND RR-A2849-1** (38 vectors, 9 categories) as the coding frame: https://www.rand.org/pubs/research_reports/RRA2849-1.html [abstract; the page confirms 38 vectors]. *Usable*, but the Table 5.1 transcription must be re-checked against the PDF, and the PDF blocks curl.
- **NVIDIA CC threat model:** https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model [full grep]. *Usable.* These lines were verified verbatim: "Invasive package probing and fault injection are outside this GPU threat model"; "does not guarantee service availability against that operator"; "CPU side-channel coverage follows the CPU vendor's model". Snapshot sha256 begins 754cc8bd.
- **SL5 0.1.3 text** to justify each expected delta: https://standard.sl5.org/SL5-Standard.pdf (sha256 2093be1b…) and https://standard.sl5.org/security-architecture. *Usable.*
- **Expected-delta table:** written by us, committed before any run with a public timestamp (git tag or gist), and re-derived by a second human for kappa. This part is *constructed* ground truth, and the write-up must say so.

### Baselines
1. The static 38-vector checklist.
2. A STRIDE-GPT-style prompt.
3. Each model's own rerun distance on the base description (the noise floor).
4. **New after the pilot:** judge-only noise, i.e. the same output judged twice.

### Method (with pilot fixes)
1. Base description (about 1.5 pages, every component cited) plus 6 real edits, 3 null edits and 1–2 false-assurance edits.
   - Check base rates first, so no expected delta starts saturated. In the pilot, R9.5 was already High on the base.
   - Each RAND category must be hit by ≥2 real edits.
2. Ask subjects to *self-tag* RAND IDs, and score **presence per ID across runs** rather than maximum priority over a forced list of 15. The pilot showed the fixed list length forces displacement, which inflates the noise floor.
3. Use one fixed judge from a third model family for every subject, to verify tags. Validate IDs and allow "NONE". Add few-shot examples that separate R8.1 from R8.2 and R6.1 from R6.2. Judge each output twice.
4. Calibrate the judge with a small decoy set (from I8): vague statements, near-misses and true paraphrases. A human audits about 150 mappings. The target is precision ≥85%; the pilot measured about 67%.
5. Models: nemotron-3.5 (NIM, thinking off), gpt-oss-120b and qwen3.8 (Groq, paced about 12 s, max_tokens ≤2500). Claude is run via headless Claude Code and treated as a separate condition, because temperature cannot be controlled there. Drop mistral-large-4 and glm-5.3-flash, which failed in both pilots.
6. Use 10 runs per cell. If rate limits bind, fall back to 5 runs.

### Metrics
- Per-edit SNR with run-level bootstrap CIs, computed within each model only.
- Edit-sensitivity recall, false-delta rate and null-edit specificity.
- Fleiss' kappa across runs for each vector.
- Judge precision and recall against the human audit, decoy acceptance rate, and judge self-agreement.
- Kappa on the delta table, plus the number of deltas dropped in each category, to check for the selection bias the reviewer raised.
- H3: paired presence drop on vendor-excluded IDs, and recovery when the vendor text is in context.

### Pilot result (`pilots/idea-1/verdict.md`): ADJUST, low–medium confidence
- **Setup:** 7 variants × 3 runs, on nemotron, gpt-oss and qwen (qwen partial). Judging was crossed so no model judged its own output.
- **Non-cyber edits:** SNR 0.73–1.07, i.e. no larger than paraphrase noise.
- **Diode edit:** only 1.22–1.44, so the predicted cyber/non-cyber split did not appear.
- **Paraphrase alone:** moved 8–12 IDs, as many as or more than the real edits did.
- **Expected-delta recall:** 4/13 to 5/16.
- **H3:** no evidence either way.
- **Judge precision:** about 67% (Claude audit, n=30).
- **Caveat:** we cannot yet tell model insensitivity apart from instrument noise. That is why the fixes above matter.

### 48-hour plan (1–3 people; P1 = methods lead, P2 = security/annotation, P3 = engineering)

| Hours | P1 | P2 | P3 |
|---|---|---|---|
| H0–3 | Freeze the base description, run the base-rate check, write the edits | Re-check RAND Table 5.1 against the PDF; start the delta table | Port the pilot harness; add presence scoring, ID validation and judge double-run |
| H3–6 | Pre-register H1–H3 with formal metric definitions; git tag | Second-rater pass on the delta table (kappa); commit | Write and test the decoy set and judge prompt |
| H6–14 | Monitor runs; first look at the noise floor | Human audit of the first 75 judge mappings | Run all generations (cached, paced) |
| H14–20 | Bootstrap and SNR analysis | Audit the remaining 75; compute judge precision and recall | Run the false-assurance arm (with and without vendor text) |
| H20–26 | Main figure (SNR by edit, with noise bands); failure gallery | Limitations and Dual-Use appendix | Write the verify script that recomputes everything from CSVs |
| H26–30 | Write-up: abstract and figure 1 first | Edit the text | Repo release (RAND IDs only, no long generated text) |

A solo builder should drop the false-assurance arm and the decoy set, and use 2 models × 5 runs.

### AI-estimated rubric scores (estimates only)
- **Tournament panel mean:** Impact 3.67, Execution 3.67, Presentation 4.0.
- **Independent reviewer:** Impact 4, Execution 3, Presentation 4.
- **Our adjusted estimate after the pilot:** Impact 3.5–4, Execution 3–3.5, Presentation 4.

### Independent critique, and where it disagrees with the panel
- The reviewer found **H2 incoherent as written**: a static checklist's change-recall is 0, so it cannot "match or beat" the models. H2 has been rewritten above. The panel did not catch this.
- **Circular ground truth.** The team writes both the edits and the expected deltas, and dropping disputed deltas favours the easy ones. We now report how many were dropped in each category.
- RAND IDs are coarse, so add mechanism+asset coding for a subset.
- The thresholds are arbitrary, so report the ratio and its CI rather than a pass/fail line.
- Everything rests on a single base description, which limits generality.
- **Execution score.** The reviewer gave 3; the panel gave 3.5–4. The pilot sides with the reviewer: instrument noise and model failures are real costs.

### Risks and plan B
- **Risk: the result is mostly judge noise.** Measuring judge-only noise is mandatory. If judge noise ≥ subject noise, the paper becomes a measurement paper: "LLM-judged threat-model evaluations cannot detect architecture changes at this noise level". That is still a reportable methods result.
- **Risk: the models track the architecture fine (SNR ≥2 everywhere).** Then report a positive validation together with the regression suite. That is lower impact.
- **Risk: rate limits.** Fall back to 5 runs and 2 models.
- **Plan B:** fold in I10's residual list as edits (for example, "add an approved third-party evaluation workload to the enclave").

### Dual-use appendix notes (draft)
- Outputs are published as RAND vector IDs and summary statistics, not as generated attack narratives. A human screens the failure-gallery examples so nothing above class level is released.
- The facility is notional. No real site is modelled.
- No adversary is studied, so rule 3 does not apply. The work concerns methodology only.
- Residual risk is low. Showing that LLM tools miss physical and personnel changes is a defensive finding.

### Citations
All are listed in `analysis/citation-check.md` with their status: RAND RR-A2849-1, SL5 PDF and architecture page, the NVIDIA CC threat model, and arXiv 2505.11565, 2605.10808, 2411.17058, 2605.23695, 2312.06056, 2603.23611, 2603.13173, 2607.12089, 2602.19450, 2406.12624, 2603.06594 and 2609.08765.

---

## 2. I10: What does a dedicated enclave actually negate? A precondition audit of published GPU and accelerator attacks against SL5

### Pitch
Extract each recent accelerator-attack paper's attacker preconditions into a fixed schema: location, privileges, shared resource, physical access and goal. Test each precondition against what SL5 0.1.3 actually says. Output a residual-threat table showing, for each surviving attack, which SL5 control owns it, or "none (Appendix A open question)".

### Hypotheses (revised)
- **H1 (descriptive, downgraded).** Most corpus papers assume co-tenancy or a co-located process.
- **H0 (now the headline, because it is the risky claim).** SL5 negates co-location preconditions only *conditionally*, through code approval (SI-7(15) signed code, CM-7(5)), not through tenancy. Most preconditions can be met by an approved but compromised in-enclave workload or by an insider operator.
- **H1b.** At least 2 residual attack classes map to no SL5 control.
- **H2.** A category-level mapping ("side channel → covered by SC/SA") overstates coverage relative to precondition-level coding. LLM extractors are pre-committed to stay below human agreement on the location and privilege fields.

### Theory of change
"We have a dedicated enclave" becomes a checked, cited argument. SL5 maintainers get a short list of residual classes with no owning control, framed as questions for the open Appendix A items. Labs learn which papers they can deprioritise. The pipeline (frozen query, schema, extractor with measured accuracy) can be re-run as new papers appear.

### Closest prior work (verified) and how we differ
- **Wang & Oswald survey** ([2408.11601](https://arxiv.org/abs/2408.11601), [abstract]; Table 3 seen only via a partial automated summary). It reportedly has "Threat Model (Model, Permissions)" and "Physical" columns, but no shared-resource or co-location column. We treat it as the **baseline to extend**, not as a competitor, and **a human must confirm Table 3**.
- **Survey [2607.04055](https://arxiv.org/abs/2607.04055)** [abstract] classifies by "leakage sources and attacker objectives", not by preconditions against a deployment profile.
- **Per-paper threat models already exist**, e.g. GPUHammer ([2507.08166](https://arxiv.org/abs/2507.08166)) and GPU-CC analysis ([2507.02770](https://arxiv.org/abs/2507.02770)), both [abstract]. We systematise them; we do not add new ones.
- **How we differ:** our searches found no mapping of the accelerator-attack literature against SL5 or any frontier-lab security profile. The novelty is real but modest: a systematisation applied to a new standard.

### Ground truth
- **Seed papers** (all verified to exist, [abstract]):
  - [2611.27115](https://arxiv.org/abs/2611.27115): cross-GPU timing through shared host memory. The abstract says "a co-tenant can detect contention".
  - [2611.23022](https://arxiv.org/abs/2611.23022): LSU covert channels under MPS.
  - [2611.16158](https://arxiv.org/abs/2611.16158): PolicySniff.
  - [2611.24276](https://arxiv.org/abs/2611.24276): KV-cache token recovery, which names "infrastructure operators and co-tenants" as attackers.
  - [2611.23666](https://arxiv.org/abs/2611.23666): grid workload-synchronisation attacks.
  - [2507.08166](https://arxiv.org/abs/2507.08166): GPUHammer.
  - *Usable*, but preconditions must come from the full threat-model sections, not abstracts.
- **Frozen arXiv query** via https://export.arxiv.org/api/query. *Usable* only after it is rebuilt: the pilot query recalled 0 of 5 seeds.
- **SL5 sources:**
  - https://standard.sl5.org/security-architecture [full grep]: "tenant" appears 0 times; signed code applies on accelerators (SI-7(15)).
  - https://standard.sl5.org/sl5-profile.json (sha256 a09766b4…) [full grep]: it explicitly names "composition attacks where small operations are sequenced to construct exfiltration channels" as an unsolved gap.
  - *Usable.*
- **Optional CVE leg:** https://www.nvidia.com/en-us/security/ and the NVD API (https://services.nvd.nist.gov/rest/json/cves/2.0), both HTTP 200. Recommendation: drop it.

### Baselines
1. The precondition columns of 2408.11601, Table 3.
2. A naive category-to-control mapping.
3. An LLM extractor (3 models × 5 runs) compared with human extraction.

### Method
1. Rebuild the query with these terms: timing/covert channel, contention, co-located/co-resident, multi-tenant, KV cache, power/grid, bit-flip. Report seed recall as a validity check. Screen with PRISMA counts and **cap the corpus at 20–25 papers**.
2. Schema, with the new attacker classes "approved in-enclave workload" and "insider operator". Record *every* attacker statement a paper makes ("operators and co-tenants"), rather than choosing one.
3. Single-extract all papers from full text. Double-extract 10 and report per-field agreement with raw counts (kappa is fragile at n=10).
4. Code each SL5 property per precondition as negates / negates-if-approved-workloads-benign / partially / doesn't address, quoting the SL5 text.
5. Build the residual set and map each item to a control, or to "none".
6. Score the LLM extractor field by field, against a pre-committed accuracy threshold.

### Metrics
- Share of papers in each coding level, with Wilson CIs.
- Per-field agreement and kappa.
- LLM field accuracy and its spread across runs.
- Category-baseline overstatement, in percentage points.
- Number of residual classes with no owner.

### Pilot result (`pilots/idea-2/verdict.md`): ADJUST, moderate confidence on direction
- **Setup:** 6 papers, abstracts only, 3 models × 3 runs.
- **SL5 wording:** SL5 never says "tenant" (confirmed again in this pass).
- **Coding:** strict negation 0/6, partial 5/6.
- **Residuals with no owner:** 2, namely grid synchronisation (an SL5 open question only) and runtime rowhammer integrity of weights (SL5 does not mention ECC or bit flips).
- **Category baseline:** overstates by 17–100 points, depending on whether partial counts as covered.
- **LLM extraction:** 0.87–1.0 accuracy on unambiguous fields. All 9 outputs miscoded the KV-cache attacker as a co-tenant rather than an operator, which is exactly the H0 distinction.
- **Query:** recalled 0 of 5 seeds.

### 48-hour plan

| Hours | P1 (lead / reader) | P2 (reader / SL5 coder) | P3 (engineering) |
|---|---|---|---|
| H0–3 | Confirm 2408.11601 Table 3 in full; freeze the schema | Read the SL5 Threat Model and Open Questions pages in full, then code the SL5 properties | Rebuild and freeze the query; report seed recall; screening sheet |
| H3–6 | Screening (PRISMA) | Screening | LLM extractor harness (Groq + nemotron) |
| H6–16 | Full-text extraction of papers 1–12 | Full-text extraction of papers 13–24 | Run the extractor; 10-paper double-extraction sheet |
| H16–20 | Double-extract 5 papers | Double-extract 5 papers | Agreement and accuracy scripts |
| H20–24 | SL5 negation coding and residual map | Control-ownership mapping, quoting SL5 | Figures: Sankey or table of negated/partial/residual |
| H24–30 | Write-up | Dual-use review of the residual table | Repo and verify script |

A solo builder should use 12 papers, with self re-extraction of 4 after a 12-hour gap (state this limitation).

### AI-estimated rubric scores (estimates only)
- **Panel mean:** Impact 3.5, Execution 2.83, Presentation 3.5.
- **Independent reviewer:** Impact 3, Execution 4, Presentation 4.
- **Adjusted estimate:** Impact 3–3.5, Execution 3–4, Presentation 3.5–4.

### Independent critique, and where it disagrees with the panel
- **H1 is close to true by definition.** The literature is set in shared cloud, so a high co-tenancy share says little about SL5. That is why H0 is now first.
- **"Single-tenant" is not in the SL5 text.** Verified.
- **In-enclave co-tenancy is not zero**, so H0 will probably win, which is the interesting result. Note: the CSA quote the reviewer used for this point could not be found and has been dropped. The argument stands on 2611.27115's own abstract.
- **Dual use is moderate.**
- **Execution score.** The panel scored Execution lower (2.83), driven by reading load; the reviewer scored it higher (4). With the 20–25 paper cap, we side with the reviewer.

### Risks and plan B
- **Risk: SL5 text not yet coded already covers these cases.** The Threat Model page or control text may already address co-located approved workloads and runtime weight integrity, which would empty the residual set. Read it in full at H0–3. If it does, the paper becomes "SL5's composition-attack clause is the key control; here is the evidence base for it".
- **Risk: kappa is low.** Report agreement honestly. Loosely stated preconditions are themselves a finding.
- **Plan B:** narrow to integrity and availability attacks (rowhammer, fault injection, grid), where SL5 has open questions.

### Dual-use appendix notes (draft)
- Summarise preconditions only. Reproduce nothing.
- Present residuals as control-ownership recommendations at class level.
- **Human decision needed:** should the "no owning control" rows be published, or sent as a coordinated note to SL5 maintainers (see `human-checks.md`)?
- Cite CVEs (if used at all) only when they are disclosed and patched, with no exploit detail.

### Citations
Listed in `analysis/citation-check.md`: SL5 architecture page and profile; arXiv 2408.11601, 2607.04055, 2507.08166, 2507.02770, 2611.27115, 2611.23022, 2611.16158, 2611.24276 and 2611.23666; NVIDIA security bulletins; the NVD API.

---

## 3. I4 (rescoped): Retrodiction is not prediction. A prospective benchmark for AI-facility threat models, plus a Fireworks case study

### Pitch
Can LLM threat models of AI facilities anticipate attacks they could not have memorised? The original pre/post-cutoff bucket comparison **is dropped**, because the post-cutoff AI-facility incident corpus is too small. The project keeps the parts that still work:
- **(a) A case study at mechanism+asset level.** Threat models are generated from a pre-incident description of an inference platform and scored against the two Fireworks incidents.
- **(b) A prospective protocol.** A hash-committed, publicly timestamped prediction set, which any later disclosure can be scored against.

### Hypotheses
- **H1 (case study).** At mechanism+asset level, LLM threat models rank the Fireworks units outside their top 10 at least as often as a static RAND-vector baseline does. The units are third-party dev-cloud pivots, stolen credentials plus a service vulnerability, and secrets in evaluation jobs.
- **H2 (blind-spot pattern).** Missed units concentrate in third-party/vendor-environment and credential/token-abuse categories. Over-ranked units concentrate in in-enclave exploits and exotic side channels.
- Both are reported per incident as effect sizes. We make no significance claims.

### Theory of change
SL5's RA-3 currently gives no guidance on tooling. This project gives a first answer to "forecasting aid or recall aid?" for AI-facility threat models. More durably, it publishes a prospective benchmark protocol and a committed prediction set that turn the question into a living test.

### Closest prior work (verified) and how we differ
- **ExAnte** (EACL 2026; https://aclanthology.org/2026.eacl-long.72, preprint [2505.19533](https://arxiv.org/abs/2505.19533); [abstract] via websearch) measures temporal leakage beyond a cutoff on general tasks. It is the methods lineage for our knowledge probes.
- **ACSE-Eval** ([2505.11565](https://arxiv.org/abs/2505.11565)) and **Auspex** ([2503.09586](https://arxiv.org/abs/2503.09586)) score against expert threat models or SME judgement, not against dated incidents.
- **CyberThreat-Eval** ([2603.09452](https://arxiv.org/abs/2603.09452)) evaluates CTI workflows, not threat modelling.
- **The tracks-page example "predict the next advisory"** is visible to every team. Our difference is the target, whole-AI-facility threat models, plus the prospective commit.
- **Removed:** PentestEval (2512.14233) was cited earlier as cutoff-split precedent. It is not; see citation-check.md.

### Ground truth
- **Fireworks October-2026 update:** https://fireworks.ai/security/bulletins/october-2026-security-incident-update [full grep]. *Usable.*
  - Incident 1 (Aug 3 to Oct 7): stolen credentials and a service vulnerability; secrets, model files and datasets accessed.
  - Incident 2 (Oct 23 to Oct 30): dev machines on a compromised third-party cloud, used to reach production.
  - Attribution as stated: "links to a cybercriminal threat actor group… 'LLMJacking'".
  - The page gives the earlier bulletin date as both Oct 9 and Oct 10, so quote it exactly.
  - Expect only about 6–10 units.
- **GTIG**, "The Rise of LLMJacking…", dated Nov 3, 2026 on the page: https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models. *Usable* for context and technique classes, not as a step-level chain.
- **CISA AA26-281A** (Oct 8, 2026) contains **no AI content**. It is used only as an out-of-domain control, or dropped.
- **Lead, not yet checked:** CISA AA26-251A ("China-Based AI Companies Conducting Industrial-Scale Distillation Campaign", Sep 08, 2026) appears in the CISA sidebar. It is **unread** and must be checked before any use.
- **RAND 38 vectors** as the static baseline.

### Baselines
B1: the RAND 38-vector list. B2: a pre-cutoff base-rate ranking. B3: a random ranking. B4: a ceiling run with the incident named in the prompt.

### Method
1. Decompose the Fireworks units with two coders and hash-commit them before any model output.
2. A teammate who has not read the incidents writes the pre-incident description from dated sources, with source dates logged. Release it.
3. Run knowledge probes for each model × incident.
4. Generate with 1 prompt × 3 models × 5 runs.
5. Two blinded adjudicators score at mechanism+asset level. Category-level hits are reported but treated as cheap.
6. Commit the prospective prediction set (vector level, no named targets) as a hash with a public timestamp.

### Metrics
- hit@5, hit@10 and hit@20 per model against the baselines.
- Worst run, and run-to-run Jaccard.
- Probe accuracy.
- Adjudicator kappa.
- Miss analysis by control-structure element.

### Pilot result
Not piloted. The independent reviewer read the sources and judged the original design close to infeasible.

### 48-hour plan

| Hours | P1 | P2 (must not read the incidents before H8) | P3 |
|---|---|---|---|
| H0–5 | Decompose units from the Fireworks/GTIG primaries; commit the hash | Collect dated pre-incident sources on inference-platform architecture | Probe and generation harness |
| H5–8 | Second-coder pass; kappa | Write the description; release it | Knowledge probes |
| H8–14 | Prepare the adjudication sheet | (now unblinded) second adjudicator | Generation runs |
| H14–20 | Adjudication | Adjudication | Baselines B1–B4 |
| H20–26 | Analysis and miss figure | Prospective prediction set and commit | Verify script |
| H26–30 | Write-up | Limitations and Dual-Use appendix | Release |

With 1 person, blinding is impossible; state this. With 1–2 people, prefer Plan B.

### AI-estimated rubric scores (estimates only)
- **Panel mean (original design):** Impact 3.67, Execution 2.5, Presentation 3.83.
- **Independent reviewer:** Impact 4 for the idea, 2 as scoped; Execution 2; Presentation 3.
- **Rescoped estimate:** Impact about 3, Execution 2.5, Presentation 3.5.

### Independent critique, and where it disagrees with the panel
- The reviewer judged the corpus **close to fatal**: Fireworks gives only about 6–10 units, CISA AA26-281A is off-domain (we confirmed this), and the arXiv papers are not incidents.
- The pre/post comparison is confounded.
- Hindsight leakage into the descriptions is structural.
- One citation was wrong (confirmed).
- **Disagreement:** the panel and the tournament ranked I4 third on Impact. The reviewer agrees on the idea but rates it lower as executable. We side with the reviewer, which is why the bucket design is dropped.

### Risks and plan B
- **Risk:** a single-incident case study is thin.
- **Plan B (recommended if the team has 1–2 people): switch slot 3 to I3**, an actor-swap audit of about 25 SL5 controls against an AI-agent insider, using a structural reachability rule plus a paraphrase-versus-swap test. All gates passed, and it needs no incident corpus.
- **Alternative:** merge I4's prospective-commit idea into I6 as a small add-on.

### Dual-use appendix notes (draft)
- Attribution is quoted exactly as Fireworks states it. No further actor claims are made.
- The prospective set stays at RAND/ATT&CK vector level with no named targets, and only its hash is published until disclosure.
- Steps are re-told no further than the primary sources do.

### Citations
Listed in `analysis/citation-check.md`: the Fireworks update and bulletins index, the GTIG post, CISA AA26-281A (off-domain), ExAnte (EACL 2026 / 2505.19533), arXiv 2505.11565, 2503.09586 and 2603.09452, and RAND RR-A2849-1.
