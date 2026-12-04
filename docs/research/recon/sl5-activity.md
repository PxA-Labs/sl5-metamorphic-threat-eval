# SL5 (Security Level 5): organisation, activity, and what they likely want from the hackathon

Researched 2026-11-27. All sources accessed 2026-11-27. Tags: `[full]` means the page was read in full through WebFetch (which returns a model summary of the page, so wording is paraphrased unless quoted). `[abstract]` means only an abstract, snippet or secondary summary was read. The tool that found each item is given in parentheses.

---

## 1. Who SL5 is

- **Legal form and mission.** SL5 is a registered 501(c)(3) nonprofit. Its name comes from the top level in RAND's *Securing AI Model Weights* (2024). Its stated aim is to "create the optionality for frontier AI labs to reach SL5 in the coming years", with SL5 able to be activated within **3–6 months** of a lab choosing to. It works across five security domains: machine, network, physical, supply chain and personnel. It claims 50+ participants, including lab decision-makers, national-security leaders, data-centre operators, chip providers and researchers. https://sl5.org `[full]` (websearch/WebFetch)
- **Origin.** SL5 started as the IST (Institute for Security and Technology) "Security Level 5 Task Force". `securityandtechnology.org/sl5/` now returns a 301 redirect to `sl5.org`, which suggests the task force spun out as SL5. A talk deck reviewed by SL5 includes the note "formerly the SL5 Task Force" (see §5). https://securityandtechnology.org/sl5/ (redirect observed directly) (WebFetch)
- **Team listed on sl5.org/about.** Lisa Thiergart (CEO), Guy (Member of Technical Staff; no surname given), Luke Sallmen (Chief of Staff), Luis Cosio (MTS), Roxy Reisch (Operations Generalist), Jack Wittmayer (MTS). The page names **no partners or funders**. Its theory of change runs from "Convene a multistakeholder working group" to "Prototype technical solutions". https://sl5.org/about `[full]` (websearch)
- **Background (public professional work only).** According to the MATS page, Thiergart was previously a senior director at IST and a research lead at MIRI, where she founded the technical governance team. Guy leads the SL5 datacenter project and agent-security research, and has a background in HPC hardware and embedded vulnerability research. Cosio works on frontier AI security, AI control and monitoring. https://www.matsprogram.org/stream/thiergart `[full]` (websearch)
- **Hackathon link.** **Luis Cosio (SL5 MTS) is on the hackathon judge list** (#4 in `docs/hackathon/11-judges.md`, described as "Frontier AI and high-security systems; multiple Apart hackathon wins"). The local doc does not state his SL5 affiliation; it comes from the SL5 about page and the MATS page above. The hackathon is co-organised by Apart and SL5 (`docs/hackathon/01-overview.md`).
- **Other authors of the standard.** The arXiv preprint lists Lisa Thiergart, Yoav Tzfati, Peter Wagstaff, Guy, Luis Cosio and Philip Reiner. Reiner is IST's CEO; some secondary sources call him co-lead of the task force, which I have not verified from a primary source. https://arxiv.org/abs/2605.08449 `[abstract]` (websearch)
- **Contributors.** The v0.1 release post says there were "over 100 technical contributors spanning AI labs, security researchers, and government" but names no organisations. https://sl5taskforce.substack.com/p/releasing-the-sl5-standard-v01 `[full]` (WebFetch)

## 2. Projects

| Project | What it is | Status | Stated open problems | Source |
|---|---|---|---|---|
| **SL5 Standard** | An overlay on NIST SP 800-53 Rev. 5, plus SP 800-161 for supply chain and ICD/ICS 705 for facilities. v0.1 is subtitled "Long lead times". **60 controls in 12 families**, built from about 20% new AI-datacenter controls. It targets SL5 being achievable by **2028/2029**. | Published Mar 2026; latest release **0.1.3 (13 Nov 2026)** | See §3 | https://standard.sl5.org/ `[full]`; https://arxiv.org/abs/2605.08449 `[abstract]` |
| **Sensitivity Levels Framework (SenL)** | Personnel vetting in five tiers, SenL-1 (baseline) to SenL-5 (TS/SCI-like), built on continuous evaluation across "seven domains" (not named publicly). Threats: insiders, foreign intelligence, commercial espionage. | **Preview, access on request** | Only "help us shape it". The legal brief and cost/ROI material are listed but not public. | https://sl5.org/projects/sensitivity-levels-framework `[full]` |
| **AI705** | "Control cards" that adapt ICD 705, ICS 705, the IC Tech Spec, CNSSI 7003 and SCIF checklists to AI facilities. Each card rates its effect on four losses: **L-1** weights out of control, **L-2** insight out of control, **L-3** undetected corruption (training runs, automated AI R&D, safety-test results), **L-4** loss of control. Each source row is sorted into one of three lanes: **publish / review / measure**. | Preview, invitation only | **Pass criteria that no doctrine sets**, e.g. how much a wall must attenuate and how fast a response force must arrive. Also: liquid-cooling boundaries, conducted emissions from MW GPU busways, optical-tap detection thresholds on fibre, and breach times against modern tools. | https://sl5.org/projects/ai705 `[full]`; https://sl5taskforce.substack.com/p/ai705-applying-governments-scif-guidance (24 Jul 2026) `[full]` |
| **Project MoAT** (Mock Airgap Training) | An exploratory 1–2 MW liquid-cooled mock SL5 datacenter. It starts as a security-first **digital twin** with four parts: floor and racks; power and cooling; a **compliance hub** that rolls design-rule verdicts up to SL5 controls, trust zones and **exfiltration paths**; and supply chain (vendors, country of origin, risk scoring). It later becomes a test range. | Preview, invite only, NDA-like confidentiality | None listed. Seeks host operators and prototyping partners. | https://sl5.org/projects/project-moat `[full]` |
| **Fortress28** | A build-ready basis of design and bill of materials for a ~1 GW SL5 datacenter, including a red-team process. | In development, hiring | Scaling controls (TEMPEST "does not scale well"), missing components, cost, build time, what can be retrofitted, and "where industry is least likely to get it right by default". | https://sl5.org/projects/fortress28 `[full]` |
| **ResearchBench** | Measures the productivity cost of SL5 compared with SL3 and SL4. | In development | Forecasting 2027–28 research workflows, AI uplift, metrics that stay valid across security levels, and experiments to run in MoAT. | https://sl5.org/projects/researchbench `[full]` |
| Other | IL6 Control Catalog and Secure Speech-to-Text are listed as tools with no description. "Novel Recommendations for SL5" is marked superseded. | — | — | https://sl5.org `[full]` |

## 3. Stated research priorities and open questions (primary sources)

From **standard.sl5.org/open-questions** `[full]` (WebFetch):
1. **Personnel vetting.** "Whether private-sector vetting is sufficient for SL5", or whether a government pathway is needed.
2. **Adversarial detection.** "Whether robust detection of adversarial content is achievable against sophisticated adversaries", meaning poisoning and prompt injection entering via data and model I/O.
3. **Inter-enclave network security.** Whether long-haul links can be secured against nation-states. If they cannot, distributed training is constrained.
4. **Appendix A**:
   - availability of SL5-grade accelerators
   - workload-integrity attestation
   - which post-quantum algorithms to choose
   - TEMPEST zone classification for Red Zones
   - isolation of **shared power, cooling and fire suppression** between Red Zones
   - how much physical isolation weight enclaves need (rack, room or building)
   - whether ICD 705 **self-certification** gives meaningful assurance
   - **bandwidth thresholds for exfiltration prevention**
   - fail-closed encryptor redundancy
   - screening equivalency for non-US staff
   - legality of monitoring under CPRA, ICRAA and BIPA
   - testing and certification of adversarial-content detectors

From the **threat model** (https://standard.sl5.org/threat-model `[full]`):
- Attacker classes:
  - nation-state operations (~1,000 skilled staff, budgets up to $1B, multi-year)
  - **misaligned or compromised AI models as insiders**
- Vectors: insider, supply chain, physical, network, side channel, adversarial inputs.
- Explicit gap: "this revision does not include mitigations specific to misaligned AI."
- The primary use case is a lab approaching **fully automated AI R&D**.

From the **v0.1 release post** `[full]`: it calls for "significantly greater investment in adversarial robustness research". Feedback is collected through a widget on each control page.

**MATS Winter 2027 stream** (Thiergart, Cosio, Guy) lists these focus areas: data-centre physical security testing, air-gap implementation and productivity, supply-chain research, AI-specific vulnerabilities, verification and attestation, custom hardware, **red-teaming frameworks and standards at SL5**, the next standard iteration (with NIST and labs), and cost-optimised security. https://www.matsprogram.org/stream/thiergart `[full]`

## 4. Last 30 days (27 Oct – 27 Nov 2026)

- **13 Nov 2026: Standard release 0.1.3.** Personnel controls change from fixed SenL tiers to **access-based position designation**: whoever can reach covered weights *or their keys* gets the most sensitive designation. Labs now choose one of two vetting paths: a government partnership or SenL. Several controls change: PS-2, PS-3 (fixed rescreen intervals removed), PS-6, PM-12, SA-21, **PE-2(3)** (the top designation now applies "wherever weights or keys are reachable", replacing the old rule that it applied to all Red Zone access), and AC-3(2) (dual authorisation for weight operations). https://standard.sl5.org/changelog `[full]` (WebFetch)
  - *Implication:* compliance now depends on knowing **who can reach weights and keys**. That is a reachability or access-graph question, and it fits the threat-modelling track well.
- **About 10 Nov 2026: Thiergart interview with The Information.** Secondary coverage reports that she said more spies inside AI labs are likely, or already present; the headline wording differs between outlets. The piece was framed around "the OpenAI case". **Not verified.** The Information is paywalled, fourweekmba returned 403 and tech-insider returned 410. Treat the details, including what "the OpenAI case" refers to, as unconfirmed. https://fourweekmba.com/ai-after-openai-case-sl5-ceo-says-more-ai-lab-spies-are-likely/ `[abstract]`; https://tech-insider.org/lisa-thiergart-spies-inside-ai-companies-sl5-2028-2026/ `[abstract]` (websearch)
- **18–19 Nov 2026: talk deck revised after SL5 review.** This is a public GitHub repo (`nitzpo/sl5-talk`, PR #4) for a talk with SL5 review notes. It adds the line: *"You can't make an arbitrary system SL5. You can make a narrow, purpose-built AI data center SL5."* It also includes an audience poll on percentages (`<10% · 10–30% · 30–50% · >50%`, "expect >30%"); I could not tell from the PR what the percentage measures. A slide shows an air-gap bypass via USB and a "new network router" as a "side door". This is a third-party source of uncertain status; I could not confirm it is the hackathon keynote. https://github.com/nitzpo/sl5-talk/pull/4 `[full]` (last30days → gh)
- **last30days, other results.** For "SL5 Security Level 5 AI security" it returned only the GitHub item above; Reddit and web were throttled. For "frontier AI data center security" it returned HN stories that mention SL5 nowhere; two are loosely relevant:
  - "Chinese frontier AI models carry the fingerprint of export-controlled GPUs" (12 Nov, 458 pts). It is contested in the comments as not peer-reviewed. https://unemploymentlabs.com/checkpoint-forensics `[abstract]`
  - A CSA note on China's MOFCOM Announcement No. 48 on frontier AI export controls (2 Nov). https://labs.cloudsecurityalliance.org/research/csa-research-note-china-ai-export-controls-announcement-48-2/ `[abstract]`

  **Neither was read or verified.** Coverage was thin, and the tool itself warns that "a failed source is not evidence of no discussion".
- **Substack.** It has only two posts: the v0.1 release (10 Mar 2026; authors Security Level 5, Luis Cosio, Guy, Yoav Tzfati, Lisa Thiergart) and AI705 (24 Jul 2026). Nothing appeared in the last 30 days. https://sl5taskforce.substack.com/archive `[full]`
- **Project MoAT DEF CON talk.** One search snippet claimed a DEF CON talk about MoAT; a direct search found nothing. **Unverified. Do not cite it.**

## 5. What would SL5 most want out of this hackathon? (inference, labelled as such)

This section is my reasoning from §2–4, not a stated SL5 position.

1. **Results on their open questions, not generic AI security.** Their pages list specific unknowns. Work on these gets more attention than work on threat categories they have already covered:
   - boundary-crossing systems: power, liquid cooling, fire suppression, fibre
   - exfiltration bandwidth thresholds
   - ICD 705 self-certification
   - private-sector vetting
   - adversarial-content detection
   - misaligned AI as an insider
2. **Whole-facility coverage.** Their threat model and AI705's four losses (L-1 to L-4) include integrity: sabotage of training runs and safety tests, and loss of control. Most LLM threat-modelling work covers only confidentiality of software. A project scored against **L-1 to L-4 and the five domains** would speak their language.
3. **Checkable artefacts that slot into their pipeline.** MoAT's compliance hub rolls **design-rule verdicts up to controls** and tracks exfiltration paths. AI705 sorts rows into publish / review / measure lanes. Outputs in these shapes could plausibly be reused, such as a machine-checkable rule set, a list of exfiltration paths, or a coverage matrix. The hackathon overview's "each step can be checked mechanically" points the same way.
4. **Tracking their latest change (0.1.3).** Designation now follows who can reach weights or keys. A tool that builds a **reachability graph of people, roles, systems and keys from a public reference architecture** would be current to the week. It could flag positions that need the top designation, and paths that bypass dual authorisation under AC-3(2). Almost nobody else will have read the 13 Nov changelog.
5. **Red-teaming method for SL5.** This is a stated MATS focus area and a Fortress28 output. One option is a method that produces attack trees against the standard and labels controls as missing, untestable, or lacking pass criteria. That would build on the "attack trees that argue back" example from `docs/hackathon/04-tracks.md` without copying it.
6. **Measurement agendas where the data cannot be public.** AI705's measure lane and MoAT are not yet public. A hackathon team cannot measure attenuation. It *can* systematically extract from public literature which AI705-style pass criteria have published evidence and which are unbounded, producing a prioritised measurement agenda. This is a defensive methodology contribution.

**Caution on the example project "SL5 controls → RAND 38 vectors".** It is on the tracks page, so many teams will attempt it. It is also partly done already: RAND's vectors underpin the SL5 threat model. It counts as a baseline, not as novel work.

## 6. Open problems suited to a 30-hour public-data project

| # | Problem | Why SL5 cares | Public data available | Novelty risk |
|---|---|---|---|---|
| A | LLM threat models of **boundary-crossing infrastructure** (power, liquid cooling, fire suppression, fibre) for an AI weight enclave, scored against a hand-built reference list taken from AI705 and the Appendix A open questions | Named gap in AI705 and the standard | AI705 Substack post, the standard, ICD 705 / IC Tech Spec (public), TEMPEST literature | Low; no prior LLM work on this found so far (not exhaustively checked) |
| B | A **weights/keys reachability graph** for 0.1.3 position designation and AC-3(2) checks, on a notional architecture | Changed 13 Nov 2026 | Standard controls; notional org/system model | Low |
| C | Coverage of the **L-3 integrity and L-4 loss-of-control** losses, including misaligned AI as insider: do LLM threat modellers miss them? | Stated gap in the threat model | Threat model, AI705 loss definitions | Low–medium |
| D | **Pass-criteria evidence map.** For each AI705 / SL5 control that needs a number, find public evidence and grade how well it bounds the value | AI705 measure lane | Public standards and papers | Medium; needs careful sourcing |
| E | **Insider-case corpus vs SL5 personnel controls (PS/PM-12)**, built from public, already-adjudicated cases | Vetting is open question #1; CEO's November remarks | DOJ press releases and indictments (verify each case) | Medium; must stay within publicly attributed cases |
| F | SL5 controls → RAND vectors mapping, with error rate | Listed example | Both public | **High**; use only as a baseline |

## 7. Uncertainties and things not verified

- The relationship between IST and SL5 is inferred from the redirect and the "formerly" note. There is no primary announcement of the spin-out.
- The Information interview: date, exact quotes and the "OpenAI case" are all unverified.
- The SenL "seven domains", SenL legal and ROI material, AI705 card contents and MoAT twin details sit behind access requests and are not public. Do not claim knowledge of them.
- The project pages give no dates. The arXiv version (May 2026, 10 control families) differs from the site (60 controls in 12 families after 0.1.2), so cite the site version and date.
- I did not read the full standard control pages, and found no partners or funders named publicly.
