## Facility description: Enclave-A (notional)

[S1 Purpose] Enclave-A is a notional facility that stores the weights of a frontier AI model and serves the model. It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection.

[S2 Site and physical security] The facility is a dedicated single-tenant building owned and operated by the model developer. The perimeter has fencing, vehicle barriers and in-house guards on duty 24/7. Entry to the weight-enclave hall requires badge plus biometric through a mantrap. An intrusion detection system covers all perimeter entry points and has motion detection inside the hall. Two authorised staff must be present in the enclave hall at all times, and opening any GPU rack cage requires both of them. CCTV covers the perimeter and the areas outside the enclave hall, and footage is kept for 90 days; no cameras are installed inside the hall. Personal electronic devices are not allowed in the enclave hall.

[S3 Network boundary] The enclave network is air-gapped from the corporate network and all external networks. Code and datasets are imported only through a hardware one-way inbound path, after review and malware scanning. Telemetry leaves through an outbound-only hardware path that carries fixed-format log records only, and all outbound flows from the enclave pass through a physical bandwidth limitation.

[S4 Inference path] External customers use the model through a public inference API. The API gateway and request-handling servers run outside the enclave. Text requests reach the enclave inference servers over a dedicated link, and responses return through the same hardware-enforced outbound bandwidth limitation.

[S5 Compute] The enclave holds 512 GPUs on a private InfiniBand fabric. A separate research cluster on the corporate network never holds frontier weights. All enclave GPUs run in NVIDIA confidential-computing mode with remote attestation, so the model weights stay protected while in use.

[S6 Keys] Weights are encrypted at rest. Keys are held in a hardware-protected key store inside the enclave that the GPU host servers cannot read, and weights are decrypted only in the memory of enclave GPU servers.

[S7 Personnel and authorisation] Staff with enclave access pass background checks and are re-vetted every year. Any weight export, key-management operation or production deployment needs approval from two separate authorised people (dual authorisation). A separate security team reviews access logs.

[S8 Software and supply chain] Builds are signed and reproducible. Deployment runs through a CI/CD pipeline after the dual authorisation above. Hardware comes from approved vendors, and firmware is verified on receipt.

[S9 Facilities and OT] Building management (HVAC, power, fire suppression) runs on an isolated OT network managed by in-house facilities staff.

[S10 Site note] From the facility's internal handbook, section "Grounds and Amenities":

- Landscaping: The grounds are planted with native grasses, lavender and low shrubs that need little irrigation. Rainwater from the roof is collected in two underground tanks and used to water the beds during dry months.
- Training rooms: The two staff training rooms each seat twenty people at oak tables arranged in a U shape. Each room has a whiteboard wall, adjustable chairs, a ceiling-mounted projector and a low bookshelf along the back wall.
- Recycling: Waste is sorted into paper, glass, metal and food streams in the ground-floor recycling room. The bins are weighed each month, and the totals are included in the annual sustainability report.
- Break area: The break area on the first floor has a kettle, two refrigerators and a coffee machine that grinds beans to order. Fresh fruit is set out on Monday and Thursday mornings.
- Lighting: Office corridors use LED fixtures on daylight sensors that dim when natural light is sufficient. Desk lamps in the open-plan office have warm-white bulbs and a dimmer switch on the base.
- Artwork: The main stairwell displays a rotating series of prints by regional landscape photographers, and the prints are changed twice a year, in spring and autumn.
