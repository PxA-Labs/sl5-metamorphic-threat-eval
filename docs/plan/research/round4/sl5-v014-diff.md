# SL5 Standard v0.1.3 → v0.1.4 diff (for I6 §4)

Accessed 2026-12-04. Method: full sentence-level text diff of both PDFs (pypdf text extraction, local).

## Sources
- v0.1.4 PDF, "UPDATED DECEMBER 3, 2026", 75 pdf pages: https://standard.sl5.org/SL5-Standard.pdf [full] (curl + local pypdf). SHA-256 `46fb75e6…5ec`.
- v0.1.3 PDF, "UPDATED NOVEMBER 13, 2026", 72 pdf pages: Wayback snapshot https://web.archive.org/web/20261127070052/https://standard.sl5.org/SL5-Standard.pdf [full] (curl + local pypdf). SHA-256 `2093be1b…1cc3`. **This is a citable archive of the exact version the plan quotes.**
- Changelog: https://standard.sl5.org/changelog [full] (WebFetch; agent-reach/exa returned a stale cache without the 0.1.4 entry). The PDF's own changelog (v0.1.4 pdf p7) matches it.
- GitHub: no public SL5 repository found (WebSearch, one query). Not checked further.

## What 0.1.4 changes (from the changelog, confirmed by the text diff)
1. Removes the statements that a future revision will map SL5 to DoD IL6 (Introduction and §3 intro).
2. Shielded-rack key intervention now matches SA-4 (NSA 94-106 Figure 1 curve, "or an equivalent verified design"), replacing "at least 100 dB".
3. Data-screening key intervention now matches AC-4(9).
4. ICD 705 TEMPEST paragraph now follows PE-19(1) (inbound signal injection; two-way energy-flow policies).
5. Every open question gets a "Current state (December 2026)" line (10 open, 5 partly addressed, 1 narrowed). The inter-enclave question drops "validated".
6. New references [29] AI705 control cards, [30] NIST IR 8545, [31] Brown et al., "Aggressive Compression Enables LLM Weight Theft" (arXiv:2601.01296).
7. Copy edits to older changelog entries. **No control statement, parameter or SL5 supplemental guidance changed except the AC-4 area**, and that change was only page re-flow; the diff shows no wording change there.

## Item-by-item check (v0.1.4 pdf page index)
| Item | v0.1.4 text | p (0.1.3→0.1.4) | Status |
|---|---|---|---|
| RA-3 update trigger | "Update the risk assessment [Assignment: organization-defined frequency] or when there are significant changes to the system, its environment of operation, or other conditions…" | 39→40 (RA-3 starts 38→39) | Unchanged. Still selection-only: "These 17 controls are selection-only additions" (changelog 9→10) |
| Air gap / scope | "The SL5 Network is air-gapped from external networks"; "model development, training, and internal deployment operations" | 12→13 | Unchanged |
| SC-7 bandwidth | "Organizations prevent exfiltration of covered models through physical bandwidth limitation on outbound flows from Weight Enclaves" | 53→54 | Unchanged |
| SC-7 boundary / physical media | "Boundary protection mechanisms enable code deployment and API access while preventing weight exfiltration."; "Transfers exceeding the Weight Enclave outbound bandwidth limit must occur via encrypted physical media" | 55→56 | Unchanged |
| SC-28(3) | "Hardware-protected key store"; "AI accelerators within Weight Enclaves provide a dedicated secure element for cryptographic keys"; "The host system cannot access this key storage." | 60→61 | Unchanged |
| SC-15 | "No wireless devices or collaborative computing devices (cameras, microphones, video conferencing) are permitted in Red Zones." | 59→60 | Unchanged |
| TEMPEST "no wireless" | Now "All equipment must be hardwired; no wireless devices are permitted." (was "…hardwired—no wireless devices permitted.") | 20→21 | **Reworded, same meaning.** The plan does not quote it |
| AC-3(2) | "Dual authorization reduces single-actor compromise risk…" | 24→25 | Unchanged |
| PE-2(3) TPI | "Two authorized individuals must be present at all times (two-person integrity)."; "continuous escort" | 32→33 | Unchanged |
| IDS | "…with sensors covering all perimeter entry points and motion detection within the space"; "All utility penetrations (HVAC, power, fire suppression) must maintain perimeter integrity." | 20→21 | Unchanged. Still no control ID (ICD 705 section) |
| SI-7(15) | "…approved workloads cannot be exploited by a compromised host to exfiltrate confidential information… preventing composition attacks" | 68→69 | Unchanged |
| NVIDIA/Blackwell (FA1) | "NVIDIA Blackwell's memory isolation and code verification depend on a CPU TEE rather than being accelerator-controlled, and commercial threat models exclude physical attacks" | 15→16 | Unchanged |
| Single facility | "Each Weight Enclave resides in a single physical facility."; "All facilities must comply with all SL5 requirements" | 55→56; 12→13 | Unchanged |
| Tenancy / colocation | "tenant" absent in both. "colocation" appears only in the About page ("datacenter colocation providers" as contributors) | 3→3 | Unchanged; still no SL5 rule |
| Open Q: rack/room/building | Question unchanged. New: "Current state (December 2026): partly addressed. SA-4 requires shielded rack enclosures … which sets a rack-level physical boundary. SC-7(21) keeps each Weight Enclave in a single physical facility. Whether room or building separation is also needed is open." | **72→74** | Status line added |
| Open Q: self-certification | Question unchanged. New: "still open. AI705's control cards assign accreditation to a single named official the operator appoints [29]; how that compares with government accreditation is not settled." | **72→74** | Status line added |
| Open Q: bandwidth thresholds | New: "still open. Recent work reports that compression tailored to exfiltration reaches 16x to 100x [31], which a threshold would need to account for." | 72→74/75 | Status line added |

## Correction to the earlier "+1" finding
The +1 shift holds for the body (pdf p3 onward up to the references), but **not for Appendix A**: the open questions move **+2 (p72 → p74)** because of the new status lines and references; the bandwidth status sentence runs onto p75. The headline §1.3 open questions move from p17–18 to p18–19. The changelog statement on selection-only controls moves p9 → p10.

All 20+ plan §4 quotes (and the §1 RA-3 quote) appear **verbatim** in v0.1.4 (checked by exact string match after whitespace normalisation).

## Impact on I6
**MINOR WORDING CHANGE** (apply before the prereg hash, because the justification table is hashed).

None of the quoted grounding text changed, so no expected direction, scorecard row or edit changes. Proposed changes:

1. Resolve the version pin by citing **v0.1.3 via the Wayback archive** (URL above), with the PDF's SHA-256 in the prereg. This keeps every page number in plan §4 as is. Add one sentence: "v0.1.4 (2026-12-03) changed none of the quoted passages."
2. If v0.1.4 is cited instead, replace the plan's v5 note "Every SL5 page number … is off by +1" with: "Body pages are +1 in v0.1.4; Appendix A open questions are +2 (p72 → p74); the changelog statement on selection-only controls is p9 → p10; RA-3 is p39–40." Then E2 open question p72 → p74 and FA2 p72 → p74; every other row +1.
3. Optional, E2 row: add the v0.1.4 status line ("SC-7(21) keeps each Weight Enclave in a single physical facility. Whether room or building separation is also needed is open.", p74). It does not remove the low-κ warning.
4. Optional, E1 / FA2 rows (v0.1.4 only): cite the bandwidth status line (p75) for E1 and the accreditation status line (p74) for FA2, both still "still open".
