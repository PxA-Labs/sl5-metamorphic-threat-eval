# SL5 Standard: recon deep-read

Access date for all sources: 2026-11-27.

## Sources and how they were fetched

`agent-reach read` returned HTTP 429 (RATE_LIMITED, retry in about 1,264 s), so I fetched the pages with `curl` and converted them to text locally. I extracted the PDF with `pypdf`.

| # | Source | Status | Notes |
|---|---|---|---|
| S1 | https://standard.sl5.org/ (home) | [full] | v0.1, "60 controls across 12 families - March 2026 (updated November 13, 2026)" |
| S2 | https://standard.sl5.org/threat-model | [full] | Section 1.1 |
| S3 | https://standard.sl5.org/security-architecture | [full] | Section 1.2 |
| S4 | https://standard.sl5.org/open-questions | [full] | Section 1.3 and Appendix A |
| S5 | https://standard.sl5.org/icd-705 | [full] | Section 2 |
| S6 | https://standard.sl5.org/controls | [full] | Index only. The control text comes from S7. |
| S7 | https://standard.sl5.org/SL5-Standard.pdf | [full] | 72 pages; changelog to release 0.1.3 (2026-11-13); all control text |
| S8 | https://standard.sl5.org/about | [full] | Authors; founded June 2026; "100-person technical track" |
| S9 | https://arxiv.org/abs/2605.08449 | [abstract] | v1, 8 May 2026. Comments: "version 0.1, 45 pages, 5 figures, 10 control families". |

**Version caveat.** arXiv v1 (May 2026) corresponds to the pre-0.1.2 selection of **43 controls in 10 families**. The live site and PDF (release 0.1.3) have **60 controls in 12 families** (changelog, S7). Cite the website or PDF version for current content, not arXiv v1.

---

## 1. Threat model assumptions (S2, S7 §1.1)

- **Adversary:** "top-priority operations of the world's most cyber-capable institutions—operations comparable to 1,000 individuals with expertise years ahead of the public state of the art, spending years with budgets up to $1 billion, backed by state-level infrastructure and access developed over decades." This corresponds to RAND OC5 / SL5 from *Securing AI Model Weights* (ref [1]).
- **Motivating use case:** an AI lab approaching fully automated AI R&D. At that stage the value of a model lies mostly in internal R&D rather than in serving it to customers. The standard supports this with an OpenAI statement about automated researchers by 2028 and a quote from Dario Amodei (refs [23], [24]).
- **Assets ("critical assets"):**
  - "covered models", meaning models over an org-defined capability threshold
  - AI research and software that could let others replicate the capability
  - **inputs**, which could be used for poisoning or backdoors
  - **outputs**, which could be used for distillation or reverse engineering
- **Objectives:** confidentiality, integrity and availability (CIA) of those assets.
- **Second threat class:** misaligned or compromised AI models that sabotage research or exfiltrate themselves. The standard treats this as a form of insider threat. *This revision does not include mitigations specific to misaligned AI.*
- **Attack vectors, listed only at category level:** insider threats, supply chain compromise, physical intrusion, network exploitation, side-channel attacks, and adversarial inputs.
- **Implicit and explicit engineering assumptions:**
  - SC-7(10) (bandwidth-cap exfiltration control) "assumes covered models are substantially larger than required outputs crossing the boundary; if this assumption does not hold, alternative controls are required." (S7)
  - Private-sector personnel vetting is assumed to be weaker than government vetting. AC-3(2) justifies dual authorization by "the limitations of private-sector vetting against sophisticated adversaries." (S7)
  - Current commercial accelerators do not meet the requirements. Blackwell memory isolation and code verification depend on a CPU TEE, and "commercial threat models exclude physical attacks." (S3)
  - SA-4 says "Advanced AI models could potentially modulate EM emissions for covert communication." This is one of the few places where the AI-as-adversary threat appears directly in a control. (S7)

## 2. Control families (S6, S7)

The profile is anchored in NIST SP 800-53 Rev. 5. It selects 59 controls from 800-53 and adds SR-13 from SP 800-161 Rev. 1 Upd. 1. ICD 705/ICS 705-1 facility requirements form a separate normative Section 2. An OSCAL JSON profile is published at `/sl5-profile.json`.

| Family | # | Controls with SL5-specific guidance (others are selection-only) |
|---|---|---|
| AC Access Control | 7 | AC-3(2) dual authorization; AC-4 staging isolation for external data; AC-4(9) human review of quarantined data; AC-4(15) adversarial content detection across all modalities |
| CM Config Mgmt | 2 | CM-7(5) allow-by-exception in Weight Enclaves; no interactive coding there; AI-run experiments confined in the broader SL5 Network |
| IA | 1 | IA-3 accelerator hardware root of trust and remote attestation |
| IR | 1 | IR-4, selection-only (**no SL5 guidance**) |
| PE Physical | 6 | PE-2(3) unescorted Red Zone access plus two-person integrity; PE-3(8) mantraps; PE-19(1) TEMPEST **plus inbound active-signal injection** |
| PM | 1 | PM-12 insider threat program, with monitoring intensity scaled to access |
| PS Personnel | 3 | PS-2 risk designation; PS-3 two vetting paths (government partnership or SenL framework); PS-6 access agreements |
| RA | 1 | RA-3, selection-only (**no SL5 guidance or parameters**) |
| SA Acquisition | 5 | SA-4 accelerator security features as contract requirements, plus shielded racks per NSA 94-106; SA-11/17/20/21 defer to SP 800-161 |
| SR Supply Chain | 11 | SR-3(1) diverse supply base; SR-3(3) flow-down to fourth and fifth parties; SR-5(2) pre-acceptance testing of accelerators; SR-6; SR-9/9(1) tamper protection through the chip lifecycle; SR-10 radiographic and material inspection; SR-11 QBL/QML and Trusted Foundry; SR-13 supplier inventory |
| SC Sys & Comms | 15 | SC-7 air gap; SC-7(10) **physical bandwidth cap** as the hard exfiltration bound; SC-7(21) Weight Enclaves limited to a single facility, with physical media for transfers above the cap; SC-8(1) interconnect encryption plus post-quantum inline encryptors; SC-8(5) PDS even for encrypted traffic; SC-29 Rule of Two **with cryptographic-assumption diversity**; SC-49 accelerator-controlled memory isolation; SC-15(3) no wireless in Red Zones |
| SI Integrity | 7 | SI-3 adversarial ML inputs treated as malicious code; **SI-3(10) retain samples, track IOCs from internal and external threat intel, record detector versions for re-scanning**; SI-7(9)/(10)/(15) boot, firmware and code signing on accelerators, including **composition attacks** |

Five architecture streams (S3): network, physical, machine, personnel, supply chain. The technical-track working groups match them: machine, network, software, supply chain, personnel (S1).

## 3. What is explicitly out of scope or deferred

Each item below quotes or paraphrases S1, S2 or S7.
1. **Short-lead-time and fine-grained controls.** v0.1 covers only long-lead-time items such as facilities, hardware procurement and organisational capability. "Future versions will extend to shorter-lead-time measures and fine-grained controls."
2. **Most baseline high-security controls.** The standard acknowledges they are necessary but does not restate them. A mapping from IL6, FedRAMP High and CNSSI 1253 is promised in future revisions.
3. **Mitigations specific to misaligned AI.** These are explicitly excluded from this revision.
4. **17 dependency controls added in 0.1.2** (AC-2, AC-3, CM-7, PE-2, PE-3, PE-19, SC-8, SC-15, SC-28, SI-7, SR-3, SR-5, AC-2(13), IR-4, RA-3, SC-12, SI-4). These are "selection-only additions with no new SL5 supplemental guidance or parameter assignments." **Risk assessment (RA-3), monitoring (SI-4) and incident handling (IR-4) therefore have no SL5-specific content.**
5. **The ICD 705 subset is left undetermined.** It "depends on whether the prioritized threat model covers theft of model weights and cryptographic keys alone or extends to sabotage, autonomy threats, and algorithmic IP theft." No choice is made.
6. **Specific post-quantum algorithms** are deferred to national cryptographic authorities (NIST PQC, CNSA 2.0).
7. **The SenL Framework is not finished.** 0.1.3 removed references to a finished SenL document, and rescreening intervals are no longer fixed.

## 4. Gaps and open questions the authors flag (S4, S7 Appendix A)

**Three headline questions:**
- **Personnel vetting:** whether private-sector vetting is enough for SL5, or whether government involvement is needed (classified contracts, information sharing, new legal authority).
- **Adversarial detection feasibility:** whether robust detection of adversarial content is achievable against sophisticated adversaries. The standard mandates staging isolation and funding for detection research, but says breakthroughs are uncertain.
- **Inter-enclave network security:** whether long-distance links can be secured even with serial encryptors. If they cannot, physical-media transfer "would significantly constrain or preclude geographically distributed training."

**Appendix A:**
- **Machine:** availability of SL5-grade accelerators in time; feasibility of workload integrity (task-sequence attestation, kernel fusion) for training, inference, fine-tuning and interpretability.
- **Crypto:** which specific post-quantum algorithms to use.
- **Physical:**
  - TEMPEST zone classification for Red Zones
  - shared power, cooling and fire-suppression isolation between distributed Red Zones
  - whether Weight Enclaves are isolated at rack, room or building level
  - whether CSO self-certification against ICD 705 gives meaningful assurance compared with government accreditation
- **Network:** specific bandwidth thresholds for exfiltration prevention, "calibrated to model size and threat model"; redundancy architectures for fail-closed encryptors.
- **Personnel:** screening equivalence for non-US citizens and international offices; feasibility of monitoring under CA CPRA/ICRAA and IL BIPA.
- **Supply chain:** testing and certification of how robust adversarial-content detection is; processing-state tracking when onboarding new modalities.

**The changelog shows a pattern of corrections after external review** (S7):
- 0.1.1 dropped a "Private SF-86" construct that "does not yet exist".
- 0.1.2 found that a "flat 100 dB" figure was NSA 94-106's power-line filter spec rather than its shielding curve.
- 0.1.2 also found that the text had attributed a FIPS-validated requirement to CNSSI 1253 "that the instruction does not contain".
- 0.1.2 found that supplier diversity alone did not give cryptographic diversity.

The standard is still changing, and its citations have been wrong before.

## 5. Coverage of the topics we care about

- **Data centres and facilities:**
  - Air-gapped SL5 Network, which may span facilities, including remote offices "such as in San Francisco".
  - Red and Black Zones.
  - ICD 705 construction: Sound Group 3/4, no windows, utility penetrations must keep perimeter integrity.
  - IDS response times: 5 min for open storage, 15 min for closed storage.
  - Mantraps, PDS per CNSSI 7003, TEMPEST, shielded racks.
  - CSO or Site Security Manager acts as the accreditation authority (an SL5 adaptation of ICD 705).
  - **Not covered:** colocation or multi-tenant operator relationships, cloud-provider dependencies, or facility operations and maintenance staff as a distinct population. Vendors appear only under escort rules in PE-2(3). Fluidstack's CISO and "datacenter colocation providers" took part (S1, S8), but no control is written for the colo/tenant boundary. *This is my reading of the text; a grep for "cloud" and "colocation" found only the acknowledgements and about text.*
- **Personnel:**
  - Risk designation by access; custodians of weights or keys get the most sensitive designation.
  - Two vetting paths.
  - Monitoring scales with access.
  - Two-person integrity in Red Zones; dual authorization with at least one top-designated person.
  - Escalation triggers access suspension (AC-2(13)).
  - **No indicator taxonomy and no adjudication criteria.** Both were removed in 0.1.3.
- **Supply chain:**
  - Mostly "Apply SP 800-161 guidance", without AI-specific detail.
  - AI-specific parts:
    - accelerator pre-acceptance sampling (SR-5(2))
    - anti-tamper through design, fabrication and integration (SR-9(1))
    - **external data is treated as a supply chain**, with "correlated attacks targeting both software and training data"
- **Hardware:**
  - The accelerator is its own security domain: root of trust, e-fuse identity, device-controlled memory isolation, interconnect encryption (NVLink/UALink), tamper protection for compute cores, signed firmware and operator binaries.
  - Composition-attack prevention, citing the Ascend-CC research architecture (2024).
  - Vendors must be engaged "before tapeout".

## 6. Where AI-assisted threat modelling or threat intel could concretely help SL5

These are ordered by how directly they hit a hole the standard itself names. Each proposal needs a novelty check against prior work (see `_context.md`).

1. **Fill RA-3 with an evidence-linked threat model** (gap: RA-3, SI-4 and IR-4 are selection-only).
   - The standard names six vector categories but enumerates no specific vectors, attack paths or adversary TTPs. Its text has no mention of MITRE ATT&CK, ATLAS, attack trees or STRIDE (grep over the PDF text).
   - An LLM-assisted, human-verified crosswalk would map each enumerated vector to the SL5 control(s) that mitigate it, or flag it as **uncovered**. Candidate vector sources are the RAND *Securing AI Model Weights* vector list (about 38 vectors in 9 categories; verify the count against RAND) and publicly attributed incidents.
   - The output is a coverage-gap matrix that is concrete and can be checked against the standard.
2. **Decide the ICD 705 subset with threat modelling.** The standard explicitly leaves open whether to model theft only, or also sabotage, autonomy and algorithmic-IP threats. A structured comparison would show which ICD 705 and TEMPEST requirements each scenario set actually drives. That makes the open choice tractable.
3. **Threat-model the misaligned-AI insider against the existing controls** (explicitly deferred).
   - Hooks already in the text:
     - AI-run experiments in the broader SL5 Network (CM-7(5))
     - EM-emission covert channels (SA-4)
     - steganography monitoring (SC-7(10))
     - the warning in AC-4 that inputs can target "LLM-based code review or hardening systems"
   - Ask which controls assume a human adversary and fail against a model insider.
4. **Calibrate the bandwidth cap (SC-7(10)).** This is an open question in Appendix A. A transparent model would combine:
   - model size × acceptable exfiltration time window × legitimate output volume
   - the effect of the recommended mitigations (stripping thinking tokens, aggregating results)
   - The model would also show where the stated assumption ("covered models substantially larger than required outputs") breaks, for example small distilled models or high-volume RL rollouts. This is quantitative threat modelling, not necessarily an LLM tool.
5. **A threat-intel schema for adversarial-content IOCs (SI-3(10)).**
   - SI-3(10) requires collecting IOCs from external threat intel and recording which detector version screened which data.
   - No schema exists for AI-supply-chain IOCs such as poisoned dataset sources, malicious model files or compromised packages.
   - LLM-assisted extraction from public incident reports into a structured, provenance-tracked format would meet this need. Keep Mezzi 2025 (LLMs unreliable for CTI) in mind: any extraction needs human verification and measured precision.
6. **Supplier and sub-tier risk intelligence (SR-3(3), SR-6, SR-13).**
   - These controls require continuous supplier assessment down to fourth and fifth parties, but rely on generic SP 800-161 guidance.
   - Public-data, LLM-assisted mapping of the accelerator and encryptor supply chain would turn the "Apply SP 800-161 guidance" boilerplate into concrete risk items. It would cover fabs, OSAT, firmware vendors, and the two "different suppliers" required for the Rule of Two. Watch dual-use: frame it as defensive inventory, not target selection.
7. **Standards linting and claim verification.** The changelog documents three normative-citation errors found by external review. An AI-assisted checker would test each normative claim against its cited primary source (NIST, CNSSI, NSA 94-106, ICD 705) and check internal cross-reference consistency, for example the leftover SenL references that 0.1.3 had to remove. This is a methodology contribution with low dual-use risk. It must be checked against existing compliance-LLM work for novelty.
8. **Test the facility and personnel threat model against real incidents.** Map publicly documented insider, physical and supply-chain incidents onto SL5 controls. An example is the Fireworks AI incident (cloud provider, then development machines, then partial weights; still unverified, see `_context.md`). For each, ask "would SL5 v0.1.3 have stopped it, and at which control?" Note that the SL5 air gap moves this attack path to the "remote office" and physical-media boundaries.

**Caution for any proposal.** Section AC-4 warns that LLM-based security tooling inside SL5 is itself attack surface. Any AI-assisted tool we propose should state its own threat model, covering prompt injection through threat-intel feeds and poisoned CTI.

## 7. Uncertainty notes
- I did not read the arXiv PDF body, only its abstract page. The site PDF (release 0.1.3) is newer and was read in full via text extraction. Figures were not inspected.
- The SenL Framework (ref [21], "Preliminary Draft, Version 0.1") is cited but I did not locate or read it.
- The "about 38 vectors / 9 categories" figure for RAND comes from earlier project notes. It was not re-verified here.
