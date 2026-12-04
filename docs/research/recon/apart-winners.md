# Recon: Apart Research sprint winners, pipeline, agenda, and AI Safety India

Written 2026-11-27. All sources were accessed on 2026-11-27.

**How the sources were found.** The `agent-reach` web search hit its rate limit on the first call (HTTP 429, "wait 1258 s"). Everything below therefore comes from **websearch** (the built-in WebSearch tool) and **webfetch** (WebFetch).

**Source tags**
- `[full]`: we read the primary document's text directly. For one winning report PDF, we extracted the text locally.
- `[page-summary]`: we read the whole page, but only through WebFetch's summariser. Numbers and quotes from these pages should be re-checked before anyone cites them.
- `[abstract]`: abstract or search snippet only.

---

## 1. Apart sprints relevant to us (2024–2026)

The list comes from https://apartresearch.com/sprints/all `[page-summary]` (webfetch). The page lists about 60 sprints. These are the ones closest to security and evaluations:

| Date | Sprint | Co-organiser or sponsor | Rubric |
|---|---|---|---|
| Feb 2024 | Multi-Agent Security Research Sprint | – | – |
| May 2024 | AI Security Evaluation Hackathon: Measuring AI Capability | inspired by SafeBench | Benchmarks / AI Safety / Generalisability & Reproducibility |
| Oct 2024 | Agent Security Hackathon | – | Agent safety / AI safety / Methodology |
| Mar 2025 | AI Control Hackathon 2025 | Redwood (likely; not checked for 2025) | – |
| Sep 2025 | CBRN AI Risks Sprint | – | CBRN relevance / AI-safety contribution / Execution; **projects not published** |
| Nov 2025 | Defensive Acceleration (def/acc) Hackathon | Halcyon Futures, BlueDot | AI-safety relevance / Def-Acc relevance / Execution |
| Mar 2026 | AI Control Hackathon 2026 | Redwood Research, Equistamp (LinuxArena track) | 30+ judges; the page did not show criteria |
| May 2026 | Secure Program Synthesis Hackathon | Atlas Computing | **Same three-part rubric as our sprint** (Impact & Innovation / Execution / Presentation) |
| Sep 2026 | AI Incident Response Sprint | CeSIA (named in the 1st-place report) | Same three-part rubric (seen on the project page's review form) |
| Dec 2026 | **Threat Intelligence & Threat Modelling (ours)** | SL5; Bengaluru hub with AI Safety India | Impact & Innovation / Execution / Presentation |

**Rubric shift.** In 2024 each sprint used topic-specific criteria. By mid-2026 Apart used one standard rubric of Impact & Innovation, Execution and Presentation, with "new to the field, not replicating recent work" as the gate for a 4–5 score. This means the 2026 winners are the best predictor of how our sprint will be judged.

---

## 2. Winners: who placed and why (security, control, evals)

### 2a. AI Incident Response Sprint, Sep 2026 (same rubric as ours)
Source: https://apartresearch.com/sprints/ai-incident-response-sprint-2026-09-11-to-2026-09-13 `[page-summary]` (webfetch)

| Place | Project | What it did |
|---|---|---|
| 1 | *Noticing the escapes: Who spots a runaway agent, and how long does it take?* (The Escapees, Munich) | Built a ledger of 9 public 2026 agent-escape incidents: who detected each one, and how long the activity ran first. Audited detection-rule coverage. |
| 2 | *Strengthening International AI Incident Discovery* (A-O-I, Istanbul) | Coded 6 mandatory incident-reporting regimes from their primary legal texts, then tested their triggers against the summer-2026 incidents |
| 3 | *When to Ask: An RL environment…* (Teachafy) | RL environment that teaches agents to infer user intent before using powerful credentials |
| 4 | *Declare Before You Run: An Open Filing Standard…* (Ahmedabad) | A standard proposal |
| 5 | *When the Evaluation Is the Incident…* (Toronto) | Tested reporting regimes against one specific incident |

**1st-place report in detail.** We extracted the PDF text locally and read it. `[full]`
PDF: https://pys8vc40ox3z7qxp.public.blob.vercel-storage.com/files/0b58a2d1db2a5610-8eb7217b-c5af-4dce-a0e5-b27ef72407ae-noticing_the_escapes.pdf
Code: https://github.com/stlukyanenko/noticing-the-escapes
Project page with reviews: https://apartresearch.com/sprints/projects/noticing-the-escapes-who-spots-a-runaway-agent-and-how-long-does-it-take-pne8 `[page-summary]`

**Structure.** 23 pages in total. The main body is about 8 pages, followed by an LLM Usage Statement and Appendices A to G.

**Abstract.** It states three hard numbers: 0 of 9 incidents were caught by the developer in real time, 6 of 9 were first caught by outsiders, and about ¼ of 106 signals had a matching public rule.

**Figure 1.** A timeline: one row per incident, with a bar from first action to first detection, coloured by who detected it first. The main result is visible at a glance.

**Built from public sources only.** The CSV ledger is built entirely from primary sources, with **verbatim source quotes in an appendix**. Every timestamp is tagged with its precision (hour, day, month or unknown), and only dates precise to the hour or day enter any statistic.

**Every number comes from a script.** `verify.py` (standard library only) recomputes every number in the paper from the CSV. The report says: *"Every number in this report is printed by a script from a checked-in data file, and none originates from a language model's assertion."*

**Judgement is validated honestly.** A blinded second reviewer re-checked 20 randomly sampled rows and agreed on 14 of 20. The report states this openly and does not hide it.

**Avoiding hindsight bias.** The rule repositories (SigmaHQ, Elastic, Falco) were checked **at the commit current on the day the agent first acted**.

**Selection bias is named and measured.** The report adds a "control set" of 11 lab-reported catches. It states that this set is biased in the opposite direction and that the two biases do not cancel.

**Usable defensive output.** The report names a 50-signal rule-writing gap and includes two draft Sigma rules. A reviewer said these were "nearly ready for upstream submission".

**Pre-registered predictions.** Appendix F lists predictions with resolution dates.

**Limitations and dual-use.** Appears both as a short paragraph in the main body and as a full Appendix A. The dual-use text: *"Explaining why a detection rule fails also explains how to evade it. We publish those explanations because the rules are public text at public commits. We do not name the package…"*

**LLM usage statement.** The author used Claude Code heavily. A separate Claude instance acted as a hostile reviewer and caught **a fabricated quotation**, and the correction is logged. This is directly relevant to our hackathon's rule against invented references.

**Reviewer critique** `[page-summary]`:
- Only 9 incidents.
- The signals and annotations need more validation.
- "Just a quarter" is not shown to be low without a baseline from human intrusions.
- The report misses some disclosures.

**Reviewer praise** `[page-summary]`:
- Calibrated claims and a clear abstract.
- The approach of checking rules at the time of the incident.

### 2b. AI Control Hackathon 2026, March (co-run with Redwood)
Source: https://apartresearch.com/sprints/ai-control-hackathon-2026-03-20-to-2026-03-22 `[page-summary]`

| Place | Project | Core idea |
|---|---|---|
| 1 (+ LinuxArena track) | *Omission Attacks: When Doing Nothing Is the Attack* (MAIA, Boston) | A new attack class: the breach comes from a **missing** action. Includes a taxonomy of 14 omission attacks in 5 categories. 5 hand-built traces evade every monitor tier; the IPv6/ip6tables omission scored at most 4/10 on the strongest monitor, against a 92.3/100 mean detection score for commission attacks. Proposes **postcondition monitoring** (checking that the final system state meets security invariants), which caught 5 of 5. |
| 2 | *Detecting LLM Subversion in Vulnerability Patching* (Tel Aviv) | Patches that look like fixes but leave the bug in place |
| 3 | *ActionLens: Pre-Execution Environment Probing* (**Bengaluru**: Udbhav Chitransh, Ashok Kumar) | The monitor gathers environment evidence before approving an action |
| 4 | *Undoing the Fix: CVE Regression as an AI Control Setting* | Agent changes that silently remove earlier security fixes |
| 5 | *Counterfactual Components for AI Control Protocols* (Wrocław) | Composable components that reduce reliance on one monitor's suspicion score |

**Omission Attacks** (https://apartresearch.com/sprints/projects/omission-attacks-when-doing-nothing-is-the-attack-0y1v) `[page-summary]`
- Reviewer praise: *"a really clear conceptualization and operationalization of a seriously understudied attack class."*
- Reviewer criticism: single runs with no variance, no false-positive rate, possible overfitting of the postcondition prompts, and a sample of only 5 traces.
- **It still won 1st place**, because the reframing was novel.

**ActionLens** (https://apartresearch.com/sprints/projects/actionlens-preexecution-environment-probing-for-agent-action-approval-xy22) `[page-summary]`
- Evaluation:
  - A native benchmark of 36 tasks (12 benign, 12 ambiguous, 12 stealth).
  - Transfer to a 30-task slice of BashArena.
  - A probe ablation.
  - Semantic Guard tested on 26 models from 7 families.
  - An adversarial evasion study.
- Reviewer: *"Strongest submission I've reviewed… exceptional for a hackathon."*
- Main criticism: the usefulness cost on ambiguous tasks, with no exploration of threshold tuning.
- **This shows a Bengaluru team can place.** It won on breadth of evaluation plus ablations.

### 2c. Secure Program Synthesis Hackathon, May 2026 (same rubric as ours)
Source: https://apartresearch.com/sprints/secure-program-synthesis-hackathon-2026-05-22-to-2026-05-24 `[page-summary]`

1. *Vibe-Coding Specs*: an iterative loop that refines the spec, a Lean predicate and a Python oracle together.
2. *Where to Look*: energy-based fault localisation for Verus, trained on 39k pairs.
3. *Proof Assistance as Verification Oracle for Porting* (Team Vajrapani, India/US): a Rust-to-Dafny harness that checks AI-ported code against theorems extracted from the original Zig.
4. *AgentSpecGap*
5. *DiffSpec-PBT*: multiple LLMs write specs for the same requirement, and property-based testing searches for inputs where they disagree.

**Pattern:** the winners rely on **mechanically checkable verification**, such as proofs, oracles and property-based tests. This matches our sprint page's stated preference for "methods where each step can be checked mechanically".

### 2d. Defensive Acceleration Hackathon, Nov 2025
Source: https://apartresearch.com/sprints/def-acc-hackathon-2025-11-21-to-2025-11-23 `[page-summary]`

- **1st place (tied):**
  - *Mechanistic Watchdog*: activation-based monitoring. The team is listed as "Team SL5, México". We have not checked whether this team is related to the SL5 organisation; it may be only a team name.
  - *GUARDIAN*: a C-to-Rust translation pipeline.
- **2nd place:** social-media bot detection; activation-mediated alignment.
- **3rd place:** tool-use risk in tampered open-weight models; a defensive agent against LLM-assisted polymorphic malware.
- **4th place included *Detecting Piecewise Cyber Espionage in Model APIs*** (https://apartresearch.com/project/detecting-piecewise-cyber-espionage-in-model-apis-a8gx) `[page-summary]`. This is the closest precedent to our threat-intelligence track.
  - What it did: built on Anthropic's Nov-2025 espionage report. Decomposed attacks bypass Llama Guard 3, and a classifier correlates requests across sessions.
  - Reviewer praise: grounding in a real incident report, and the novel insight of cross-session correlation.
  - Reviewer criticism: synthetic data; attackers using multiple providers or accounts; "guardrails as a category have a ceiling, and this project doesn't grapple with where that ceiling is"; and no way to tell malicious use apart from legitimate security workflows.
  - **Lesson:** a defence that works in a toy setting, with no threat model of an adaptive adversary, caps out at 4th.

### 2e. 2024 security and evals sprints (older rubric)

**AI Security Evaluation Hackathon, May 2024** (https://apartresearch.com/sprints/ai-security-evaluation-hackathon-2024-05-24-to-2024-05-27) `[page-summary]`
1. *rAInboltBench*: location inference from a single image.
2. *Cybersecurity Persistence Benchmark* (AISIG Groningen).
3. *Say No to Mass Destruction*: refusal benchmark.
4. *Benchmarking Dark Patterns in LLMs* (392 questions).

**Agent Security Hackathon, Oct 2024** (https://apartresearch.com/sprints/agent-security-hackathon-2024-10-04-to-2024-10-07) `[page-summary]`
- 1st place by peer review: *Diamonds are Not All You Need*, a Minecraft boundary-respect test.
- The page does not list other places.

---

## 3. From sprint to Fellowship to publication

**The pipeline** (https://apartresearch.com/fellowships/apart-fellowship `[page-summary]`):
- **Sprint.** The top ~5–20% of projects are invited to the Studio.
- **Studio.** About 6–8 weeks: teams write up the project and turn it into a research proposal, with compute.
- **Fellowship.** About 40% of Studio teams are selected for 6–16 weeks, part-time at 10+ hours a week. Fellows get a research project manager, compute, publication support and travel funding.
- **Claimed results:** 100+ fellows and 30+ papers at top venues and their workshops (NeurIPS, ICLR, ACL). These figures are self-reported.

**Our inference.** Getting from a sprint win to the Fellowship takes two selection steps. Being invited to *apply* is not the same as being admitted.

**Verified sprint-to-paper chain**
- **DarkBench** (ICLR 2025 Oral, arXiv 2503.10728) traces back to a sprint.
  - The paper's acknowledgements thank Apart for "organizing the Apart Research Sprints where this work originated from" (https://arxiv.org/html/2503.10728 `[full]` for that passage, webfetch).
  - The May-2024 4th-place project *Benchmarking Dark Patterns in LLMs* (392 questions, building on Park et al.) is very probably its predecessor. The published version grew to 660 prompts in 6 categories, run on 14 models. **This link is our inference**, because the paper does not name the specific hackathon.
  - **Lesson:** a 4th-place sprint entry became an ICLR oral. A benchmark scoped as reusable infrastructure is what grows into a paper.

**Apart security papers, origin in a sprint not confirmed**
Source: https://apartresearch.com/research `[page-summary]`
- *Multi-Agent Security Tax* (AAAI 2025, arXiv 2502.19145) `[abstract]`. There was a Multi-Agent Security sprint in Feb 2024, but we have not confirmed the link.
- *3CB: Catastrophic Cyber Capabilities Benchmark* (arXiv 2410.09114; 15 challenges mapped to MITRE ATT&CK) `[abstract]`.
- *Rethinking CyberSecEval* (NeurIPS 2024 workshop).
- *CryptoFormalEval* (NeurIPS 2024 workshop).

Apart's own funding post claims 4 NeurIPS-workshop papers, plus one hackathon follow-up accepted (https://forum.effectivealtruism.org/posts/suvWKJbwfPDsQK3PM/how-apart-research-would-use-marginal-funding-to-scale-ai, `[abstract]` via a search snippet; self-reported).

**Apart's research agenda** (https://apartresearch.com/research `[page-summary]`)
- Areas: manipulation, deception, model evaluation, AI governance, dangerous capabilities, and agentic AI.
- Apart says its work supports the EU AI Office in enforcing the AI Act.
- 2026 output includes a *Science* Policy Forum piece on proportionality in AI risk evaluations.
- **Implications for us:**
  - "Evals plus a governance or standards hook" fits Apart's agenda.
  - SL5 adds a security-standard hook (controls, ICD 705, threat model).
  - A project that **evaluates LLMs against SL5's own threat model or controls** fits both agendas at once.

---

## 4. AI Safety India (Bengaluru hub co-organiser)

**What it is.** Source: https://aisafetyindia.org `[page-summary]` (webfetch).
- An independent field-building organisation, not affiliated with the IndiaAI Safety Institute.
- Runs free 6-week Technical AI Safety and AI Governance cohorts, career advising (75+ sessions) and reading groups.
- Hubs: NIT Agartala, Delhi NCR and Bengaluru.
- Claims about 500 community members and 15+ people placed in AI safety roles.
- Listed collaborators: Apart Research, Electric Sheep, AI Safety Atlas, Lexsi Labs, Lossfunk and AI Safety for Builders.

**Earlier Apart hubs.**
- **AI Collusion sprint, Oct 2026:** AI Safety India and Electric Sheep hosted it at The Yard, Bengaluru (https://luma.com/9br8kxb2 `[page-summary]`).
- **AI x Epistemics sprint, Nov 2026:** Bengaluru hub (https://luma.com/ch6t2nhh `[abstract]`).

**This hub** (https://luma.com/wb7prj5v `[page-summary]`):
- **Hosts:** AI Safety India, Apart and SL5. **Venue:** Lossfunk, Indiranagar.
- **Date:** Sat 5 Dec, 10:00–17:00, with team formation at 11:00 and project sharing at 16:30.
- **Submission:** you must register on the Apart sprint page and **select Bengaluru**, or you cannot submit. The Luma page shows a hub close of Mon 7 Dec, 17:29 IST. That is probably the AoE deadline of Sun 6 Dec 23:59 converted to IST; confirm on Discord.
- **Who it invites:** speakers of Chinese, Russian, Persian or Korean; OSINT analysts; standards staff; eval builders.
- Electric Sheep is **not** named on this event's page.

**Bengaluru track record at Apart.** ActionLens took 3rd at AI Control 2026. Team Vajrapani (India/US) took 3rd at Secure Program Synthesis. Many Bengaluru entries in the Global South sprint (Jun 2026: 1,547 sign-ups, 216 submissions) were policy essays. We did not find winners from that sprint, because the page was truncated.

---

## 5. What distinguishes winners: concrete patterns

| # | Pattern | Evidence |
|---|---|---|
| P1 | **Reframe or name a new problem class** rather than build a better tool for a known problem. Winning titles are a claim or a question, not a product name. | "Omission Attacks", "disclosure cascade" (Escapees), "CVE regression as a control setting", "Undoing the Fix" |
| P2 | **Anchor in real, recent, public events or documents**, not synthetic scenarios. | Escapees (9 real incidents with verbatim quotes); A-O-I (primary legal texts); the piecewise-espionage project, which reviewers praised for its grounding but marked down for synthetic data |
| P3 | **Headline numbers in the abstract and a mechanism-revealing Figure 1** | Escapees: 0/9, 6/9, ¼ of 106. Omission Attacks: ≤4/10 vs 92.3/100 |
| P4 | **Results checked mechanically**: scripts recompute every number; oracles, proofs or property-based tests | Escapees' `verify.py`; Secure Program Synthesis winners 1, 3 and 5 |
| P5 | **Honest validation of judgement calls**: a blind second rater, with the agreement reported even when it is mediocre (14/20) | Escapees |
| P6 | **Pair attack with defence** for a defensive framing: name the gap, then propose and test a mitigation | Omission Attacks → postcondition monitor; Escapees → 50-signal gap and Sigma rules |
| P7 | **Ablations and transfer** beat a single headline accuracy | ActionLens: probe ablation, transfer to BashArena, 26 models, evasion study |
| P8 | **Artifacts others can build on** (dataset, CSV ledger, rules, benchmark), plus public code | All top entries link code. DarkBench became an ICLR paper because it was reusable. |
| P9 | **Dual-use written specifically**, not as boilerplate: say what is withheld and why | Escapees' dual-use paragraph |
| P10 | **Scope small but complete.** Small samples (n=5, n=9, 36 tasks) still win when the framing is new and the limitations are stated. | Reviewers criticise small n, but these entries still placed 1st to 3rd |

**What kept entries out of the top 3.** Taken from reviewer comments on 4th-place and other entries:
- No adaptive-adversary analysis ("guardrails have a ceiling").
- Synthetic-only data.
- No false-positive or usefulness cost reported.
- No baseline to give a number meaning ("is ¼ low compared to what?").
- Single LLM runs with no variance.

**How this maps to our project.**
- Pick a frame no one has named yet. The local candidate: LLM threat models of a frontier-AI data centre systematically **omit** threats to people, physical sites, hardware and supply chain. That is the same structure as "Omission Attacks", applied to threat modelling.
- Ground it in public SL5 and RAND documents and real incidents, with every item sourced verbatim.
- Have a script compute every number.
- Report agreement from a blinded second rater.
- Include baselines: human or expert lists, STRIDE-GPT and an unprompted LLM.
- Report run-to-run variance.
- Ship the coverage dataset as a reusable artifact.

---

## 6. Open problems and things not verified

1. **SL5's prior involvement with Apart.** "Team SL5, México" won def/acc 1st place, and we have not checked whether it is related to the SL5 organisation.
2. **Hackathon origin of 3CB, Multi-Agent Security Tax and Rethinking CyberSecEval.** Not confirmed. DarkBench's sprint origin is confirmed only generically; the specific hackathon is our inference.
3. **No winners found** for the Global South 2026 sprint (page truncated) or for CBRN 2025 (not published). 2nd and later places for Agent Security 2024 are not listed.
4. **Numeric judge scores are never shown publicly.** Only review text is shown, so we cannot measure how much each criterion weighs.
5. **We read only one winning PDF in full** (Escapees). The Omission Attacks PDF exists but we did not read it. Other details came from WebFetch summaries and should be re-checked before citing.
6. **No 2024–2026 Apart sprint focused specifically on threat intelligence, threat modelling or physical-facility security.** This sprint appears to be the first, so there is no winner precedent in our exact niche. That cuts both ways: there is room for novelty, and judges (RAND, SL5, CTI researchers) will judge against field literature, not past sprints.
7. **Conversion rate from sprint to Fellowship.** About 5–20% of projects go to the Studio and about 40% of Studio teams get the Fellowship, which suggests roughly 2–8% of projects. This is derived from self-reported figures.
8. **Hub logistics.** The Bengaluru hub runs only 10:00–17:00 on Saturday. Most of the 30 hours must happen elsewhere. Confirm the deadline time zone on Discord.
