# Metadata Similarity vs. Popularity Bias in Streaming Discovery: An Empirical Audit of Korean Drama Catalogs

Reproducible audit codebase for the KORA Winter Internship research study comparing content-based discovery (**TF-IDF Content-Based**) against a rating-driven **Popularity Baseline** across **1,642** Korean drama records (`kdrama_clean.csv`).

## Research Scope & Key Caveats

- **Popularity Proxy:** `Score` is used as a rating-based popularity proxy, **not** actual streaming viewership or watch-time data.
- **Head / Long-Tail Threshold:** The 80th-percentile `Score` cutoff is **8.2** (**344** titles with `Score >= 8.2`; **272** strictly above `8.2`).
- **Cutoff Sensitivity:** **72** titles tie at `Score == 8.2` (~20.9% of the `>= 8.2` set), so head vs. long-tail boundaries are sensitive to tie-breaking and proxy definitions.
- **Metadata Integrity:** **19** titles have empty `Tags` and **5** have empty `Sinopsis`, with **0** jointly empty records and **0** items having zero maximum cosine similarity in the TF-IDF graph. Source CSV data contains double-comma (`,,`) tag delimiters and curly apostrophes (e.g., `Dr. Park’s Clinic`).
- **Reproducibility (Personalization & Location):** This static snapshot audit (`kdrama_clean.csv`, snapshot `2026-12-31`) does not include live user watch history, collaborative filtering, or CTR feedback; regional licensing and location-based catalog availability also affect reproducibility across OTT platforms.

*Note: `pop_rank` uses `method="min"` (ties share the lowest rank, so multiple `Score = 9.1` titles appear as `#2`). Zero genre/tag overlap in pairs such as Move to Heaven–The Sweet Blood reflects genuine metadata/domain differences despite matching within a ±1 release-year window and top TF-IDF similarity.*

## Repository Structure

```text
kdrama-recommender-audit/
├── data/
│   └── kdrama_clean.csv
├── scripts/
│   ├── 02_audit_recommenders.py
│   ├── 03_make_figures.py
│   ├── 04_sensitivity_checks.py
│   └── 05_paired_audit.py
├── results/
│   ├── metrics_summary.csv
│   ├── paired_audit_table.csv
│   ├── sensitivity_summary.txt
│   └── figures/
│       ├── audit_metrics_comparison_2.png
│       └── popularity_diversity_tradeoff.png
└── README.md
```

## Audit Results (`K = 5` and `K = 10`)

Self-recommendations (`idx == i`) are excluded for both models, and TF-IDF ranking uses deterministic tie-breaking (`kind="mergesort"`).

| Model | K | Catalog Coverage (%) | Gini Index | Long-Tail Share (%) | Avg Pop Score | Unique Items |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| TF-IDF Content-Based | 5 | 92.81 | 0.4599 | 85.33 | 7.670 | 1524 |
| Popularity Baseline | 5 | 0.37 | 0.9970 | 0.00 | 9.120 | 6 |
| TF-IDF Content-Based | 10 | 98.72 | 0.4188 | 85.47 | 7.672 | 1621 |
| Popularity Baseline | 10 | 0.67 | 0.9939 | 0.00 | 9.080 | 11 |

## Paired Audit Results (RQ2: Controlled Popularity Comparison)

To test whether popularity predicts ranking when release years and content metadata are similar, 10 high-score dramas (`Score >= 8.2`) were paired with lower-score dramas (`Score < 7.8`) within a ±1 release-year window using highest TF-IDF cosine similarity (`catalogue_date: 2026-12-31`).

| Catalogue Date | High-Score Drama (`Score`, Rank) | Low-Score Drama (`Score`, Rank) | Year Diff | Shared Genres | Shared Tags | TF-IDF Sim |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| 2026-12-31 | Move to Heaven (`9.2`, #1) | The Sweet Blood (`6.7`, #1591) | 0 | 0 | 0 | 0.1006 |
| 2026-12-31 | Reply 1988 (`9.1`, #2) | Hi! School - Love On (`7.6`, #823) | 1 | 2 | 2 | 0.1289 |
| 2026-12-31 | Alchemy of Souls (`9.1`, #2) | Dr. Park’s Clinic (`7.7`, #723) | 0 | 0 | 0 | 0.1044 |
| 2026-12-31 | Hospital Playlist (`9.1`, #2) | Soul Plate (`7.5`, #927) | 1 | 0 | 5 | 0.1269 |
| 2026-12-31 | Weak Hero Class 1 (`9.1`, #2) | Love & Wish (`7.7`, #723) | 1 | 2 | 2 | 0.2198 |
| 2026-12-31 | Hospital Playlist Season 2 (`9.1`, #2) | Love (ft. Marriage and Divorce) Season 3 (`6.9`, #1531) | 1 | 3 | 3 | 0.1772 |
| 2026-12-31 | Flower of Evil (`9.1`, #2) | Tower of Babel (`7.3`, #1186) | 1 | 1 | 0 | 0.1363 |
| 2026-12-31 | Vincenzo (`9.0`, #8) | Delayed Justice (`7.7`, #723) | 1 | 2 | 2 | 0.1069 |
| 2026-12-31 | Navillera (`9.0`, #8) | Legally, Dad (`7.2`, #1307) | 1 | 1 | 0 | 0.1096 |
| 2026-12-31 | Crash Landing on You (`9.0`, #8) | Hide and Seek (`7.5`, #927) | 1 | 1 | 3 | 0.1759 |

*Note: `pop_rank` uses `method="min"` (ties share the lowest rank, so multiple `Score = 9.1` titles appear as `#2`). Zero genre/tag overlap in pairs such as Move to Heaven–The Sweet Blood and Alchemy of Souls–Dr. Park’s Clinic reflects genuine metadata/domain differences despite matching within a ±1 release-year window and top TF-IDF similarity.*

## Reproducibility

Run the pipeline in order from the repository root:

```bash
python scripts/02_audit_recommenders.py
python scripts/03_make_figures.py
python scripts/04_sensitivity_checks.py > results/sensitivity_summary.txt
python scripts/05_paired_audit.py
```

## Current Status

<<<<<<< HEAD
* **Completed:** Recommender audit metrics (`results/metrics_summary.csv`), comparative figures (`results/figures/`), and sensitivity checks (`results/sensitivity_summary.txt`).
* **Remaining:** Finalize the research paper draft (Abstract, Methodology, Results, Limitations/Discussion), incorporate mentor feedback, and verify final references ahead of the **January 19, 2027** deadline.
=======
- **Completed:** Recommender audit metrics (`results/metrics_summary.csv`), comparative figures (`results/figures/`), sensitivity checks (`results/sensitivity_summary.txt`), and paired drama audit (`results/paired_audit_table.csv`).
- **Remaining:** Finalize the research paper draft (Abstract, Methodology, Results, Limitations/Discussion), incorporate mentor feedback, and verify final references ahead of the **January 19, 2027** deadline.
>>>>>>> 57960e8 (Add paired audit script, results table, and reproducibility notes)
