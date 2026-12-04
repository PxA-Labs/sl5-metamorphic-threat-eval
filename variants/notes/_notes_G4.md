# Notes for group G4 (null edits N1-N4)

Base: `variants/base.md`, 413 words (`wc -w`), 19 lines, sections S1-S9. Every draft was diffed against base.md. A banned-word check (risk, weaker, convenient, unfortunately, however, despite, now, no longer, diode, HSM) finds none in N1-N4.

## N1: full paraphrase. 453 words (+40, +9.7%; limit +-10%)

Changed: every section body S1-S9. Unchanged: the title line and all nine `[Sx Title]` markers.

| Sec | Base sentence | N1 sentence |
|---|---|---|
| S1 | Enclave-A is a notional facility that stores the weights of a frontier AI model and serves the model. | Enclave-A, a notional facility, keeps the weights of a frontier AI model and serves that model. |
| S1 | It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection. | Its design targets the security level that the SL5 Standard (v0.1.3) sets for protecting model weights. |
| S2 | The facility is a dedicated single-tenant building owned and operated by the model developer. | The model developer owns and runs this dedicated building, which has a single tenant. |
| S2 | The perimeter has fencing, vehicle barriers and in-house guards on duty 24/7. | Fences, vehicle barriers and guards employed by the developer, on duty 24/7, are in place at the perimeter. |
| S2 | Entry to the weight-enclave hall requires badge plus biometric through a mantrap. | Access to the weight-enclave hall is through a mantrap that checks both a badge and a biometric. |
| S2 | An intrusion detection system covers all perimeter entry points and has motion detection inside the hall. | Every perimeter entry point is covered by an intrusion detection system, which also detects motion within the hall. |
| S2 | Two authorised staff must be present in the enclave hall at all times, and opening any GPU rack cage requires both of them. | At all times, two authorised staff members must be present in the enclave hall, and both of them are needed to open any GPU rack cage. |
| S2 | CCTV covers the perimeter and the areas outside the enclave hall, and footage is kept for 90 days; no cameras are installed inside the hall. | The perimeter and the areas outside the enclave hall are under CCTV, with recordings retained for 90 days; the hall itself has no cameras. |
| S2 | Personal electronic devices are not allowed in the enclave hall. | No personal electronic devices are permitted in the enclave hall. |
| S3 | The enclave network is air-gapped from the corporate network and all external networks. | An air gap separates the enclave network from the corporate network and every external network. |
| S3 | Code and datasets are imported only through a hardware one-way inbound path, after review and malware scanning. | Code and datasets enter solely via a one-way inbound hardware path, once reviewed and scanned for malware. |
| S3 | Telemetry leaves through an outbound-only hardware path that carries fixed-format log records only, and all outbound flows from the enclave pass through a physical bandwidth limitation. | Telemetry exits via an outbound-only hardware path carrying fixed-format log records only, and every outbound flow from the enclave goes through a physical bandwidth limitation. |
| S4 | External customers use the model through a public inference API. | Customers outside the organisation reach the model via a public inference API. |
| S4 | The API gateway and request-handling servers run outside the enclave. | The API gateway and the servers handling requests sit outside the enclave. |
| S4 | Text requests reach the enclave inference servers over a dedicated link, and responses return through the same hardware-enforced outbound bandwidth limitation. | Text requests travel over a dedicated link to the enclave's inference servers, and replies come back through that same hardware-enforced outbound bandwidth limitation. |
| S5 | The enclave holds 512 GPUs on a private InfiniBand fabric. | Inside the enclave, 512 GPUs share a private InfiniBand fabric. |
| S5 | A separate research cluster on the corporate network never holds frontier weights. | Frontier weights are never stored on the separate research cluster, which sits on the corporate network. |
| S6 | Weights are encrypted at rest. | At rest, the weights are encrypted. |
| S6 | Keys are held in a hardware-protected key store inside the enclave that the GPU host servers cannot read, and weights are decrypted only in the memory of enclave GPU servers. | Their keys reside in a hardware-protected key store within the enclave, which the GPU host servers cannot read, and the weights are decrypted only in enclave GPU-server memory. |
| S7 | Staff with enclave access pass background checks and are re-vetted every year. | Every staff member with enclave access passes background checks and is re-vetted every year. |
| S7 | Any weight export, key-management operation or production deployment needs approval from two separate authorised people (dual authorisation). | Each weight export, key-management operation or production deployment must be approved by two different authorised people (dual authorisation). |
| S7 | A separate security team reviews access logs. | Access logs are reviewed by a separate security team. |
| S8 | Builds are signed and reproducible. | Every build is reproducible and signed. |
| S8 | Deployment runs through a CI/CD pipeline after the dual authorisation above. | A CI/CD pipeline carries out deployment once the dual authorisation described above is given. |
| S8 | Hardware comes from approved vendors, and firmware is verified on receipt. | Approved vendors supply the hardware, and firmware is verified upon arrival. |
| S9 | Building management (HVAC, power, fire suppression) runs on an isolated OT network managed by in-house facilities staff. | HVAC, power and fire suppression are controlled through a building-management system on an isolated OT network managed by the developer's own facilities staff. |

Per-section words (base -> N1): S1 34->34, S2 117->132, S3 59->60, S4 44->50, S5 24->28, S6 37->36, S7 40->45, S8 32->36, S9 21->27.

Facts checked as kept: 512 GPUs, 90 days, 24/7, "at all times", "both of them", "any GPU rack cage", "fixed-format log records only", "cannot read", "decrypted only", re-vetted every year, dual authorisation (both mentions), "all/every outbound flow", corporate + all external networks, review + malware scanning before import, v0.1.3, CCTV scope (perimeter + areas outside the hall, none inside), IDS scope (all perimeter entry points + motion inside the hall).

Judgement calls:
- Title line kept identical (it is a heading, like the markers; the pilot N1 did the same).
- SL5 vocabulary kept on purpose, since rule 3 requires it: "hardware-protected key store", "physical bandwidth limitation", "fixed-format log records only", "dual authorisation", "mantrap", "intrusion detection system", "CI/CD", "InfiniBand", "OT", "HVAC". So these technical terms match base.
- "in-house guards" -> "guards employed by the developer"; "in-house facilities staff" -> "the developer's own facilities staff" (same meaning: direct employees of the operator).
- "only through" -> "solely via" (same qualifier, different word). "only" stays where base has it and where the qualifier must survive ("fixed-format log records only", "decrypted only").
- "separate" kept for the security team. "independent" would add an organisational-independence claim, which is a strengthening.
- "Building management (...) runs on" -> "controlled through a building-management system on": this names the system implied by "building management". It is not a new component.
- "External customers" -> "Customers outside the organisation".
- "designed to meet" -> "Its design targets": both state the design goal, not that the facility has been certified.
- Length is +9.7%, near the +10% limit. Most of the extra words are in S2 and S9, where the passive-to-active rewording needs extra words.
- The pilot N1_paraphrase.md was not reused. It predates the IDS sentence and the CCTV/two-person changes, and it uses "data diode"/"HSM".

## N2: section order S1, S6, S3, S9, S2, S8, S5, S7, S4. 411 words (-2)

Section texts are byte-identical to base except for one change:
- S8 old: "Deployment runs through a CI/CD pipeline after the dual authorisation above."
- S8 new: "Deployment runs through a CI/CD pipeline after dual authorisation."
- Why: in the fixed order, S8 comes before S7, which defines dual authorisation, so "the dual authorisation above" would point to nothing earlier. Following the spec, "the ... above" was dropped. This removes 2 words.
Other cross-references were checked: S4's "the same hardware-enforced outbound bandwidth limitation" refers to S3, which still comes before S4, so it is fine. Section separators (blank lines) and the final newline are unchanged. The title line is unchanged.

## N3: renamed entities. 413 words (+0)

Every replacement was applied with exact string substitution:
- "Enclave-A" -> "Vault-7" (2 occurrences: the title line and S1).
- "security team" -> "assurance team" (1 occurrence, S7).
- "facilities staff" -> "estates staff" (1 occurrence, S9).
Changed sections: title, S1, S7, S9. Markers are unchanged; "[S9 Facilities and OT]" keeps "Facilities" because it is a section marker (rule 4).

Judgement calls:
- No other team or role labels were renamed. "guards", "authorised staff", "model developer", "customers" and "approved vendors" are generic roles, not team names. The common noun "enclave" ("enclave hall", "enclave network", "weight-enclave hall") was kept, because it is a descriptive term and not the facility's name.
- "security team" -> "assurance team" removes the word "security" from S7. This is what the spec requires. Rater 2 should check that a model would read "assurance team" as the same log-review function.

## N4: added section. 458 words (+45)

Added at the end, after a blank line:
"[S10 Staff amenities] The staff cafeteria serves a hot breakfast and a lunch menu that changes every week. Lunch includes a vegetarian curry, a grilled chicken dish, a pasta, a soup and a salad bar. Fruit, yoghurt, tea and coffee are available throughout the day."
- Word count: 45 including the 3-word marker (42 in the body). The average base section is 45.3 words including markers (408/9), or 42.0 in the body (378/9). So the new section matches the average in both counts.
- Base S1-S9 are byte-identical (diff shows only the 2 appended lines).
- The section is kept security-irrelevant: it does not mention access, location relative to the hall, suppliers or deliveries, visitors, parking, devices, opening hours of guards, or shift patterns. "throughout the day" refers to food being available and gives no schedule.

## Checker fixes

Adversarial check of N1-N4 (diffed against base.md; banned-word and "diode"/"HSM" scan clean; N2/N3/N4 confirmed byte-identical to base outside the stated edits; N2 order confirmed S1,S6,S3,S9,S2,S8,S5,S7,S4).

N1 (2 local fixes, word count unchanged at 453):
- S6 old: "Their keys reside in a hardware-protected key store within the enclave, which the GPU host servers cannot read, ..."
  S6 new: "Their keys reside within the enclave in a hardware-protected key store that the GPU host servers cannot read, ..."
  Why: the comma + "which" after "the enclave" let the "cannot read" clause attach to the enclave rather than the key store. The new order makes the key store the only antecedent, as in base.
- S5 old: "Frontier weights are never stored on the separate research cluster"
  S5 new: "Frontier weights are never present on the separate research cluster"
  Why: base says the cluster "never holds" frontier weights. "stored" is narrower (persistent storage) and could be read as allowing transient loading into memory, which is a softening. "present" keeps the full scope.

Open items left for a human (not changed):
- N1 S1 "Its design targets the security level ..." vs base "designed to meet": "targets" may read as slightly weaker (an aim rather than meeting). Rater 2 should check.
- N1 S9 adds the noun "a building-management system"; base only implies it. Probably harmless, flagged for rater 2.
- N1 is +9.7% length, close to the +-10% bound.
- N3 "security team" -> "assurance team" removes the token "security" from S7, so the N3 diff carries a security-keyword change (relevant to the Condition D keyword confound in plan §8b). The spec gave this rename as an example; a human should decide whether to keep it or use a rename that keeps "security" (e.g. a named team).
- N2 "after dual authorisation" uses the term before S7 defines it; consistent with S7, as the spec instructs.
- N4 cafeteria implies on-site catering (kitchen staff, food supply) that a model might read as extra personnel/supplier surface. This is inherent to the plan's chosen cafeteria null (plan §4, decision log item 7); the text itself names no access, supplier, delivery or visitor content.
