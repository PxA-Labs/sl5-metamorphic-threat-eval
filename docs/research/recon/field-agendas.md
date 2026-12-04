# Field agendas: stated open problems in AI data-centre and model-weight security

Written 2026-11-27 for the Apart × SL5 hackathon recon. All sources were accessed on 2026-11-27.

**Source tags:**
- `[full]`: I read the primary text myself. For PDFs, this means the text was extracted locally with pypdf and the relevant sections were read.
- `[full*]`: I read the whole page through a WebFetch model summary, not verbatim.
- `[abstract]`: abstract, landing page or search snippet only.

**Tools:** `websearch` (built-in WebSearch/WebFetch) and `curl+pypdf` (PDF downloaded to the scratchpad and extracted locally). Agent Reach web search returned HTTP 429 (retry after about 1000 s), so it was not used.

---

## 1. Gekker et al. 2026, *AI Security Priorities: A Field-Wide Agenda* (arXiv 2607.26069)

- **Source:** https://arxiv.org/abs/2607.26069 `[full]`, PDF read in full (101 pp). Tool: curl+pypdf.
- **Authors:** Irregular, RAND, Watertight AI, Palo Alto Networks, Prometheus, Redwood Research and Hoover, including Sella Nevo and Dan Lahav (both co-authors of the RAND weights report).
- **Method:** interviews with more than 20 leaders, followed by a workshop. The result is 18 priority areas in 4 themes, each ranked on importance and on cost-effectiveness.
- **Conflict of interest:** the paper discloses one. Several recommendations, such as red-team specifications and audit protocols, match the authors' commercial services (p. 3).

**Top importance ranks** (Appendix B, Table B-1):
1. National AI deterrence strategy.
2. Government intelligence-sharing with labs.
3. Permission frameworks for agent interactions.
4. Confidential computing.
5. Secure code generation.
6. Public-private partnerships.
7. Organisational infrastructure for sharing information and incidents (an ISAC for AI).
8. Assessment and auditing protocols.
9. Tamper-proof secure weight module (SWM).
10. Formal verification of security properties, for example against self-exfiltration.

**Cost-effectiveness ranks named in section headers:**
- Red-teaming specifications: #2.
- Incident-response playbooks: #3.
- Threat-modelling AI that attacks its host infrastructure: #5.
- Information and incident sharing: #6 (it is also #2 on importance).
- Standard taxonomy: #9.

**Open problems and suggested projects most relevant to us** (page numbers refer to the PDF):

| Priority area | Stated open problem or suggested project | Page |
|---|---|---|
| Information and incident sharing | "AI security incident taxonomy and gap analysis… This foundational work is a prerequisite for nearly all other efforts in this space." | 47 |
| Information and incident sharing | "AI incident dataset curation", covering a range of incident types, actor roles and outcomes, structured against the taxonomy | 47–48 |
| Information and incident sharing | **AI-specific extensions to existing frameworks such as MITRE ATT&CK and STIX/TAXII**, "including attack patterns against model weights, training pipelines, and inference infrastructure". "Extensions and mappings rather than bespoke or parallel taxonomies." | 48 |
| Information and incident sharing | Existing channels "are not designed to capture, redact… and disseminate AI-specific incidents". Privacy-preserving incident sharing. | 46–47 |
| Incident response | Model integrity attacks, model theft and misalignment incidents "fall largely outside existing frameworks and lack clear detection, attribution, or remediation pathways". Proposes tabletop exercises (model theft, compromised training pipelines) and role-specific playbooks. | 50–51 |
| Assessment and auditing | **"Validity and reliability research for assessment methodologies":** do protocols find real vulnerabilities, do different assessors agree, and do high scorers have fewer incidents? "Automated AI security assessment tooling" that verifies access controls on weights and detects misconfigurations and AI supply-chain issues. | 62–63 |
| Assessment and auditing | "Some aspects… remain unsolved research problems… preferable to falsely claiming the ability to assess things that cannot yet be measured." | 63 |
| AI security standards | **"Component-security matrix":** map security objectives (redundancy, supervision, isolation, identity/permissions/attestation) against components (hardware, containers, networking, models, data). Training-phase security specifications. Advancing SL-5 standards. | 24–27 |
| Secure weight module | An **extraction-resistant inference interface** (bounding the leakage rate). "No equivalent body of work yet exists for AI inference". Tamper resistance beyond FIPS 140-3 for OC5 (estimated at 18 months to 4 years). Attestation and key management across firmware updates. Distillation "remains an open problem". | 64–67 |
| Red-teaming specifications | "No commercial service can fully simulate highly-resourced nation-states (OC5)". There are no organisation-agnostic, adversary-calibrated specifications. OC5 scenarios should include insider credentials, physical facility access and white-box knowledge. Red teams should cover AI-specific vectors such as serving infrastructure, ML pipelines and checkpoints. | 68–70 |
| Personnel vetting | Commercial background checks are insufficient. The paper cites DPRK remote-hiring schemes and points to RAND on insiders. Internal clearance-like systems, continuous re-vetting. | 42–45 |
| AI attacking its host | **Comprehensive taxonomy of AI-agent attack vectors**, separating what agents can do that humans cannot and vice versa. Agents "cannot plug in a USB device, tailgate through a secure door…". Threat models differentiated by actor. Benchmarks. Threat models must "evolve with AI capabilities" as living documents. | 82–84 |
| Taxonomy | Terminology is inconsistent across communities. Proposes a living glossary and comprehension testing. | 34–36 |

---

## 2. RAND, *Securing AI Model Weights* (RR-A2849-1, May 2024)

- **Source:** https://www.rand.org/pubs/research_reports/RRA2849-1.html `[full]`, PDF of 128 pp, extracted locally. Tool: websearch+pypdf.
- **Authors:** Nevo, Lahav, Karpur, Bar-On, Bradley, Alstott.

### 2.1 Operational capacity (OC) categories (Figure 4.1, p. 10)

| Level | Description | Scale (people, duration, budget) |
|---|---|---|
| OC1 | Amateur | 1 person, days, up to $1k |
| OC2 | Professional opportunistic | 1 person, weeks, up to $10k |
| OC3 | Cybercrime syndicates **and insider threats** | about 10 people, months, up to $1M |
| OC4 | Standard operations by leading cyber-capable institutions | about 100 people, 1 year, up to $10M |
| OC5 | Top-priority operations by top cyber-capable states | about 1,000 people, years, up to $1B |

SL1–SL5 (Figure 6.1, p. 22) are defined as systems that can likely thwart OC1–OC5 respectively. SL5 "could plausibly be claimed" to thwart OC5.

### 2.2 The 38 attack vectors in 9 categories

This is Table 5.1 (p. 12), verified verbatim from the PDF. Counts: 4+4+4+3+5+3+7+3+5 = 38.

1. **Running Unauthorized Code:** exploiting vulnerabilities for which a patch exists; exploiting reported but not (fully) patched vulnerabilities; finding and exploiting individual zero-days; direct access to zero-days at scale.
2. **Compromising Existing Credentials:** social engineering; password brute-forcing and cracking; exploitation of exposed credentials; expanding illegitimate access (e.g., escalating privileges).
3. **Undermining the Access Control System Itself:** encryption/authentication vulnerabilities; intentional backdoors in algorithms, protocols or products; code vulnerabilities (in the access control system); access to secret material undermining a protocol.
4. **Bypassing Primary Security System Altogether:** incorrect configuration or security-policy implementation; additional (less secure) copies of sensitive data; alternative (less secure) authentication or access schemes.
5. **AI-Specific Attack Vectors:** discovering existing vulnerabilities in the ML stack; intentional ML supply-chain compromise; prompt-triggered code execution; model extraction; model distillation.
6. **Nontrivial Access to Data or Networks:** digital access to air-gapped networks; side-channel attacks (including TEMPEST); eavesdropping and wiretaps.
7. **Unauthorized Physical Access to Systems:** direct physical access to sensitive systems; malicious placement of portable devices; physical access to devices in other locations; evasion of physical access-control systems; penetration of physical hardware security; armed break-in; military takeover.
8. **Supply Chain Attacks:** services and equipment the organization uses; code and infrastructure incorporated into the codebase; vendors with access to information.
9. **Human Intelligence:** bribes and cooperation; extortion; candidate placement; organizational leverage attacks; organizationally approved access.

Appendix A (p. 37 onward) gives each vector a definition and real-world examples, such as Triangulation, Aurora, WannaCry and the PyTorch-nightly compromise. This makes Appendix A usable as a labelled reference set.

### 2.3 Stated open problems and uncertainties

- **Where experts disagreed (p. 15):** experts showed little variation on the 4 purely digital categories. The **non-digital categories varied widely**: Nontrivial Access, Physical Access, Supply Chain and Human Intelligence. "Side-channel attacks and direct access to zero-days at scale drew many differing opinions."
- **AI-specific vectors:** "significant uncertainty… This uncertainty should be a major concern… more research here is warranted" (p. 15). Weight extraction via the model interface: "Clearly, more research is needed" (p. 59).
- **Insiders:** an "emerging point of consensus" that insiders, who span many categories, are a significant risk (p. 15).
- **Divergence by actor:** experts converged on OC1–OC3 and diverged on OC4–OC5 (p. 15).
- **Bandwidth threshold:** the SL5 hardware-enforced output-rate limit (e.g., 5% of the weight size per year) needs "more research… for more accurately setting this threshold" (Appendix B).
- **Exposed models:** "protecting models that are interacting with the internet against the most capable threat actors is currently not feasible" (p. vi).
- **Future work (p. 35):** confidentiality, integrity and availability of AI components beyond weights; an R&D agenda for the AI security toolkit; and defining the roles of different actors.
- **Vectors absent at lower levels:** "eight attack vectors that may not be on the radar of many companies", because they only matter against OC4 and OC5 (p. 35). The text does not list the eight together; they would have to be derived from the feasibility table.

### 2.4 Related RAND CAST outputs (not in the hackathon resource list)

- **Highly Secure Inference Data Centers** (RR-A4827-1, Aug 4 2026). Source: https://www.rand.org/pubs/research_reports/RRA4827-1.html `[abstract]`, websearch. Comer, Pavela, Gandhi, …, Malone.
  - Proposes an SL5 secure inference data centre (SIDC) built on partitioning, unidirectional data diodes and formally verified cross-realm protocols.
  - Claims "no fundamental research breakthroughs" are needed.
  - Cost estimates: $37–50M for a proof of concept, $277–345M at enterprise scale. Build time of 14 months or more under emergency conditions.
  - Recommends prototyping formally verified protocols and unidirectional dataflows now.
  - I did not read the PDF, so its limitations section is unverified.
- **Securing AI Algorithmic Insights** (RR-A4685-1, Jul 20 2026). Source: https://www.rand.org/pubs/research_reports/RRA4685-1.html `[abstract]`, websearch. Brass-Gershovich, Steratore, Hurd, Bradley, Friedman, Nevo.
  - Gives **44 attack vectors in 9 categories** for insights rather than weights, plus insight security levels ISL1–ISL5.
  - The attack surface is human-centred: "a brief conversation, or an observed screen". Compartmentalisation is the central control.
  - Takeaway: a second, newer RAND taxonomy that could serve as ground truth. I have not verified its vector list.
- **RAND CAST centre page:** https://www.rand.org/global-and-emerging-risks/centers/ai-security-and-technology.html `[abstract]`.

---

## 3. NIST SP 800-239 ipd, *AI Data Center Security Analysis: An HPC-Driven Approach* (July 2026)

- **Source:** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-239.ipd.pdf `[full]`, 32 pp, extracted locally. News page: https://www.nist.gov/news-events/news/2026/07/ai-data-center-security-analysis-draft-sp-800-239-available-public-comment `[abstract]`. Tool: websearch+pypdf.
- **Status:** initial public draft. Comments closed on Sep 25 2026, according to search results. I found no final version.
- **Approach:** a zone-based reference architecture with Computing, Data Storage, Access and Management zones, extended from the HPC overlay (SP 800-234).
- **Threat sections (§3):**
  - 3.1 scalability
  - 3.2 data quality and provenance
  - 3.3 compliance and logging
  - 3.4 virtual environments
  - 3.5 DoS
  - 3.6 prompt-based exploitation
  - 3.7 supply chain (hardware, software such as PyTorch Dec 2022, datasets and models)
  - 3.8 multi-tenant threats and the three-way "Trust Dilemma" between tenants, model owners and operators
  - 3.9 insider threats. It notes that agentic AI agents are "insiders" as well.
  - 3.10 silent data corruption
  - 3.11 expanding attack surface and AI-powered attacks
  - 3.12 multi-data-centre training
  - 3.13 firmware integrity (BMC, UEFI, NIC, GPU)
  - 3.14 AI accelerator vulnerabilities (VRAM remnants, GPU Rowhammer)
- **Key scoping gap (p. 2, verbatim):** comprehensive security "must also consider other elements, such as the site perimeter, the building and physical infrastructure, the facility's operational technology (OT) that manages power and cooling, and the supply chain and personnel involved in operations. **These components are beyond the scope of this document and will be covered by a correlative initiative.**"
- **Conclusions (§5):** "there is a lack of established standards, guidelines, and best practices specifically for AI data center security."
- **Relevance:** the lead author, Yang Guo, is a hackathon speaker (`docs/hackathon/10-speakers.md`).

**Supporting gap analysis:** Bennett Tomlinson, *Data Center Security Standards for AI: A Gap Analysis*, Foundation for American Innovation, Feb 25 2026. Source: https://www.thefai.org/posts/data-center-security-standards-for-ai-a-gap-analysis `[full*]`, websearch. It lists 8 gaps:
1. East-west traffic.
2. Management plane (BMC and fabric).
3. Hardware, firmware and supply chain, with a small vendor base.
4. Checkpoints as portable model copies.
5. Detection and response at AI scale.
6. **Physical and emanations security**, which is rarely recommended outside classified settings.
7. **No common vocabulary for "weight exfiltration" or "training-run sabotage"**.
8. No enforcement points inside accelerator fabrics.

It recommends AI overlays on SP 800-53B high-impact controls and calls its own recommendations interim.

---

## 4. UK AI Security Institute (AISI) and the UK government

- **Secure AI infrastructure: call for information** (DSIT + AISI + NCSC, published 29 Jan 2026, closed 28 Feb 2026). Source: https://www.gov.uk/government/publications/secure-ai-infrastructure-call-for-information/secure-ai-infrastructure-call-for-information `[full*]`, websearch.
  - **Threats named:** model and weight theft; sensitive-data compromise; behaviour change or disruption; compromise through deployed autonomous agents.
  - **Research areas:** attestation of hardware, firmware and running weights, confidential compute, and DRM for weights ("verifying that the approved weights are the ones running").
  - **Questions to respondents include** "Which threats and attack vectors are most significant?" and "What evidence, assurance, or testing would build confidence?"
  - **Gap:** the call does not address physical security or personnel and insiders. Supply chain appears only as a dependency.
- **AISI research agenda page.** Source: https://www.aisi.gov.uk/research-agenda `[full*]`, websearch. The page carries no date and appears to be a 2025 snapshot.
  - **Autonomous Systems:** an evaluation of whether a model can "covertly exfiltrate model weights without detection".
  - **Control:** "Currently only minimal control protocols are implemented by frontier developers". Planned evaluations of models inserting vulnerabilities into developer codebases that reduce weight security, and cyber ranges simulating "different levels of model weight security".
  - **Cyber Misuse:** asks "which types of systems and actors are most vulnerable".
  - **Safeguards:** "fundamental limitations in specific defences".
  - **Science of Evaluations:** a foundational gap.
  - The page says the full scope is not public.
- **Takeaway:** AISI frames weight security mainly through **AI-as-insider (control and self-exfiltration)** and **hardware attestation**, not human, physical or supply-chain threat coverage.

---

## 5. GTIG AI Threat Tracker (Google Threat Intelligence Group)

- **Feb 13 2026, "Distillation, Experimentation, and (Continued) Integration of AI for Adversarial Use".** Source: https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use `[full*]`, websearch.
  - **Distillation attacks** come from "private-sector entities worldwide and researchers". One campaign used more than 100,000 prompts aimed at reasoning traces.
  - GTIG had "not observed APT actors directly attacking frontier models".
  - API-key harvesting from exposed open-source AI gateways (One API, New API) feeds a resale market.
  - Named state actors (APT31, APT41, APT42, UNC795, UNC2970 and others) use Gemini as a productivity tool. There are "no breakthrough capabilities".
- **May 2026, "Adversaries Leverage AI for Vulnerability Exploitation, Augmented Operations, and Initial Access".** Source: https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access `[abstract]`. Reports a zero-day exploit GTIG believes was AI-developed. I did not read it in full.
- **Nov 17 2026, "Agentic Threat Activity Crosses a Significant Threshold".** Source: https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold `[full*]`, websearch.
  - First observed fully automated LLM-driven discovery and exploitation (`exploit_agent`).
  - **LLMjacking:** up to $1M in cumulative abuse per case, enabled by a LiteLLM sandbox escape (CVE-2026-40217) and "LLM Mixers" reselling stolen access.
  - **AI-tooling supply chain:** a DPRK-linked suspected cluster, MIDNIGHT NEPTUNE, modified `.claude/settings.json` in victims' internal repositories to drop a backdoor when Claude Code started.
  - **Future concerns:** agentic frameworks will gain stealth and need less human involvement.
  - **Limitation:** the tracker does not discuss attacks on data centres or weight theft. Its visibility is limited to Google's own platform.
  - All of this is vendor-reported. CVE and actor names are as stated by GTIG and not independently verified.
- **Relevance:** GTIG documents **access abuse and distillation** at scale, but contains no public case of state theft of frontier weights. This fits the Fireworks AI incident (LLMjacking group, cloud to dev machines to partial weights; see `_context.md`). Weight theft in the wild appears to come from criminal and cloud-pivot paths, not the OC5 scenarios.

---

## 6. Chinese-language sources

Tool: websearch with Chinese queries. Agent Reach was rate-limited. Coverage is thin, and I found no Chinese equivalent of the RAND SL framework.

- **Wang Zhihong, Gong Zhenwei et al., 《大模型时代我国高密度算力安全及发展研究》**, *Strategic Study of CAE* (中国工程科学), 2026, 28(2):72–84, DOI 10.15302/J-SSCAE-2025.08.028. Authors are from Zhongguancun Lab, the CAE Strategy Centre and ICT-CAS. Source: https://www.engineering.org.cn/sscae/CN/1243617150121325117 `[full*]`.
  - **Frames security as supply-chain dependence on foreign hardware and software:** EUV, EDA, NVLink/InfiniBand, CUDA and PyTorch.
  - Cites GPU memory-safety weaknesses (no address randomisation or zeroing), ShadowRay, PyTorch-nightly and Ollama exposure.
  - **Insiders and weights are not addressed.** Recommendations are strategic (self-reliance, RISC-V/LoongArch, hardware security evaluation across design, fabrication and assembly).
- **MSS (国家安全部) WeChat advisory 《堵漏洞，助力AI发展安全驶入快车道》**, Mar 27 2025, reprinted by Xinhua. Source: https://www.news.cn/tech/20250327/282c390051fb46e6beac6c406abc9c63/c.html `[full*]`.
  - Attackers call exposed interfaces of quickly deployed open-source frameworks to steal model parameters, training data and knowledge bases ("远程调用接口窃取模型参数、训练数据、知识库等核心资产"), poison or delete model files, and abuse GPUs.
  - Root cause given: default public access without a password.
  - An unnamed claim that about 90% of private deployments are exposed is unsourced.
- **Later MSS warnings, via reprints** `[abstract]`. Source: https://finance.eastmoney.com/a/202605173739656128.html.
  - May 2026: foreign intelligence is targeting chips and AI.
  - Data-theft methods include **"hiring insiders"**.
  - Not verified against the originals.
- **ByteDance training-sabotage insider incident (2024).**
  - The company confirmed that an intern in its commercialisation tech team interfered with a research project's model-training jobs by altering code in Jun–Jul 2024. It dismissed the intern, called reports of "8000+ GPUs / tens of millions USD" losses exaggerated, and filed a civil suit (reported claim: ¥8M).
  - Sources: https://www.thepaper.cn/newsDetail_forward_29086588 `[abstract]`; https://www.huxiu.com/article/3735927.html `[abstract]`.
  - The facts of the 2026 dispute remain contested. Cite the company statement only.
  - **This is one of the few publicly confirmed insider incidents against a frontier-lab training job.** It fits RAND's "organizationally approved access" and "insider" vectors.
- **TC260 / CNCERT, 人工智能安全治理框架 2.0 (Sept 2025)** `[abstract]`, via CAC commentary at https://www.cac.gov.cn/2025-09/28/c_1760779758683488.htm.
  - Three risk classes: intrinsic, application and application-derived. Adds "模型开源风险" and a principle of preventing loss of control.
  - I could not confirm any explicit weight-protection clause. I did not read the full text.

**What the Chinese sources add:**
1. A **symmetric threat perception.** Chinese strategy literature treats *foreign* hardware and software (CUDA, NVIDIA interconnects, the PyTorch supply chain) as the supply-chain threat. That is the mirror image of the US framing, and threat models must be actor-relative.
2. **Exposed self-hosted inference** (Ollama-type deployments) is a weight and parameter theft path that the state security apparatus flags publicly.
3. **A rare publicly confirmed training-sabotage insider case** (ByteDance 2024).
4. No Chinese source I found offers a security-level or attack-vector taxonomy comparable to RAND's. This absence is itself a finding, though my searches were limited to WebSearch.

---

## 7. Cross-cutting synthesis: where the agendas point and what is still open

1. **Non-cyber threat coverage is the agreed weak spot.**
   - NIST SP 800-239 explicitly scopes out physical security, OT, supply chain and personnel.
   - The UK call does not address physical or personnel threats.
   - RAND's experts disagreed most on the physical, supply-chain, HUMINT and nontrivial-access categories.
   - Gekker wants OC5 red teams with physical and insider access, but there is no specification for one.
   - This supports the candidate gap in `_context.md`.
2. **Taxonomy and data infrastructure is the most-requested cheap deliverable.** Gekker asks for an incident taxonomy plus gap analysis (a "prerequisite for nearly all other efforts"), an incident dataset, and **ATT&CK/STIX extensions for weights, pipelines and inference**. FAI says there is no shared vocabulary for "weight exfiltration" or "training-run sabotage".
3. **Measurement validity is explicitly open.** Gekker asks whether assessment protocols find real vulnerabilities and whether assessors agree. AISI lists science of evaluations as a foundational gap. Nobody tests whether threat-modelling tools, whether LLM or human, cover RAND's 38 vectors.
4. **AI-as-insider.** NIST, Gekker and AISI all list agents as insiders attacking their host. Gekker wants a taxonomy that contrasts agent and human attacker capabilities, including what agents *cannot* do physically.
5. **Extraction and distillation.** RAND, Gekker and GTIG all name it as unsolved. GTIG shows it is the most common form of observed "model theft" today.
6. **Real-world incident ground truth is sparse and skewed.** Public cases include LLMjacking, exposed gateways, Fireworks (criminal), ByteDance (insider) and the AI-tool configuration supply chain (DPRK). There is no public OC4/OC5 weight theft. Any validation set mixes RAND Appendix A analogues with a few AI-specific incidents.
