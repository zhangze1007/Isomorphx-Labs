# Manifest — UMDAC Datathon 2026 Audit Package

**Purpose.** Self-contained audit evidence for the revised dossier
`UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx`. It contains
(1) the revised dossier, (2) per-issue changelog, (3) exported evidence CSVs,
(4) validated SQL queries, (5) the exact build scripts that produced them, and
(6) regenerated charts. Nothing outside this package was modified.

## Integrity fingerprints (recorded, re-verified at packaging time)

| Item | SHA-256 | Bytes | Status |
|---|---|---|---|
| Original dossier `UMDAC_Datathon2026_Rule_Reconstruction_Dossier.docx` | `BC14E55025F04BEC7E9D072D43644A103AB3F2B4594FDA882A334C47C23E4D39` | 666,824 | UNCHANGED (verified) |
| Workbook `datathon_rule_validation.xlsx` | `C3737CB91F0D61F554E3B3C1241D12806411DCF38C12BD8A1E9A52FF5D2068B5` | — | UNCHANGED (not touched by this audit) |
| Official CSV `swift_umdac_datathon_2026_fictitious_payment_data.csv` | `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363` | — | UNCHANGED (read-only source) |

Original EDA outputs (`eda1/`, `eda2/`, `eda3/`, `charts/`, all eda scripts) were
treated as read-only inputs; original charts were **not** overwritten — the
revised chart set lives in this package's `charts/` directory.

## Package tree

```
UMDAC_Datathon2026_Audit_Package/
├── UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx   revised dossier (built by audit/build/report_revised.py)
├── CHANGELOG.md      issue-by-issue corrections (I-1..I-20, R11, H13, EXTRA-1/2)
├── MANIFEST.md       this file
├── charts/           12 revised figures (fig01..fig12; titles corrected per EXTRA/I-7)
└── audit/
    ├── evidence/     27 evidence CSVs (see table below)
    ├── sql/          7 validated query files + README.md (run instructions, semantics)
    └── build/        v8_compute_and_export.py (A–Q batch), v8b_diag.py, v8c_tie_check.py,
                      v8d_dots_ff.py (diagnostics), charts_revised.py, report_revised.py
```

## Evidence CSV inventory

| CSV | Purpose | Produced by |
|---|---|---|
| `conversion_count_distribution.csv` | conv distribution 0–17 (context) | v8 A |
| `F2_home_currency_AUD_tiebreak.csv` | 228-row home-currency map, adopted AUD tie-break | v8 A |
| `R11_fx_rule_exceptions.csv` | the 3 EUR-tie sensitivity rows + mismatch_under flag | v8 B |
| `R11_map_coverage_NA_ER.csv` | NA (mapped, NAD) vs ER (unmapped, '?') segment occurrences | v8 B2 |
| `R11_unmapped_ER_segment_rows.csv` | the 2 visible-path rows containing ER segments | v8 B2 |
| `R11_conv_equality_rate.csv` | conv = participants−1 equality rates (68.90% non-Direct; 78.65% all) | v8 B3 |
| `R11_residual_gapped_paths.csv` | full (r, extra, nvp) joint distribution on 767,204 gapped rows | v8 D |
| `R11_residual_NA_handling_sensitivity.csv` | NA-mapped vs NA-sentinel residual comparison (0 differing rows) | v8 D2 |
| `R11_H13_NR_tiebreak_summary.csv` | headline summary under both tie conventions | v8 Q |
| `NR_home_tie_source_rows.csv` | the 2 Direct NR rows (1 AUD / 1 EUR) — tie provenance | v8 P / v8c |
| `R12_covered_share_by_conversion_level.csv` | 15.80/10.60/11.38/11.15% + all-row shares | v8 (R12 section) |
| `R13_duration_ladder_definitions.csv` | pooled + per-type-cell duration ladder definitions | v8 |
| `R14_party_combo_counts_and_medians.csv` | medians + all-row count shares (56.04/15.15/6.11/22.71%) | v8 K |
| `R15_window_calendar.csv`, `R15_april_days.csv` | 93 distinct days; April = 1 day, 6,161 rows | v8 |
| `R16_day_of_week_counts.csv` | dow totals (Sat 434,935; Sun 683,541) | v8 |
| `R19_endpoint_mismatch_counts.csv`, `R19_mismatch_composition.csv` | 498,399/499,265 (4.99%)/24,693; absent 99.59%; country-diff 95.17% | v8 J |
| `R7_duration_min_tail.csv`, `R7_duration_max_row.csv` | min tail (2,098 rows at 2 s) + max row (21,649 s) | v8 L |
| `R4_dots_vs_extra_gapped.csv` | '...' marker count == hidden-hop count (6 cells, all rows) | v8d |
| `A1_romance_multiplicity_buckets.csv` | victim-multiplicity buckets 61/95/64/71/74/66/69 | v8 M |
| `A2_unlabeled_twin_keys.csv`, `A2_loose_key_twin_rows.csv` | strict 0 / loose 2 twin keys + the 2 rows | v8 N |
| `A4_fatfinger_bands_cutoffs.csv` | FAT_FINGER bands with explicit cutoffs (≤-boundary variant) | v8 P |
| `FF_concentration_above_100k.csv` | 57.63% ≥ $100k vs 9.69% of all rows (+ value shares) | v8d |
| `RH1_broad_vs_strict.csv` | broad/strict IBAN-prefix match rates by group | v8 O |

## Reproduction

1. Load the official CSV into a local DuckDB database (10M rows; the audit used
   `swift.duckdb`, read-only).
2. Run the audit SQL package: `duckdb swift.duckdb < audit/sql/0N_*.sql` — every
   query prints its expected output as a comment (see `audit/sql/README.md`).
3. Rebuild the package artifacts (Python 3.12):
   `audit/build/v8_compute_and_export.py` → evidence CSVs;
   `audit/build/charts_revised.py` → `charts/`;
   `audit/build/report_revised.py` → the revised DOCX.
   Diagnostics: `v8b_diag.py` (sentinel/NA root-cause), `v8c_tie_check.py`
   (tie resolution under original query shapes), `v8d_dots_ff.py` (dots==extra,
   FF concentration).

## Known caveats and disclosures

- **A4 band boundary.** The audit's `A4_fatfinger_bands_cutoffs.csv` uses an
  inclusive (≤) boundary on band `i_100M-1.39B` (275 rows, 50.18% labeled; band
  j 24/24 = 100%), while the original eda3 `D1` banding (reproduced in
  `audit/sql/07 (d)` and quoted in the dossier) uses an exclusive (<) boundary
  (274 rows, 50.365%; band j 25/24 = 96%). Both are internally consistent; the
  boundary row is the unlabeled genuine maximum ($1,395,062,089.32). The
  revised dossier keeps the D1 convention.
- **R7 original "4 s" lower bound.** The observed minimum is 2 s (2,098 rows).
  The origin of the original "4 s" could not be located in any surviving
  analysis artifact; the revised text states the reproducible value.
- **R13 fingerprint source.** The original "365 vs 134 / 297 vs 98 / 279 vs 84 s"
  cells could not be traced to a surviving source CSV; fresh values
  (362/298/279 vs 134/96/83 at parts=3) were substituted from the verified
  duration grid and the substitution is disclosed here.
- **pandas 'NA' hazard.** Country code `'NA'` (Namibia → NAD, n=2,677) is
  silently parsed as NaN by default pandas options; this corrupted the map in
  downstream frames during the audit (and would silently break `NOT IN`
  subqueries). All package tooling reads the map with `keep_default_na=False`.
- **NR tie is hash-order dependent in ad-hoc reruns.** The 1 EUR / 1 AUD tie
  resolves differently depending on query shape/plan; the revised dossier fixes
  it deterministically (alphabetical → AUD) everywhere.
- **rowid ≠ CSV order.** DuckDB `rowid` is used as a per-row join key only.
- **DuckDB version.** Verified on DuckDB 2.0 (single-arrow lambdas are rejected
  by 2.0; package queries avoid them).
