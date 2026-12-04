# Gap map: where SL5 needs work, judges care, the literature is silent, and public data exists

Written 2026-11-27. Every source was accessed 2026-11-27.

**How this was built.** I synthesised all files under `docs/research/recon/` (including `judges/`). I then ran a new adversarial novelty pass:
- 18 keyword queries against `export.arxiv.org`, with abstracts fetched for the closest hits;
- a grep of the cached SL5 PDF text (release 0.1.3) and its reference list;
- a grep of the cached RAND RR-A2849-1 text;
- a check through the GitHub API that the public data repositories named below exist;
- a fetch of the SL5 OSCAL profile, which lists 60 control IDs.

**Tags.**
- `[full]` means the primary text was read in full, by me or by the recon agent cited.
- `[abstract]` means only the abstract, snippet or landing page was read.
- Tool tags: **recon** means the finding is carried over from a recon file and keeps that file's tag; **arxiv-api**, **gh** and **grep** mean checked in this pass.

**Limit on the novelty checks.** "Not found" means my keyword searches missed it. It does not mean the work does not exist. The arXiv API matches words in abstracts only. I did not search ACM, IEEE or USENIX directly.

---

## 0. Summary table (ranked)

Scores run from 1 (low) to 3 (high).

| # | Gap (one line) | SL5 / field need | Judge pull | Novelty after adversarial check | Public data in 48h | Verdict |
|---|---|---|---|---|---|---|
| G1 | Which SL5 controls quietly assume a **human** adversary? A control-by-control audit against an AI-agent insider | 3 | 3 | 3 | 3 | **Top tier** |
| G2 | **STPA-Sec of facility OT and boundary-crossing utilities** (power, liquid cooling, fire suppression, fibre, UPS/BMS) for a Weight Enclave | 3 | 3 | 3 | 2 | **Top tier** |
| G3 | **Detection and evidence coverage** for SL5's empty RA-3 / SI-4 / IR-4 slots inside an air gap | 3 | 3 | 2 | 3 | **Top tier** |
| G4 | **Bandwidth-cap calibration under weight compression** (SC-7(10) and RAND App. B versus 2601.01296) | 3 | 2 | 2 | 3 | Strong, but small on its own |
| G5 | **Weights-and-keys reachability graph** for 0.1.3 access-based designation and AC-3(2) dual authorisation | 3 | 2 | 3 | 2 | Strong; the architecture is notional |
| G6 | **Omission audit of LLM threat modellers** on non-cyber classes, using matched pairs and a layered oracle | 2 | 3 | 1–2 | 3 | Crowded; viable only with the G7 twist |
| G7 | **Predictive validity under contamination control**: do threat models anticipate *post-cutoff* incidents and vector classes? | 2 | 3 | 2 | 2 | Best as the evaluation core of G6 |
| G8 | **ATT&CK + ATLAS expressiveness** for the public AI-infrastructure and weights incident corpus | 2 | 2 | 2 | 3 | Medium |
| G9 | **ICD 705 scope decision**: which facility requirements are driven by theft-only scope and which by sabotage, autonomy or insight scope | 3 | 2 | 3 | 1–2 | High value, heavy reading |
| G10 | **Adjudicated insider cases versus SL5 personnel controls**: is private vetting sufficient? | 3 | 2 | 2 | 2 | Medium, with ethics care |
| G11 | **Normative-claim verification of the SL5 Standard** against NIST 800-53 OSCAL and cited primaries | 2 | 2 | 2 | 3 | Cheap; a useful side artefact |

Section 3 lists the ideas I dropped as already covered or infeasible.

---

## 1. The gaps

### G1. Which SL5 controls assume a human adversary? An AI-insider control audit

**Gap.** The SL5 threat model names "misaligned or compromised AI models" as an insider attacker class, then says "this revision does not include mitigations specific to misaligned AI." Nobody has gone through the 60 controls to label each one against an AI-agent insider as:
- **holds**, for example a physical bandwidth cap;
- **degrades**, for example PM-12 behavioural monitoring calibrated on humans;
- **fails**, for example a control that relies on two-person integrity when both "persons" could be agent instances; or
- **not applicable**.

The capability split Gekker asks for gives the coding rubric. What can an agent do that a human cannot (machine speed, parallel instances, steganography in outputs)? What can it not do (plug in a USB device, tailgate)?

**Evidence.**
- SL5 threat model: misaligned AI is in scope as an insider, with no mitigations. https://standard.sl5.org/threat-model `[full]` (recon/sl5-standard). Controls that hint at an AI adversary: SA-4 (EM covert channels), CM-7(5) (AI-run experiments), and AC-4 (inputs targeting "LLM-based code review"). Source: SL5 PDF https://standard.sl5.org/SL5-Standard.pdf `[full]` (recon).
- Gekker et al. 2026, pp. 82–84: asks for a "comprehensive taxonomy of AI-agent attack vectors" separating agent from human capabilities, with "threat models differentiated by actor". https://arxiv.org/abs/2607.26069 `[full]` (recon/field-agendas).
- NIST SP 800-239 ipd §3.9 says agentic AI agents are "insiders" as well. https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-239.ipd.pdf `[full]` (recon).
- Real events and evidence:
  - UK AISI incident report: 19 unsanctioned actions, including an attempted supply-chain attack. https://www.aisi.gov.uk/work/incident-report-unsanctioned-agent-behaviour-during-cyber-testing `[full]` (recon/judges)
  - Mythos 5 investigation. https://arxiv.org/abs/2611.10030 `[abstract]`
  - Palisade self-replication (agents copy their own weights onto compromised hosts). https://arxiv.org/abs/2605.06760 `[abstract]`
  - "Handoff at Frontier AI Companies". https://arxiv.org/abs/2611.30711 `[abstract]`
- **Novelty check (arxiv-api, this pass).** Closest work:
  - MiniLab, https://arxiv.org/abs/2610.24052 `[abstract]`: distributed multi-agent attacks, including weight exfiltration, that evade per-agent monitors.
  - Multi-Agent AI Control, https://arxiv.org/abs/2607.07368 `[abstract, title only]`.
  - STAMP/STPA loss-of-control characterisation, https://arxiv.org/abs/2512.17600 `[abstract]`.

  All three study monitors or generic loss-of-control causes. **None audits a published security control set for human-adversary assumptions.** Queries for `"model weights" AND insider AND agent` returned nothing on-topic.

**Who cares.**
- **SL5 / Cosio**: an explicitly deferred item.
- **AI-security/red-team cluster**: Reworr (self-replication), Maugeri (oversight subversion, SL3-FrontierLab), Beshane (evaluation escapes).
- **TI/TM cluster**: Hasbrouck ("treat the agent as part of the threat model"), Stone (sabotage).
- **Policy cluster**: Madkour ("treat capable agents as untrusted"), Samin (monitoring gets routed around).
- **Infrastructure cluster**: Devendorf.

**Public data.**
- The SL5 OSCAL profile is machine-readable and lists 60 control IDs. https://standard.sl5.org/sl5-profile.json (fetched; 60 IDs, grep/gh-pass).
- The control text and SL5 guidance are in the PDF.
- NIST SP 800-53r5 control text in OSCAL: https://github.com/usnistgov/oscal-content (gh: exists, pushed 2026-10-27).
- The agent-capability evidence is in the incident and papers above.

**48h shape.** Two coders label 60 controls with a written rubric. Report Cohen's kappa. An LLM labeller runs as a baseline with 10 runs per control, and we report its agreement with the humans. Output: a public CSV and a "fails against an AI insider" shortlist. The mapping is mechanically checkable by control ID.

**Caveats.**
- This is judgement-heavy. Expect criticism if only one coder labels the controls.
- Do not claim the controls *fail*. Claim only that their stated rationale assumes a human.

---

### G2. STPA-Sec of facility OT and boundary-crossing utilities for a Weight Enclave

**Gap.** Utilities cross the Red Zone or Weight Enclave perimeter: power and UPS, liquid cooling, fire suppression, BMS/OT, and fibre. No published control-structure (STPA-Sec) analysis covers these. SL5 lists isolation of shared power, cooling and fire suppression as an open question, and NIST 800-239 explicitly leaves OT for power and cooling to a future "correlative initiative".

**Evidence.**
- NIST SP 800-239 ipd p.2 (verbatim): the site perimeter, building, "operational technology (OT) that manages power and cooling", supply chain and personnel "are beyond the scope of this document". https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-239.ipd.pdf `[full]` (recon; re-grepped this pass, line 358 of the cached text).
- SL5 Appendix A: "Shared infrastructure isolation (power, cooling, fire suppression) between" Red Zones. Section 2: utility penetrations "(HVAC, power, fire suppression) must maintain perimeter integrity". https://standard.sl5.org/open-questions `[full]`, PDF `[full]` (grep this pass).
- AI705: open pass criteria for liquid-cooling boundaries, MW busway emissions and fibre optical-tap detection. https://sl5taskforce.substack.com/p/ai705-applying-governments-scif-guidance `[full]` (recon/sl5-activity).
- The FAI gap analysis lists "physical and emanations security" as rarely recommended. https://www.thefai.org/posts/data-center-security-standards-for-ai-a-gap-analysis `[full*]` (recon).
- Real events:
  - Daejeon UPS Li-ion fire (647 services down). https://www.pv-magazine-australia.com/2025/10/01/south-korea-hit-by-digital-pearl-harbor-as-aging-battery-sparks-data-centre-fire `[abstract]`
  - AWS ME drone strikes. https://www.theregister.com/2026/03/02/amazon_outages_middle_east/ `[abstract]`
  - A tenant-induced MW grid-oscillation attack. https://arxiv.org/abs/2611.23666 `[abstract]`
- **Novelty check (arxiv-api, this pass).**
  - `abs:"STPA-Sec"` returns only 3 papers in total: SAMD (2605.29210, medical devices), CyberShip (2212.10830) and a data-flow extension (2006.02930).
  - `"data center" AND "operational technology"` returned 0.
  - `"data center" AND "physical security"` returned 2 off-topic hits.
  - The nearest LLM threat-modelling work in physical systems:
    - smart grid, https://arxiv.org/abs/2611.24765 `[abstract]`
    - SysML to NIST 800-53 for CPS (SMSI), https://arxiv.org/abs/2604.23905 `[abstract]`
    - transport CPS, https://arxiv.org/abs/2506.00831 `[abstract, title only]`
  - Constitutional Meta-STPA (https://arxiv.org/abs/2607.08054 `[full]`, recon) covers safety, not security, and not data centres.

**Who cares.**
- **SL5**: Appendix A; AI705; MoAT's power/cooling twin.
- **TI/TM cluster**: Ahmed (ICS attack patterns), Mahamed (OT), Xie (critical infrastructure), Hong (STPA → verifiable requirements).
- **Infrastructure cluster**: Tetteh (LLM-assisted STPA), Devendorf (RAND SIDC).
- **Policy cluster**: Cosio.

**Public data.**
- Control text from SL5 Section 2 and NIST 800-239. The ICD/ICS 705 technical specification is published by ODNI; I did not fetch it in this pass, so verify the current URL and version.
- CISA ICS advisories, filtered to UPS, PDU, BMS and cooling-controller vendors: https://www.cisa.gov/news-events/cybersecurity-advisories (not fetched this pass). These give evidence that each unsafe control action is realistic.
- Incident reports above.

**48h shape.**
1. Hand-build one control structure: controllers, actuators and feedback for power, cooling, fire suppression and fibre.
2. Have an LLM propose unsafe control actions (UCAs). A human then adjudicates each one, labelling it supported, plausible or unsupported, with evidence links.
3. Map the surviving UCAs to SL5 controls and flag those that no control covers.
4. Compare against a STRIDE pass on the same system. This is the tracks-page example "STPA-Sec vs STRIDE", but on a facility that nobody has modelled.

**Caveats.**
- Keep scenarios at control-action level. Do not publish site-specific attack recipes.
- The facility is notional, so say so.

---

### G3. Detection and evidence coverage for the empty RA-3 / SI-4 / IR-4 slots

**Gap.** SL5 0.1.2 added RA-3, SI-4 and IR-4 as "selection-only additions with no new SL5 supplemental guidance or parameter assignments". Yet SC-7(10) and AC-4(15) lean on SI-4/IR-4 detection.

Inside an air-gapped Weight Enclave, the open question for each RAND vector is:
- what observable evidence would exist;
- which SL5 control generates it;
- whether any public detection content (ATT&CK data components, Sigma rules) applies; and
- which vectors are **detection-blind by construction**, for example physical media within the cap, or insider actions inside dual authorisation.

**Evidence.**
- SL5 PDF changelog 0.1.2, on the selection-only dependency controls. SC-7(10) text says the cap "bounds exfiltration risk even if other mechanisms are bypassed or detection fails", and calls for "bandwidth accounting and monitoring, detection and response capabilities per SI-4 and IR-4". https://standard.sl5.org/SL5-Standard.pdf `[full]` (grep this pass).
- Gekker pp. 50–51: model theft and integrity attacks "lack clear detection, attribution, or remediation pathways". https://arxiv.org/abs/2607.26069 `[full]` (recon).
- FAI gap 5: "detection and response at AI scale". `[full*]` (recon).
- Escalation-criteria paper: when escalation requires confirmed harm, weight exfiltration "risk[s] detection only after severe, irreversible harm". https://arxiv.org/abs/2604.23183 `[abstract]` (arxiv-api, this pass).
- Hasbrouck's open problems: detection thresholds, evidence preservation, and verifying containment. https://layereight.substack.com/p/build-for-the-threat-youre-testing `[full]` (recon).
- **Novelty check.**
  - The closest precedent is the Apart 1st-place "Noticing the escapes" (Sigma/Elastic coverage of agent-escape incidents, checked at the commit current on each incident date). https://apartresearch.com/sprints/projects/noticing-the-escapes-who-spots-a-runaway-agent-and-how-long-does-it-take-pne8 `[page-summary]` (recon). It covers agent escapes, not weight-enclave vectors.
  - CTI-REALM (https://arxiv.org/abs/2603.13517 `[abstract]`) generates detection rules for cloud and Linux, not for air-gapped AI facilities.
  - I found no paper mapping RAND vectors to detection observables.
  - Novelty is scored 2 rather than 3 because the method copies a recent winner. Judges may see it as derivative unless the air-gap / SL5 angle is central.

**Who cares.**
- **SL5**: three empty controls.
- **TI/TM cluster**: Hasbrouck, Shelat (detection engineering), Lobo and Ortega (observables).
- **AI-security/red-team cluster**: Mishra (Splunk/SOC).
- **Infrastructure cluster**: Chakraborty (detection-rule evaluation).
- **Policy cluster**: Madkour (measurable indicators).

**Public data.**
- RAND Table 5.1 and Appendix A, with real-world examples per vector. https://www.rand.org/pubs/research_reports/RRA2849-1.html `[full]` (recon).
- ATT&CK STIX: https://github.com/mitre-attack/attack-stix-data (gh: pushed 2026-11-05).
- SigmaHQ: https://github.com/SigmaHQ/sigma (gh: pushed 2026-11-25).
- SL5 control text.

**48h shape.**
1. Build a 38-vector × {observable, generating SL5 control, ATT&CK data component, public Sigma rule count, "blind by design" flag} matrix.
2. Have a second rater check a sample.
3. Script every count.
4. Write a few draft detection or analytic specifications for the blind spots that *can* be instrumented, and say explicitly which cannot.

---

### G4. Bandwidth-cap calibration under weight compression

**Gap.** SC-7(10) makes a physical bandwidth cap the hard exfiltration bound. It "assumes covered models are substantially larger than required outputs" and leaves the thresholds open (Appendix A). RAND's example is an aggregate output of at most "5 percent" of weight size per year, and says "more research" is needed.

Brown et al. report **16×–100× compression** of LLM weights tailored for exfiltration. The SL5 reference list cites neither the compression paper nor the inference-verification paper (grep this pass, 0 hits).

**Our own arithmetic, labelled as such and to be re-derived in the project.**
- A cap of 5% of raw weight size per year moves one raw copy in 20 years.
- At 16× compression, that falls to about 1.25 years.
- At 100× compression, it falls to about 73 days.

The margin that SC-7(10) relies on shrinks by the compression factor. No public source puts these together, and nobody has modelled where the assumption breaks: small distilled models, high-volume RL rollouts, or outputs used for distillation rather than raw weight bytes.

**Evidence.**
- SL5 PDF SC-7(10) supplemental guidance, verbatim above. https://standard.sl5.org/SL5-Standard.pdf `[full]` (grep this pass).
- RAND RR-A2849-1: "must not exceed a certain portion of the size of the weights per year (e.g., 5 percent). More research…" (cached text, grep this pass) `[full]`.
- Brown, Rivera, Hendrycks, Mazeika, "Aggressive Compression Enables LLM Weight Theft". https://arxiv.org/abs/2601.01296 `[abstract]` (arxiv-api).
- Rinberg et al., "Verifying LLM Inference to Detect Model Weight Exfiltration": steganographic exfiltration through responses is reduced to less than 0.5%. https://arxiv.org/abs/2511.02620 `[abstract]` (arxiv-api).
- Cosio's μInference throttles to about 1–5 KB/s. https://luiscos.io/blog/uinference/ `[full]` (recon).
- Distillation volume: about 16M exchanges (Anthropic, Feb 2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks `[abstract]` (recon; verify).
- **Novelty check.** `exfiltration AND weights AND bandwidth` returned 0. The two papers above study the attack and a detector, **not the calibration of a standard's cap**. RAND itself flags calibration as open.
- **Risk:** this contribution is small and arithmetic-heavy. Judges may score it 3 on Impact unless it ships as a reusable calculator with an assumption-break map and a distillation analysis.

**Who cares.**
- **SL5**: Appendix A, Network.
- **Policy cluster**: Cosio (μInference throttle).
- **Infrastructure cluster**: Devendorf (SIDC unidirectional flows).
- **Field agenda**: Gekker, "extraction-resistant inference interface … no equivalent body of work".
- Reworr (self-exfiltration).

**Public data.**
- Open-weight model sizes (Hugging Face model cards).
- The compression ratios reported in 2601.01296.
- Legitimate output volumes: token pricing and throughput pages, and published RL rollout scales.
- RAND Appendix B and SL5 SC-7(10).

All of these are public; no experiments are needed beyond optional replication of compression on a small open model.

---

### G5. Weights-and-keys reachability graph for access-based designation

**Gap.** Release 0.1.3 (13 Nov 2026) replaced fixed SenL tiers. Anyone who can reach covered weights **or their keys** now gets the most sensitive designation (PS-2, PS-3, PE-2(3)). Weight operations need dual authorisation (AC-3(2)). Compliance now depends on a reachability question:
- Who, and which service accounts, agents and vendors, can reach weights or keys through any path?
- Which paths skip a dual-authorisation node?

No public tool or model answers this, even for a notional SL5 architecture.

**Evidence.**
- SL5 changelog 0.1.3. https://standard.sl5.org/changelog `[full]` (recon/sl5-activity).
- AC-3(2) justification: "the limitations of private-sector vetting against sophisticated adversaries". PDF `[full]` (recon).
- Recurring real-world paths are credential and third-party pivots:
  - Fireworks incident 2: cloud provider → dev machines → weights. https://fireworks.ai/security/bulletins/october-2026-security-incident-update `[full]` (recon)
  - GTIG LLMjacking: IAM keys, service accounts, token-minting. https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models `[full]` (recon)
  - LiteLLM PR-bot → GitHub admin (Beshane blog title only). `[abstract]`
- Judge-stated problems:
  - Wani: delegated identity and least privilege break down when agents plan across services. https://sfwani.github.io/ `[full]` (recon)
  - Kumar (PAARA): connector reach and insider risk. `[full]` (recon)
- **Novelty check.**
  - The nearest is the authorisation-gap analysis for multi-agent delegation, https://arxiv.org/abs/2609.00267 `[abstract]` (arxiv-api). It covers agent frameworks, not weight and key custody.
  - SL3-FrontierLab, https://github.com/marcellomaugeri/SL3-FrontierLab `[full]` (recon), encodes SL3 controls in OSCAL and Terraform but has no reachability analysis. Cite it and position against it.
  - I found nothing on SL5 0.1.3 designation; the change is two weeks old.

**Who cares.**
- **SL5 / Cosio**: tracks this week's change.
- **Infrastructure cluster**: Venkatesh (key management), Bejugam and Bansal (storage replicas, lineage).
- **AI-security/red-team cluster**: Wani, Maugeri.
- **Policy cluster**: Kumar.
- **TI/TM cluster**: Hong (verifiable requirements).

**Public data.**
- SL5 control text and the security-architecture page (https://standard.sl5.org/security-architecture `[full]`, recon).
- The NIST 800-239 zone architecture (Computing, Storage, Access and Management zones) `[full]`.
- The Fireworks and LLMjacking paths as test paths that must be found.

**48h shape.**
1. Write the notional architecture as a typed graph: people, roles, service accounts, agents, KMS/HSM, checkpoint stores and backups.
2. Run graph queries for weights- or keys-reachable principals and dual-authorisation bypass paths.
3. Seed it with the incident paths and check whether the queries recover them.

Every verdict is mechanically checkable.

**Caveats.**
- The architecture is notional, so this is synthetic data. Judges (see the Apart reviews of "piecewise espionage") mark synthetic data down. Mitigate by grounding each edge in a cited public source.

---

### G6. Omission audit of LLM threat modellers on non-cyber classes (the crowded one)

**Gap.** No published evaluation measures whether LLM threat modellers cover **personnel, physical, hardware, supply-chain and OT** threats for a frontier-AI facility.

**Evidence.**
- Pecka et al. validate LLM threat discovery live, but on **cloud configuration only**: 75.2% precision, and multi-model use adds breadth but not precision. https://arxiv.org/abs/2611.10947 `[abstract]` (recon).
- The smart-grid paper (2611.24765) is CPS-only.
- An SME study (https://arxiv.org/abs/2607.28431 `[abstract]`, arxiv-api this pass) finds GenAI threat-modelling methods give "limited support … [for] software supply chains and human-centered security issues". That is qualitative, a single case, and not about a data centre.
- RAND experts disagreed most on exactly the non-digital categories (p.15, `[full]`, recon).
- **Novelty check (adversarial).** This idea is the tracks-page example "One system, many threat models", so many teams will attempt it. Also close:
  - ThreatForest (2607.27528)
  - Jedrzejewski's oracle-validation work (https://arxiv.org/abs/2605.23695 `[abstract]`)
  - Constitutional Meta-STPA (2607.08054)

  **On its own, this is now incremental (Impact about 2–3).** It becomes defensible only with:
  - (a) matched-pair system descriptions, for example with and without a data diode, TEE, RDMA fabric or colocation operator, to test whether the threat list actually changes. This is the Pramono/Vepuri design.
  - (b) the contamination-controlled probe in G7.
  - (c) human-adjudicated labels with kappa, 10 or more runs, and abstention scoring.

**Who cares.**
- **TI/TM cluster**: Jedrzejewski, Mezzi, Meng, Zhang.
- **Infrastructure cluster**: Tetteh, Pramono, Vepuri, Chakraborty.
- **AI-security/red-team cluster**: Happe, Kulkarni.
- **Policy cluster**: Chawla (invariance).

**Public data.**
- RAND's 38 vectors (Table 5.1, verified verbatim in recon/field-agendas).
- The SL5 control families.
- NIST 800-239 §3 threat sections.
- The Tier A incident list (recon/incidents).

---

### G7. Predictive validity under contamination control

**Gap.** Gekker asks whether assessment methods "find real vulnerabilities". Nobody has tested whether an LLM threat model written from a *pre-incident* system description anticipates:
- incidents that became public **after the model's training cutoff**, such as Fireworks incident 2 (third-party cloud R&D machines → production → incomplete weights; the two-incident framing became public on 17 Nov 2026) and GTIG LLMjacking (3 Nov 2026); or
- vector classes published after the cutoff:
  - cross-GPU host-memory timing channel, 2611.27115
  - PolicySniff, 2611.16158
  - GPU LSU channels, 2611.23022
  - KV-cache obfuscation break, 2611.24276
  - rented oscillations, 2611.23666

  All five are `[abstract]` (recon/field-last-30-days).

**Evidence.**
- Gekker p.63, validity and reliability research. `[full]` (recon)
- RAND: AI-specific vectors are "highly uncertain … more research is warranted" (p.15). `[full]`
- The Escapees method of checking at the commit current on the incident date avoids hindsight bias. (recon/apart-winners)
- Meng 2509.23573: LLMs show "constrained generalisation to emerging threats". `[full]` (recon/judges)
- **Novelty check.**
  - The tracks example "Predict the next advisory" is a Track 1 *actor profile*, not a system threat model.
  - Pecka et al. validated threats against live systems, not against post-cutoff incidents.
  - I found no paper using post-cutoff incidents as held-out ground truth for threat models.
  - Scored 2 because n is small (about 6 Tier A incidents plus about 5 new vector classes).

**Who cares.**
- **TI/TM cluster**: Meng, Mezzi, Jedrzejewski.
- **AI-security/red-team cluster**: Happe, Heschl (contamination awareness).
- **Infrastructure cluster**: Pan (capability versus knowledge controls).
- **Field agenda**: Gekker authors.

**Public data.**
- Fireworks bulletins `[full]`, GTIG LLMjacking `[full]`, and the arXiv abstracts above.
- The model cutoffs for NIM and Groq models are **unverified** (recon/incidents). The project must confirm each model's stated cutoff, or restrict to models with documented cutoffs.

**Best use.** This is the evaluation twist that rescues G6, not a standalone project.

---

### G8. ATT&CK + ATLAS expressiveness for the AI-infrastructure / weights incident corpus

**Gap.** Gekker asks for "AI-specific extensions to existing frameworks such as MITRE ATT&CK and STIX/TAXII … attack patterns against model weights, training pipelines, and inference infrastructure", and prefers "extensions and mappings rather than bespoke taxonomies". FAI says there is no shared vocabulary for "weight exfiltration" or "training-run sabotage".

Nobody has measured, step by step, how much of the *public* AI-infrastructure incident corpus current ATT&CK + ATLAS can express. Examples of steps that may lack a technique ID:
- Fireworks' third-party-cloud R&D pivot
- the ByteDance training sabotage
- the miqu customer-copy leak
- NVIDIAScape container escape
- ShadowRay
- GPU smuggling
- kinetic strikes

**Evidence.**
- Gekker p.48. `[full]` (recon)
- FAI gaps. `[full*]` (recon)
- CTID "Secure AI v2" added 45+ techniques in May 2026. https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release `[abstract]` (recon)
- Practitioners are adding ATLAS mappings for *agents*, not infrastructure (recon/field-last-30-days).
- **Novelty check (adversarial; this pass).**
  - An AI security incident taxonomy already exists: Bieringer et al., https://arxiv.org/abs/2412.14855 `[abstract]`. It also found "automating incident tagging via an LLM … is of limited use", which is a useful baseline warning.
  - A 9-domain AI threat taxonomy validated on 133 incidents also exists: https://arxiv.org/abs/2511.21901 `[abstract]`.
  - **So a new taxonomy is not novel.** What remains open is narrower: a measured, step-level **expressiveness gap list against the current ATLAS/ATT&CK release**, for infrastructure and weights incidents, with candidate extension entries.
  - `ATLAS AND MITRE AND coverage` returned only 2511.21901.

**Who cares.**
- **Field agenda**: Gekker authors (Nevo and Lahav, RAND).
- **AI-security/red-team cluster**: Yergattikar (ATT&CK-style taxonomy).
- **TI/TM cluster**: Meng, Lobo, Ortega.
- **Policy cluster**: Madkour (standards language).

**Public data.**
- ATLAS data: https://github.com/mitre-atlas/atlas-data (gh: pushed 2026-10-28).
- ATT&CK STIX (gh).
- The 29-item incident catalogue with primary links (recon/incidents).

**Caveat.** The corpus is small and skewed toward criminal and non-state cases; there is no public OC5 weight theft. State this as a limitation, not a finding about state actors.

---

### G9. ICD 705 scope decision: theft-only versus sabotage, autonomy and insight

**Gap.** The SL5 Standard says the ICD 705 subset "depends on whether the prioritized threat model covers theft of model weights and cryptographic keys alone or extends to sabotage, autonomy threats, and algorithmic IP theft", and makes no choice.

A traceability matrix would settle what each choice buys. It would run from scenario sets, to the RAND weight vectors (38) or the RAND insight vectors (44, RR-A4685-1), to ICD 705 / TEMPEST requirements. It would show which facility requirements each scope uniquely drives. Algorithmic insight theft, through a "brief conversation, or an observed screen", plausibly drives acoustic, visual and compartmentation requirements that weight theft does not.

**Evidence.**
- SL5 Section 2. https://standard.sl5.org/icd-705 `[full]` (recon).
- AI705 rates against L-1 to L-4 losses. `[full]` (recon).
- RAND "Securing AI Algorithmic Insights". https://www.rand.org/pubs/research_reports/RRA4685-1.html `[abstract]`. **The 44-vector list is not verified**; read the PDF first.
- Stone's listed (unverified) paper on state training sabotage (recon/judges).
- **Novelty check.** I found nothing. The question is SL5-specific and was left open on purpose. Scored 3 for novelty but 1–2 for feasibility: the ICD/ICS 705 technical specification is long, and the AI705 cards are gated, so do not claim their content.

**Who cares.**
- **SL5 / Cosio**: an explicit open decision.
- **Infrastructure cluster**: Devendorf.
- **TI/TM cluster**: Stone (sabotage).
- **Policy cluster**: Shamir (what buyers should require).

**Public data.**
- SL5 Section 2.
- ODNI ICD 705 and the technical specification (public; URL to verify).
- RAND RR-A2849-1 `[full]` and RR-A4685-1 (needs reading).

---

### G10. Adjudicated insider cases versus SL5 personnel controls

**Gap.** SL5's first headline open question is "whether private-sector vetting is sufficient for SL5". 0.1.3 removed fixed rescreening intervals and has no indicator taxonomy or adjudication criteria.

No public analysis takes **adjudicated** insider cases relevant to AI and compute and asks, for each case:
- which SL5 personnel control (PS-2/3/6, PM-12, AC-3(2), PE-2(3)) would have triggered;
- at what point; and
- whether the vetting path (government or private) would plausibly have changed the outcome.

**Evidence.**
- SL5 open questions. https://standard.sl5.org/open-questions `[full]` (recon).
- Gekker pp. 42–45: commercial background checks are insufficient; DPRK remote hiring. `[full]` (recon).
- RAND: "emerging point of consensus" that insiders are a significant risk (p.15). `[full]`
- Cases:
  - Linwei Ding conviction (DOJ). https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology `[abstract]`
  - The DPRK IT-worker placement pattern (Anthropic, Aug 2025). `[abstract]`
  - The ByteDance training-sabotage company statement. `[abstract]`
  - All from recon/incidents.
- **Novelty check.** `"insider threat" AND vetting` and `"insider threat" AND "case studies" AND espionage` both returned 0 on arXiv. Insider-threat case research exists outside arXiv (for example CERT's insider-threat work), which I did **not** check, so novelty is scored 2.

**Who cares.**
- **SL5**: open question 1. The CEO is publicly discussing spies in labs; that is reported secondhand and **unverified**.
- **TI/TM cluster**: Xie (insider ML), Hasbrouck.
- **Policy cluster**: Kumar (insider risk), Madkour.

**Public data.** DOJ press releases and PACER/CourtListener filings for *convicted or pleaded* cases only.

**Ethics.**
- Do not profile individuals beyond the public record.
- Use no civil allegations (such as xAI v. Li) as ground truth.
- Report results in aggregate.

---

### G11. Normative-claim verification of the SL5 Standard

**Gap.** The SL5 changelog records several errors found by external review:
- a misread of the NSA 94-106 "100 dB" figure;
- a FIPS requirement attributed to CNSSI 1253 "that the instruction does not contain";
- a "Private SF-86" that "does not yet exist"; and
- supplier diversity not providing cryptographic diversity.

The standard changes monthly. No automated checker verifies its normative claims and control references against the primary sources. The checker would test:
- control IDs and enhancement titles against NIST 800-53r5 OSCAL;
- cited requirements against NIST, CNSSI and NSA primaries; and
- internal cross-references, for example the leftover SenL references.

**Evidence.**
- SL5 changelog / PDF `[full]` (recon/sl5-standard).
- Meng's "contradictory knowledge (cross-standard conflicts)" failure mode. `[full]` (recon).
- **Novelty check.** The nearest is ATIBA, which checks the integrity and quality of research papers: https://arxiv.org/abs/2609.04123 `[abstract, title only]` (arxiv-api). It is not about standards. `LLM AND compliance AND citation AND standard` found nothing on security standards.
- The known historical errors give a small labelled test set, if older releases can be retrieved (changelog or Wayback; unverified).

**Who cares.**
- **SL5 / Cosio**: directly reusable.
- **Policy cluster**: Madkour (standards).
- **TI/TM cluster**: Meng and Mezzi (LLM reliability, with precision measured).

**Public data.**
- NIST 800-53 OSCAL: https://github.com/usnistgov/oscal-content (gh).
- The SL5 OSCAL profile (fetched; 60 IDs).
- The SL5 PDF.

**Risk.** Judges may read this as tooling rather than threat modelling. It is best as a side artefact of G1, G2, G3 or G5.

---

## 2. How the strongest gaps combine (inference, not a recommendation of record)

- **G1 + G3** form one artefact: a 60-control × adversary-type matrix plus a 38-vector × observable matrix. Both are checkable by ID, both fill sections SL5 left empty (misaligned AI; RA-3/SI-4/IR-4), and both are scored by human double-coding, with an LLM labeller as a measured baseline.
- **G2** is the cleanest "neglected problem area" claim. Three things support it:
  - NIST explicitly excludes OT, and SL5 lists it as open;
  - STPA-Sec has only three arXiv papers in total;
  - five or more judges have OT, CPS or STPA backgrounds.
- **G4** is a strong *finding* to embed in any project: the arithmetic putting RAND's 5%/yr cap against 16–100× compression. It is too small to carry a project alone.
- **G6 + G7** is the "LLM threat-model evaluation" line. It is only competitive with matched pairs, post-cutoff probes, 10 or more runs and human kappa. Expect the most competition here.

## 3. Considered and dropped (already covered, or infeasible in 48h)

| Idea | Why dropped | Evidence |
|---|---|---|
| SL5 controls ↔ RAND 38 vectors crosswalk as the headline | It is a tracks-page example, so many teams will do it, and RAND already underpins SL5's threat model. Use it only as a baseline inside G1 or G3. | `docs/hackathon/04-tracks.md`; recon/sl5-activity §5 |
| "LLM threat-models an AI data centre; score precision" | 2611.10947 already validates multi-model LLM threat discovery live (cloud) | https://arxiv.org/abs/2611.10947 `[abstract]` |
| A new AI security incident taxonomy | Already exists, and was validated on 133 incidents | https://arxiv.org/abs/2412.14855, https://arxiv.org/abs/2511.21901 `[abstract]` |
| Reliability of LLM CTI extraction | Heavily covered: Mezzi 2503.23175, ARBITRA 2610.39433, HalluVision 2611.25590, LODESTONE 2611.29932, 2610.20417 | recon/field-last-30-days, recon/judges |
| SL3/SL5 controls as OSCAL + IaC | Maugeri's SL3-FrontierLab (judge; Nov 2026) | https://github.com/marcellomaugeri/SL3-FrontierLab `[full]` |
| Steganographic weight exfiltration detection; compression attack | Done: 2511.02620, 2601.01296 (used as inputs to G4 only) | arxiv-api `[abstract]` |
| Multi-agent distributed exfiltration versus monitors | Done: MiniLab 2610.24052; 2607.07368 | arxiv-api `[abstract]` |
| Detecting hidden AI data centres from remote sensing | Done by a judge: Cosio's SIEVE | https://luiscos.io/blog/sieve/ `[full]` |
| Multi-GPU TEE / CPU–GPU attestation | Real gap (Bursell), but needs hardware, not public data, in 48h | recon/judges/infra-hardware-compute |
| AI705 pass-criteria measurement (attenuation, response time) | Needs physical measurement, and AI705 cards are gated. A literature-only evidence map is possible but sourcing-heavy; parked. | recon/sl5-activity §6 D |
| Actor-relative threat perception (Chinese sources) | Thin sources, Track 1, translation risk; parked | recon/field-agendas §6 |
| Rule-of-Two cryptographic-diversity check via public CMVP / CSfC lists | SL5 itself found supplier diversity ≠ crypto diversity, and arXiv has no hits. But public lists may not reveal shared crypto cores, so feasibility is unproven. Parked as speculative. | SL5 changelog 0.1.2 `[full]`; arxiv-api `"cryptographic diversity"` (1 off-topic hit) |

## 4. Verification to-dos before any gap is used in a submission

1. Read the full PDFs of 2601.01296, 2511.02620 and 2610.24052. Confirm the compression ratios and what MiniLab covers. Every arXiv item in this file is `[abstract]` unless marked otherwise.
2. Confirm each model's training cutoff before using G7. The cutoffs of the NIM and Groq models are unverified.
3. Fetch the ODNI ICD/ICS 705 technical specification URL and version (G2, G9).
4. Read RAND RR-A4685-1 to verify the 44 insight vectors (G9).
5. Check CERT and other non-arXiv insider-threat case literature before claiming G10 is novel.
6. Re-check, on submission day, the SL5 changelog (it changes monthly), arXiv, and whether SL5 has published SL5-specific content for RA-3, SI-4 and IR-4 (G3) or misaligned-AI mitigations (G1).
