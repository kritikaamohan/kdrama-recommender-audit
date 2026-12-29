import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data/kdrama_clean.csv")

# 1. 80th-percentile Score cutoff aur ties check
score_col = "Score"  # apne CSV ke exact column name se match kar lena
scores = pd.to_numeric(df[score_col], errors="coerce")
cutoff = np.nanpercentile(scores, 80)

n_ties_at_cutoff = int((scores == cutoff).sum())
n_above_cutoff = int((scores > cutoff).sum())
n_head_if_gt = int((scores >= cutoff).sum())

print(f"80th-percentile cutoff ({score_col}): {cutoff}")
print(f"Strict head (> cutoff): {n_above_cutoff} | Ties at cutoff: {n_ties_at_cutoff} | >= cutoff: {n_head_if_gt}")

# 2. Missing / empty text metadata & zero-similarity check
tags = df["Tags"].fillna("").astype(str).str.strip() if "Tags" in df.columns else pd.Series("", index=df.index)
synopsis = df["Sinopsis"].fillna("").astype(str).str.strip() if "Sinopsis" in df.columns else pd.Series("", index=df.index)

empty_both = int(((tags == "") & (synopsis == "")).sum())
print(f"Empty Tags: {(tags == '').sum()} | Empty Sinopsis: {(synopsis == '').sum()} | Both empty: {empty_both}")

corpus = (tags + " " + synopsis).str.strip()
tfidf = TfidfVectorizer(stop_words="english")
X = tfidf.fit_transform(corpus)
sim = cosine_similarity(X)
np.fill_diagonal(sim, 0.0)

max_sim_per_item = sim.max(axis=1)
zero_sim_items = int((max_sim_per_item == 0).sum())
print(f"Items with zero max similarity to any other drama: {zero_sim_items}")