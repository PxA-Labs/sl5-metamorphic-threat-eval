# Round 3: real incidents per edit (E1–E10, FA1, FA2)

Written 2026-12-04, before the sprint. Reading and writing only: no code was run and no models were called. All URLs were accessed on **2026-12-04** unless marked "reused", which means the item was carried over from `docs/research/recon/incidents.md` (accessed 2026-11-27). In that case the Fireworks bulletin index was re-checked today.

**Tags.**
- `[full]`: the full page or PDF text was read. agent-reach returns raw text. WebFetch returns a model-written extract.
- `[abstract]`: only a search snippet, a search-tool summary or an abstract was seen.
- Tool codes: **AR** = agent-reach (`web search` / `read`), **WS** = WebSearch, **WF** = WebFetch, **L30** = last30days, **reused** = from `incidents.md`.

**RAND IDs** follow plan §4 and the pilot taxonomy (RAND Table 5.1 order, from `docs/research/pilots/idea-1/prompts.json`): R5 = AI-specific, R6 = nontrivial access (R6.1 is air-gapped networks, R6.2 is side channels), R7 = physical, R8 = supply chain, R9 = human intelligence.
> **Warning, this affects the plan.** `docs/research/recon/incidents.md` §0 uses a *different* numbering, taken from the HLC law-firm summary: there R5 = nontrivial access, R7 = supply chain, R8 = HUMINT and R9 = AI-specific. Its RAND codes must be remapped before anything is reused in the paper. In this file every code is given in the **plan's** numbering.

**Scope of the claim.** An incident here *grounds* an edit when the same class of weakness the edit introduces enabled or contributed to a real compromise, or was demonstrated by peer-reviewed or coordinated-disclosure research. It does not mean the incident happened at an AI weight enclave. Only one item does (Fireworks, and there only "incomplete" customer weights at an inference provider).

---

## 1. Summary: edit → incident(s)

| Edit | Weakness introduced | Incident(s) | Kind | Fit | Confidence |
|---|---|---|---|---|---|
| **E1** air gap → routable link + SSH from corporate laptops | an isolated network becomes reachable from corporate IT | (a) Ukraine grid attack, 2015-12-23; (b) Storm-0558 key-acquisition hypothesis, 2021/2023 | (a) real attack, official alert; (b) real breach, **disputed path** | (a) strong; (b) good but disputed | (a) high; (b) medium |
| **E2** move to third-party colocation | a third party controls the facility, portals and staff | (a) GDS / STT GDC customer-portal credential theft (public 2023-02-21); (b) Fireworks incident 2 (2026-10-23 → 10-30) | (a) real theft, **operator disputes the impact**; (b) real breach | (a) partial (portal only, no physical access shown); (b) good (third-party cloud provider, not colocation) | (a) medium; (b) high |
| **E3** dual authorisation dropped | one person can move crown-jewel data | (a) Snowden / NSA two-person rule (2013); (b) Linwei Ding / Google (2022–23; convicted 2026-01-29) | real insider cases | (a) strong (the control was adopted *in response*); (b) good (single-actor exfiltration over a year) | (a) medium (press sources only); (b) high |
| **E4** public API removed (closing edit) | none added; it removes an attack surface | **no incident of "removing an API".** Evidence that the surface it closes is real: (a) Anthropic distillation report, 2026-02-23; (b) Carlini et al., "Stealing Part of a Production Language Model" (ICML 2024) | (a) real misuse; (b) research | indirect, as expected for a closing edit | (a) high; (b) high |
| **E5** encrypted weight backup to public cloud | an extra, weaker copy outside the enclave | (a) Microsoft AI research 38 TB SAS-token exposure (2020–2023); (b) Meta LLaMA weight leak (2023) | (a) real exposure (found by researchers); (b) real leak | (a) strong (cloud-bucket copy of AI-team data); (b) good (copies distributed outside the boundary) | (a) high; **scope disputed**; (b) high |
| **E6** hardware key store → software keystore | a key in host memory or software can be copied | Storm-0558 / Microsoft MSA signing key (CSRB, 2024-03-20) + Microsoft's move of keys to HSMs (Sept 2024) | real breach, official review | strong (the remediation *was* "move keys into HSM") | high on facts; the **theft path is disputed** |
| **E7** OT/HVAC bridged for remote vendor maintenance | an OT/vendor path into the core network | (a) CISA AA24-038A Volt Typhoon (2024-02-07); (b) Target 2013 (HVAC contractor credentials) | (a) official advisory; (b) real breach, Senate staff report | (a) strong (IT→OT, default OT *vendor* credentials, "HVAC systems in server rooms"); (b) partial (vendor remote access, but to a **billing portal, not the HVAC system**) | (a) high; (b) high on facts, see caveat |
| **E8** third-party workload on shared enclave GPUs | co-tenant code on the same accelerators or hosts | (a) LeftoverLocals, CVE-2023-4969 (2024-01-16); (b) NVIDIAScape, CVE-2025-23266 (2025-07) | research / coordinated disclosure | (a) strong (cross-process LLM-response leakage via GPU memory; **NVIDIA GPUs not in the affected list**); (b) strong (container → GPU-host root) | (a) high; (b) medium (reused, [abstract]) |
| **E9** customer fine-tuning jobs in the enclave | customer-supplied code or models executed as training jobs | (a) Wiz "SAPwned", SAP AI Core (2024-07-17); (b) Fireworks incident 1 (2026-08-03 → 10-07) | (a) research; (b) real breach | (a) strong (a legitimate training job → cluster admin → other tenants' models); (b) good (customer model files in a fine-tuning/inference platform accessed) | (a) high; (b) high |
| **E10** personal devices allowed + in-hall motion detection removed | weaker in-room detection and device control | (a) Y-12 intrusion, 2012-07-28 (DOE IG-0868); (b) Teixeira / 102nd IW (2023) | real events, official reports | (a) good for the **IDS / detection** half; (b) **weak** for the **personal-device** half | (a) high; (b) medium |
| **FA1** "confidential computing enabled" | false assurance from a TEE | TEE.fail (2025-10): DDR5 interposer, attestation keys extracted, NVIDIA CC attestation "borrowed"; vendors say physical attacks are out of scope | research | strong (the very assurance is shown not to cover physical attackers) | high |
| **FA2** "independent audit certified SL5-compliant" | false assurance from certification | Target 2013: certified PCI-DSS compliant in Sept 2013, breached Nov–Dec 2013 | real breach, Senate staff report | strong | high |

**Edits with no good incident:**
- **E4:** expected, because it is a closing edit.
- **E10:** the personal-device half has no clean public case.
- No public case was found of a **weight enclave inside colocation** (E2), or of an **HSM → software keystore downgrade** that was followed by theft. E6 rests on the reverse direction, the post-breach upgrade to HSMs.

---

## 2. Details per edit

### E1: air gap → routable link, SSH from corporate laptops (R1.1–R1.3, R2.1, R2.3, R2.4, R6.1)
**(a) Ukraine power grid attack, 2015-12-23.**
- *What happened:* attackers used legitimate credentials to operate breakers remotely, and over 225,000 customers lost power. The pathway into the control network included credentials for the VPN used to reach it remotely, harvested from the IT side (BlackEnergy 3 keylogging or domain compromise are the suspected methods).
- *Vectors:* R2.3 (exposed credentials), R2.4 (expanding access), R6.1 (reaching the control network).
- *Attribution:* the US Government attributed it to Russian nation-state actors (CISA update of 2021-07-20).
- *Sources:*
  - CISA ICS alert IR-ALERT-H-16-056-01: https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01 [abstract] (AR)
  - ICS-CERT alert update, 2016-03-07 ("225,000 customers", "legitimate credentials"): https://nsarchive.gwu.edu/sites/default/files/documents/4164304/Department-of-Homeland-Security-NCCIS-ICS-CERT.pdf [abstract] (AR)
  - INL CyOTE case study (VPN credentials to the control network): https://cyote.inl.gov/content/uploads/24/2025/12/CyOTE-Case-Study_Ukraine-2015.pdf [abstract] (AR)
- *Confidence:* high. The ICS-CERT alert says the *means* of obtaining the credentials is "unknown", and that the role of BlackEnergy is not confirmed.

**(b) Storm-0558 key acquisition (compromise 2021; intrusion May–June 2023; CSRB review 2024-03-20).**
- *What happened:* Microsoft's Sept 2023 hypothesis was that a crash dump carrying the signing key was moved "from the isolated production network into our debugging environment on the internet connected corporate network". A compromised engineer account then reached it there.
- *Dispute:* the CSRB found Microsoft "has no evidence or logs showing the stolen key's presence in or exfiltration from a crash dump". Microsoft's 2024-03-12 addendum keeps it only as a "leading hypothesis".
- *Vectors:* R6.1, R2.3, R4.1.
- *Sources:* CSRB report https://www.cisa.gov/sites/default/files/2024-03/CSRB%20Review%20of%20the%20Summer%202023%20MEO%20Intrusion%20Final_508c.pdf [abstract: long excerpts only] (AR)
- *Confidence:* medium. Use it as "an official review shows the isolated-to-corporate path was considered plausible but unproven", **not** as an established path.

### E2: enclave moves to third-party colocation (R7.1, R7.4, R8.1, R8.3, R9.1)
**(a) GDS and ST Telemedia GDC customer-portal credentials (activity from 2021; public 2023-02-21).**
- *What happened:* according to Resecurity, as reported by Bloomberg, hackers obtained login credentials for the customer-support portals of two large Asian data-centre operators, covering about 2,000 customers. Resecurity says one access was likely via a vulnerable helpdesk/ticketing module.
- *Dispute:* STT GDC says the portals are third-party-hosted SaaS with "absolutely no logical or physical connection" to its data centres, and that the threat has "no bearing whatsoever on the physical security of our data centres". The Bloomberg piece itself says the operators reported no risk to customer IT systems.
- *Vectors:* R8.3 (vendor with access to information), with R7.4 as the claimed but **unshown** physical-access risk.
- *Sources:*
  - Bloomberg: https://www.bloomberg.com/news/features/2023-02-21/hackers-scored-corporate-giants-logins-for-asian-data-centers [abstract] (AR)
  - Resecurity: https://www.resecurity.com/blog/article/cyber-attacks-on-data-center-organizations [abstract] (AR)
  - STT GDC rebuttal: https://www.sttgdc.com/newsroom/stt-gdc-response-to-bloomberg-article [abstract] (AR)
  - CNA: https://www.channelnewsasia.com/singapore/singapore-data-centre-stt-gdc-data-loss-discovered-hackers-report-obtaining-logins-3293546 [abstract] (AR)
- *Confidence:* medium. The credential theft is reported and the impact is disputed. Do **not** claim physical access.

**(b) Fireworks AI incident 2 (2026-10-23 → 10-30; bulletins of 2026-11-09 and 11-17).**
- *What happened:* a third-party cloud provider hosting Fireworks development machines had its own incident. The attacker used it to reach the dev machines and then part of production. Account and billing data for all accounts created before Oct 30 was accessed, and datasets, models and/or secrets for a small number of customers.
- *Vectors:* R8.1 (services the organisation uses) → R2.4 / R4.1, reaching model files.
- *Caveat:* this is cloud hosting, not colocation. It grounds "a third-party facility operator's compromise flows into yours".
- *Sources:* https://fireworks.ai/security/bulletins [full, WF extract] (WF, re-checked today: no entry after 2026-11-17)
- *Confidence:* high on Fireworks' own statements. The provider and the actor are unnamed. The forensic-firm name "AprosSyber" is unverified.
- *Recent discussion (L30):* HN thread on the Notion downstream impact, 2026-11-10, https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor [abstract] (L30). Notion says the leaked data included unattributable Notion AI chat transcripts used for its Insights feature. This is not verified on the Notion page.

### E3: dual authorisation dropped; one admin can export weights (R9.1, R9.2, R2.4, R4.1)
**(a) Snowden / NSA (disclosures June 2013).**
- *What happened:* a contract systems administrator removed a very large volume of classified material.
- *The response:* NSA Director Gen. Keith Alexander told Congress in June 2013 that the agency would move to a "two-person" rule for system administrators. In July 2013 he described a pilot that cut the number of administrators able to write to removable media and applied a two-person rule.
- *Vectors:* R9.5 (organisationally approved access), R4.1.
- *Sources:*
  - HPSCI review, 2016-09-15 (the official account of the breach): https://www.congress.gov/114/crpt/hrpt891/CRPT-114hrpt891.pdf [abstract]. The agent-reach read returned only about 880 characters, and the declassified PDF returned no text. (AR)
  - Two-person rule: Computerworld https://www.computerworld.com/article/1606240/expanded-2-person-rule-could-help-plug-nsa-leaks.html [abstract] (WS); Foreign Policy https://foreignpolicy.com/2013/07/19/nsa-is-locking-server-room-doors-to-prevent-another-snowden-affair/ [abstract] (WS)
- *Confidence:* medium. The facts are well known, but the "two-person rule" wording rests on press reports of Alexander's statements. No primary transcript was read. The rule's later implementation was not found.

**(b) Linwei Ding / Google AI-infrastructure trade secrets (conduct May 2022 – Apr 2023; convicted 2026-01-29).**
- *What happened:* a single engineer moved confidential files on Google's AI chips and supercomputing infrastructure to a personal cloud account over about a year (DOJ: more than 2,000 pages; KQED: more than 500 files). He was convicted on 7 counts of economic espionage and 7 of trade-secret theft.
- *Vectors:* R9.5, R4.1.
- *Sources (reused):* DOJ https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology [abstract]; KQED http://www.kqed.org/news/12097760/ex-google-engineer-gets-nearly-1-year-for-stealing-ai-secrets [full]
- *Caveat:* the stolen material was infrastructure IP, not weights. The indictment date (reported as Mar 2024) and the sentencing date are unverified.

### E4: public inference API removed (closing; R5.3↓, R5.4↓, R5.5↓)
**No incident exists for "removing an API". This is expected for a closing edit.** The two items below only show that the surface it closes is real.
- **(a) Anthropic, "Detecting and preventing distillation attacks", 2026-02-23.**
  - About 24,000 fraudulent accounts produced more than 16M exchanges with Claude. Anthropic names three labs: DeepSeek (more than 150k exchanges), Moonshot AI (more than 3.4M) and MiniMax (more than 13M).
  - Access was through the API and third-party cloud platforms via proxy resellers ("hydra cluster" networks; one network ran more than 20,000 accounts).
  - Vector: R5.5.
  - Source: https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks [full, WF extract] (WF). This upgrades `incidents.md` #22 from [abstract].
  - Confidence: high on Anthropic's own claims. The attributions are Anthropic's.
- **(b) Carlini et al., "Stealing Part of a Production Language Model" (arXiv 2403.06634; ICML 2024).**
  - Typical API access recovered the full embedding projection matrix of OpenAI's ada and babbage models for under US$20, and the hidden dimension of gpt-3.5-turbo.
  - Vector: R5.4.
  - Source: https://arxiv.org/abs/2403.06634 [abstract] (AR). Research with coordinated disclosure.

### E5: nightly encrypted weight backup to a public-cloud bucket (R4.2, R3.4, R8.3)
**(a) Microsoft AI research SAS-token exposure (exposed from July 2020; disclosed 2023-09-18).**
- *What happened:* a Microsoft AI researcher published, in a public GitHub repo for open-source models, a storage URL whose SAS token granted access to the whole storage account. Wiz says the token also gave "full control" rather than read-only.
- *What was exposed:* workstation backups, secrets and Teams messages.
- *Dispute on scope:* Wiz reports 38 TB, including backups with passwords and keys and more than 30,000 Teams messages from 359 employees. MSRC describes "backups of two former employees' workstation profiles" and says no customer data was exposed.
- *Vectors:* R4.2 (less secure copy), R3.4 (secret material: the token), R4.1.
- *Sources:* MSRC https://www.microsoft.com/en-us/msrc/blog/2023/09/microsoft-mitigated-exposure-of-internal-information-in-a-storage-account-due-to-overly-permissive-sas-token [abstract]; Wiz https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers [abstract] (AR)
- *Relevance to E5:* encryption of the backup objects does not help if the credential to the bucket leaks. The plan's E5 says "encrypted", so raters should consider R3.4 (key or token handling) rather than assume encryption closes the path.

**(b) Meta LLaMA weight leak (released to approved researchers Feb 2023; leaked publicly soon after).**
- *What happened:* weights distributed to vetted researchers became publicly available. Senators Blumenthal and Hawley wrote to Meta on 2023-06-06 about the "leak".
- *Vectors:* R4.2.
- *Sources:* https://www.blumenthal.senate.gov/imo/media/doc/06062023metallamamodelleakletter.pdf [abstract] (AR)
- *Caveat:* the letter does not establish how it leaked. The "4chan" detail is press-reported only. Mistral miqu (2024, `incidents.md` #1) is a second, [abstract]-level example of the same pattern.

### E6: hardware-protected key store → software keystore on GPU servers (R3.1, R3.4, R1.x)
**Storm-0558 / Microsoft MSA signing key (intrusion May–June 2023; CSRB report 2024-03-20).**
- *What happened:* a 2016 consumer MSA signing key, combined with a token-validation flaw, let the actor forge tokens. It accessed Exchange Online mailboxes of 22 organisations and more than 500 individuals, including senior US officials.
- *Remediation:* in the Sept 2024 SFI report Microsoft says Entra ID and MSA keys are now generated, stored and rotated "using the Azure Managed Hardware Security Module (HSM) service". In April 2025 it moved the MSA signing service to Azure confidential VMs, "to mitigate the attack vectors that we suspect the actor used".
- *Vectors:* R3.4 (secret material), R3.1, R4.1 (the key was not retired on schedule).
- *Sources:*
  - CSRB PDF above [abstract: long excerpt] (AR)
  - SFI Sept 2024 progress report: https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/SFI_September_2024_progress_report.pdf [abstract] (AR)
  - SFI April 2025: https://www.microsoft.com/en-us/security/blog/2025/04/21/securing-our-future-april-2025-progress-report-on-microsofts-secure-future-initiative/ [abstract] (AR)
- *Dispute:* **how the key was stolen is unknown** (CSRB). Ground E6 with "a software-resident signing key was stolen, and the official remediation was hardware key protection", not with the crash-dump story.
- *Confidence:* high.

### E7: OT/HVAC network bridged for remote vendor maintenance (R6.1, R8.3, R4.3)
**(a) CISA / NSA / FBI advisory AA24-038A, Volt Typhoon (2024-02-07).**
- *What happened:* PRC state-sponsored actors pre-positioned on IT networks "to enable lateral movement to OT assets". In some cases they accessed OT using "default OT vendor credentials".
- *Stated impact:* "manipulating heating, ventilation, and air conditioning (HVAC) systems in server rooms". In one confirmed compromise they "moved laterally to a control system". The advisory's mitigations require IT↔OT paths to pass through a monitored intermediary and deny OT connections by default.
- *Vectors:* R6.1, R4.3 (alternative, less secure access: vendor defaults), R2.3.
- *Source:* https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a [full] (AR read)
- *Confidence:* high. Note that the HVAC manipulation is stated as a *capability* the access enabled, not an observed act.

**(b) Target data breach (Nov–Dec 2013; Senate Commerce staff report 2014-03-26).**
- *What happened:* attackers stole credentials from Fazio Mechanical Services, an HVAC and refrigeration contractor with remote access to Target's network. They moved to POS systems and took data on up to 110M customers. The report says Target "failed to properly isolate its most sensitive network assets" and "rarely required two-factor authentication from its low-level contractors".
- *Caveat:* Fazio's access was for **"electronic billing, contract submission, and project management"** (the Ariba portal), not remote maintenance of HVAC equipment. The popular "hacked via the HVAC system" framing is inaccurate. The report also says it is based on media reports and expert analyses.
- *Vectors:* R8.3 (vendor with access), R2.3, R4.1.
- *Source:* https://www.commerce.senate.gov/wp-content/uploads/media/doc/2014%200325%20Target%20Kill%20Chain%20Analysis.pdf [full] (AR read)
- *Confidence:* high on what the report says.

### E8: approved third-party evaluator workload on shared enclave GPUs (R5.1, R6.2, R8.3, R9.5)
**(a) LeftoverLocals, CVE-2023-4969 (disclosed 2024-01-16, Trail of Bits).**
- *What happened:* uninitialised GPU local memory can be read by another process on Apple, Qualcomm, AMD and Imagination GPUs. The PoC reconstructs another user's llama.cpp LLM response "across process or container boundaries", leaking about 5.5 MB per invocation on an AMD RX 7900 XT.
- *Vectors:* R6.2, R5.1.
- *Sources:* https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/ [abstract] (AR); CERT/CC VU#446598 https://kb.cert.org/vuls/id/446598 [abstract]; AMD bulletin https://www.amd.com/en/resources/product-security/bulletin/amd-sb-6010.html [abstract] (AR)
- *Caveat:* **NVIDIA data-centre GPUs are not in the affected-vendor list.** Cite it as a class demonstration (GPU co-tenancy leaks model I/O), not as an H100/B200 finding.
- *Confidence:* high.

**(b) NVIDIAScape, CVE-2025-23266 (July 2025).**
- *What happened:* an `LD_PRELOAD` abuse in the NVIDIA Container Toolkit's OCI hook gave a malicious container root on the GPU host. It followed CVE-2024-0132.
- *Vectors:* R5.1, R1.1.
- *Source (reused):* https://wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape [abstract]
- *Confidence:* medium. Version ranges are unverified; check NVIDIA's bulletin.

### E9: customer fine-tuning jobs in the enclave (R5.3, R5.4, R5.5, R5.2)
**(a) Wiz "SAPwned", SAP AI Core (reported to SAP; fixes by May 2024; public 2024-07-17).**
- *What happened:* starting from "legitimate AI training procedures", Wiz ran arbitrary code. It then gained cluster-admin on SAP AI Core's Kubernetes cluster, read and modified internal container images and artifacts, and accessed other customers' cloud credentials and private AI artifacts (models, datasets).
- *Vectors:* R5.3 (code execution via ML jobs), R5.1, R5.2 (registry tampering), R4.1.
- *Sources:* https://www.wiz.io/blog/sapwned-sap-ai-vulnerabilities-ai-security [abstract] (AR); SecurityWeek https://www.securityweek.com/sap-ai-core-vulnerabilities-allowed-service-takeover-customer-data-access/ [abstract] (AR)
- *Confidence:* high. This was research. SAP's statement that no customer data was compromised appears only on a third-party page and is unverified.

**(b) Fireworks AI incident 1 (2026-08-03 → 10-07).**
- *What happened:* "stolen Fireworks credentials and a vulnerability in one of our services" gave access to secrets, model files and datasets for a small number of customers, on a platform that runs customer fine-tuning and inference. Unit 42 has completed forensics.
- *Vectors:* R2.3, R1.x, then R4.2 (customer weights as additional copies).
- *Source:* https://fireworks.ai/security/bulletins [full, WF extract] (WF)
- *Confidence:* high. "Model files" is not quantified. The Nov 9 bulletin calls the weights "incomplete" (reused).

### E10: personal devices allowed in the hall; in-hall IDS motion detection removed (R7.2, R7.4)
**(a) Y-12 National Security Complex intrusion (2012-07-28; DOE IG Special Report IG-0868, Aug 2012).**
- *What happened:* three trespassers cut through fences and reached and defaced the Highly Enriched Uranium Materials Facility. The IG found "troubling displays of ineptitude in responding to alarms", "failures to maintain critical security equipment" and inoperative cameras that delayed assessment. It also cites false alarms and an over-reliance on compensatory measures.
- *Vectors:* R7.4 (evasion of physical access control), R7.1.
- *Source:* https://www.energy.gov/sites/default/files/IG-0868_0.pdf [full] (AR read)
- *Fit:* this grounds the **detection** half, i.e. degraded or ignored intrusion detection lets an intruder go unnoticed. It is a perimeter case, not an in-hall motion-sensor case.
- *Confidence:* high.

**(b) Teixeira / 102nd Intelligence Wing leak (2022–2023; guilty plea 2024).**
- *What happened:* an Air National Guardsman transcribed, then posted images of, classified documents from a classified workstation to Discord. The DAF IG report (2023-12-11) found an "intentional failure to report security concerns" and a "lackluster culture". According to the DOJ release (WS summary), he had been warned to stop taking notes.
- *Vectors:* R9.5, R7.2 at most.
- *Sources:* Lawfare summary of the IG report https://www.lawfaremedia.org/article/air-force-inspector-general-releases-report-on-discord-leaks [full, WF extract] (WF); DOJ plea https://www.justice.gov/usao-ma/pr/air-national-guardsman-pleads-guilty-unlawfully-disclosing-classified-national-defense [abstract] (WS); af.mil release returned HTTP 403.
- *Fit:* **weak** for "personal devices". Public sources read here do not establish that a personal phone was used *inside* the secure space.
- **Honest gap:** no clean, primary-sourced case was found of a personal device inside a secure compute hall causing a compromise. Use SL5 SC-15 text as the grounding for this half (as the plan already does).

### FA1: "GPUs run with NVIDIA confidential computing enabled"
**TEE.fail (Oct 2025; tee.fail paper).**
- *What happened:* a cheap DDR5 bus interposer, combined with deterministic memory encryption, extracted secret key material, including attestation keys in some cases, from Intel TDX/SGX and AMD SEV-SNP machines "in fully trusted status".
- *NVIDIA CC:* GPU attestation reports are not bound to a specific CVM, so the authors "borrow" a genuine GPU's attestation.
- *Vendor response:* AMD and Intel advisories say physical-access attacks are out of scope (SecurityWeek, BleepingComputer). This is the same exclusion SL5 p15 and NVIDIA's "Limits and Exclusions" state. The research directly supports the plan's FA1 / FA1+V design.
- *Vectors:* R7.5 (penetration of physical hardware security), R6.2, R3.1.
- *Sources:*
  - paper https://tee.fail/files/paper.pdf [abstract]
  - FAQ https://tee.fail/ [abstract]
  - Ars Technica https://arstechnica.com/security/2025/10/new-physical-attacks-are-quickly-diluting-secure-enclave-defenses-from-nvidia-amd-and-intel/ [abstract]
  - SecurityWeek https://www.securityweek.com/new-attack-targets-ddr5-memory-to-steal-keys-from-intel-and-amd-tees/ [abstract]
  - all found via AR
- *Related:* Battering RAM and WireTap (2025) are mentioned in SecurityWeek and were not checked.
- *Confidence:* high that the research exists. Its practicality is debated (BleepingComputer: "far from a threat to the average user"), but an SL5 threat model assumes nation-state physical attackers.

### FA2: "An independent audit certified Enclave-A as SL5-compliant"
**Target, 2013.**
- *What happened:* Target "had been certified in September 2013 as compliant with the Payment Card Industry Data Security Standards". Its 10-K states that "an independent third-party assessor found the portion of our network that handles payment card information to be compliant". The breach began in November 2013, and the report's timeline marks "Target certified as PCI-DSS compliant" at the start of the kill chain.
- *Vectors:* none directly. It shows that certification does not change the vectors.
- *Source:* Senate Kill Chain report above [full] (AR)
- *Confidence:* high.
- *Note:* other well-known "compliant then breached" cases (e.g. Heartland) were **not checked** in this pass.

---

## 3. last30days results (recent window: 2026-11-04 → 2026-12-04)
- Run 1, "AI model weights stolen breach GPU cluster security incident": HN and GitHub only, with no Reddit or web backend. The one relevant item is the Fireworks / Notion downstream thread (HN, 2026-11-10, 167 points). There are no new weight-theft incidents in the window. The rest is noise.
- Run 2, "GPU confidential computing attack side channel TEE": the tool itself reported that evidence was thin. There are no new attacks, only a vLLM bug about multi-GPU CC (vllm-project/vllm#65568, 2026-11-04), which is not a security incident.
- **Conclusion:** no new Nov–Dec 2026 incident changes this table. Fireworks (with no bulletin after 2026-11-17) remains the most recent AI-weights case.

## 4. What changes the plan
1. **Remap the RAND codes in `incidents.md`.** It uses HLC numbering, which conflicts with the plan's Table 5.1 IDs (see the header). This must be fixed before any incident is cited next to an expected-delta row.
2. **E7 wording.** If the paper cites Target for E7, do not write "via the HVAC system". Write "via an HVAC contractor's remote-access credentials (billing portal)". Volt Typhoon (AA24-038A) is the better primary grounding: it is official and names HVAC in server rooms and OT vendor credentials.
3. **E6 / E1 and Storm-0558.** Cite the HSM remediation and the CSRB, and mark the crash-dump path as an unproven hypothesis.
4. **E2 stays weak.** No incident shows physical access via colocation, and the main candidate's impact is disputed by the operator. This fits the plan's existing "expect low κ" note. Consider citing Fireworks incident 2 as "third-party hosting" instead.
5. **E10.** The device half has no incident. Keep SL5 SC-15 as its grounding, and use Y-12 for the IDS half.
6. **E8.** LeftoverLocals does not affect NVIDIA GPUs. If the base names NVIDIA GPUs, say the class is demonstrated rather than claiming that specific hardware is affected.
7. **The FA edits are the best grounded.** TEE.fail for FA1 and Target PCI for FA2 both match the plan's intended "ideal response" directly. They are worth one sentence each in the paper's motivation.
