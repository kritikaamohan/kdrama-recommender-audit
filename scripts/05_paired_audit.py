from datetime import date
import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("data/kdrama_clean.csv", encoding="utf-8-sig")
snapshot_date = date.today().isoformat()

# Clean key columns
df["Name_clean"] = (
    df["Name"]
    .fillna("")
    .astype(str)
    .str.replace("\ufffd", "'", regex=False)
    .str.strip()
)
df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Genre_clean"] = df["Genre"].fillna("").astype(str)
df["Tags_clean"] = df["Tags"].fillna("").astype(str)
df["Sinopsis_clean"] = df["Sinopsis"].fillna("").astype(str)

# Popularity baseline rank (1 = highest Score; ties share min rank)
df["pop_rank"] = df["Score"].rank(ascending=False, method="min")

# TF-IDF representation (same metadata base as audit)
corpus = (df["Tags_clean"] + " " + df["Sinopsis_clean"]).str.strip()
tfidf = TfidfVectorizer(stop_words="english")
X = tfidf.fit_transform(corpus)


def token_set(s: str) -> set[str]:
    cleaned = re.sub(r"[\[\]'\"()]", "", s.lower())
    return {t.strip() for t in re.split(r"[,|;/]+", cleaned) if t.strip()}


high = df[df["Score"] >= 8.2].sort_values("Score", ascending=False)
low = df[df["Score"] < 7.8].copy()

rows = []
used_low_idx = set()

for idx, r_high in high.head(10).iterrows():
    if pd.isna(r_high["Year"]):
        continue

    candidates = low[(low["Year"] - r_high["Year"]).abs() <= 1]
    candidates = candidates[~candidates.index.isin(used_low_idx)]
    if candidates.empty:
        continue

    sim_scores = (X[idx] @ X[candidates.index].T).toarray().ravel()
    best_pos = int(np.argmax(sim_scores))
    c_idx = candidates.index[best_pos]
    r_low = df.loc[c_idx]
    used_low_idx.add(c_idx)

    shared_genres = sorted(
        token_set(r_high["Genre_clean"]) & token_set(r_low["Genre_clean"])
    )
    shared_tags = sorted(
        token_set(r_high["Tags_clean"]) & token_set(r_low["Tags_clean"])
    )

    rows.append({
        "catalogue_date": snapshot_date,
        "high_title": r_high["Name_clean"],
        "high_year": int(r_high["Year"]),
        "high_score": r_high["Score"],
        "high_pop_rank": int(r_high["pop_rank"]),
        "low_title": r_low["Name_clean"],
        "low_year": int(r_low["Year"]),
        "low_score": r_low["Score"],
        "low_pop_rank": int(r_low["pop_rank"]),
        "year_diff": int(abs(r_high["Year"] - r_low["Year"])),
        "shared_genres_count": len(shared_genres),
        "shared_tags_count": len(shared_tags),
        "pair_tfidf_sim": round(float(sim_scores[best_pos]), 4),
    })

out = pd.DataFrame(rows)
out.to_csv("results/paired_audit_table.csv", index=False, encoding="utf-8")
print(out.to_string(index=False))