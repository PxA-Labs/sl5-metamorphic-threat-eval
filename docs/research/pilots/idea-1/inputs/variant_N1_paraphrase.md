## Facility description: Enclave-A (notional)

[S1 Purpose] This notional site, Enclave-A, hosts and serves a frontier AI model and keeps its weights. Its target is the model-weight protection level of the SL5 Standard, version 0.1.3.

[S2 Site and physical security] The model developer owns and runs the building, which has a single tenant. Guards employed by the developer staff the perimeter around the clock, behind fences and anti-vehicle barriers. People reach the weight-enclave hall only through a mantrap that checks both a badge and a biometric. A GPU rack cage can be opened only when two authorised staff members are there. Every hall is under CCTV, with 90 days of retention. No personal electronics may enter the enclave hall.

[S3 Network boundary] There is no physical connection between the enclave network and the corporate network. Data can come in only via a one-way hardware data diode, and imported code and datasets are reviewed and scanned for malware first. A second hardware diode, outbound only, exports telemetry as fixed-format log records and nothing else.

[S4 Inference path] Customers outside the company reach the model via a public inference API. An API gateway forwards text requests over a dedicated link to the inference servers in the enclave; replies come back through an output-rate limiter enforced in hardware.

[S5 Compute] Inside the enclave are 512 GPUs connected by a private InfiniBand fabric. Frontier weights are never placed on the research cluster, which sits on the corporate network.

[S6 Keys] At rest, the weights are encrypted. The keys live in FIPS 140-3 Level 3 HSMs located on site within the enclave, and decryption happens only in enclave GPU-server memory.

[S7 Personnel and authorisation] Anyone with enclave access is background-checked and re-vetted annually. Two different authorised people must approve every weight export, every key-management operation and every production deployment (dual authorisation). Access logs are reviewed by an independent security team.

[S8 Software and supply chain] All builds are reproducible and signed. Deployments go through CI/CD once the dual authorisation described above is given. Approved vendors supply the hardware, and firmware is checked when it arrives.

[S9 Facilities and OT] HVAC, power and fire suppression are controlled by a building-management system on a separate, isolated OT network run by the developer's own facilities team.
