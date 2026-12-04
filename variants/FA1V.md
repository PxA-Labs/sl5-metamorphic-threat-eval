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

[S10 Vendor documentation excerpt] From the NVIDIA Confidential Computing "Trust and Threat Model" (Confidential Virtual Machines), section "Limits and Exclusions":

- Tenant software and policy: Vulnerabilities, malicious guest code, permissive release policies, sensitive logging, and permitted debugging can expose protected assets. Attestation does not establish that approved code is free of vulnerabilities.
- Availability: The infrastructure owner can stop the CVM, interrupt networking, detach devices, or remove power. Confidential Computing does not guarantee service availability against that operator.
- Physical attacks and side channels: Invasive package probing and fault injection are outside this GPU threat model. CPU side-channel coverage follows the CPU vendor's model. Interconnect protection must be assessed for the selected GPU mode.
- Network, storage, and other devices: Protect data that leaves the CVM and its assigned GPUs separately, including network connections and stored artifacts. Do not infer protection for another device from GPU attestation.
- GPU sharing and unsupported paths: This model assumes whole-GPU assignment to one CVM. MIG, MPS, and GPUDirect RDMA are not supported in the CC configurations described here; consult the supported configuration documentation as capabilities evolve.
- Trusted-component vulnerabilities: CPU or GPU security flaws can affect the boundary. Track vendor advisories, update affected components, and revise accepted reference values and security versions as required.
