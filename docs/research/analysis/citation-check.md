# Citation check for ideas-ranked.md

Date: 2026-11-27. Checker: Claude (one automated pass; no human has re-checked).

## How each item was checked
- **arXiv IDs:** fetched in one batch from the arXiv export API (`export.arxiv.org/api/query?id_list=...`). Title, date, first authors and the full abstract were compared with the claim made. Level: `[abstract]`.
- **Web pages:** fetched with curl. The text was extracted and grepped for the exact phrase being relied on. Level: `[full]` means the whole page text was searched; it does not mean every line was read.
- **RAND:** curl returned 403, so the page was read with WebFetch.
- **ExAnte:** the cited PDF link returned 404; WebSearch found the working canonical page.

Tools used: curl, the arXiv API, WebFetch, WebSearch. Agent Reach was not needed.

**Status codes**
- **OK:** exists and supports the claim.
- **OK-narrow:** exists, but supports a narrower claim than earlier drafts made. Use the wording given here.
- **FLAG:** exists but does not support the claim, or the quote was not found. Removed or reworded.
- **UNVERIFIED:** could not be confirmed this pass. Not used as evidence.

## Primary sources and ground truth

| Ref | Status | What was confirmed | Level |
|---|---|---|---|
| RAND RR-A2849-1, https://www.rand.org/pubs/research_reports/RRA2849-1.html | OK | Title *Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models*. Nevo, Lahav, Karpur, Bar-On, Bradley, Alstott, 2024-05-30. The page says "38 meaningfully distinct attack vectors" and "five security levels". The Table 5.1 transcription comes from earlier recon (`recon/field-agendas.md` §2.2) and was **not re-checked against the PDF** in this pass. | [abstract] page via WebFetch |
| SL5 Standard PDF, https://standard.sl5.org/SL5-Standard.pdf | OK | HTTP 200. sha256 begins `2093be1b06660610`, the same as the recon hash. The PDF text was not re-grepped (no PDF tool was available). | hash only |
| SL5 profile JSON, https://standard.sl5.org/sl5-profile.json | OK | HTTP 200. sha256 begins `a09766b4587e65db`, the same as the pilot. It contains "preventing composition attacks where small operations are sequenced to construct exfiltration channels" and "Current implementations also lack mechanisms preventing composition attacks". The string "tenant" appears 0 times. | [full] grep |
| SL5 security architecture, https://standard.sl5.org/security-architecture | OK | HTTP 200. Contains "cryptographically signed code executes on Weight Enclave accelerators (see SI-7(15))". The string "tenan" appears 0 times. This confirms the pilot and the reviewer: SL5 does **not** say "single-tenant". | [full] grep |
| NVIDIA CC threat model, https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model | OK | HTTP 200. sha256 begins `754cc8bdb43d5d12`, the same as the pilot snapshot. These sentences were found verbatim: "Confidential Computing does not guarantee service availability against that operator", "Invasive package probing and fault injection are outside this GPU threat model", "CPU side-channel coverage follows the CPU vendor's model" and "Interconnect protection must be assessed…". | [full] grep |
| NVIDIA H100 HCC whitepaper, https://images.nvidia.com/aem-dam/en-zz/Solutions/data-center/HCC-Whitepaper-v1.0.pdf | OK (exists) | HTTP 200, PDF. Its contents (the "Out-of-Scope" section) were not re-read in this pass. | exists only |
| Fireworks bulletins index, https://fireworks.ai/security/bulletins | OK | HTTP 200. | exists |
| Fireworks Oct-2026 update, https://fireworks.ai/security/bulletins/october-2026-security-incident-update | OK, with date corrections | Confirmed two incidents. **Incident 1** (Aug 3 to Oct 7, 2026): stolen credentials plus a service vulnerability; secrets, model files and datasets were accessed for some customers; Unit 42 forensics. **Incident 2** (Oct 23 to Oct 30): dev machines on a third-party cloud provider that "had experienced a security incident", used to reach production. The page states: "The evidence indicates links to a cybercriminal threat actor group … known as 'LLMJacking'". **Date discrepancy:** the page says the earlier bulletin was "published on October 9, 2026" but also refers to "our November 9 and October 10 bulletins". Recon used 10-10. Quote both. | [full] grep |
| GTIG LLMjacking, https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models | OK, with date note | HTTP 200. Title "The Rise of LLMJacking: How Threat Actors Monetize Compromised Cloud and Model Resources". The page shows the date **November 3, 2026**, while the Fireworks bulletin says GTIG published "On November 2". This is probably a time-zone difference; cite the page date. Whether it describes weight theft was not checked; recon says it does not. | [full] grep (date, title) |
| CISA AA26-281A, https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-281a | **OK-narrow** | Title "Chinese Government-linked Cyber Threat Actors Combine Automated and Hands-on Hacking Tools to Steal Sensitive Data", released October 8, 2026. A grep of the body found **no LLM, AI-agent or AI-infrastructure content**, only IOC tables, which matches the independent reviewer. **Do not use it as an AI-facility incident.** At most it is an out-of-domain control. The sidebar links AA26-251A, "China-Based Artificial Intelligence Companies Conducting Industrial-Scale Distillation Campaign" (Sep 08, 2026). That one was **not opened**, so it is a lead to check, not a source. | [full] grep |
| NVIDIA security bulletins, https://www.nvidia.com/en-us/security/ | OK | HTTP 200. | exists |
| NVD CVE API 2.0, https://services.nvd.nist.gov/rest/json/cves/2.0 | OK | HTTP 200 without a key. | exists |
| arXiv export API, https://export.arxiv.org/api/query | OK | HTTP 200. | exists |

## Prior work (arXiv; all checked via the export API at [abstract] level)

| ID | Title (as returned) | Status | Note |
|---|---|---|---|
| 2505.11565 | ACSE-Eval: Can LLMs threat model real-world cloud infrastructure? | OK | Fixed-input benchmark: 100 AWS scenarios scored against expert threat models. It does not perturb the architecture. |
| 2605.10808 | Threat Modelling using Domain-Adapted Language Models (Pourhanifeh et al.) | OK | Coverage/accuracy evaluation. |
| 2411.17058 | ThreatModeling-LLM … for Banking System | OK | Coverage/accuracy evaluation. |
| 2504.18369 | ThreMoLIA (Jedrzejewski, Fucci, Adamov) | OK | Threat modelling of LLM-integrated apps. |
| 2605.23695 | Validating Threat Modeling Results with the Help of Vulnerable Test Applications | **OK, attribution fix** | First author **Adamov** (Adamov, Fucci, Jedrzejewski). Cite it as "Adamov et al.", not "Jedrzejewski". It validates threat models with intentionally vulnerable applications as the oracle. |
| 2607.27528 | ThreatForest | OK | Attack-tree generation from code. |
| 2610.03820 | From Requirements to Attack Trees | OK | Design-time LLM review. |
| 2603.13173 | **Semantic Invariance in Agentic AI** (de Zarzà, de Curtò, Cabot) | OK | The title differs from earlier drafts. It is a metamorphic test with 8 semantics-preserving transformations on reasoning problems; it is not about security. |
| 2312.06056 | METAL: Metamorphic Testing Framework for … LLM Qualities | OK | Generic LLM metamorphic testing. |
| 2603.23611 | LLMORPH: Automated Metamorphic Testing of LLMs | OK | Generic NLP tasks. |
| 2607.12089 | Cross-Cutting Security Analysis of LLM-Generated Code via Metamorphic Testing … | OK | Closest security-flavoured metamorphic work, but on generated **code**, not threat models. |
| 2602.19450 | Red-Teaming Claude Opus and ChatGPT-based Security Advisors for TEEs (TEE-RedBench) | OK | The abstract says assistants "overclaim guarantees (e.g., what attestation does and does not establish)". Scope is SGX and TrustZone, in Q&A form. |
| 2406.12624 | Judging the Judges (Thakur et al.) | OK | LLM-as-judge alignment and vulnerabilities. |
| 2603.06594 | A Coin Flip for Safety: LLM Judges Fail to Reliably Measure Adversarial Robustness | OK | Judge unreliability. |
| 2609.08765 | Benchmark Scores Are Pipeline-Dependent: … Cybersecurity LLM Benchmarks | OK | Pipeline and judge reliability in cyber benchmarks. |
| 2408.11601 | Confidential Computing on Heterogeneous CPU-GPU Systems: Survey (Wang & Oswald) | OK | The abstract reviews GPU attacks. The pilot's partial read says Table 3 has "Threat Model (Model, Permissions)" and "Physical" columns. That was a WebFetch summary, so **a human should confirm it**. |
| 2607.04055 | Securing Deep Learning Hardware: A Survey of Side-Channel Vulnerabilities … | OK | The abstract says it classifies "leakage sources and attacker objectives". |
| 2507.08166 | GPUHammer: Rowhammer Attacks on GPU Memories are Practical | OK | |
| 2507.02770 | Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing | OK | Analyses GPU-CC under its threat model. The claim that it "states the co-location assumption" was not checked against the abstract, so it is dropped. |
| 2611.27115 | A Footprint-Sensitive Cross-GPU Timing Channel Through the Shared Host Memory Subsystem | OK | The abstract says "a co-tenant can detect contention…"; separate GPUs do not isolate host memory traffic. |
| 2611.23022 | Dissecting the GPU Load/Store Unit and Exposing Its Security Risks | OK | Covert channels under MPS, and up to 750x slowdown of co-located cuBLAS on A100. |
| 2611.16158 | PolicySniff: Inferring Agent Policy States through Shared-GPU Execution | OK | |
| 2611.24276 | When Shuffling Fails: Token Recovery from Obfuscated KV Caches | OK | The abstract says "exposing token-level representations to infrastructure operators and co-tenants". |
| 2611.23666 | Rented Oscillations: Multi-Tenant Data Center Workload Synchronization Attacks and Mitigation | OK | |
| 2503.09586 | Auspex | OK | An SME-judged threat-modelling copilot. |
| 2603.09452 | CyberThreat-Eval | OK | Benchmark of CTI workflows, not threat modelling. |
| 2511.01144 | AthenaBench | **OK-narrow** | The abstract describes an extended CTIBench. It does **not** describe a cutoff split, so do not cite it for cutoff methodology. |
| 2512.14233 | PentestEval | **FLAG, removed** | It is a stage-level pen-testing benchmark, and the abstract has nothing about cutoff splits or leakage probes. It was misattributed in the I4 proposal. Removed from I4's design lineage. |
| ExAnte, https://aclanthology.org/2026.eacl-long.72 (preprint https://arxiv.org/abs/2505.19533) | OK (search-level) | The originally cited `.pdf` preview URL returns **404**, so it was replaced with the canonical Anthology page. WebSearch summary: EACL 2026 long paper (Liu et al.) that measures a temporal-leakage rate beyond the cutoff. The full PDF was not read. | [abstract] via websearch |

## Other items

| Ref | Status | Note |
|---|---|---|
| CSA research note, GPUBreach, https://labs.cloudsecurityalliance.org/research/csa-research-note-gpubreach-gddr6-rowhammer-20260408-csa-sty/ | **FLAG (quote)** | The page exists (2026-04-08). The independent review quoted it as saying "the attacker can be your own code". **That phrase was not found** in the page text. The page discusses multi-tenant risk and co-located GDDR6. Do not use that quote; cite the page only for "GPU co-location should be treated as an isolation boundary". |
| Trail of Bits, Safeheron, Cobo, Blockaid, Comer & Young deck, Redwood, PERSEREC, Herbig, CERT, CIS CDM | Not checked | These appear only in `ideas-all.md` as context for dropped or lower-ranked ideas and are labelled there as found by earlier gauntlet agents. **They are not cited as evidence in ideas-ranked.md.** |

## Summary
- 28 of 28 arXiv IDs exist.
- 1 was misattributed (PentestEval) and has been removed.
- 1 author attribution was corrected (2605.23695 is Adamov et al.).
- 1 arXiv title was corrected (2603.13173).
- 1 URL was dead and has been replaced (ExAnte PDF).
- 1 quote was not found (CSA) and has been dropped.
- 1 source was off-target (CISA AA26-281A has no AI content) and has been relabelled.
- 2 date discrepancies are noted (Fireworks Oct 9 vs 10; GTIG Nov 2 vs 3).
- The RAND table, the SL5 PDF text and the 2408.11601 Table 3 claim still need a human check against the full PDFs.
