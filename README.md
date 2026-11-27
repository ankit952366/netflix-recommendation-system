# Netflix Recommendation System

A content-based recommendation prototype that ranks catalog titles by similarity in their metadata. It uses TF-IDF text features and cosine similarity with fields for format, director, country, maturity rating, and genres.

> **Dataset source:** [Shivam Bansal's Netflix Movies and TV Shows on Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows), listed there as CC0: Public Domain. Retrieved 27 November 2026. The included `Dataset.csv` is the Kaggle `netflix_titles.csv` snapshot used for the evaluation below. It is historical catalog metadata, not a live Netflix catalog. Confirm that your internship accepts this source before submitting.

## How it works

1. Reads a CSV and checks for `title`, `type`, `director`, `country`, `rating`, and `listed_in`.
2. Drops rows without a usable title and fills missing metadata fields with empty text.
3. Combines the metadata fields, converts them to TF-IDF vectors, and ranks other rows by cosine similarity.
4. Optionally reports reproducible metadata diagnostics: average top-K similarity, intra-list diversity, catalog coverage, duplicate titles, and missing required values.

These diagnostics describe metadata overlap. They are **not** evidence of viewer satisfaction or recommendation accuracy. No ratings, viewing history, or relevance labels are available in the supplied files.

## Project files

```text
netflix_recommendation_system/
├── recommendation.py       # CLI recommender and metadata diagnostics
├── requirements.txt        # Python dependencies
├── README.md               # Setup, use, and project notes
├── PROJECT_REPORT.md       # Internship report draft
├── SUBMISSION_GUIDE.md     # Quick submission checklist and commands
├── evaluation_report.json  # Reproducible metadata diagnostics for included data
├── .gitignore
└── Dataset.csv             # Kaggle Netflix catalog snapshot (CC0 listing)
```

## Requirements and setup

- Python 3.9 or newer
- The included catalog CSV, or another compatible CSV named `Dataset.csv`

```bash
python -m venv .venv
```

Activate the environment (`.venv\Scripts\Activate.ps1` in Windows PowerShell, or `source .venv/bin/activate` on macOS/Linux), then:

```bash
python -m pip install -r requirements.txt
```

## Run recommendations

Interactive prompt:

```bash
python recommendation.py
```

Choose a title directly and show the top ten:

```bash
python recommendation.py --title "Breaking Bad" --top-k 10
```

Run the reproducible metadata diagnostics and save a JSON report:

```bash
python recommendation.py --evaluate --sample-size 100 --top-k 10 --report evaluation_report.json
```

Provide a differently named or located CSV with `--dataset path/to/file.csv`. Title matching ignores case. If multiple rows have the same title, the first row is used and a note is printed.

## Evaluation guide

The diagnostic run samples query rows without replacement using seed 42. It excludes each query itself from its result list and reports:

- **Mean top-K cosine similarity:** average metadata similarity among returned items; higher means more overlap.
- **Mean intra-list diversity:** one minus average pairwise cosine similarity among returned items; higher suggests less repetitive metadata.
- **Catalog coverage:** fraction of catalog rows appearing in sampled recommendation lists.
- **Data checks:** row count, distinct titles, repeated-title rows, and null counts in required fields.

On the included snapshot, the reproducible 100-query, top-10 run reports 8,807 catalog rows, mean top-K cosine similarity 0.4847, mean intra-list diversity 0.5190, and catalog coverage 0.0949. It found 12 rows belonging to repeated title names; missing counts were 2,634 directors, 831 countries, and 4 ratings. The full output is in `evaluation_report.json`. These are descriptive metadata-only measures, not preference-quality metrics. A proper preference evaluation needs held-out user interactions or relevance labels and measures such as Precision@K, Recall@K, or NDCG@K.

## Limitations

- Metadata similarity is not personalization and may surface titles with shared broad tags.
- There is no interaction or rating data, so viewer preference cannot be evaluated.
- Duplicate title names are ambiguous; the first match is selected.
- TF-IDF text features do not understand plot meaning or context.
- A dense similarity calculation is made for each query; very large catalogs may need a more scalable nearest-neighbor approach.
- This historical dataset does not represent today's Netflix catalog. Check the source, terms, and internship requirements before sharing it.

## Submission checklist

- [x] Add the Kaggle catalog snapshot and record its source/license and row count.
- [x] Install dependencies and run a recommendation against an included title.
- [x] Run `--evaluate`; include the JSON output and summarize its values in the report.
- [ ] Capture screenshot files if your internship requires them; instructions are in `PROJECT_REPORT.md`.
- [x] Fill the report with available author, date, dataset, and evaluation details.
- [x] Create the public GitHub repository and upload the project files.

## License

No code license is declared. Confirm the internship's terms before choosing one. Dataset rights are separate from code rights.
