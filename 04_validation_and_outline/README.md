# UMDAC Datathon 2026 — Validation & Slide Outline

**Built:** 2026-11-17 (validation compute runs: 2026-11-16) · **Mode:** source read-only; no existing package modified

## Purpose

1. **Task 1** — independently validate Analysis-Extension findings **N01–N07** against the original dataset and the v11 evidence CSVs (`VALIDATION_REPORT_N01_N07.md`).
2. **Task 2** — produce the team-shareable preliminary-round slide outline (`UMDAC_Datathon2026_Preliminary_Slide_Outline.md`).
3. Keep all new outputs separate from the Audit Package and the Analysis Extension.

## Source of truth

- Official CSV `swift_umdac_datathon_2026_fictitious_payment_data.csv` — SHA-256 `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`, 4,952,194,328 bytes, **never modified, never opened by row** here.
- Read-only derived store `swift.duckdb` (10,000,000 rows; epoch fingerprint re-verified) — the only data source queried.
- Compared against: `Analysis_Extension/evidence/*.csv` (v11) and `Audit_Package/audit/evidence/*.csv` (read-only).

## Commands

```
py -3.12 build/v12_validate.py         # full independent recomputation; writes validation_evidence/ + V_match_matrix.csv (~4 min)
py -3.12 build/v12b_tie_diagnostic.py  # MW tie-structure diagnostic; V_tie_structure*.csv (~2 min)
```

Environment: Python 3.12, DuckDB 2.0, pandas 3.1.1, numpy. Deterministic: bootstrap seeds 2026 (v12) and 42 (v11); sorted-array midranks are order-stable.

## Outputs

| File | Content |
|---|---|
| `VALIDATION_REPORT_N01_N07.md` | per-finding status, recalculated values, assumption checks, wording corrections |
| `UMDAC_Datathon2026_Preliminary_Slide_Outline.md` | 17 main slides + 5 backups; every slide: message / finding ID / evidence / visual / business read / caveat |
| `validation_evidence/V_match_matrix.csv` | 62 metric-level v11-vs-v12 checks — **59 PASS / 3 method-level z diffs** |
| `validation_evidence/V_N01…V_N07*.csv` | fresh contingency, medians + MW (plain & tie-corrected) + bootstrap CIs, top-100 composition, threshold enrichment, fat-finger concentration, romance frequency probe, hop profile + hop-3 test, fresh daily series, weekend test, Sun-vs-Sat weekly check, BIC concentration, pairs, accounts |
| `validation_evidence/V_tie_structure*.csv` | exact-tie diagnostics (largest run $10,000 × 35,650 rows; correction factor ~1e-7) |
| `validation_evidence/V_validation_summary.json` | machine-readable pass/fail counts and key statistics |

## Validation statuses (headline)

- **VERIFIED:** N02, N04, N06, N07
- **PARTIALLY VERIFIED (values verified; wording corrected in report):** N01 ("independent" → "practically negligible association"), N03 ("high-frequency" claim unsupported — probe shows below-average frequency), N05 ("duration driver" → association; hops 4–6 not estimable)
- **NOT VERIFIED / NOT REPRODUCIBLE:** none
- **Not in scope this round:** N08–N10 (awaiting validation), F-series (audit-verified)

## Limitations

1. Single validator, single pass — scripts are deterministic; a teammate re-run is the recommended second check.
2. 3 of 62 checks show z differences ≤ 0.03 on small groups from midrank-vs-row_number tie handling; both implementations agree on direction and every practical conclusion. v12's first tie-corrected variance contained a double-counting bug — found and fixed during this pass (final z_tie = z_plain to 2 decimals).
3. Bootstrap CI widths carry Monte-Carlo error of roughly ±1–2% of the bound width (10,000 resamples for group medians).
4. All tests are associational; no causal claims are made or implied anywhere.
5. The official Preliminary Round requirements document was not available in-session; the slide outline follows the team's 16-topic narrative provided with the task and flags where to re-map if the official rubric differs.

## Compliance

- Official 10M-row CSV: untouched (read-only chain only).
- Audit Package and Analysis Extension: untouched; all findings preserved as originally written — corrections live **only** in this folder's report and outline.
- No PPTX or dashboard artifacts generated (explicitly out of scope per task instructions).
