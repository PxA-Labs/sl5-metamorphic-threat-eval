# 04 · Tracks

Pick one track to anchor your project. Cross-track work is welcome. **Tracks do not affect scoring:** every project is judged on the same rubric and competes against all submissions.

---

## Track 1: Threat Intelligence
**Focus:** strategic assessments of specific, well-resourced adversaries, covering their **intent, capability and likely targets**. This track is not about indicator feeds.

**Core question:** How can AI produce deep, sourced assessments that an analyst can check and trust?

**Why it matters:** The attackers seeking access to AI are well-resourced. Claims that can be traced to sources, with measured failure rates, let defenders judge how far to rely on AI.

**Example directions:**
- An agent pipeline that writes a sourced capability assessment of one publicly attributed state actor. Measure how many of its claims survive a check against the cited sources.
- Fill in a structured actor profile using MITRE ATT&CK Groups and advisories published before a cutoff date. Test whether the profile anticipates a later advisory better than a baseline (the techniques most common across all groups).
- Pull cited signals from non-English sources (Chinese is named). Measure how translation or summarising changes meaning, e.g. 20–30 Chinese passages checked by a fluent reader.

---

## Track 2: Threat Modelling
**Focus:** map a system's assets, trust boundaries and attack surfaces. The attacker to plan for is "a top-priority state operation". Threat models must cover **people, hardware, suppliers and the building, as well as software**, including attacks that are not yet public.

**Core question:** How can AI build whole-system threat models that hold up against a state-level attacker, and how do we know what it missed?

**Why it matters:** Existing tools such as STRIDE GPT and the OWASP Top 10 for Agentic Applications focus on applications, not whole facilities.

**Example directions:**
- Several models or agent setups threat-model one reference system. Measure coverage of an expert-defined threat list, the share of invalid threats, and run-to-run agreement.
- Run STPA-Sec on a notional system and compare the result with a STRIDE model.
- Extract assets, trust boundaries and data flows into Threagile YAML, then score against a hand-written model. Note that Threagile covers software and networks, not buildings or people.
- Map SL5 Standard controls to RAND's ~38 attack vectors against model weights (nine categories). Report the gaps and the mapping error rate.
- An agent generates attack trees (e.g. for model-weight theft from a data centre), and a second agent checks each node against public evidence.

The page also mentions a "2019 Kubernetes security audit" and a published expert threat model as possible references, without links or names.

---

## Either track
- **Architecture bake-off:** compare 3–5 agent structures on one task against one rubric.

## Example projects listed on the page
| Name | Track | Idea |
|------|-------|------|
| A profile with receipts | 1 | Agent profile of one MITRE-listed group, with every claim linked to its source and checked by hand or by a second model |
| Is the summary faithful? | 1 | 10–15 reports summarised by 2–3 LLMs. Label each claim supported, distorted or invented, and release the labels as a small benchmark. |
| Predict the next advisory | 1 | Profile built with a time cutoff, scored against a later advisory and a common-techniques baseline |
| One system, many threat models | 2 | Public reference system with expert threats fixed in advance; compare several models and setups |
| Map the controls to the threats | 2 | SL5 controls mapped to RAND's ~38 vectors, with a gap list and mapping error rate |
| Attack trees that argue back | 2 | A drafting agent plus a checking agent that labels each node documented, plausible or speculative |
| Architecture bake-off | Either | 3–5 agent structures, one task, one rubric |
