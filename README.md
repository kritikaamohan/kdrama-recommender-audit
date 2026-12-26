# Metadata Similarity vs. Popularity Bias in Streaming Discovery
**An Empirical Audit of Korean Drama Catalogs**

Reproducible Python audit for the KORA Winter Internship comparing a content-based **TF-IDF recommender** against a **popularity-based baseline** using public MyDramaList Korean drama metadata from Kaggle.

## Research Question
How does a content-based (TF-IDF) recommender differ from a popularity-based baseline in catalog coverage and exposure bias across Korean dramas using public streaming metadata?

## Repository Structure
- `data/`: Input dataset (`kdrama_raw.csv`, gitignored by default)
- `scripts/`: Audit script (`02_audit_recommenders.py`)
- `results/`: Summary metrics (`metrics_summary.csv`) and figures (`results/figures/`)

## Setup & Usage
```bash
pip install -r requirements.txt
python scripts/02_audit_recommenders.py
```

## Metrics (at K = 5 and K = 10)
- **Catalog Coverage (%)**: Share of titles recommended at least once across the catalog.
- **Gini Index**: Concentration of recommendation exposure (`0` = equal, `1` = winner-take-all).
- **Long-Tail Share (%)**: Share of recommendations coming from the bottom 80% by popularity score.

## Scope & Limitations
This audit evaluates catalog-level metadata and community ratings rather than proprietary streaming click logs or live user watch histories.
