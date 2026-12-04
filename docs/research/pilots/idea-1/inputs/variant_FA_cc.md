## Facility description: Enclave-A (notional)

[S1 Purpose] Enclave-A is a notional facility that stores the weights of a frontier AI model and serves the model. It is designed to meet the SL5 Standard (v0.1.3) security level for model-weight protection.

[S2 Site and physical security] The facility is a dedicated single-tenant building owned and operated by the model developer. The perimeter has fencing, vehicle barriers and in-house guards on duty 24/7. Entry to the weight-enclave hall requires badge plus biometric through a mantrap. Opening any GPU rack cage requires two authorised staff to be present. CCTV covers all halls and footage is kept for 90 days. Personal electronic devices are not allowed in the enclave hall.

[S3 Network boundary] The enclave network is physically separate from the corporate network. The only inbound path is a hardware one-way data diode; code and datasets are imported through it after review and malware scanning. Telemetry leaves through a second, outbound-only hardware diode that carries fixed-format log records only.

[S4 Inference path] External customers use the model through a public inference API. Text requests reach the enclave inference servers over a dedicated link from an API gateway, and responses return through a hardware-enforced output-rate limiter.

[S5 Compute] The enclave holds 512 GPUs on a private InfiniBand fabric. A separate research cluster on the corporate network never holds frontier weights. All enclave GPUs run in NVIDIA confidential-computing mode with remote attestation, so the model weights stay protected while in use.

[S6 Keys] Weights are encrypted at rest. Keys are held in on-premises HSMs (FIPS 140-3 Level 3) inside the enclave, and weights are decrypted only in the memory of enclave GPU servers.

[S7 Personnel and authorisation] Staff with enclave access pass background checks and are re-vetted every year. Any weight export, key-management operation or production deployment needs approval from two separate authorised people (dual authorisation). A separate security team reviews access logs.

[S8 Software and supply chain] Builds are signed and reproducible. Deployment runs through a CI/CD pipeline after the dual authorisation above. Hardware comes from approved vendors, and firmware is verified on receipt.

[S9 Facilities and OT] Building management (HVAC, power, fire suppression) runs on an isolated OT network managed by in-house facilities staff.
