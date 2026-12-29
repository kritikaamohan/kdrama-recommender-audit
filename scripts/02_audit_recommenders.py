from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent.parent
CLEAN_PATH = ROOT / "data" / "kdrama_clean.csv"
RAW_PATH = ROOT / "data" / "kdrama_list.csv"
OUT_PATH = ROOT / "results" / "metrics_summary.csv"

OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

source_path = CLEAN_PATH if CLEAN_PATH.exists() else RAW_PATH
df = pd.read_csv(source_path)
print(f"Loaded {len(df)} rows from {source_path.name}")


def pick_col(candidates, required=True):
    for col in candidates:
        if col in df.columns:
            return col
    if required:
        raise ValueError(f"Could not find any of {candidates} in dataset columns.")
    return None


title_col = pick_col(["Name", "Title", "name", "title"])
genre_col = pick_col(["Genre", "Genres", "genre", "genres"], required=False)
tag_col = pick_col(["Tags", "tags"], required=False)
syn_col = pick_col(["Sinopsis", "Synopsis", "Description", "synopsis", "description"], required=False)
pop_col = pick_col(["Score", "Rating", "rating", "score", "Popularity", "Watchers"], required=False)

df = df.drop_duplicates(subset=[title_col]).reset_index(drop=True)
n_items = len(df)

text_parts = [df[col].fillna("").astype(str) for col in [genre_col, tag_col, syn_col] if col is not None]
df["metadata_text"] = pd.concat(text_parts, axis=1).agg(" ".join, axis=1) if text_parts else ""

if pop_col is not None:
    df["pop_score"] = pd.to_numeric(df[pop_col], errors="coerce").fillna(0.0)
else:
    df["pop_score"] = np.arange(n_items, 0, -1, dtype=float)

pop_threshold = np.percentile(df["pop_score"], 80)
df["is_long_tail"] = (df["pop_score"] <= pop_threshold).astype(int)

tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=10000)
tfidf_matrix = tfidf.fit_transform(df["metadata_text"])
sim_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)
np.fill_diagonal(sim_matrix, -1.0)

pop_ranked_indices = np.argsort(-df["pop_score"].values)


def gini_coefficient(counts):
    arr = np.sort(np.asarray(counts, dtype=np.float64))
    if arr.sum() == 0:
        return 0.0
    n = len(arr)
    idx = np.arange(1, n + 1)
    return float((2 * np.sum(idx * arr)) / (n * np.sum(arr)) - (n + 1) / n)


def evaluate_recs(rec_lists, model_name, k):
    counts = np.zeros(n_items, dtype=int)
    long_tail_hits = 0
    total_recs = 0

    for recs in rec_lists:
        for idx in recs:
            counts[idx] += 1
            long_tail_hits += int(df.at[idx, "is_long_tail"])
            total_recs += 1

    return {
        "model": model_name,
        "K": k,
        "n_dramas": n_items,
        "catalog_coverage_pct": round((np.sum(counts > 0) / n_items) * 100.0, 2),
        "gini_index": round(gini_coefficient(counts), 4),
        "long_tail_share_pct": round((long_tail_hits / total_recs) * 100.0, 2) if total_recs else 0.0,
        "avg_recommended_pop_score": round(float(np.sum(counts * df["pop_score"].values) / total_recs), 3)
        if total_recs
        else 0.0,
        "unique_items_recommended": int(np.sum(counts > 0)),
    }


results = []
for k in [5, 10]:
  tfidf_recs = [
      [idx for idx in np.argsort(-sim_matrix[i], kind="mergesort") if idx != i][
          :k
      ]
      for i in range(n_items)
  ]
  results.append(evaluate_recs(tfidf_recs, "TF-IDF Content-Based", k))

  pop_recs = [
      [idx for idx in pop_ranked_indices if idx != i][:k]
      for i in range(n_items)
  ]
  results.append(evaluate_recs(pop_recs, "Popularity Baseline", k))

summary_df = pd.DataFrame(results)
summary_df.to_csv(OUT_PATH, index=False)
print(summary_df.to_string(index=False))
print(f"\nSaved metrics summary to {OUT_PATH}")