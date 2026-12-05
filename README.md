# Architecture or Wording?

Project for the Apart Research × SL5 *Threat Intelligence & Threat Modelling* hackathon (sprint 4–6 Dec 2026, remote, solo entrant).

**Question.** When an LLM writes a threat model for a notional SL5-style weight enclave, do its scores over RAND's 38 attack vectors move more for real architecture edits than for edits that keep the meaning the same? We measure this against a noise floor, with expected directions pre-registered before any run.

## Prior work declared (made before the sprint start, Fri 4 Dec 2026 17:30 IST)
All of the following existed before the sprint. It is declared here as the rules require.
- `docs/research/`: idea-selection research (27 Nov 2026), AI-assisted, and its limitations are stated in that folder.
- `docs/research/pilots/idea-1/`: a **small pilot** (`pilot.py`, `score.py`, 3 runs per cell, an LLM-judge design). The sprint harness in `harness/` is new code. It reuses the pilot's HTTP-retry pattern, its Enclave-A base description (revised) and the RAND vector list. It does not reuse the judge design.
- `docs/plan/`: the study plan and literature research (27 Nov – 4 Dec 2026). No sprint code was written before 17:30 IST on 4 Dec.

## Layout
- `harness/`: Condition A runner: prompt builder, API clients, schema validation, cache, run scheduler, and `verify.py`.
- `variants/`: the frozen facility descriptions (one file per cell) plus `manifest.json`.
- `runs/scores.csv`: every valid score (model × temperature × cell × run × vector). Raw responses, including the short rationales, are not published (dual-use policy; see the paper's Appendix B).
- `prereg/`: pre-registration hashes (`prereg.txt`, published as a gist before the first study run; git tag `prereg-v1`), the rater-1 table, the base-rate drops and `DEVIATIONS.md`.
- `analysis/`: `analyze.py` (confirmatory, pre-registered), `followup.py` (exploratory checklist-order follow-up, deviation 6), `fig_followup.py` and `figures_paper.py` (paper figures, drawn from the result files); outputs in `analysis/out/`.
- `paper/`: `draft.md` (source), `build_docx.py` (renders it into the official Apart template), `submission.pdf`.
- `docs/plan/i6-final.md`: the full plan and analysis rules.

## Reproduce the numbers
```
python3 -m venv .venv && .venv/bin/pip install numpy matplotlib
.venv/bin/python analysis/analyze.py --csv runs/scores.csv     # writes analysis/out/report.md
.venv/bin/python analysis/followup.py --csv runs/scores.csv    # writes analysis/out/followup.md
```

Data use: public sources only. The facility is notional and describes no real site. API keys live in `.env` (gitignored).

AI assistance: this project was built with Claude Code (Anthropic). Claude is also one of the tested models; the conflict of interest is reported in the paper.
