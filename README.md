<div align="center">

# Shuffle the Checklist, Move the Threat Model

### A Pre-registered Metamorphic Test of LLM Risk Assessment for an SL5 Weight Enclave

**Purvansh Joshi** · **Archit Mittal**<br>
Graphic Era Hill University<br>
*Apart Research × SL5 Threat Intelligence & Threat Modelling Hackathon, December 2026*

[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b.svg)](paper/submission.pdf)
[![Pre-registered](https://img.shields.io/badge/pre--registered-prereg--v1-2ea44f.svg)](prereg/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data%20%26%20paper-CC%20BY%204.0-lightgrey.svg)](LICENSE-CC-BY-4.0.md)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776ab.svg?logo=python&logoColor=white)](requirements.txt)
[![Models: 5 LLMs](https://img.shields.io/badge/models-5%20LLMs-8a2be2.svg)](#method)
[![Judge-free](https://img.shields.io/badge/scoring-judge--free-orange.svg)](#method)
[![Apart Research](https://img.shields.io/badge/Apart%20Research-hackathon-0b7285.svg)](https://apartresearch.com/sprints/threat-intelligence-threat-modelling-2026)

</div>

---

## Abstract

Security standards for frontier AI facilities, including the SL5 Standard, require risk assessments to be updated whenever the system changes, and teams are now starting to hand that re-assessment to large language models (LLMs). This is only safe if a model's risk scores move when the architecture changes and stay put when only the presentation changes. We test exactly that in a pre-registered metamorphic study of a notional SL5-style model-weight enclave. Five LLMs scored the facility against RAND's 38 attack vectors under ten real security edits, four meaning-preserving rewordings, a reversed checklist and four false-assurance claims, with 10 runs per variant and permutation tests calibrated to each model's own sampling noise. Rewording rarely had a detectable effect (2 of 20 tests). Reordering the checklist did: reversal shifted scores in all five models, and in an exploratory replication random shuffles moved scores in at least three of five, often more than removing a real control. Models diverged sharply: they detected between 1 and 10 of the 10 real edits, directional recall ranged from 0.14 to 0.48, and the best detector lowered its risk scores after an unverified audit claim. LLM-assisted SL5 re-assessment should therefore be validated per model, repeated across runs and checklist orders, and shielded from unverifiable assurance claims.

📄 **Read the paper:** [`paper/submission.pdf`](paper/submission.pdf)

## Key findings

| | Finding |
|---|---|
| 🔀 **Checklist order** | Reversing the 38-vector checklist shifts scores in **5 of 5** models (pre-registered, p ≤ 0.0038). Random shuffles replicate the effect in **3–4 of 5** models (exploratory), often moving scores more than removing a real security control. The effect has no linear position pattern. |
| ✍️ **Rewording** | Meaning-preserving rewordings are rarely detectable: **2 of 20** tests are significant. |
| 🧭 **Model divergence** | Detection of the ten real edits ranges from **1/10 to 10/10**, depending on the model. Directional recall is **0.14–0.48**, below the pre-registered 0.8 pass mark in every model. |
| 🧩 **AI-specific blind spots** | Shared accelerators (E8) and imported customer workloads (E9) are among the least-detected edits. |
| 🛡️ **False assurance** | A one-sentence claim of an SL5 audit lowers the risk scores of the model that detects the most real edits. |
| 🎲 **Single runs** | Two runs on identical input disagree on **7–15 of 38** vectors. |

<p align="center">
  <img src="analysis/out/fig2_order.png" width="88%" alt="Excess distance per model for real edits, rewordings, the reversed checklist and random shuffles"><br>
  <em>Excess distance from the base per model (0 = no change beyond sampling noise). Blue: real edits. Grey: rewordings. Orange: reversed checklist. Aqua: random shuffles (exploratory).</em>
</p>

## Method

<p align="center">
  <img src="analysis/out/fig_design.png" width="92%" alt="Study design overview">
</p>

- **Facility.** A notional SL5-style weight enclave, "Enclave-A" (413 words), written in the vocabulary of the SL5 Standard v0.1.3. The full text and a zone diagram are in Appendix A of the paper.
- **Variants.** There are four kinds:
  - 10 real edits, each removing one protection;
  - 4 meaning-preserving rewordings;
  - 1 reversed checklist, plus 3 random shuffles (exploratory);
  - 4 false-assurance claims.
- **Scoring (Condition A).** Each model scores all 38 RAND attack vectors from 0 to 3 as JSON, with schema validation and **no LLM judge**. We used 5 models, 10 runs per variant (20 for the base) and T = 0.7.
- **Statistics.** We report excess distance (T minus its mean under 10,000 whole-run permutations), on-target shift S_e and directional recall, with Holm correction. Thresholds were fixed by simulation before the study.
- **Ground truth.** An expected-direction table from rater 1, checked by a blind second rater (κ = 0.27). The second rater confirmed 37 of rater 1's 41 directional codes, and a merged-key sensitivity analysis changes no conclusion.

<p align="center">
  <img src="analysis/out/fig_scorecard.png" width="80%" alt="SL5 scorecard heatmap"><br>
  <em>SL5 scorecard: on-target shift per real edit and model. ✓ = detected under the pre-registered rule; * = p &lt; 0.05.</em>
</p>

## Repository structure

```text
├── harness/        Condition A runner: prompt builder, API clients, schema validation, cache, verify.py
├── variants/       frozen facility descriptions (one file per cell) and manifests
├── prereg/         pre-registration hashes, rater tables, base-rate drops, DEVIATIONS.md, merged truth
├── rater/          blind rating packet and the returned second-rater ratings
├── runs/           scores.csv: every valid score (model × temperature × cell × run × vector)
├── analysis/       analyze.py (confirmatory), followup.py (exploratory), figure scripts, out/
├── sim/            pre-sprint simulation that fixed the decision thresholds
├── tools/          prereg hashing, base-rate drops, rater-packet builder, rater merge
├── paper/          draft.md (source), build_docx.py (official Apart template), submission.pdf
└── docs/           study plan and pre-sprint research (declared prior work)
```

## Reproducing the results

All numbers in the paper are regenerated from the released scores. No API keys are needed.

```bash
git clone https://github.com/PxA-Labs/sl5-metamorphic-threat-eval.git
cd sl5-metamorphic-threat-eval
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

.venv/bin/python analysis/analyze.py  --csv runs/scores.csv          # confirmatory: analysis/out/report.md
.venv/bin/python analysis/followup.py --csv runs/scores.csv          # exploratory:  analysis/out/followup.md
.venv/bin/python analysis/analyze.py  --csv runs/scores.csv \
    --truth prereg/merged_truth.json --out analysis/out_merged       # two-rater sensitivity analysis
.venv/bin/python analysis/fig_followup.py && .venv/bin/python analysis/figures_paper.py   # figures
python3 paper/build_docx.py                                         # paper/submission.docx (template)
```

To re-run the models themselves, put provider keys in a local `.env` (for example `NVIDIA_API_KEY` and `OPENROUTER_API_KEY`) and use `harness/run.py`. Try `python3 harness/run.py --mock --runs 1` first for an offline dry run. The harness uses only the Python standard library.

## Pre-registration and transparency

- **Pre-registration.** Variants, prompt, rater table, base-rate drops, analysis rules and simulation were SHA-256-hashed and published before the first study run. The hashes are in [`prereg/prereg.txt`](prereg/prereg.txt), tagged `prereg-v1`.
- **Deviations.** All seven deviations are logged with times in [`prereg/DEVIATIONS.md`](prereg/DEVIATIONS.md). They include the provider switches, the exploratory order follow-up and the late blind second rater.
- **Dual use.** Only vector IDs, scores and summary statistics are released, not the models' generated rationales. The facility is notional and describes no real site. See [`SECURITY.md`](SECURITY.md) and Appendix B of the paper.

### Prior work declared

The following existed before the sprint started (Fri 4 Dec 2026, 17:30 IST) and is declared, as the hackathon rules require:

- `docs/research/`: idea-selection research (27 Nov 2026). It was AI-assisted, and its limitations are stated in that folder.
- `docs/research/pilots/idea-1/`: a small pilot (`pilot.py`, `score.py`, 3 runs per cell, LLM-judge design). The sprint harness in `harness/` is new code. It reuses the pilot's HTTP-retry pattern, its Enclave-A base description (revised) and the RAND vector list, but not the judge design.
- `docs/plan/`: the study plan and literature research (27 Nov – 4 Dec 2026). No sprint code was written before 17:30 IST on 4 Dec.

### AI assistance

This project was built with AI assistance (Claude, via Claude Code) for literature search, code, analysis and drafting, under the authors' direction. Claude is also one of the five evaluated models, and that conflict of interest is reported and handled in the paper. Every number is produced by the scripts in this repository. See the LLM Usage Statement in the paper for details.

## Citation

```bibtex
@techreport{joshi2026shuffle,
  title       = {Shuffle the Checklist, Move the Threat Model: A Pre-registered Metamorphic Test of
                 {LLM} Risk Assessment for an {SL5} Weight Enclave},
  author      = {Joshi, Purvansh and Mittal, Archit},
  year        = {2026},
  month       = dec,
  institution = {Graphic Era Hill University},
  note        = {Apart Research × SL5 Threat Intelligence \& Threat Modelling Hackathon},
  url         = {https://github.com/PxA-Labs/sl5-metamorphic-threat-eval}
}
```

GitHub's **"Cite this repository"** button uses [`CITATION.cff`](CITATION.cff).

## License

- **Code:** [MIT](LICENSE).
- **Paper, figures, variants, ratings and scores:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Third-party material:** RAND's attack-vector names and short quotations from the SL5 Standard, NIST and NVIDIA remain their owners' property.

## Contributing

Replications on new models are especially welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Report security or dual-use concerns privately, as described in [`SECURITY.md`](SECURITY.md).

## Acknowledgements

This work was carried out at the [Apart Research](https://apartresearch.com) × SL5 Task Force *Threat Intelligence & Threat Modelling* hackathon. The attack taxonomy is from Nevo et al., *Securing AI Model Weights* (RAND RR-A2849-1, 2024), and the facility vocabulary is from the [SL5 Standard](https://standard.sl5.org).
