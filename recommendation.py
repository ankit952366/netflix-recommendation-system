"""Content-based Netflix catalog recommender and metadata evaluation utility."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

REQUIRED_COLUMNS = ["title", "type", "director", "country", "rating", "listed_in"]
FEATURE_COLUMNS = ["type", "director", "country", "rating", "listed_in"]


def load_catalog(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {path}. Put Dataset.csv beside this script or pass --dataset.")
    frame = pd.read_csv(path)
    missing = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing:
        raise ValueError("Dataset is missing required columns: " + ", ".join(missing))
    source_null_counts = {c: int(frame[c].isna().sum()) for c in REQUIRED_COLUMNS}
    frame = frame.dropna(subset=["title"]).copy()
    frame["title"] = frame["title"].astype(str).str.strip()
    frame = frame[frame["title"] != ""].reset_index(drop=True)
    if frame.empty:
        raise ValueError("Dataset has no rows with a usable title.")
    for column in FEATURE_COLUMNS:
        frame[column] = frame[column].fillna("").astype(str).str.strip()
    frame.attrs["source_null_counts"] = source_null_counts
    return frame


def prepare_model(frame: pd.DataFrame) -> Tuple[TfidfVectorizer, object, object]:
    combined = frame[FEATURE_COLUMNS].agg(" ".join, axis=1).str.lower()
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(combined)
    return vectorizer, matrix, combined


def find_title(frame: pd.DataFrame, query: str) -> int:
    matches = frame.index[frame["title"].str.casefold() == query.strip().casefold()].tolist()
    if not matches:
        raise ValueError(f"Title not found: {query!r}. Check the spelling and try again.")
    if len(matches) > 1:
        print(f"Note: {len(matches)} rows share this title; using the first catalog row.")
    return int(matches[0])


def recommend(frame: pd.DataFrame, matrix, query: str, top_k: int = 10) -> pd.DataFrame:
    if top_k < 1:
        raise ValueError("top_k must be at least 1")
    source = find_title(frame, query)
    scores = cosine_similarity(matrix[source], matrix).ravel()
    scores[source] = -1.0
    order = scores.argsort()[::-1]
    order = [int(i) for i in order if scores[i] >= 0][:top_k]
    result = frame.iloc[order][["title", "type", "release_year", "listed_in"] if "release_year" in frame else ["title", "type", "listed_in"]].copy()
    result.insert(len(result.columns), "similarity", [round(float(scores[i]), 4) for i in order])
    return result.reset_index(drop=True)


def evaluate_metadata(frame: pd.DataFrame, matrix, sample_size: int = 100, top_k: int = 10, seed: int = 42) -> Dict:
    """Report descriptive metadata-similarity diagnostics, not user-preference accuracy."""
    n = len(frame)
    if n < 2:
        raise ValueError("At least two catalog rows are needed for evaluation.")
    if sample_size < 1 or top_k < 1:
        raise ValueError("sample_size and top_k must be at least 1")
    rng = __import__("numpy").random.default_rng(seed)
    queries = rng.choice(n, size=min(sample_size, n), replace=False)
    similarities: List[float] = []
    diversities: List[float] = []
    recommended_indices = set()
    for source in queries:
        scores = cosine_similarity(matrix[int(source)], matrix).ravel()
        scores[int(source)] = -1.0
        ranked = scores.argsort()[::-1]
        picks = [int(i) for i in ranked if scores[i] >= 0][:top_k]
        if not picks:
            continue
        recommended_indices.update(picks)
        similarities.extend(float(scores[i]) for i in picks)
        if len(picks) > 1:
            pair = cosine_similarity(matrix[picks], matrix[picks])
            upper = pair[__import__("numpy").triu_indices(len(picks), k=1)]
            diversities.append(float(1 - upper.mean()))
        else:
            diversities.append(0.0)
    null_counts = frame.attrs.get("source_null_counts", {c: int(frame[c].isna().sum()) for c in REQUIRED_COLUMNS})
    duplicate_titles = int(frame["title"].str.casefold().duplicated(keep=False).sum())
    return {
        "evaluation_type": "metadata-based descriptive diagnostics; not a user-preference accuracy test",
        "catalog_rows": n,
        "queries_sampled": int(len(queries)),
        "top_k": top_k,
        "mean_top_k_cosine_similarity": round(sum(similarities) / len(similarities), 4) if similarities else None,
        "mean_intra_list_diversity": round(sum(diversities) / len(diversities), 4) if diversities else None,
        "catalog_coverage": round(len(recommended_indices) / n, 4),
        "unique_titles": int(frame["title"].nunique()),
        "duplicate_title_rows": duplicate_titles,
        "missing_required_values_before_feature_fill": null_counts,
        "seed": seed,
        "interpretation": "Higher similarity means closer metadata overlap. Diversity is 1 minus mean pairwise cosine similarity; neither measures whether viewers will like a title."
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Recommend titles using catalog metadata and TF-IDF cosine similarity.")
    parser.add_argument("--dataset", type=Path, default=Path(__file__).with_name("Dataset.csv"))
    parser.add_argument("--title", help="Exact catalog title; matching ignores case")
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--evaluate", action="store_true", help="Run reproducible metadata diagnostics")
    parser.add_argument("--sample-size", type=int, default=100)
    parser.add_argument("--report", type=Path, default=Path("evaluation_report.json"))
    args = parser.parse_args()
    try:
        catalog = load_catalog(args.dataset)
        _, matrix, _ = prepare_model(catalog)
        if args.title:
            print(recommend(catalog, matrix, args.title, args.top_k).to_string(index=False))
        elif not args.evaluate:
            title = input("Enter a Netflix title: ").strip()
            print(recommend(catalog, matrix, title, args.top_k).to_string(index=False))
        if args.evaluate:
            report = evaluate_metadata(catalog, matrix, args.sample_size, args.top_k)
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")
            print(json.dumps(report, indent=2))
            print(f"Saved evaluation report to {args.report}")
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
