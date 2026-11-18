# SQL Evidence Queries — UMDAC Datathon 2026 Audit

Validated DuckDB SQL for every quantitative statement in the revised dossier.
Each query carries its **expected output** as a comment; all expected values were
reproduced on the full 10,000,000-row `payments` table (no sampling) during the
audit, and match the exported evidence CSVs in `../evidence/`.

## How to run

Option 1 — DuckDB CLI:

```bash
duckdb swift.duckdb < 01_structural_identities_r1_r10.sql
```

Option 2 — Python (DuckDB 2.0 was used for the audit):

```python
import duckdb
con = duckdb.connect("swift.duckdb", read_only=True)
print(con.execute(open("01_structural_identities_r1_r10.sql").read().split(";")[1]).df())
```

Option 3 — run everything: `duckdb swift.duckdb < 01_*.sql` file by file
(each statement is independent; only 02/03 build temp tables implicitly through
CTEs, so any single statement can be run alone).

The database itself is **not** part of this package; it is derived from the
official competition CSV (10M rows, 21 columns). Rebuild it by loading the CSV
into DuckDB and running any of the queries here.

## Files

| File | Covers | Key expected results |
|---|---|---|
| `01_structural_identities_r1_r10.sql` | R1–R10 (Sec. 4.1) | all identities 0 violations; R4 dots==extra; R7 min duration **2** s (rows@2s = 2,098), max 21,649 s |
| `02_fx_rule_r11.sql` | R11 (Sec. 4.2), map derivation, NR tie | 0 exceptions under the adopted AUD tie-break; Σpred = Σobs = 12,045,967; EUR alternative = 3 rows; equality 68.90% non-Direct / 78.65% all |
| `03_residual_gapped_r4.sql` | Sec. 4.3 residual model | n=767,204; neg_r=0; r>extra=0; nvp0=321,148; mean 0.8741, max 4; dots==extra on all rows |
| `04_duration_grid_r13.sql` | R13 (Sec. 4.5) | pooled ladders 39/126/418/590/796/1,033/1,236 and 47/41/181/895/2,508.5; type cells 87–288 … 2,126/3,564; crossover −4 s at parts=5, −118 s at parts=8 |
| `05_window_weekday_r15_r16_r17.sql` | R15–R17 (Sec. 4.7) | **93** distinct calendar days (Apr = 1 day, 6,161 rows); dow totals (Sat 434,935, Sun 683,541); 13–14 weekday occurrences |
| `06_anomaly_r19_a1_a2_rh1.sql` | R19 (Sec. 4.8), A1/A2 (Sec. 5.1), RH1 (Sec. 6) | 498,399 / 499,265 (**4.99%**) / 24,693; absent 99.59%, country-diff 95.17%; A1 buckets 61/95/64/71/74/66/69; A2 strict 0 / loose 2; RH1 broad+strict both 1.0000 |
| `07_geo_share_r12_r14_a3_a4.sql` | R12 (Sec. 4.4), R14 (Sec. 4.6), A3/A4 (Sec. 5.3) | conv-level Covered share 15.80/10.60/11.38/11.15; by-parts 11.29–11.43%; R14 shares 56.04/15.15/6.11/22.71%; A4 bands (floor 0.0050% at $1k–10k); FF ≥$100k **57.6% vs 9.7%** |

## Semantics notes (important)

1. **Home-currency map (R11).** Home currency per country = modal `CURRENCY_CODE`
   of Direct rows whose ORDERING bank sits in that country. Two audit-critical
   points:
   - The 228-row map contains country code **`NA`** (Namibia → NAD, n=2,677).
     If you export/import it through pandas with default options, `'NA'` is
     silently parsed as NaN — this corrupted three `NOT IN` subqueries in the
     original analysis chain. Always use `keep_default_na=False` (or handle SQL-side).
   - **Only `ER` is unmapped** (0 Direct-ordering rows; 2 visible path segments).
     The original implementation coalesces unmapped countries to a `'?'`
     sentinel: unknown-vs-known adjacent pairs count as **one** conversion,
     unknown-vs-unknown as zero. All queries here replicate that exactly.
2. **NR tie-break.** NR has exactly 2 Direct ordering rows: one billed AUD,
   one EUR — a 1/1 tie. The revised dossier adopts the **alphabetical
   tie-break (AUD)** everywhere: R11 then holds with **0 exceptions** on all
   9,232,796 visible paths. The as-exported EUR map gives exactly 3 exception
   rows (exported: `../evidence/R11_fx_rule_exceptions.csv`); H13 (13,713) is
   identical under both conventions.
3. **rowid ≠ CSV order.** DuckDB `rowid` is a stable per-row key inside the
   database file but is *not* the CSV line number; use it only for joins.
4. **Medians.** DuckDB `median()` interpolates for even-sized groups
   (e.g. conv=12 → 2,508.5, n=36). The revised text quotes interpolated values.
5. **A4 band boundary.** `07 (d)` replicates the original band convention
   (upper edge exclusive). The audit's `A4_fatfinger_bands_cutoffs.csv` uses an
   inclusive boundary on band i; both are internally consistent and the
   MANIFEST documents the difference (boundary row = the unlabeled genuine max).
6. **DuckDB version.** Queries avoid lambda filters and single-arrow syntax;
   verified on DuckDB 2.0 (earlier 1.x also fine).
