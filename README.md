# Metadata Similarity vs. Popularity Bias in Streaming Discovery: An Empirical Audit of Korean Drama Catalogs

Reproducible audit codebase for the KORA Winter Internship research study comparing content-based discovery (**TF-IDF Content-Based**) against a rating-driven **Popularity Baseline** across **1,642** Korean drama records (`kdrama_clean.csv`).

## Research Scope & Key Caveats

* **Popularity Proxy:** `Score` is used as a rating-based popularity proxy, **not** actual streaming viewership or watch-time data.
* **Head / Long-Tail Threshold:** The 80th-percentile `Score` cutoff is **8.2** (**344** titles with `Score >= 8.2`; **272** strictly above `8.2`).
* **Cutoff Sensitivity:** **72** titles tie at `Score == 8.2` (~20.9% of the `>= 8.2` set), so head vs. long-tail boundaries are sensitive to tie-breaking and proxy definitions.
* **Metadata Integrity:** **19** titles have empty `Tags` and **5** have empty `Sinopsis`, with **0** jointly empty records and **0** items having zero maximum cosine similarity in the TF-IDF graph.

*Note: `pop_rank` uses `method="min"` (ties share the lowest rank, so multiple `Score = 9.1` titles appear as `#2`). Zero genre/tag overlap in pairs such as Move to Heaven–The Sweet Blood reflects genuine metadata/domain differences despite matching within a ±1 release-year window and top TF-IDF similarity.*

## Repository Structure

```text
kdrama-recommender-audit/
├── data/
│   └── kdrama_clean.csv
├── scripts/
│   ├── 02_audit_recommenders.py
│   ├── 03_make_figures.py
│   └── 04_sensitivity_checks.py
├── results/
│   ├── metrics_summary.csv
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

## Reproducibility

Run the pipeline in order from the repository root:

```bash
python scripts/02_audit_recommenders.py
python scripts/03_make_figures.py
python scripts/04_sensitivity_checks.py > results/sensitivity_summary.txt
```

## Current Status

* **Completed:** Recommender audit metrics (`results/metrics_summary.csv`), comparative figures (`results/figures/`), and sensitivity checks (`results/sensitivity_summary.txt`).
* **Remaining:** Finalize the research paper draft (Abstract, Methodology, Results, Limitations/Discussion), incorporate mentor feedback, and verify final references ahead of the **January 19, 2027** deadline.
