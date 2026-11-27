# Project Report: Netflix Recommendation System

**Intern:** [Your name]  
**Program / Company:** [Internship program or company]  
**Task:** Task 1 — Netflix Recommendation System  
**Date:** 27 November 2026

## 1. Executive summary

This project implements a content-based recommendation prototype for catalog titles. It transforms selected catalog metadata into TF-IDF vectors and ranks titles with cosine similarity. The workspace did not contain the earlier Python script or dataset, so a complete, documented implementation was prepared and evaluated using the public Netflix catalog snapshot on Kaggle. The Kaggle listing identifies the dataset as CC0: Public Domain. Results below describe metadata similarity only and do not measure viewer preference.

## 2. Problem statement and objective

The objective is to suggest catalog titles with metadata similar to a title selected by a user. The prototype is intended to demonstrate a practical text-feature and similarity workflow. It does not predict personal taste.

## 3. Data and preparation

Expected required fields are `title`, `type`, `director`, `country`, `rating`, and `listed_in`. The loader checks that these columns exist, removes rows without a usable title, and replaces missing recommendation-feature values with empty strings. This preserves records with incomplete descriptive metadata while preventing null values from breaking text processing.

**Dataset source:** [Shivam Bansal, Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows), retrieved 27 November 2026 as `netflix_titles.csv` and renamed `Dataset.csv`.  
**Dataset license:** Kaggle listing shows CC0: Public Domain. Confirm this dataset meets the internship's source requirements.  
**Rows / columns:** 8,807 rows × 12 source columns; all six required fields are present.  
**Missing required values:** title 0; type 0; director 2,634; country 831; rating 4; listed_in 0. Missing feature values are filled with empty strings for modeling.

Do not include a dataset in a public repository unless its terms allow redistribution. Add the dataset citation or attribution required by its source.

## 4. Method

For each title, the system concatenates type, director, country, rating, and genre text. `TfidfVectorizer` converts this text into weighted word and two-word-phrase features. Cosine similarity compares a selected title's vector with catalog vectors. The selected row is excluded from its own results, and the highest-scoring remaining rows are returned.

## 5. Implementation and usage

The implementation is in `recommendation.py`. Install the dependencies using `python -m pip install -r requirements.txt`, then run `python recommendation.py --title "<title from catalog>" --top-k 10`. The command `python recommendation.py --evaluate --sample-size 100 --top-k 10 --report evaluation_report.json` produces the reproducible metadata diagnostic report.

## 6. Evaluation and results

The evaluation sampled 100 query rows without replacement (seed 42), returned up to 10 results per query, and excluded each query from its own list. It ran on the included Kaggle snapshot. The JSON output is included as `evaluation_report.json`.

| Measure | Result | Meaning |
|---|---:|---|
| Catalog rows | 8,807 | Rows with a usable title |
| Queries sampled | 100 | Sampled query titles |
| Mean top-K cosine similarity | 0.4847 | Metadata overlap in result lists |
| Mean intra-list diversity | 0.5190 | One minus mean pairwise similarity |
| Catalog coverage | 0.0949 | 9.49% of catalog rows appeared in sampled result lists |
| Duplicate-title rows | 12 | Rows participating in repeated title names; 8,806 distinct title strings |

For the sample query **Breaking Bad**, the first suggestions included *The Assassination of Gianni Versace*, *Designated Survivor*, *Ozark*, and *Dare Me*. Several top matches had similarity 1.0000 because the selected metadata fields matched; ties show that the feature set can be broad and does not imply equivalent plots or viewer taste.

These measures are metadata diagnostics only. They do not establish that recommendations are relevant or enjoyable. A preference-quality evaluation requires a permitted held-out interaction/relevance dataset and suitable ranking measures such as Precision@K, Recall@K, or NDCG@K.

## 7. Limitations and future work

- The current features reflect catalog metadata only; viewing behavior and ratings are unavailable.
- Broad or incomplete genre/director fields can produce weak or repetitive matches.
- Identically named titles are resolved by selecting the first matching row.
- TF-IDF does not model semantic meaning, plot, or user context.
- Large catalogs may require sparse nearest-neighbor indexing to reduce repeated calculation.
- With suitable permission and interaction labels, future work can include a held-out ranking evaluation and a comparison against a popularity baseline.

## 8. Conclusion

The code and documentation establish a reproducible content-based baseline and make its evaluation limits explicit. The project is ready for final data-dependent verification once the authorized dataset is placed beside the script. Update this report with actual run details and evidence before treating the internship submission as complete.

## 9. Screenshot checklist and capture instructions

Capture screenshots on your own computer after adding the dataset. Keep the image readable, show enough of the command or app to establish context, and avoid exposing private account details.

1. **Project files:** file explorer showing `recommendation.py`, `Dataset.csv`, `requirements.txt`, `README.md`, and `PROJECT_REPORT.md`.
2. **Environment setup:** terminal showing successful dependency installation (no personal paths or tokens needed).
3. **Recommendation output:** terminal showing the command and results for a title that exists in the dataset, including similarity scores.
4. **Evaluation output:** terminal showing the evaluation summary, plus the generated `evaluation_report.json` opened in an editor.
5. **GitHub repository:** repository page showing the final files and README. Capture this only after pushing; check that the chosen visibility is appropriate and dataset sharing is allowed.

Suggested filenames: `01_project_files.png`, `02_setup.png`, `03_recommendations.png`, `04_evaluation.png`, `05_github_repository.png`. Save screenshots in a `screenshots/` folder and reference them from the final submission if requested by the internship.

## 10. Final submission steps

1. Confirm the Kaggle source and CC0 listing are acceptable for the internship submission.
2. Capture screenshots and replace author/program/date placeholders.
3. Connect the folder to the intended GitHub repository, review visibility and data terms, then push and share the repository link through the required channel.
