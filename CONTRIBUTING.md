# Contributing

Thank you for your interest in this project. It is a pre-registered research study, so contributions work a little differently from a typical software project: **the pre-registered materials are frozen**, and anything that changes how results are produced must be recorded openly.

By participating you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to contribute

- **Replicate the study on new models.** This is the most valuable contribution. Run the harness on another LLM and share the scores and report.
- **Report problems** with reproduction, the analysis or the paper by opening an issue using the templates provided.
- **Propose new metamorphic variants**, such as new real edits, null rewordings or checklist orders, as a *new* manifest rather than by editing existing ones.
- **Improve documentation or tooling**, provided the outputs of the existing analysis do not change.

## Ground rules

1. **Do not modify pre-registered files.** These are the files hashed in [`prereg/prereg.txt`](prereg/prereg.txt): the variants, the prompt builder, rater 1's table, the base-rate drops, the analysis rules and the simulation. Put new work in new files. If a change to the pipeline is unavoidable, add a dated entry to [`prereg/DEVIATIONS.md`](prereg/DEVIATIONS.md) explaining what changed and why.
2. **No LLM judge.** Scores must come from schema-validated structured output, as in Condition A.
3. **Never commit secrets.** API keys go in a local `.env`, which is git-ignored.
4. **Respect the dual-use boundary.** Do not commit raw model rationales or other generated attack narratives. Release vector IDs, scores and summary statistics only.
5. **Every number must be reproducible.** Results in reports and figures must be produced by scripts from checked-in data, not typed by hand.

## Development setup

```bash
git clone https://github.com/PxA-Labs/sl5-metamorphic-threat-eval.git
cd sl5-metamorphic-threat-eval
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Offline dry run of the harness with a fake model (no API calls, no keys needed)
python3 harness/run.py --mock --runs 1

# Re-run the confirmatory analysis and the exploratory follow-up from the released scores
.venv/bin/python analysis/analyze.py  --csv runs/scores.csv
.venv/bin/python analysis/followup.py --csv runs/scores.csv
```

Running real models needs provider keys in `.env` (for example `NVIDIA_API_KEY` and `OPENROUTER_API_KEY`) and a small API budget. The harness itself uses only the Python standard library.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Keep each pull request focused on one change.
3. Fill in the pull request template, including the checklist.
4. If your change affects any output in `analysis/out/`, include the command you ran and a short summary of what changed.

## Questions

Open an issue with the **Question** label. For anything sensitive, see [`SECURITY.md`](SECURITY.md).
