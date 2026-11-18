# UMDAC Datathon 2026 - Analysis Extension (v11)

Built 2026-11-16. Complements (does not modify) `UMDAC_Datathon2026_Audit_Package`.

- **Source**: official CSV (SHA-256 `86762A76...D8363`, 10,000,000 rows), read-only via `swift.duckdb`.
- **Main deliverable**: `FINDINGS_SUMMARY.xlsx` - sheets README / FINDINGS (What-Evidence-Why per finding) / COVERAGE_MATRIX / STATS_ANNEX / PBI_FEED / data sheets.
- **Charts**: `charts/fig13..fig19` (hour x dow heatmap, daily trend + anomaly rate, anomaly amount profile, amount histogram, top pairs, BIC concentration, gapped-path profile).
- **Evidence**: `evidence/D1..D5_*.csv` + `COVERAGE_MATRIX.csv`.

## Division of labour
- BA (owner) + analysis engine: findings consolidation, new exploration, statistics, exports (this package).
- Data analyst / dashboard: assemble Power BI from `PBI_FEED` sheets; optionally cross-check 2-3 numbers.
- Data engineer: data access + reproducibility (audit SQL package remains authoritative).

## Statistics policy
With n = 10,000,000, classical p-values are uninformative. Reported instead:
Cramer's V (categorical association), Mann-Whitney rank effect r and median ratios (group shifts),
Wilson 95% CIs (proportions), bootstrap 95% CIs (medians).

## Reproduction
1. `build/v11a_schema_probe.py` - schema/value-domain probe (read-only).
2. `build/v11b_compute.py` + `build/v11b2_resume.py` - full compute pass -> `evidence/`.
3. `build/v11c_build.py` - charts + workbook + README.
