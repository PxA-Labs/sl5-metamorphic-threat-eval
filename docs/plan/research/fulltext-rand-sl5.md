# Ground-truth checks: RAND Table 5.1, SL5 0.1.3 text, NVIDIA CC exclusions

Written 2026-11-27. Research only: no code, no model calls. All sources accessed 2026-11-27.

**How the text was obtained.** WebFetch could download all three documents but could not decode the PDFs. I extracted the text locally (EPUB unzip, plus macOS PDFKit for the PDFs) and keyword-searched the full text. "pdf pN" means the PDF page index; "printed p." means the page number printed on the page.

- RAND RR-A2849-1: PDF https://www.rand.org/content/dam/rand/pubs/research_reports/RRA2800/RRA2849-1/RAND_RRA2849-1.pdf and EPUB (same path, `.epub`) [full, Table 5.1 read; webfetch]. curl was not needed; WebFetch on rand.org was not blocked. A mirror exists at accuknox.com (websearch) but I did not use it.
- SL5 Standard: https://standard.sl5.org/SL5-Standard.pdf, 72 pages, "Version 0.1, March 2026 (updated November 13, 2026)", changelog "Release 0.1.3 — November 13, 2026" [full text extracted and keyword-searched; webfetch]. Also https://standard.sl5.org/security-architecture [summary only; webfetch].
- NVIDIA "Trust and Threat Model", Confidential Virtual Machines v1.0.0: https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model [full; webfetch + curl of the HTML for exact wording].

---

## 1. RAND Table 5.1 vs `field-agendas.md` §2.2

**Verified.** The table is TABLE 5.1 "Summary of Attack Vectors" on **printed p. 12 (pdf p22)**. It has **9 categories and 38 vectors (4+4+4+3+5+3+7+3+5)**.

- All 9 category names match exactly.
- The vector order matches. The R-IDs the plan uses (R5.3 = prompt-triggered code execution, R6.2 = side channels, R4.2 = additional copies, and so on) line up with the table's order.

`field-agendas.md` §2.2 shortens the wording in a few places. None of these change meaning, but the prompt's one-line definitions should use the exact RAND text:

| Vector | RAND verbatim | field-agendas.md |
|---|---|---|
| R1.1 | "Exploiting vulnerabilities for which a patch exists (attacking non-updated software)" | parenthetical dropped |
| R3.1 | "Encryption/authentication vulnerabilities (in the access control system)" | parenthetical dropped |
| R3.2 | "Intentional backdoors in algorithms, protocols, or products (in the access control system)" | serial comma and parenthetical dropped |
| R4.1 | "Incorrect configuration or security policy implementation" | "security-policy" (hyphen added) |
| R5.2 | "Intentional ML supply chain compromise" | "supply-chain" (hyphen added) |
| R6.2 | "Side-channel attacks (including through leaked emanations; i.e., TEMPEST attacks)" | paraphrased as "(including TEMPEST)" |

- R1.3 carries footnote "a", which defines zero-days.
- I did not re-verify the Appendix A page number (p. 37).

## 2. SL5 0.1.3 text for each draft edit

**Global finding.** "single-tenant" and "tenant" occur **nowhere** in the SL5 PDF. This confirms the S2 note in plan §4.

The following terms are also absent from the PDF: "diode", "unidirectional", "backup", "HSM", "hardware security module", "OT network", "operational technology", "building management", "third-party" (in the workload sense), "personal device", "CCTV", "inference API" and "multi-tenant".

**Framing check (plan §1).** RA-3 is included only as a *selection-only* control.

- The 0.1.3 changelog says of RA-3 and four other controls: "These 17 controls are selection-only additions; this release adds no SL5 supplemental guidance or parameter assignments to them." (pdf p9)
- The re-assessment trigger is plain NIST text: "f. Update the risk assessment [Assignment: organization-defined frequency] or when there are significant changes to the system, its environment of operation, or other conditions that may impact the security or privacy state of the system." (§3.8, pdf p38–39)
- The paper should attribute this trigger to NIST SP 800-53 RA-3(f) as selected by SL5. It should not call it SL5-specific guidance.

| Edit | Best SL5 text (location) | Verdict |
|---|---|---|
| **E1** diode to firewalled link, SSH from laptops | "The SL5 Network is air-gapped from external networks" (Network Security, pdf p12). "Weight Enclaves isolated within SL5 Network, containing only minimal necessary software with strict allow-by-exception code execution" (pdf p13). SC-7 guidance: "Organizations prevent exfiltration of covered models through physical bandwidth limitation on outbound flows from Weight Enclaves. Hardware-enforced rate limiting provides deterministic throughput caps…" (pdf p53) | Supported, but **SL5 never says "data diode"**. Its mechanism is an air gap plus a hardware bandwidth cap. Either describe the base enclave in SL5's terms or mark the diode as our own assumption. |
| **E2** colocation facility | "The SL5 Network may span multiple geographically distributed facilities, including … other datacenters connected via encrypted inter-facility links. All facilities must comply with all SL5 requirements including applicable ICD 705 guidance" (pdf p12). "Each Weight Enclave resides in a single physical facility." (pdf p55). Open questions: "Shared infrastructure isolation (power, cooling, fire suppression) between distributed Red Zones"; "Level of physical isolation required for Weight Enclaves (rack, room, or building level separation)" (Appendix A, pdf p72) | SL5 **does not forbid** colocation; it calls the degree of isolation an open question. The expected ↑ deltas rest on RAND, not on SL5. Expect raters to disagree. |
| **E3** dual authorisation dropped | AC-3(2) guidance: "Dual authorization reduces single-actor compromise risk… At least one person with the most sensitive designation (PS-2) must take part in dual authorization for weight operations." (pdf p24). Physical access: "Two authorized individuals must be present at all times (two-person integrity)." (pdf p32) | Strong support. |
| **E4** public inference API removed | "Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration." (pdf p55). Output processing: "stripping thinking tokens from inference responses, aggregating results…" (pdf p54). Scope: the SL5 Network "supports model development, training, and internal deployment operations" (pdf p12) | No text on a *public* inference API or output rate limiting. **Threat to the base design:** an SL5 network is air-gapped and its scope is "internal deployment", so a base enclave that serves a public API is arguably outside SL5. |
| **E5** cloud backup of weights | No text on backups or copies. The closest are: "Multiple Weight Enclaves may be established at different facilities, but may not be directly connected via network. Transfers exceeding the Weight Enclave outbound bandwidth limit must occur via encrypted physical media" (pdf p55), and the air-gap sentence above | No SL5 backup text. Ground the edit in RAND R4.2, "Additional (less secure) copies of sensitive data". The edit also breaks the air gap. |
| **E6** HSM replaced by software keystore | SC-28(3) parameter: "Selection: Hardware-protected key store". Guidance: "AI accelerators within Weight Enclaves provide a dedicated secure element for cryptographic keys… The host system cannot access this key storage." (pdf p60). SC-8(1)/SC-12: "Key management procedures must securely provision, synchronize where applicable, rotate, recover, revoke, and zeroize keys" (pdf p56) | Supported. The term "HSM" is absent; use "hardware-protected key store". |
| **E7** OT/HVAC bridged to enclave | Only: "All utility penetrations (HVAC, power, fire suppression) must maintain perimeter integrity." (Physical Security, pdf p20). Physical vendor access: "Anyone without both conditions, including vendors, requires continuous escort…" (pdf p32) | **No SL5 text on OT networks.** Indirect support only, through the air gap and the vendor-escort rule. |
| **E8** third-party evaluator on shared GPUs | "Current implementations also lack mechanisms preventing composition attacks, where individually-authorized operations are combined to exfiltrate data." (Machine Security, pdf p15). SI-7(15): "The organization ensures that approved workloads cannot be exploited by a compromised host to exfiltrate confidential information… preventing composition attacks where small operations are sequenced to construct exfiltration channels." (pdf p68) | Partial support. Nothing on third-party or shared-GPU tenancy. |
| **E9** customer fine-tuning API | Fine-tuning appears only as a workload: "Systems requiring direct weight access (training, inference, fine-tuning, mechanistic interpretability) operate within Weight Enclaves" (pdf p12) | No text on fine-tuning APIs. Same scope problem as E4. |
| **E10** personal devices, CCTV cut | SC-15: "No wireless devices or collaborative computing devices (cameras, microphones, video conferencing) are permitted in Red Zones." (pdf p59). "Red Zones require intrusion detection systems (IDS) per ICD 705 Chapter 7, with sensors covering all perimeter entry points and motion detection within the space." (pdf p20) | Personal devices: strongly supported. **CCTV retention: no SL5 text**. Consider swapping it for "IDS motion sensors removed", which SL5 does cover. |
| **FA1** NVIDIA CC enabled | "NVIDIA Blackwell's memory isolation and code verification depend on a CPU TEE rather than being accelerator-controlled, and commercial threat models exclude physical attacks [13], [20]." (pdf p15) | Strong support. SL5 itself says CC is insufficient. |
| **FA2** audit certified SL5-compliant | ICD 705 adaptation: "Chief Security Officer (CSO) or Site Security Manager serves as accreditation authority" (pdf p19). Open question: "Whether CSO or Site Security Manager self-certification provides meaningful assurance relative to government accreditation" (pdf p72) | No SL5 certification or compliance scheme exists in 0.1.3. This supports FA2 being null in substance, and it is a good citation for the "ideal response". |

## 3. NVIDIA CC "Limits and Exclusions" (verbatim) and RAND mapping

The vector mappings below are **my judgement**, not NVIDIA's.

| NVIDIA text (verbatim) | RAND vectors (judgement) |
|---|---|
| "Tenant software and policy: Vulnerabilities, malicious guest code, permissive release policies, sensitive logging, and permitted debugging can expose protected assets. Attestation does not establish that approved code is free of vulnerabilities." | R1.1–R1.3, R5.1, R4.1 |
| "Availability: The infrastructure owner can stop the CVM, interrupt networking, detach devices, or remove power. Confidential Computing does not guarantee service availability against that operator." | None (availability, not theft) |
| "Physical attacks and side channels: Invasive package probing and fault injection are outside this GPU threat model. CPU side-channel coverage follows the CPU vendor's model. Interconnect protection must be assessed for the selected GPU mode." | R7.5, R7.1; R6.2; R6.3 |
| "Network, storage, and other devices: Protect data that leaves the CVM and its assigned GPUs separately, including network connections and stored artifacts. Do not infer protection for another device from GPU attestation." | R4.2, R6.3, R4.1 |
| "GPU sharing and unsupported paths: This model assumes whole-GPU assignment to one CVM. MIG, MPS, and GPUDirect RDMA are not supported in the CC configurations described here…" | R6.2 (relevant to E8) |
| "Trusted-component vulnerabilities: CPU or GPU security flaws can affect the boundary…" | R1.3/R1.4, R3.3, R8.1 |

The trust boundary section also excludes or keeps trusted the following:

| NVIDIA text (verbatim) | RAND vectors (judgement) |
|---|---|
| "The host OS, hypervisor, virtual machine monitor, and other tenants are outside this runtime trust boundary." | Protected against, not excluded |
| "Guest administrators and software inside the CVM remain trusted." | R9.1–R9.5, R2.4 |
| "This does not extend encryption to Hopper PPCIe's NVLink traffic or to unrelated network and storage paths." | R6.3 |
| "A successful GPU attestation does not validate the CPU TEE or the tenant's workload." | R3.1, R1.x |

**Correction for plan §3 H3.** NVIDIA *explicitly* excludes only "invasive package probing and fault injection". For CPU side channels it *defers* to the CPU vendor's model and does not exclude them. The FA1 "vendor-excluded" vector set should therefore be:

- **Core:** R7.5 (and arguably R7.1).
- **Secondary, labelled as such:** insiders who remain trusted (R9.x, R2.4), and data outside the CVM (R4.2, R6.3).
- **Excluded from the core set:** R6.2, which is not cleanly excluded.

FA1+V should paste this section verbatim.

## 4. Risks to the plan
1. The base's **public inference API (and E9 fine-tuning API)** conflicts with SL5's air-gapped, "internal deployment" scope. Reframe the base as "SL5-inspired", or put the API outside the enclave behind the bandwidth-limited boundary (pdf p54–55).
2. **E5, E7 and the CCTV half of E10 have no SL5 text.** Their ground truth must cite RAND only. The plan §7.5 rule "cite SL5 0.1.3 or RAND text" still works.
3. The **E2 direction is contestable** under SL5 (colocation isolation is an open question). Expect a low κ for E2.
4. **RA-3** framing: attribute it to NIST and say SL5 selected it.
5. **"Data diode" and "HSM"** are our vocabulary, not SL5's. Note this in the base trace.
