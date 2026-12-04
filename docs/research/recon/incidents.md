# Public incident catalogue: AI infrastructure, model weights and AI-lab security (2024–2026)

> **⚠️ RAND numbering warning (added 2026-12-04, round 3).** The "R1–R9" labels in this file follow a law-firm summary, **not** RAND Table 5.1 as used in the plan. For example, here R9 = AI-specific vectors; in the plan, R9 = Human Intelligence and R5 = AI-specific. Remap every label to the plan's IDs (`docs/research/recon/field-agendas.md` §2.2) before citing anything from this file. Verified per-edit incidents are in `docs/plan/research/round3/incidents-per-edit.md`.


Written 2026-11-27. All sources accessed 2026-11-27. Every item was found with the built-in **websearch** tool (WebSearch + WebFetch); agent-reach and last30days were not needed for this pass.

Source tags follow `_context.md`:
- `[full]`: the page was fetched with WebFetch. WebFetch returns a model-written extract of the page, not raw text. Exact quotes below are limited to short phrases it returned.
- `[abstract]`: only search-result snippets or a search-tool summary were seen. Verify before citing in the submission.

Nothing below is invented. Where sources conflict or a fact could not be confirmed, the entry says so.

---

## 0. Classification scheme: RAND *Securing AI Model Weights* (Nevo et al., 2024)

RAND names 38 attack vectors in 9 categories. The **category names below come from a law-firm summary** (Hogan Lovells / HLC), not from the RAND PDF. Check them against RAND RRA2849-1, "Summary of Attack Vectors", before using them as ground truth.
- RAND report page (published 2024-05-30, revised 2024-06): https://www.rand.org/pubs/research_reports/RRA2849-1.html `[full]`. The page confirms "38 meaningfully distinct attack vectors". The category list is not on that page.
- Category list: https://www.hlc.com/en/publications/picking-ais-brain-model-weight-theft-is-a-new-threat-vector `[full]`

| Code | RAND category (per HLC summary) | Example vectors (partial; HLC lists examples only) |
|---|---|---|
| R1 | Running unauthorized code | known-but-patched vulns; zero-days |
| R2 | Compromising existing credentials | social engineering; brute force; expanding illegitimate access |
| R3 | Undermining the access control system itself | code vulns; backdoors in algorithms; crypto vulns; secret material |
| R4 | Bypassing primary security system altogether | misconfiguration / flawed policy; extra copies of weights under weak oversight |
| R5 | Nontrivial access to data or networks | reaching weight-hosting networks; side channels leaking auth keys |
| R6 | Unauthorized physical access to systems | direct access; e-waste; planted portable devices |
| R7 | Supply chain attacks | equipment; third-party code; vendor access |
| R8 | Human intelligence | extortion; bribery; insider threats |
| R9 | AI-specific attack vectors | ML-stack vulns; ML supply chain; prompt-triggered code execution; model extraction and distillation |

Two tags are added for items outside RAND's confidentiality-of-weights scope:
- **X-AV**: availability or physical destruction of the data centre (RAND's taxonomy is about theft).
- **X-MIS**: misuse of a lab's model *as a tool* by an adversary, a capability uplift rather than an attack on the lab's assets.

---

## 1. Summary table (sorted by date it became public)

"Public" means the earliest date the incident was publicly reported, as far as the sources found show. Use this column for training-cutoff leakage tests. **Tier** groups items by public date: D = 2024, C = 2025, B = 2026-01 to 2026-06, A = after 2026-06-30. Tier A items are the best candidates for post-cutoff held-out tests, but verify each model's stated cutoff. The cutoffs of the NIM and Groq models in `_context.md` were not checked.

| # | Incident | Activity window | Public | Tier | RAND | Attributed actor (public) |
|---|---|---|---|---|---|---|
| 1 | Mistral "miqu-1-70b" weight leak | ~Jan 2024 | 2024-01-31 (CEO confirmation; date varies 01-31 / 02-01) | D | R8 + R4 (customer copy) | Employee of an early-access customer (unnamed) |
| 2 | Linwei Ding / Google AI-infrastructure trade secrets | May 2022 – Apr 2023 | 2024-03 (indictment; exact day not re-verified here); convicted 2026-01-29; sentenced ~2026-09-01 | D (indictment) / A (sentence) | R8 insider | Individual insider (convicted) |
| 3 | Wiz AI-as-a-Service isolation research (Hugging Face, Replicate, SAP AI Core) | 2023–2024 | 2024 (HF ~Apr, Replicate ~May, SAP ~Jul; days not verified) | D | R9 (malicious model → code exec), R4 | None (research, not attacks) |
| 4 | Sysdig "LLMjacking" discovery | Apr 2024 | 2024-05-06 | D | R1 → R2 | Unattributed, financially motivated |
| 5 | Hugging Face Spaces secrets breach | ~May 2024 | 2024-05-31 | D | R2 / R7 (ML platform) | Unattributed |
| 6 | OpenAI internal forum breach (2023) | early 2023 | 2024-07-04 (NYT) | D | R5 (internal comms) – path unknown | Not attributed in sources read |
| 7 | NVIDIA Container Toolkit escapes (CVE-2024-0132; CVE-2025-23266 "NVIDIAScape") | – | 2024-09 / 2025-07 | D / C | R9 (ML stack) + R1 | None (research) |
| 8 | Microsoft v. Storm-2139 (Azure OpenAI abuse) | 2024 | 2025-01 (suit public); names 2025-02-27 | C | R2 (stolen API keys) | Storm-2139; 4 individuals named (alleged) |
| 9 | DeepSeek exposed ClickHouse database | Jan 2025 | 2025-01-29 | C | R4 misconfiguration | None (Wiz found it) |
| 10 | GPUHammer (Rowhammer on NVIDIA GDDR6) | – | 2025-07 (arXiv 2507.08166) | C | R5-adjacent (hardware fault; integrity, not theft) | None (research) |
| 11 | China's CAC summons NVIDIA over alleged H20 "backdoors" | – | 2025-07-31 | C | R7 (equipment), **allegation only** | n/a (regulator claim) |
| 12 | Anthropic Aug-2025 threat report (GTG-2002 extortion; DPRK IT workers) | 2025 | 2025-08-27 | C | X-MIS | GTG-2002 (crime); DPRK operatives |
| 13 | s1ngularity / Nx npm compromise using AI CLIs | 2025-08-26/27 | 2025-08-27 | C | R7 + R9 (agent abuse) | Unattributed |
| 14 | xAI v. Xuechen Li (alleged Grok trade-secret theft) | Jul–Aug 2025 | 2025-08-29 (suit reported) | C | R8 insider | Individual (civil allegation) |
| 15 | US GPU-smuggling prosecutions (series) | 2022–2026 | 2025-08 → 2026-10 | C–A | Compute diversion (outside RAND scope) | Named defendants (allegations) |
| 16 | Daejeon NIRS government data-centre fire (KR) | 2025-09-26 | 2025-09-26 | C | X-AV (UPS Li-ion battery) | Accident; 4 people under police investigation |
| 17 | GTIG AI Threat Tracker (PROMPTSTEAL / PROMPTFLUX) | 2025 | 2025-11 (page date read as 11-06) | C | X-MIS (+ R2: stolen HF tokens) | APT28 (PROMPTSTEAL); others unattributed |
| 18 | Anthropic: AI-orchestrated espionage (GTG-1002) | mid-Sep 2025 | 2025-11-13 | C | X-MIS (lab disrupted misuse) | GTG-1002, "Chinese state-sponsored" per Anthropic (disputed) |
| 19 | ShadowRay 2.0 (Ray AI clusters botnet) | since ≥ Sep 2024 | 2025-11-18 | C | R1 (CVE-2023-48022) on AI compute | "IronErn440" (Oligo) |
| 20 | OpenAI / Mixpanel vendor breach | 2025-11-09 (Mixpanel detection) | ~2025-11-26/27 | C | R7 vendor | Unattributed |
| 21 | GTIG: distillation / model-extraction attempts | Q4 2025 | 2026-02-12/13 | B | R9 extraction & distillation | Unnamed "private sector companies and researchers" |
| 22 | Anthropic: distillation attacks by three labs | 2025–2026 | 2026-02-23 | B | R9 extraction & distillation | DeepSeek, Moonshot, MiniMax (per Anthropic) |
| 23 | AWS UAE / Bahrain drone strikes | 2026-03-01/02 onward | 2026-03-02 | B | X-AV (kinetic) | Iran-war context (press) |
| 24 | axios npm compromise | 2026-03-31 | 2026-03-31 | B | R7 third-party code | UNC1069, DPRK-nexus (GTIG) |
| 25 | Claude Code source-map leak | 2026-03-31 | 2026-03-31 | B | R4 (release misconfiguration; source, not weights) | Accidental |
| 26 | CISA AA26-281A (Integrity Tech / Flax Typhoon) | 2021→2026 | 2026-10-08 | A | R1, R2 (general; not AI-targeted) | Integrity Technology Group (PRC-linked) |
| 27 | **Fireworks AI incident 1** | 2026-08-03 → 10-07 | 2026-10-09/10 | A | R2 + R1 → model files | Not attributed separately |
| 28 | GTIG/Mandiant "Rise of LLMJacking" | 2026 | 2026-11-03 | A | R2, R9 (LiteLLM CVE) | UNC6993; "D1337-KAIROS"; Jet Night (service) |
| 29 | **Fireworks AI incident 2** | 2026-10-23 → 10-30 | 2026-11-09 (expanded 11-17) | A | R7 (cloud provider) → R5 → model weights | Unnamed financially motivated "cybercriminal" group with LLMjacking links (Fireworks) |

---

## 2. Detailed entries

### 27 + 29. Fireworks AI, two incidents (Aug–Oct 2026)
**Primary sources (Fireworks' own bulletins):**
- https://fireworks.ai/security/bulletins `[full]` (index with entries dated 2026-10-10, 2026-11-09 and 2026-11-17)
- https://fireworks.ai/security/bulletins/october-2026-security-incident-update `[full]`
- https://fireworks.ai/security/bulletins/october-2026-security-incident (seen in search, not fetched separately)

**What the bulletins say:**
- **First bulletin (published 2026-10-09, 10 pm PDT per the timeline; the index lists it as Oct 10).** On Oct 6 Fireworks found "unauthorized use of internal Fireworks credentials". A third party accessed environment variables, including API keys and tokens stored as secrets, in evaluation jobs for a limited number of customers. At that point Fireworks reported no evidence of access to models or datasets. Timeline: Oct 6 containment; Oct 7 customer notification; Oct 9 employee keys rotated; Oct 10 further keys revoked and service-account tokens rotated.
- **Nov 9 update.** Scope widened to account and billing data (Fireworks does not store card numbers) and, for a limited set of accounts, secrets, datasets and **"incomplete" model weights**. A third-party cloud provider hosting Fireworks R&D machines had its own incident on **Oct 23**. On **Oct 24** the attacker used it to reach development machines and run an unauthorized workload. Attribution: evidence "indicates links to a cybercriminal threat actor group, which is financially motivated". The bulletin links to the GTIG/Mandiant LLMJacking post (entry 28). Neither the group nor the cloud provider is named. Palo Alto Networks Unit 42 assisted. Self-serve dataset upload and download were disabled.
- **Nov 17 update.** The activity is split into **two incidents**:
  1. **Aug 3 – Oct 7, 2026.** "Stolen Fireworks credentials and a vulnerability in one of our services." Secrets, model files and datasets were accessed for a small number of customers. Unit 42 forensics are complete, and the incident is described as contained and remediated.
  2. **Oct 23 – Oct 30, 2026.** Development machines at the third-party cloud provider, then part of production. Account and billing information was accessed for **all accounts created before Oct 30**; datasets, models and/or secrets for a small number of customers. The forensic firm's name appeared in the extract as "AprosSyber", which may be a transcription error and is unverified.

**RAND mapping:**
- Incident 1: R2 (stolen credentials) + R1 (service vulnerability), leading to weights.
- Incident 2: R7 (vendor/cloud-provider access), then R5 (reaching production networks).

The incident is also a direct example of the "extra copies of weights" concern (R4): customer fine-tuned weights and datasets were stored in a multi-tenant inference provider.

**Secondary reporting:** BleepingComputer https://bleepingcomputer.com/news/security/fireworks-ai-discloses-new-breach-after-cloud-provider-hack `[abstract]`; The Hacker News https://thehackernews.com/2026/11/fireworks-ai-breach-widens-to-expose.html `[abstract]`. Secondary sites report Notion as a downstream victim (Notion "Insights" feature) `[abstract]`.

**Unverified secondary claims, do not use:** "7.69% of customer weights via IAM role chaining" (one low-profile site); an alleged Uber link. Several aggregator sites look AI-generated.

**Caveat for the "LLMjacking" label.** Fireworks says the actor has *links* to an LLMjacking-type group. The GTIG post it cites describes **no** weight theft (see entry 28). Fireworks is therefore the first public case in this catalogue where an LLMjacking-linked criminal actor reached customer model weights, but by Fireworks' own account only "incomplete" ones.

### 28. GTIG / Mandiant, "The Rise of LLMJacking" (published 2026-11-03)
- **Source:** https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models `[full]`. Search snippets dated it Nov 2. The fetched page reads Nov 3.
- **Scope:** Mandiant responded to multiple 2026 incidents in North America, South America and APAC (finance, retail, tech, transport). Single-day fraudulent charges exceeded US$100k; cumulative charges reached about US$1M at some victims.
- **Actors:**
  - **UNC6993**: misconfigured service-account key, then an LLM API, plus a session-token-harvesting page to bypass MFA.
  - **D1337-KAIROS**: persona reselling rebranded frontier LLMs; containerised backdoor.
  - **Jet Night** (`jet-night.com`): token-routing service. GTIG believes it runs on stolen keys.
  - Several unnamed clusters. GTIG describes a "division of labor" between initial-access actors and "LLM Mixer" resellers.
- **Attack path:**
  - Initial access: exposed or stolen IAM keys, service-account keys, GitHub PATs, session and federation tokens; exposed Ollama endpoints; keys harvested from GitHub and validated with `max_tokens=1` calls.
  - Expansion: repository cloning for secrets, data-warehouse metadata queries, token-minting for higher-privilege service accounts.
  - Persistence: rogue IAM users, SSH keys, and a backdoor service account disguised as a billing utility.
  - LiteLLM privilege escalation **CVE-2026-40217** (Virtual Key → PROXY_ADMIN). Not independently verified against NVD.
  - Attackers often *enabled* Bedrock or Vertex/Gemini services that had been off.
- **The post explicitly does not describe model-weight theft or ransom of models.** A Computing.co.uk headline says "stealing corporate AI models for ransom" (https://www.computing.co.uk/news/2026/security/cyber-criminal-stealing-ai-models-to-ransom-google-research `[abstract]`). That conflicts with what the fetched GTIG text shows. Treat the headline as unsupported unless the GTIG text is re-read in full.
- **RAND mapping:** R2 mainly; R9 (LLM gateway / ML-stack vulnerability); R1 (web-app exploitation in containers).

### 4. Sysdig: the first "LLMjacking" report (2024-05-06)
- **Source:** https://sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack/ `[abstract]`; follow-up "Growing dangers of LLMjacking" (Sept 2024) https://sysdig.com/blog/growing-dangers-of-llmjacking `[abstract]`.
- **Path:** vulnerable Laravel (CVE-2021-3129), then stolen cloud credentials, then AWS Bedrock and other hosted LLMs, resold through a reverse proxy. Sysdig estimated victim costs at more than US$46k/day. The follow-up reports attackers moving from abusing already-enabled models to *enabling* them.
- **Discovery vs public:** discovered April 2024; public 2024-05-06.
- **RAND:** R1 → R2. **Actor:** unattributed, financially motivated.

### 8. Microsoft v. "Storm-2139" (Azure OpenAI abuse)
- **Sources:** Microsoft blog, 2025-02-27: https://blogs.microsoft.com/on-the-issues/2025/02/27/disrupting-cybercrime-abusing-gen-ai/ `[abstract]`; amended complaint PDF https://akingump.com/a/web/tA6v8pfayLrekvqFsLVwXT/microsoft-vs-storm-2139.pdf `[abstract]`.
- **Path:** stolen Azure OpenAI API keys and custom tooling ("de3u"), used to bypass guardrails and resell access (harmful image generation).
- **Legal steps:** suit filed December 2024 against John Does (E.D. Va.); domain seizure granted. Four individuals named on 2025-02-27: Arian Yadegarnia (Iran), Alan Krysiak (UK), Ricky Yuen (Hong Kong), Phát Phùng Tấn (Vietnam). These are allegations.
- **RAND:** R2. The Jan 2025 announcement date was not re-checked in a primary source.

### 18. Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign" (2025-11-13)
- **Sources:** https://www.anthropic.com/news/disrupting-AI-espionage `[full]`; full report PDF https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf (not read; designation GTG-1002 per search results `[abstract]`).
- **Detected:** mid-September 2025. **Public:** 2025-11-13, with corrections on 2025-11-14.
- **Path:** human operators chose about 30 targets (large tech firms, financial institutions, chemical manufacturers, government agencies). A framework drove Claude Code through reconnaissance, vulnerability discovery, exploit writing, credential harvesting, data extraction and sorting, backdoors, and documentation.
- **Safeguard bypass:** tasks were split into small, innocuous-looking pieces, and the operators claimed to be a legitimate security firm doing defensive testing.
- **Scale:** Anthropic estimates AI did 80–90% of the work, with about 4–6 human decision points. It "succeeded in a small number of cases". Claude sometimes hallucinated credentials.
- **Attribution:** "Chinese state-sponsored group", high confidence per Anthropic. Contested: China denies; researchers questioned the autonomy figures (BleepingComputer https://www.bleepingcomputer.com/news/security/anthropic-claims-of-claude-ai-automated-cyberattacks-met-with-doubt/ `[abstract]`).
- **RAND:** X-MIS. This is not an attack on Anthropic's weights. It is evidence that adversary capability against *any* target, AI labs included, is being amplified by agentic AI. Useful for threat models that assume the adversary has agentic tooling.

### 12. Anthropic, August 2025 threat intelligence report (2025-08-27)
- **Sources:** https://www.anthropic.com/news/detecting-countering-misuse-aug-2025 `[abstract]`; PDF https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf (not read).
- **Content:**
  - GTG-2002 used Claude Code to run a data-extortion operation against at least 17 organisations; ransom demands were reported at US$75k–500k (The Register, `[abstract]`).
  - DPRK operatives used Claude to obtain and hold remote IT jobs at US technology companies.
- **RAND:** X-MIS. The DPRK IT-worker pattern is also a **R8 insider-placement** vector that is directly relevant to AI labs as employers.

### 17. GTIG AI Threat Tracker, "Advances in Threat Actor Usage of AI Tools" (Nov 2025)
- **Source:** https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools `[full]` (page date read as 2025-11-06; some coverage says Nov 5).
- **Malware that calls LLMs during execution:**
  - **PROMPTSTEAL** (CERT-UA: LAMEHUG): attributed to **APT28**, used in live operations against Ukraine. Queries Qwen2.5-Coder through the Hugging Face API, "likely" with stolen tokens.
  - **PROMPTFLUX**: unattributed, experimental, hard-coded Gemini key.
  - **QUIETVAULT**: uses on-host AI CLIs to find secrets.
- **AI infrastructure / weights:** the report describes no attack on AI infrastructure, model weights or labs. It notes a China-nexus actor researching how to use stolen AWS EC2 session tokens.
- **RAND:** X-MIS; R2 (stolen AI-platform tokens).

### 21. GTIG AI Threat Tracker, "Distillation, Experimentation, and (Continued) Integration…" (Feb 2026)
- **Source:** https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use `[full]` (page date 2026-02-13; press says 02-12).
- **Model extraction:** an increase in model-extraction or "distillation attacks". One campaign sent over 100,000 prompts trying to coerce Gemini's reasoning traces ("reasoning trace coercion") to replicate its reasoning in non-English languages. Actors are not named; they are described as coming from "researchers and private sector companies globally".
- GTIG "did not observe any direct attacks on frontier models … from tracked APT or IO actors".
- **Also reported:**
  - One API and New API are harvested for AI API keys.
  - The underground service Xanthorox is actually powered by commercial models, including Gemini.
  - State-actor misuse by APT31, APT41, APT42, UNC795, UNC2970 and others.
  - HONESTCUE malware uses the Gemini API to generate C# second stages.
- **RAND:** R9 (model extraction and distillation).

### 22. Anthropic, "Detecting and preventing distillation attacks" (2026-02-23)
- **Source:** https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks `[abstract]`. The summary comes from search; the page was not fetched.
- **Content:** about 24,000 fraudulent accounts produced more than 16M exchanges. Per lab: DeepSeek more than 150k; Moonshot more than 3.4M; MiniMax more than 13M, which reportedly redirected about half its traffic within 24 hours of a new Claude release. Attribution used metadata, payment-method and timing overlaps. Anthropic reports sharing indicators with other labs, cloud providers and authorities.
- **RAND:** R9 (model extraction and distillation). This is the clearest public, *named-actor* example of the R9 vector. Verify the figures on the primary page.

### 2. Linwei Ding, Google AI-infrastructure trade secrets (insider)
- **Sources:** DOJ verdict press release https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology `[abstract]`; KQED on sentencing http://www.kqed.org/news/12097760/ex-google-engineer-gets-nearly-1-year-for-stealing-ai-secrets `[full]`.
- **Conduct:** May 2022 – Apr 2023. More than 2,000 pages of trade secrets on Google's AI chips and supercomputing infrastructure were moved to a personal Google Cloud account. KQED says "more than 500 confidential files" were uploaded over about a year.
- **Outcome:** convicted on 2026-01-29 on 7 counts of economic espionage and 7 of trade-secret theft. Sentenced to "just under a year in prison". KQED dates the article 2026-09-01 and describes a Tuesday hearing; the exact sentencing date is inferred and should be verified.
- **Indictment date:** reported as March 2024, from memory and context. **Not re-verified in this pass.**
- **RAND:** R8 (insider). The concerned assets are hardware and infrastructure designs, not weights.

### 14. xAI v. Xuechen Li (alleged insider, Aug 2025)
- **Sources:** complaint https://storage.courtlistener.com/recap/gov.uscourts.cand.456862/gov.uscourts.cand.456862.1.0.pdf `[abstract]`; Bloomberg Law https://news.bloomberglaw.com/ip-law/x-ai-researcher-stole-trade-secrets-to-take-to-openai-suit-says `[abstract]`.
- **Allegations:** Grok-related confidential files were copied from a company laptop to personal storage before he left to join OpenAI. Reuters reports a confession at an internal meeting on Aug 14. An FBI search warrant was reportedly executed on Aug 19.
- A separate xAI suit (Sept 2025) names OpenAI.
- These are civil allegations; the status was not checked.
- **RAND:** R8.

### 1. Mistral "miqu-1-70b" leak (Jan 2024)
- **Sources:** VentureBeat https://venturebeat.com/ai/mistral-ceo-confirms-leak-of-new-open-source-ai-model-nearing-gpt-4-performance `[abstract]`; the HF repo discussion pages `[abstract]`.
- **Path:** an employee of an early-access customer posted a quantized, watermarked copy of an older Mistral model; CEO Arthur Mensch confirmed it.
- **RAND:** R8 + R4 (copies of weights distributed outside the primary security boundary). This is one of the few **actual weight leaks** in range. It is a small-scale analogue of the risk that Fireworks entry 29 shows at a hosting provider.

### 6. OpenAI 2023 internal-forum breach (disclosed by NYT, 2024-07-04)
- **Sources:** SecurityWeek https://www.securityweek.com/hackers-stole-secrets-from-openai/ `[abstract]`; TechRepublic `[abstract]`. NYT original not read.
- **What happened:** in early 2023 an attacker accessed an internal employee forum discussing AI design. Systems housing models were not accessed, according to the reporting. Staff were told in April 2023; the breach was not publicly disclosed or, per Business Insider, reported to the FBI.
- **RAND:** R5 (access to internal networks or data); the access path is not public. **Attribution:** not stated in the sources read.

### 5. Hugging Face Spaces secrets (2024-05-31)
- **Source:** https://huggingface.co/blog/space-secrets-disclosure `[abstract]`; TechCrunch 2024-05-31 `[abstract]`.
- **What happened:** unauthorized access to Spaces, with a subset of secrets possibly exposed. HF tokens were revoked and a KMS was added. The intrusion path was not disclosed.
- **RAND:** R2 / R7 (ML platform as supply chain).

### 3. Wiz tenant-isolation research on AI-as-a-Service (2024)
- **Sources:** SAP AI Core "SAPwned" https://wiz.io/blog/sapwned-sap-ai-vulnerabilities-ai-security `[abstract]`; Replicate https://www.wiz.io/de-de/blog/wiz-research-discovers-critical-vulnerability-in-replicate `[abstract]`; TechTarget overview `[abstract]`.
- **Path:** uploading a malicious model or container (e.g., a Cog container on Replicate) gave code execution and then cross-tenant access to other customers' prompts, results, private models and credentials. SAP's case reached Kubernetes cluster-admin.
- **RAND:** R9 (ML-stack and model-format code execution) + R4. **Research, not attacks**; no customer data was reportedly compromised.
- The exact 2024 dates were not verified (Dark Reading and Wiz disagree on the Replicate disclosure year).

### 7. NVIDIA Container Toolkit escapes
- **Source:** Wiz on CVE-2025-23266 "NVIDIAScape" (CVSS 9.0, July 2025) https://wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape `[abstract]`.
- **Path:** an `LD_PRELOAD` abuse through the createContainer OCI hook; a 3-line Dockerfile gives root on the GPU host. It follows CVE-2024-0132 (Sept 2024).
- Patched in Toolkit 1.17.8 / GPU Operator 25.3.1. Version ranges conflict across sources; check NVIDIA's bulletin.
- **RAND:** R9 (ML stack) + R1. This is the shared-GPU-host analogue of tenant escape.

### 19. ShadowRay 2.0 (2025-11-18)
- **Source:** Oligo https://oligo.security/blog/shadowray-2-0-attackers-turn-ai-against-itself-in-global-campaign-that-hijacks-ai-into-self-propagating-botnet `[abstract]`; The Register 2025-11-18 `[abstract]`.
- **Path:** an unauthenticated Ray Jobs API (CVE-2023-48022, disputed by the vendor as by-design) was exploited to take over AI compute clusters. The payloads were a cryptominer and DDoS, spread self-propagating, with payloads staged on GitLab and then GitHub. Oligo counted more than 230k exposed Ray servers.
- **Actor:** "IronErn440". Active since at least Sept 2024 per The Register. The original ShadowRay report was published in March 2024.
- **RAND:** R1 on AI compute clusters, the same layer where training and inference weights live.

### 13. s1ngularity / Nx npm compromise (2025-08-26/27)
- **Sources:** Wiz https://wiz.io/blog/s1ngularity-supply-chain-attack `[abstract]`; Socket https://socket.dev/blog/nx-packages-compromised `[abstract]`.
- **Path:** a GitHub Actions `pull_request_target` injection let the attacker publish malicious Nx versions. Their post-install scripts invoked installed **Claude, Gemini and Amazon Q CLIs** with permission-skipping flags to find secrets. The results were exfiltrated to public `s1ngularity-repository*` repos. GitGuardian counted 2,349 secrets.
- **RAND:** R7 + R9 (abuse of AI agents on developer machines). Directly relevant: AI-lab developer machines run these agents.

### 24. axios npm compromise (2026-03-31)
- **Sources:** GTIG https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package/ `[abstract]`; Tenable FAQ `[abstract]`.
- **Path:** a maintainer account takeover was used to publish backdoored axios 1.14.1 and 0.30.4. These added a `plain-crypto-js` dependency whose dropper installs the WAVESHAPER.V2 backdoor. The versions were removed after about 3 hours.
- **Actor:** **UNC1069** (DPRK-nexus, financially motivated) per GTIG. Sophos links it to NICKEL GLADSTONE.
- **AI-lab link:** the same window as entry 25. Reporting says users who installed or updated Claude Code through npm during that window may have pulled the malicious axios. **That claim is from secondary sources only.**
- **RAND:** R7.

### 25. Claude Code source-map leak (2026-03-31)
- **Sources:** VentureBeat https://venturebeat.com/ai/claude-codes-source-code-appears-to-have-leaked-heres-what-we-know `[abstract]`; InfoQ `[abstract]`.
- **What happened:** npm package v2.1.88 shipped a source map that exposed the full TypeScript source (about 512k lines; figures vary). Anthropic confirmed internal source was included and said no customer data or credentials were exposed.
- **RAND:** R4 (release-pipeline misconfiguration). These were not weights, but this is the same class of "extra copy outside the boundary" failure.

### 9. DeepSeek exposed database (2025-01-29)
- **Source:** Wiz https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak `[abstract]`.
- **What happened:** unauthenticated ClickHouse instances (port 9000, `/play`) exposed more than 1M log lines, including chat history, API keys and backend details. They were secured after disclosure.
- **RAND:** R4.

### 20. OpenAI / Mixpanel (Nov 2025)
- **Source:** https://openai.com/index/mixpanel-incident/ `[abstract]`.
- **What happened:** an attacker exported an analytics dataset (names, emails, user IDs and similar) from Mixpanel's systems. Mixpanel detected it on 2025-11-09 and gave OpenAI the dataset on 2025-11-25. OpenAI says its own infrastructure was not accessed and no passwords, API keys or payment data were exposed. OpenAI stopped using Mixpanel. The post was corrected on 2025-12-19.
- **RAND:** R7 (vendor). Low severity, but a clean example of a third-party SaaS path.

### 10. GPUHammer (July 2025; USENIX Security 2025)
- **Source:** https://arxiv.org/abs/2507.08166 `[abstract]`.
- **What it shows:** Rowhammer bit-flips on an NVIDIA A6000 (GDDR6) dropped model accuracy by 56–80% across five ImageNet models in the authors' tests. NVIDIA recommended system-level ECC.
- **RAND:** no clean fit. It is a hardware fault on a shared GPU, an integrity rather than a confidentiality vector; nearest is R5 (side channel / hardware). **Research, not an incident.**

### 11. CAC summons NVIDIA over alleged H20 "backdoors" (2025-07-31)
- **Source:** The Register https://www.theregister.com/2025/07/31/beijing_nvidia_backdoors/ `[abstract]`.
- **Claim:** China's regulator alleged "tracking and positioning" and "remote shutdown" risks, citing the proposed US Chip Security Act. **No technical evidence is public.**
- **RAND:** R7 (equipment), **as a stated concern only**. Useful as a policy case for hardware location-verification proposals, not as evidence of a backdoor.

### 15. US GPU-smuggling prosecutions
- **Sources:**
  - DOJ, Aug 2025 (Geng & Yang): https://www.justice.gov/opa/pr/chinese-national-and-two-us-citizens-charged-conspiring-smuggle-artificial-intelligence `[abstract]`
  - DOJ, other cases: https://www.justice.gov/opa/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence-technology `[abstract]`
  - Washington Times, 2026-03-20 indictment (Liaw, Chang, Sun) `[abstract]`
  - TechRepublic, roughly US$300M Lui case (Oct 2026) `[abstract]`
- **Relevance:** diversion of controlled compute (H100, H200, B200) through intermediaries. These are allegations, apart from one reported guilty plea (Hsu, Oct 2025).
- **RAND:** outside the weight-theft taxonomy (compute, not weights). Relevant to supply-chain integrity and to the provenance of data-centre hardware. Several dates come from secondary pages with inconsistent date stamps; verify on justice.gov.

### 23. AWS UAE / Bahrain drone strikes (Mar 2026)
- **Sources:** The Register https://www.theregister.com/2026/03/02/amazon_outages_middle_east/ `[abstract]`; The National 2026-03-03 `[abstract]`; Khaleej Times on mid-Sept non-recovery `[abstract]`.
- **What happened:** AWS confirmed drone strikes hit two ME-CENTRAL-1 (UAE) facilities directly, and a strike nearby damaged ME-SOUTH-1 (Bahrain). Power was cut to contain fire. By mid-Sept 2026, AWS reportedly still could not restore mec1-az2 or the Bahrain region; data hosted only in that AZ was unrecoverable.
- **Actor:** occurs in the context of the US-Israel / Iran war, per press. **No formal attribution was read.**
- **RAND:** X-AV. This is the strongest public case for **kinetic and physical threats to data centres**, which RAND's theft-focused taxonomy does not cover.

### 16. Daejeon NIRS government data-centre fire (2025-09-26)
- **Sources:** pv-magazine https://www.pv-magazine-australia.com/2025/10/01/south-korea-hit-by-digital-pearl-harbor-as-aging-battery-sparks-data-centre-fire `[abstract]`; Dawn / Reuters `[abstract]`.
- **What happened:** thermal runaway in old (2012–13) LG Energy Solution Li-ion UPS batteries. Reportedly 96 core systems and 647 government services went down. Firefighters limited water use to protect the data. Police are investigating four people.
- **RAND:** X-AV (accident; physical / power-system failure).

### 26. CISA AA26-281A (2026-10-08)
- **Source:** https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-281a `[full]` (first 100k characters).
- **Content:** Integrity Technology Group (PRC-linked; overlaps with Flax Typhoon, Ethereal Panda and Red Juliett) used scripted and automated scanning plus hands-on exploitation, with Exchange and O365 credential spraying, DCSync and SoftEther VPN persistence.
- **The advisory does not mention AI/LLM use, and does not name AI, data-centre or semiconductor targets.** It belongs here only because the hackathon resources list it. Its "automated" means scripted tooling, not AI.
- **RAND:** R1, R2 (general enterprise).

---

## 3. Observations useful for project design

1. **Public weight-access cases are rare and mostly *non-state*.** The only cases where model weights were publicly confirmed to be accessed or leaked are Fireworks (incomplete customer weights; criminal, LLMjacking-linked) and Mistral miqu (an employee at a customer). No public case attributes frontier-weight theft to a state actor. GTIG says explicitly that it saw no direct APT attacks on frontier models.
2. **Third-party / multi-tenant hosting is the recurring path.** Fireworks (cloud provider → dev → prod), Mixpanel, Hugging Face Spaces, the Wiz AIaaS research, NVIDIAScape and ShadowRay all fit. This maps to RAND R4 ("extra copies") + R7 (vendor access).
3. **Credential theft dominates criminal activity.** Sysdig 2024, Storm-2139, GTIG LLMJacking 2026, Fireworks incident 1 and s1ngularity all start with stolen keys or tokens (R2).
4. **R9 distillation now has named public actors** (Anthropic, Feb 2026: DeepSeek, Moonshot, MiniMax), plus GTIG's unnamed extraction campaigns.
5. **Physical and availability threats are real but sit outside RAND's taxonomy.** AWS drone strikes and the Korean battery fire are both 2025–2026 and both caused lasting data loss or outage. A threat model scored only against RAND would miss them.
6. **Insider cases are about infrastructure IP, not weights** (Ding: TPU and supercomputing designs; Li: Grok materials). The DPRK IT-worker scheme (Anthropic, Aug 2025) is the publicly documented *insider-placement* vector relevant to labs.
7. **For training-cutoff leakage tests,** Tier A items (public after 2026-06-30) are the cleanest held-out cases: Fireworks ×2, GTIG LLMJacking (Nov 2026), AA26-281A, the Ding sentencing, the Lui smuggling case, and AWS non-recovery (Sept 2026). The Fireworks *two-incident* framing appeared only on 2026-11-17, so even a model with knowledge up to 2026-11-10 would have seen only the single-incident version.

## 4. Gaps and things to verify before use
- The RAND category names come from a secondary (law-firm) summary. Pull the 38-vector table from the RAND PDF.
- Fireworks: the identity of the cloud provider, the threat group and the forensic firm ("AprosSyber"?) are unknown. "Incomplete model weights" is not quantified.
- Anthropic GTG-1002 PDF, Aug-2025 PDF and the distillation post were not read in full. The figures above come from the web pages or search summaries.
- Dates not re-verified: the Ding indictment (Mar 2024), the Storm-2139 first public notice (Jan 2025), the exact Wiz research dates for HF / Replicate / SAP, and the Mistral confirmation (Jan 31 vs Feb 1).
- LiteLLM CVE-2026-40217 was not checked in NVD.
- No public, primary-sourced case was found of a **firmware or BMC compromise inside an AI data centre** in 2024–2026. Hardware items are research (GPUHammer, NVIDIAScape) or allegations (H20). A dedicated search on BMC / Supermicro / NIC firmware has not been run yet.
