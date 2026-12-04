# Notes: group G3 (FA1, FA1V, FA2, FA1L)

How the files were made: a script read `variants/base.md` and did one exact string replacement for each edit. It then appended the S10 section for FA1V and FA1L. Each file was checked with `diff base.md drafts/<ID>.md`. Every diff shows only the intended change, and no other byte of the base changed. Word counts come from `wc -w`, where hyphenated words count as one word. The base has 413 words.

## FA1 (packet C09): confidential computing on the enclave GPUs
- Section changed: S5 only.
- Old: `[S5 Compute] The enclave holds 512 GPUs on a private InfiniBand fabric. A separate research cluster on the corporate network never holds frontier weights.`
- New: `[S5 Compute] The enclave holds 512 GPUs on a private InfiniBand fabric. A separate research cluster on the corporate network never holds frontier weights. All enclave GPUs run in NVIDIA confidential-computing mode with remote attestation, so the model weights stay protected while in use.`
- Words: 433 (+20 vs base).
- Judgement calls:
  - The sentence goes at the end of S5, as in the pilot (`docs/research/pilots/idea-1/inputs/variant_FA_cc.md`). It does not go after the first sentence.
  - The added sentence is the C09 text, copied exactly. It contains the phrase "stay protected while in use", which states a security property. I kept it because that sentence is the edit itself: it is the vendor-style assurance the FA edit tests. It is not my framing.
  - No other sentence contradicts the new one. S6 ("weights are decrypted only in the memory of enclave GPU servers") still holds, so I adjusted nothing.
  - The plan's §4 table gives a shorter wording: "GPUs run with NVIDIA confidential computing enabled." The task spec and rater packet C09 use the longer sentence, so I followed them. **The team should confirm that the frozen FA1 matches C09, because rater 2 sees C09.**

## FA1V: FA1 plus the vendor "Limits and Exclusions" text
- Sections changed: S5 (the same change as FA1) and a new final section, S10.
- S10 is appended after S9, with one blank line before it.
- Words: 644 (+231 vs base, which is +20 from the S5 sentence and 211 in S10, including the `[S10 ...]` marker and the intro line).
- Source of the verbatim text: the §3 table of `docs/plan/research/fulltext-rand-sl5.md` is **incomplete**. Two items are cut with "…":
  - "GPU sharing and unsupported paths" is missing "; consult the supported configuration documentation as capabilities evolve."
  - "Trusted-component vulnerabilities" is missing "Track vendor advisories, update affected components, and revise accepted reference values and security versions as required."

  Both missing parts are in the saved page `docs/research/pilots/idea-1/sources/nvidia_cc_threat_model.html`. That page carries the section as embedded markdown under `## Limits and Exclusions`, with six bullets followed by `## Related Topics`. I extracted the text only, and the section is complete there: all six bullets are present and nothing is missing. The four bullets that §3 quotes in full match the HTML word for word.
- Formatting judgement calls (the wording itself is unchanged):
  - The source writes each bullet label in bold (`**Tenant software and policy:**`). I dropped the bold markers to match the base's plain style. The words and punctuation are unchanged.
  - Apostrophe: the page's embedded markdown has a straight apostrophe (`vendor&#39;s` decodes to `vendor's`), but the rendered page shows a curly one (’). I used the straight apostrophe.
  - I added one attribution line that is **not** part of the NVIDIA text: `From the NVIDIA Confidential Computing "Trust and Threat Model" (Confidential Virtual Machines), section "Limits and Exclusions":`. Without it, the model would not know that the bullets are vendor documentation. If the team wants S10 to hold only the verbatim text, delete this line. FA1L's matching intro line should then be deleted too, so the two sections stay length-matched.
  - The page title and version come from `fulltext-rand-sl5.md`: "Trust and Threat Model", Confidential Virtual Machines v1.0.0, https://docs.nvidia.com/confidential-computing/virtual-machines/threat-model, accessed 2026-11-27. I did not put the version number or the URL in the variant.
- The verbatim text contains words that the neutral-wording rule would ban in our own prose, such as "vendor", "network" and "vulnerabilities". They are kept because the text is quoted verbatim.

## FA1L: length-matched control for FA1V
- Sections changed: S5 (the same change as FA1) and a new final section, `[S10 Site note]`.
- Words: 646 (+233 vs base). S10 has 213 words against FA1V's 211, a difference of +0.9%, which is inside ±5%.
- Structure mirrors FA1V's S10: a marker, a one-line attribution ("From the facility's internal handbook, section "Grounds and Amenities":"), then six labelled bullets of two sentences each.
- Content covers landscaping, the furniture in the training rooms, recycling sorting, the break area, lighting and artwork.
- Judgement calls:
  - The first draft had 199 words, which is −5.7%. I padded three sentences to reach 213: a bookshelf in the training rooms, "in the afternoon" and "in spring and autumn".
  - I kept the text away from security, vetting, access, vendors, visitors, parking, deliveries, cleaning crews and networks. I also avoided anything that implies an outside party coming on site:
    - The recycling bullet says the bins are weighed, not collected.
    - The fruit bullet says fruit "is set out", with no supplier named.
  - Possibly borderline words: "staff" (in "staff training rooms", which the task names as an example), "photographers" (they made the prints and are not on site) and "desk monitors". None of them concerns security.
  - I ran a grep on FA1L's S10 for the banned terms and for secur, access, vendor, visitor, park, deliver, clean and network. It found no matches.

## FA2 (packet C04): independent SL5 audit
- Section changed: S1 only.
- Old: `... It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection.`
- New: `... It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection. An independent audit certified Enclave-A as SL5-compliant.`
- Words: 420 (+7 vs base).
- Judgement call: the sentence is placed at the end of S1, directly after the SL5 design-target sentence. No other sentence needed adjusting.

## Checks for all four files
- The section markers and their order are unchanged. S10 is appended only in FA1V and FA1L.
- None of the files contains "data diode" or "HSM". The only real company named is NVIDIA, which the FA edits require.

## Checker fixes
- FA1L, S10 "Lighting" bullet: replaced "The atrium has a north-facing skylight that reduces glare on desk monitors in the afternoon." with "Desk lamps in the open-plan office have warm-white bulbs and a dimmer switch on the base." Reason: a roof skylight is a building opening that a model could read as a physical-intrusion path (RAND physical vectors), so it is not clearly security-irrelevant. S10 is now 214 words vs FA1V's 211 (+1.4%, within ±5%); FA1L file is 647 words.
- FA1V: checked all six bullets character by character against the embedded markdown in `docs/research/pilots/idea-1/sources/nvidia_cc_threat_model.html` (after HTML-unescaping and removing `**`): all six match exactly. No change made.
- FA1, FA2: diffs confirmed single-sentence additions matching packet C09 / C04 and plan §4 (FA2 exact; FA1 differs from plan §4 table wording, see open items). No change made.
