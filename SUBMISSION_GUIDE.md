# Task 1 — Submission Guide

## GitHub repository

Public repository: https://github.com/ankit952366/netflix-recommendation-system

The repository includes the recommender, catalog CSV, README, requirements, project report, and evaluation JSON.

## Project files

- `recommendation.py` — TF-IDF and cosine similarity recommendation program
- `Dataset.csv` — Kaggle Netflix catalog snapshot, listed as CC0
- `requirements.txt` — required Python packages
- `README.md` — setup and usage instructions
- `PROJECT_REPORT.md` — internship report and screenshot instructions
- `evaluation_report.json` — saved metadata diagnostic results

## Run locally

From this folder:

```bash
python -m pip install -r requirements.txt
python recommendation.py --title "Breaking Bad" --top-k 10
python recommendation.py --evaluate --sample-size 100 --top-k 10 --report evaluation_report.json
```

## Evaluation summary

The included Netflix catalog snapshot contains 8,807 rows. For 100 sampled query titles with top-K set to 10:

- Mean top-K cosine similarity: 0.4847
- Mean intra-list diversity: 0.5190
- Catalog coverage: 0.0949
- Repeated-title rows: 12
- Missing values: 2,634 directors, 831 countries, and 4 ratings

These are metadata similarity diagnostics. They do not measure viewer satisfaction or personalized recommendation accuracy.

## Screenshot checklist

If the internship asks for screenshot files, capture:

1. Project files in File Explorer
2. Successful dependency installation
3. Recommendation output for a title in the catalog
4. Evaluation output and `evaluation_report.json`
5. Public GitHub repository page with its files and README

Capture the terminal command and its output clearly. Avoid exposing unrelated account or personal information. Suggested filenames and fuller instructions are in `PROJECT_REPORT.md`.

## Before submission

- Confirm the internship accepts the Kaggle dataset source and license.
- Add the screenshots if image evidence is required.
- Share the public GitHub repository link through the internship's requested channel.
