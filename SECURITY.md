# Security Policy

This repository is research code for an evaluation study. It is not a production system, and it describes a **notional** facility, not any real site. Even so, we take two kinds of report seriously: software security issues and dual-use concerns.

## Supported versions

| Version | Supported |
|---|---|
| `main` | ✅ |
| Older commits and tags (including `prereg-v1`) | ❌ kept unchanged as a pre-registration record |

## Reporting a vulnerability

**Please do not open a public issue for security problems.**

Use GitHub's private vulnerability reporting: go to the **Security** tab of this repository and choose **Report a vulnerability**. Only the maintainers can see these reports.

Please include:

- what you found and where (file, line, commit);
- how to reproduce it, or why it matters;
- whether you believe it has been exploited or disclosed elsewhere.

We aim to acknowledge reports within **7 days** and to resolve confirmed issues as quickly as is practical for a research project. We are happy to credit reporters unless they prefer to stay anonymous.

## What to report

**Software issues**, for example:

- a committed secret, API key or credential (keys belong only in a local, git-ignored `.env`);
- unsafe handling of model output or input files in `harness/` or `tools/`;
- a dependency with a known vulnerability that affects this code.

**Dual-use concerns**, for example:

- any file that contains attack guidance beyond the high-level, class-level descriptions used in the paper;
- released data that could reveal details of a real facility.

By design, the repository releases only RAND vector IDs, scores and summary statistics, not the models' generated rationales (see Appendix B of the paper). If you believe this boundary has been crossed, please report it privately as above.

## Out of scope

- The security of any real data centre, AI lab or vendor product. This project assesses how LLMs *re-assess* a notional design; it does not evaluate real infrastructure.
- Weaknesses of the evaluated LLMs themselves. Please report those to the model providers.
