# Follow-up drop folder — N08–N10 + pair-level probe (2026-11-18)

**Status: `REPORTED — artifact pending`.** Yee Syuen reported the results in chat; the files below are not yet in the repository, so nothing here is citable yet.

## What goes in this folder

| File | Required content |
|---|---|
| `n08_n10_followup.R` (or `.ipynb` / `.py`) | The exact script that produces the numbers. No manual edits between run and output. |
| `n08_n10_output.csv` (or `.json`) | One row per check: `check_id`, `metric`, `value`, `n`, `denominator`, `method`, `seed`. |
| `REPORT.md` | 10–20 lines: method, data window, seeds, and the explanation for any discrepancy. |
| `pairs_romance_*.csv` (optional) | Pair-level output behind the 494 figure, including the exclusivity flag. |

## REPORT.md must answer

1. **N08:** why the beneficiary account count is **2,590,277** here versus **2,590,877** in the reference — what exactly are the 600 rows?
2. **N09 / N10:** what was reproduced, on which denominator, with which package versions (R 4.6.0? data.table? DuckDB?).
3. **494 pairs:** the exact definition. Is it "pairs with **at least one** Romance-labelled transaction" or "Romance-only pairs"? State the denominator (1,293,631 distinct pairs).
4. **Seed / determinism:** how a reviewer reproduces the same output.

## Cross-check already supplied (2026-11-19)

`N08_duckdb_crosscheck.md` + `n08_duckdb_crosscheck.sql` + `n08_duckdb_crosscheck.csv`
record a live read-only query of the original `swift.duckdb` (DuckDB 2.0.0):
`COUNT(DISTINCT BENEFICIARY_ACCOUNT)` = **2,590,877**, matching the committed
`V_N07_accounts_recalc.csv`. The 600-account gap is explained: 57,139 distinct
beneficiary IDs carry a trailing space, and trimming collapses 600 of them onto
an existing ID, giving **2,590,277**. This is a whitespace-collapse discrepancy,
not a data error. Status should become `DISCREPANCY DISCLOSED — explained`,
but N08 stays `REPORTED — artifact pending` until the three core files below
are committed.

## Rules

- Do **not** edit `04_validation_and_outline/VALIDATION_REPORT_N01_N07.md`. The v12 report is frozen; this is a separate follow-up layer.
- Once the three core files are committed, update **root `README.md` §6.3** and **`04_validation_and_outline/SLIDE_MAP_19_to_17.md` §5** from `REPORTED — artifact pending` to `VERIFIED` (or `DISCREPANCY DISCLOSED` if the 600-row difference remains).
- If the 600-row difference cannot be explained, keep both counts visible and label the item **unresolved**. Do not pick one silently.
