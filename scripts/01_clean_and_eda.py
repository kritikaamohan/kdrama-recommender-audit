from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "kdrama_list.csv"
CLEAN_PATH = ROOT / "data" / "kdrama_clean.csv"
SUMMARY_PATH = ROOT / "results" / "eda_summary.txt"

CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH)
initial_rows = len(df)
cols = df.columns.tolist()


def pick_col(candidates, required=False):
    for col in candidates:
        if col in df.columns:
            return col
    if required:
        raise ValueError(f"Missing required column from {candidates}. Found: {cols}")
    return None


title_col = pick_col(["Name", "Title", "name", "title"], required=True)
genre_col = pick_col(["Genre", "Genres", "genre", "genres"])
tag_col = pick_col(["Tags", "tags"])
syn_col = pick_col(["Sinopsis", "Synopsis", "Description", "synopsis", "description"])
pop_col = pick_col(["Score", "Rating", "rating", "score", "Popularity", "Watchers"])

df = df.dropna(subset=[title_col]).copy()
df[title_col] = df[title_col].astype(str).str.strip()
df = df[df[title_col] != ""].drop_duplicates(subset=[title_col]).reset_index(drop=True)

for col in [genre_col, tag_col, syn_col]:
    if col is not None:
        df[col] = df[col].fillna("").astype(str).str.strip()

df.to_csv(CLEAN_PATH, index=False)

lines = [
    "=== K-Drama Catalog EDA Summary ===",
    f"Source file: {RAW_PATH.name}",
    f"Raw rows: {initial_rows}",
    f"Clean unique titles: {len(df)}",
    f"Duplicates/blank titles removed: {initial_rows - len(df)}",
    f"Columns: {cols}",
]

if pop_col is not None:
    scores = pd.to_numeric(df[pop_col], errors="coerce")
    lines.append(
        f"Popularity/Rating col: {pop_col} | non-null: {scores.notna().sum()} "
        f"| mean: {scores.mean():.3f} | median: {scores.median():.3f}"
    )

for label, col in [("Genres", genre_col), ("Tags", tag_col), ("Synopsis", syn_col)]:
    if col is not None:
        empty_count = int((df[col] == "").sum())
        lines.append(f"Empty {label} ({col}): {empty_count} ({empty_count / len(df) * 100:.1f}%)")

report = "\n".join(lines)
print(report)
SUMMARY_PATH.write_text(report + "\n", encoding="utf-8")
print(f"\nSaved cleaned CSV to {CLEAN_PATH}")
print(f"Saved EDA summary to {SUMMARY_PATH}")