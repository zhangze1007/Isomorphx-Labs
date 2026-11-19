# N08 — cross-check against the original `swift.duckdb`

**Date:** 2026-11-19 · **Method:** live read-only query of the original derived
store, plus comparison with the already-committed validation evidence.
**Inputs:** `n08_duckdb_crosscheck.sql`, `n08_duckdb_crosscheck.csv` (this folder).

## 1. Direct answer to the three requests

| Requested | Provided |
|---|---|
| 1. Original `swift.duckdb` | **It exists locally**: `C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb` (1,899,507,712 bytes, mtime 2026-11-15 09:45:38). It is correctly absent from GitHub — a 1.9 GB derived binary must not be committed. |
| 2. Original SQL + execution result + dataset version | Q1 in `n08_duckdb_crosscheck.sql`. Run live on DuckDB **2.0.0**, read-only: `(391132, 2590877)` on a 10,000,000-row `payments` table. |
| 3. Evidence reproducing `2,590,877` | (a) new live result above; (b) committed `04_validation_and_outline/validation_evidence/V_N07_accounts_recalc.csv` = `a_ord,a_ben` / `391132,2590877`; (c) `V_match_matrix.csv` rows `N07_accounts_ordering` and `N07_accounts_beneficiary` = `... ,...,True`; (d) `VALIDATION_REPORT_N01_N07.md` §N07 line 145 documents the independent recalc. |

So the reference figure **2,590,877 is reproducible from the exact original
computation source**. No new dataset version is involved.

## 2. What the 600 accounts actually are

The difference is **trailing whitespace**, not different data and not 600 lost
records:

| Metric | Value |
|---|---:|
| Distinct raw `BENEFICIARY_ACCOUNT` | 2,590,877 |
| Distinct after `trim()` | **2,590,277** |
| Distinct account IDs carrying trailing spaces | 57,139 |
| Of those, padded variants whose trimmed form already exists as a raw ID | **600** |
| Leading spaces / tabs | 0 |

Examples (all `_FAKE_000000xxxx` with one trailing space):

```
'_FAKE_0000000003 ' -> '_FAKE_0000000003'
'_FAKE_0000000780 ' -> '_FAKE_0000000780'
'_FAKE_0000000986 ' -> '_FAKE_0000000986'
```

`COUNT(DISTINCT BENEFICIARY_ACCOUNT)` in DuckDB treats `'_FAKE_0000000003 '`
and `'_FAKE_0000000003'` as two accounts → 2,590,877. An R pipeline that
applied `trimws()` / `strip.white = TRUE` collapses exactly 600 of the 57,139
padded IDs onto an existing ID → 2,590,277. The other 56,539 padded IDs remain
distinct after trimming, so they do not change the total.

## 3. Interpretation and next step

- Both numbers are **correct under their own definition**; neither is a data
  error. The original report's 2,590,877 counts raw string values, which is
  what `v11b_compute.py` and `v12_validate.py` actually executed.
- The discrepancy is fully explained, so it should be labelled
  **`DISCREPANCY DISCLOSED — explained (whitespace collapse)`**, not
  `unresolved` and not silently replaced with 2,590,277.
- Keep both counts visible. If a business-facing figure is needed, use
  2,590,877 with a footnote: "raw distinct values; 600 IDs differ from an
  existing ID only by a trailing space (2,590,277 after trimming)."
- Do **not** edit the frozen `VALIDATION_REPORT_N01_N07.md`. Record this in the
  follow-up layer only, as done here.

The N08 item itself stays `REPORTED — artifact pending` until the exact script,
output CSV and short report that produced 2,590,277 are committed to this
folder. This document supplies the missing cross-check, not Yee Syuen's
artifacts.
