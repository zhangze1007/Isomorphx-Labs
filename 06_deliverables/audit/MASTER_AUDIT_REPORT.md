# MASTER AUDIT REPORT
## TEAM Σ ISOMORPH X — UMDAC Datathon 2026
### Independent Evidence, Data Integrity, Statistical & Presentation Audit

**Audit Date:** 19 November 2026  
**Auditor Role:** Independent Analytical Auditor (audit and correction specification only; zero PDF edits applied)  
**Audit Targets:**
- [Sigma_IsoMorph_X_Slides.pdf](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/Sigma_IsoMorph_X_Slides.pdf) — 19 pages (referred to in specification as `Updated_Sigma_IsoMorph_X_Slides.pdf`)
- [Sigma_IsoMorph_X_Dashboard.pdf](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/Sigma_IsoMorph_X_Dashboard.pdf) — 8 pages (referred to in specification as `Updated_Sigma_IsoMorph_X_Dashboard.pdf`)

**Companion Deliverable:** [CORRECTION_PLAN.md](file:///C:/Users/fucha/.gemini/antigravity/brain/ad2cbf8b-79ca-4667-86b6-68553d856498/CORRECTION_PLAN.md) (separate page-by-page correction specification)

---

## 0. Evidence Inventory & Data-Availability Boundary

All available project archives were extracted and inspected prior to auditing:
- **Private GitHub Repository (`isomorphx-labs-main.zip`, 240 files):** Extracted to `scratch/repo/isomorphx-labs-main/`. Contains Priority 1 scripts (`01_load_and_map.R`, `02_data_validation.R`, `03_exploratory_analysis.R`, `04_statistical_testing.R`, `v8_compute_and_export.py`, `v10_csv_identity_check.py`, `v10b_zip_identity_check.py`, `v11b_compute.py`, `v12_validate.py`, `v12b_tie_diagnostic.py`, SQL `01`–`07`), validation reports (`VALIDATION_REPORT_N01_N07.md`, `V_validation_summary.json`, `V_match_matrix.csv`, `STAGE2_IDENTITY_CHECK.md`, `MANIFEST.md`, `CHANGELOG.md`), business insights (`01_EXECUTIVE_SUMMARY.md`, `02_FINDING_BY_FINDING_ASSESSMENT.md`, `03_REAL_WORLD_RESEARCH.md`, `04_BUSINESS_INSIGHT_MATRIX.xlsx`, `FINDINGS_SUMMARY.xlsx`), Official Brief PDFs (5 documents), and all 7 evidence CSV directories.
- **Power BI Model (`UMDAC_Datathon_2026_Dashboard.pbix`):** All 12 analytical tables extracted to `scratch/pbix_tables/` and cross-checked cell-by-cell against `03_analysis_extension/evidence/` (0 numeric discrepancies across all 9 matched core tables; `rate_cis.csv` matches `D5_wilson_intervals.csv`).
- **Build & Chart Scripts:** Inspected [build_charts_slides_v3.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_charts_slides_v3.py), [build_charts_v2.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_charts_v2.py), and full extracted PDF text of all 27 pages.

> [!IMPORTANT]
> **Critical Validation Boundary (Missing Raw 10M-Row Data Files):**  
> The raw 4.95 GB CSV (`swift_umdac_datathon_2026_fictitious_payment_data.csv`), DuckDB database (`swift.duckdb`), and R binaries (`clean_data.rds`, `analysis_data.rds`) are **NOT included** in `isomorphx-labs-main.zip`. Consequently, **0 metrics** could be independently recomputed directly from raw row-level records during this audit. Every metric in Section G is therefore strictly classified into one of three achievable validation levels:
> 1. **Recomputed from Evidence CSVs (`CSV-RECOMPUTED`):** Derived aggregates, proportions, Wilson 95% CIs, Chi-square/Cramér's V, two-proportion z-tests, sums, ratios, and shares independently recomputed from authoritative evidence CSVs via [run_audit_recompute.py](file:///C:/Users/fucha/.gemini/antigravity/brain/ad2cbf8b-79ca-4667-86b6-68553d856498/scratch/run_audit_recompute.py).
> 2. **Source Evidence + Script Verified Only (`EVIDENCE-ONLY`):** Row-level metrics (medians, IQRs, quantiles, HHI/Gini, FX closure `12,045,967`, endpoint mismatch counts, bootstrap CIs, Mann-Whitney ranks) traced directly to exported evidence CSVs and verified for formula logic inside the original SQL/Python/R scripts, but blocked from raw 10M-row recomputation.
> 3. **Unresolved / Unverified (`UNRESOLVED`):** Metrics or claims missing from all evidence CSVs, uncalculated, or based on unopened external sources.

---

## A. Executive Audit Summary

All counts below are computed directly from Sections B–E and Section G of this report.

| Audit Dimension | Exact Count | Breakdown / Notes |
|---|---:|---|
| **Overall Audit Result** | **FAIL — NOT READY** | 7 Critical and 12 High unresolved issues require correction prior to submission |
| **Pages Reviewed** | **27** | 19 Slides (`Sigma_IsoMorph_X_Slides.pdf`) + 8 Dashboard pages (`Sigma_IsoMorph_X_Dashboard.pdf`) |
| **Page Ratings** | **1 PASS · 4 PASS WITH CAVEAT · 22 NEEDS CORRECTION** | `0 UNVERIFIED` pages; `0 NOT AUDITED` pages |
| **Total Metrics Checked (Section G)** | **56** | `M01`–`M56` covering global profile, routing, FX, duration, value tail, typologies, calendar, network, validation, and external/blocked claims |
| **Recomputed from Raw 10M Dataset** | **0** | Blocked: raw CSV, `swift.duckdb`, `clean_data.rds`, and `analysis_data.rds` absent from archive |
| **Independently Recomputed from Evidence CSVs** | **33** (+ **3** partially recomputed) | 33 fully recomputed (`CSV-RECOMPUTED`) + 3 hybrid (`M41`, `M43`, `M50`: derived ratios/means recomputed; underlying medians/counts/bootstraps `EVIDENCE-ONLY`) |
| **Traced to Source Evidence & Scripts Only** | **15** | Verified in exported repo CSVs + original SQL/Python/R code (`EVIDENCE-ONLY`); raw 10M-row re-execution blocked |
| **Unresolved / Unverified Metrics & Claims** | **5** | Repeat-pair-only median (`M51`), four-eyes ROI (`M53`), `SRC-09` unread content (`M54`), `SRC-10` publication date (`M55`), raw 10M-row re-execution (`M56`) |
| **Critical Issues** | **7** | `CRIT-01` through `CRIT-07` |
| **High-Priority Issues** | **12** | `HIGH-01` through `HIGH-12` |
| **Medium-Priority Issues** | **11** | `MED-01` through `MED-11` |
| **Low-Priority Issues** | **6** | `LOW-01` through `LOW-06` |
| **Total Issues Identified** | **36** | All 36 issues catalogued with evidence and mapped to exact pages |

**Main reasons the project is NOT READY for submission:**
1. **Material factual and denominator errors:** Slide 6 attaches `4.99%` endpoint mismatch to *gapped rows* and mixes last-entry `4.99%` with first-entry `95.17%` (`CRIT-01`); Slide 9 states *"Only 0.73% reach ≥ \$1M"* (confusing the `0.73%` labelled rate with the `1.30%` population share and contradicting Dashboard Page 5, `CRIT-02`); Dashboard Page 1 reports `767k hidden hops` instead of `767,204 gapped rows` (`831,251` total hidden hops) and both PDFs cite the broken single-character Unicode ellipsis `count("…")` instead of ASCII `'...'` (`CRIT-07`).
2. **Violations of mandatory validation rules and status chips:** Slides p. 5 and Dashboard pp. 1–2 retain the rejected claim *"Anomaly labels are generated independently of transaction type"*, and Dashboard p. 2 falsely claims every typology mirrors the `~4%` Covered baseline when scams sit at `0.12%–0.74%` Covered (`CRIT-03`). Dashboard p. 1 marks `D3` as `AUDIT` (omitting `PARTIALLY VERIFIED` N05 and attaching `(0 exceptions)` to `+150 s/hop`) and marks `D6` as `VERIFIED` despite `PARTIAL N03` (`CRIT-05`).
3. **Fabricated/non-existent source filenames & overclaimed validation scope:** Footers cite `V_N01_type_label_cramersV.csv` and `R11_home_currency_map.csv`, neither of which exists in the repository (`CRIT-04`). Slide 4 and Slide 17 conflate Stage-2 file-identity parsers with the single-validator 62-check validation pass (`CRIT-06`).
4. **Statistical, economic, and competition-rule compliance gaps:** Bank-pair `mean 7.7, median 1` is falsely attached to repeat pairs (`HIGH-01`); `+150 s/hop` implies constant linear causation (`HIGH-02`); `p = 0.067` is framed as proof of zero weekend risk (`HIGH-03`); unproven four-eyes ROI is claimed (`HIGH-04`); FTC `SRC-05` is mischaracterised (`HIGH-05`); `2023` is omitted from all date ranges (`HIGH-07`); and Slide 18 does not follow the competition's mandatory APA + full-URL citation rule (`HIGH-08`).

---

## B. Critical Issues

### CRIT-01 — Endpoint Mismatch Wrong Denominator (`4.99%` of Gapped Rows) & First/Last Endpoint Conflation

- **Severity:** Critical
- **Location:** Slides page 6 (`4.99%` stat callout); Dashboard page 3 (KPI 5)
- **Metric or claim:** Endpoint BIC mismatch rate (`4.99%`) and cross-country mismatch share (`95.17%`)
- **Current wording/value:** Slide 6: *"4.99% endpoint mismatch of gapped rows; 95.17% occur on cross-country routes"*. Dashboard Page 3 KPI 5: *"Endpoint Mismatch: 4.99% — 95.17% occur on cross-country routes"* (placed on Gapped Routing page with no 10M denominator).
- **Expected evidence:** Exact mismatch counts and denominators from `R19_endpoint_mismatch_counts.csv` and `06_anomaly_r19_a1_a2_rh1.sql`.
- **Evidence actually found:** `R19_endpoint_mismatch_counts.csv` and `06_anomaly_r19_a1_a2_rh1.sql` lines 8–34 show:
  - `rows_total = 10,000,000`
  - `first_entry_mismatch` (`ORDERING_BIC8 != first BIC8_PATH segment`) = `498,399 / 10,000,000` = **`4.98%`**
  - `last_entry_mismatch` (`BENEFICIARY_BIC8 != last BIC8_PATH segment`) = `499,265 / 10,000,000` = **`4.99%`**
  - `both_endpoints_mismatch` = `24,693 / 10,000,000` = **`0.247%`**
  - `first_mm: country differs` = `474,324 / 498,399` = **`95.17%`** of **first-entry mismatches**
  - `first_mm: endpoint absent from path` = `496,342 / 498,399` = **`99.59%`** of **first-entry mismatches**
  - `first_mm: QFLAG=N` = `37,959 / 498,399` = **`7.62%`** of first mismatches (`37,959 / 767,204 = 4.95%` of gapped rows — flat relative to the 7.67% population gapped rate).
  - *Provenance note:* Upstream team document `02_FINDING_BY_FINDING_ASSESSMENT.md` §5.6 accidentally paired `499,265 (4.99%)` with first-segment mismatch; Slide 6 then compounded that error by replacing the 10M denominator with *"of gapped rows"*.
- **Calculation or methodological concern:** Two distinct errors: (1) assigning an all-10M-row rate to the 767,204 gapped-row subpopulation (`4.99%` of 10M ≈ 499k rows, whereas `4.99%` of gapped rows would imply ~38k rows), and (2) pairing `last_entry_mismatch` (`4.99%`) with a conditional share (`95.17%`) computed exclusively on `first_entry_mismatch` (`4.98%`, `n = 498,399`).
- **Impact on interpretation:** Misleads judges into thinking endpoint substitution is specific to gapped routes (`QFLAG = N`), when R19 explicitly demonstrates endpoint mismatch is **flat across continuous and gapped routes** (`7.6%` QFLAG=N share among mismatches vs `7.67%` overall).
- **Recommended correction:** State exact all-row denominators and pair matching metrics: *"4.98% first-endpoint mismatch (498,399 / 10M rows; 95.17% cross-country) and 4.99% last-endpoint mismatch (499,265 / 10M rows); flat across continuous and gapped paths."*
- **Required source file or calculation:** `02_audit_package/audit/evidence/R19_endpoint_mismatch_counts.csv`; `02_audit_package/audit/sql/06_anomaly_r19_a1_a2_rh1.sql`.
- **Independently reproduced:** Partially (exact percentages and conditional ratios recomputed from `R19_endpoint_mismatch_counts.csv`; raw 10M-row counts traced to SQL script).
- **Final status:** Open

---

### CRIT-02 — Slide 9 Misstates `0.73%` Labelled Rate as Share of Rows Reaching `≥ $1M`

- **Severity:** Critical
- **Location:** Slides page 9 (subtitle); cross-document conflict with Dashboard page 5 (KPI 4 and Escalation Thresholds table)
- **Metric or claim:** Population share vs labelled anomaly rate for payments `≥ $1M`
- **Current wording/value:** Slide 9 subtitle: *"Only 0.73% reach ≥ \$1M, so large value alone is not proof of an anomaly."*
- **Expected evidence:** Row count, population share, labelled count, and labelled rate for `USD_AMOUNT >= 1,000,000` in `V_N02_labeled_share_by_threshold.csv`.
- **Evidence actually found:** `V_N02_labeled_share_by_threshold.csv` and `D4_log_amount_histogram.csv` (`b >= 6`: `122,555 + 7,287 + 264 + 32 + 3 = 130,141`):
  - Rows `≥ $1M`: `130,141 / 10,000,000` = **`1.3014%`** (`1.30%` of all rows)
  - Labelled rows `≥ $1M`: `953` (`489 + 302 + 128 + 31 + 3 = 953`)
  - Labelled rate among rows `≥ $1M`: `953 / 130,141` = **`0.7323%`** (`0.73%`, Wilson 95% CI `[0.69%, 0.78%]`).
  - Dashboard Page 5 correctly reports `≥ $1M Tail Rate: 0.73% (953 / 130,141 rows)` and `1.3% volume`.
- **Calculation or methodological concern:** Conflates $P(\text{Labelled} \mid \text{Amount} \ge \$1\text{M}) = 0.73\%$ with $P(\text{Amount} \ge \$1\text{M}) = 1.30\%$.
- **Impact on interpretation:** Directly contradicts Dashboard Page 5 and undermines the core logic of the sentence (the reason large value alone is not proof of an anomaly is that **only 0.73% of payments `≥ $1M` are labelled**, NOT that only 0.73% of payments reach `$1M`).
- **Recommended correction:** Replace Slide 9 subtitle sentence with: *"At ≥ \$1M (1.30% of all rows), only 0.73% are labelled (953 / 130,141), so large value alone is not proof of an anomaly."*
- **Required source file or calculation:** `04_validation_and_outline/validation_evidence/V_N02_labeled_share_by_threshold.csv`; `03_analysis_extension/evidence/D4_log_amount_histogram.csv`.
- **Independently reproduced:** Yes (recomputed identically from both `V_N02_labeled_share_by_threshold.csv` and `D4_log_amount_histogram.csv`).
- **Final status:** Open

---

### CRIT-03 — Violation of Mandatory N01 Wording ("Independent of Transaction Type") & False Covered-Share Baseline Claim

- **Severity:** Critical
- **Location:** Slides page 5 (`RULE`); Dashboard page 1 (`Business-Rule Register`, D2); Dashboard page 2 (`RECONSTRUCTED RULE` and Chart 2 subtitle)
- **Metric or claim:** Statistical relationship between `ANOMALY_TYPE` and `TRANSACTION_TYPE_CODE`, and per-typology transaction-type mix
- **Current wording/value:**
  - Slide 5 `RULE` & Dashboard p. 2 `RECONSTRUCTED RULE`: *"Anomaly labels are generated independently of transaction type."*
  - Dashboard p. 1 Register `D2`: *"Direct ⇔ 2 banks; labels independent (V = 0.0032)"*.
  - Dashboard p. 2 Chart 2 subtitle: *"Every typology mirrors the ~63% / 33% / 4% baseline"*.
- **Expected evidence:** `V_N01_type_anomaly_contingency.csv`, `V_N01_effect_summary.csv`, `stat_chisquare_results.csv`, and `VALIDATION_REPORT_N01_N07.md` §N01.
- **Evidence actually found:**
  1. Recomputed from `V_N01_type_anomaly_contingency.csv` (3×7 table, $N = 10,000,000$): $\chi^2 = 204.2574$, $df = 12$, $p < 10^{-36}$, Cramér's $V = 0.003196$, $\min(\text{expected}) = 13.19$. Binary 3×2 table (`stat_chisquare_results.csv`): $\chi^2 = 86.0171$, $df = 2$, $p = 2.10 \times 10^{-19}$, $V = 0.002933$. Both tests **reject exact mathematical independence**. `VALIDATION_REPORT_N01_N07.md` §N01 and `02_FINDING_BY_FINDING_ASSESSMENT.md` §2.2 explicitly prohibit the word *"independent"* and mandate *"practically negligible association"*.
  2. Within the 7,006 labelled rows (`V_N01_type_anomaly_contingency.csv`, 3×6 table, $\chi^2 = 189.07$, $df = 10$, $p = 3.06 \times 10^{-35}$, $V = 0.1162$): **Covered shares do NOT mirror the 4.16% baseline for scam typologies**:
     - `ROMANCE_SCAM`: **0.12%** Covered (`3 / 2,476`), 60.34% Direct, 39.54% Indirect
     - `ACCOUNT_REPLACEMENT_SCAM`: **0.46%** Covered (`3 / 649`), 68.26% Direct, 31.28% Indirect
     - `CEO_SCAM`: **0.74%** Covered (`7 / 945`), 62.65% Direct, 36.61% Indirect
     - `FAT_FINGER_MISTAKE`: **4.54%** Covered (`88 / 1,940`), 65.52% Direct, 29.95% Indirect
     - `DUPLICATE_PAYMENT`: **4.57%** Covered (`31 / 679`), 60.09% Direct, 35.35% Indirect
     - `CUSTOMER_RECALL`: **4.73%** Covered (`15 / 317`), 58.99% Direct, 36.28% Indirect
     - That 35× drop in Covered share among scam typologies is the exact mathematical driver of Covered's lower overall labelled rate (`0.0353%` vs `0.0695%` Direct and `0.0756%` Indirect)!
- **Calculation or methodological concern:** Asserting statistical independence when the team's own $\chi^2$ test yields $p < 10^{-18}$ is factually false; asserting every typology mirrors the `~4%` Covered baseline contradicts the plotted contingency table.
- **Impact on interpretation:** Hands a quantitatively rigorous judge two directly refutable statements on the very first finding page, while concealing an actual structural nuance (scam labels rarely appear on Covered payments — only 13 scam rows across 415,962 Covered payments — whereas operational errors appear at baseline Covered proportions).
- **Recommended correction:** Replace *"independently"* with *"show no practically meaningful overall association with transaction type (V = 0.0032; formal χ² rejects exact independence at n = 10M, effect ≈ 0)"*. On Dashboard p. 2 Chart 2, replace the subtitle with: *"Direct/Indirect shares remain near 60–68% / 30–40%, while Covered drops to 0.1%–0.7% on scam labels vs 4.5%–4.7% on process errors (overall V = 0.0032)."*
- **Required source file or calculation:** `V_N01_type_anomaly_contingency.csv`; `V_N01_effect_summary.csv`; `stat_chisquare_results.csv`; `VALIDATION_REPORT_N01_N07.md` §N01.
- **Independently reproduced:** Yes (all three $\chi^2$ tables, Cramér's $V$ values, and all 21 cell percentages independently recomputed from `V_N01_type_anomaly_contingency.csv`).
- **Final status:** Open

---

### CRIT-04 — Non-Existent Source Filenames Cited in Footers

- **Severity:** Critical
- **Location:** Slides pages 5 and 7; Dashboard pages 2 and 4
- **Metric or claim:** Authoritative source CSV citations in page footers
- **Current wording/value:**
  - Slide 5 & Dashboard p. 2 footer: `Source: V_N01_type_label_cramersV.csv`
  - Slide 7 & Dashboard p. 4 footer: `Source: ... R11_home_currency_map.csv`
- **Expected evidence:** Existence of cited filenames in the repository.
- **Evidence actually found:** Recursive inventory of all 240 files in `isomorphx-labs-main.zip` confirms **neither file exists**:
  - `V_N01_type_label_cramersV.csv` → **MISSING**. Actual files are `04_validation_and_outline/validation_evidence/V_N01_effect_summary.csv` and `V_N01_type_anomaly_contingency.csv` (plus `03_analysis_extension/evidence/D1_type_anomaly_contingency.csv`).
  - `R11_home_currency_map.csv` → **MISSING**. Actual file is `02_audit_package/audit/evidence/F2_home_currency_AUD_tiebreak.csv` (228 rows).
- **Calculation or methodological concern:** Direct breach of Audit Principle §2.5 (*"Do not fabricate source file names"*) and chain-of-custody traceability.
- **Impact on interpretation:** If a judge inspects the repository or asks for those exact files, they will not be found, damaging credibility on data governance.
- **Recommended correction:** Replace `V_N01_type_label_cramersV.csv` with `V_N01_effect_summary.csv; V_N01_type_anomaly_contingency.csv`, and replace `R11_home_currency_map.csv` with `F2_home_currency_AUD_tiebreak.csv` across all four affected pages.
- **Required source file or calculation:** Repository file inventory (`isomorphx-labs-main.zip`).
- **Independently reproduced:** Yes (verified via exhaustive recursive filename scan).
- **Final status:** Open

---

### CRIT-05 — Overstated Verification Status Chips & False Zero-Exception Closure Claim on `+150 s/hop`

- **Severity:** Critical
- **Location:** Dashboard page 1 (top chip `AUDIT-VERIFIED · 59/62`; Business-Rule Register rows `D3` and `D6`); Dashboard page 3 (top chip `AUDIT-VERIFIED · F02/F06`)
- **Metric or claim:** Page-level and rule-level verification statuses; scope of `(0 exceptions)` on D3
- **Current wording/value:**
  - Dashboard p. 1 top chip: `AUDIT-VERIFIED · 59/62`
  - Dashboard p. 1 Register `D3`: `hidden_hops = count("…") · +150 s/hop (0 exceptions)` with status `AUDIT`
  - Dashboard p. 1 Register `D6`: `FF 71× · CEO 5.6× · Romance 0.03× median` with status `VERIFIED`
  - Dashboard p. 3 top chip: `AUDIT-VERIFIED · F02/F06`
- **Expected evidence:** Finding verification statuses in `VALIDATION_REPORT_N01_N07.md` and `04_BUSINESS_INSIGHT_MATRIX.xlsx → FINDING_ASSESSMENT`.
- **Evidence actually found:**
  - `F02` (hidden-hop `'...'` count identity) is `AUDIT-VERIFIED` (0 exceptions), **but** `N05` (hidden-hop duration gradient and hop-3 anomaly rate, which occupies half of Dashboard p. 3) is **`PARTIALLY VERIFIED`** (`VALIDATION_REPORT_N01_N07.md` p. 1). Placing `(0 exceptions)` immediately after `+150 s/hop` implies a deterministic `+150 s` per-hop duration identity, which is false (actual median differences vary from `+153 s` to `+50 s` and decline at hops 5–6).
  - `N03` (Romance scam, displayed on Dashboard p. 6 and summarized in Dashboard p. 1 Register `D6`) is **`PARTIALLY VERIFIED`**. Dashboard p. 6 correctly carries the chip `VERIFIED N02/N04 · PARTIAL N03`, directly contradicting Dashboard p. 1's `VERIFIED` tag for `D6`.
  - Dashboard p. 1's blanket chip `AUDIT-VERIFIED · 59/62` violates Flag D (§5): *"Do not use a general 'AUDIT-VERIFIED' label to imply that every claim on that page has been independently verified."*
- **Calculation or methodological concern:** Silent upgrading of `PARTIALLY VERIFIED` findings to `AUDIT` / `VERIFIED` violates Audit Principle §2.2, and conflating a deterministic routing identity (`0 exceptions`) with an empirical median trend (`+150 s/hop`) misrepresents the nature of the rule.
- **Impact on interpretation:** Overstates analytical certainty on the executive landing page and creates a visible internal contradiction between Dashboard Page 1 and Dashboard Page 6.
- **Recommended correction:**
  - Dashboard p. 1 top chip: change to `MIXED STATUS · 59/62 PASS (SEE REGISTER)`.
  - Dashboard p. 1 `D3` row: change rule text to `hidden_hops = count("...") (0 exceptions); duration 140→505.5 s (1–4 hops)` and status to `AUDIT / PARTIAL`.
  - Dashboard p. 1 `D6` row: change status from `VERIFIED` to `VERIFIED / PARTIAL` (matching Dashboard p. 6).
  - Dashboard p. 3 top chip: change to `AUDIT F02/F06 · PARTIAL N05`.
- **Required source file or calculation:** `VALIDATION_REPORT_N01_N07.md`; `04_BUSINESS_INSIGHT_MATRIX.xlsx`.
- **Independently reproduced:** Yes (verified directly against authoritative status registers).
- **Final status:** Open

---

### CRIT-06 — Conflation of Stage-2 File-Identity Readers with Single-Validator 62-Check Pass & "Zero Unverified Findings" Overstatement

- **Severity:** Critical
- **Location:** Slides page 4 (subtitle, KPI 4, non-pass explanation) and page 17 (`CAN ESTABLISH` bullet 4); Dashboard page 1 (KPI 5)
- **Metric or claim:** Meaning of "5 independent readers", validation independence of the 59/62 checks, scope of "zero unverified findings", and magnitude `|Δz| ≤ 0.03`
- **Current wording/value:**
  - Slide 4 subtitle: *"Five independent readers verified the 10M-row dataset, passing 59 of 62 checks with zero unverified findings."*
  - Slide 4 KPI 4: *"5 independent readers — byte-identical 10M-row reads across team tools"*.
  - Slide 4 body: *"The three non-passes come from rank tie-handling differences (|Δz| ≤ 0.03)"*.
  - Slide 17: *"Evidence-based rule reconstruction across 5 independent readers"*.
  - Dashboard p. 1 KPI 5: *"59 / 62 — 5 readers · 3 tie Δz ≤ 0.03"*.
- **Expected evidence:** `STAGE2_IDENTITY_CHECK.md`, `v10_csv_identity_check.py`, `v10b_zip_identity_check.py`, `VALIDATION_REPORT_N01_N07.md`, `V_match_matrix.csv`, `v12_validate.py`.
- **Evidence actually found:**
  1. **What Stage 2 actually checked (`STAGE2_IDENTITY_CHECK.md`):** Stage 2 ran **5 integrity checks** (hashes + row counts) using **4 software parsers** (`pandas 3.1.1` & Python `csv` on the ZIP; `DuckDB 2.0` & `Polars` on the byte-identical CSV — DuckDB failed direct ZIP dialect sniffing and Polars lacked ZIP support; teammate's R `data.table` was a 5th tool in separate scripts). Those parsers checked **file identity and 10,000,000 row count ONLY** — they did NOT reconstruct business rules or run the 62 analytical checks!
  2. **Who ran the 62 checks (`VALIDATION_REPORT_N01_N07.md` line 171):** Explicitly states **"Single validator, single pass — for submission-grade assurance, a second pass by a teammate on a fresh environment is recommended."** Equating file-identity reads with independent multi-reader rule validation directly violates §6 Slide 4 (*"Do not equate reading the same dataset with independently validating every analytical result"*).
  3. **"Zero unverified findings":** `VALIDATION_REPORT_N01_N07.md` lines 155–157 and `02_FINDING_BY_FINDING_ASSESSMENT.md` §6 classify **N08, N09, and N10 as `AWAITING VALIDATION`** (unverified). Only among the 7 audited findings `N01–N07` were `0` rated `NOT VERIFIED`.
  4. **`|Δz| ≤ 0.03` accuracy (`V_match_matrix.csv`):** The 3 non-passing z checks had `|Δz| = 0.021–0.028`, **but** two *passing* z checks exceeded `0.03`: `mw_z_CEO_SCAM` (`17.616` vs `17.654`, **`|Δz| = 0.038`**) and `mw_z_FAT_FINGER_MISTAKE` (`36.062` vs `36.109`, **`|Δz| = 0.047`**) — they passed only because `reg()` used a relative tolerance `0.5% × |z|`. Furthermore, `V_tie_structure.csv` proves tie-variance correction itself changed `z` by `< 0.00001` (`var_tie/var_plain = 0.9999999`); the `0.021–0.047` shift came from `row_number()` vs midranks plus a reference-population mismatch (`n2 = N - n1` in v11 vs `n2 = n_unlabeled` in v12 inside a 10M-row global rank pool; see `HIGH-12`).
- **Calculation or methodological concern:** Overstates analytical independence, misstates the scope of unverified findings, and slightly understates max `|Δz|` while misattributing the cause purely to tie-variance handling.
- **Impact on interpretation:** Creates an exaggerated assurance claim that collapses if a judge reads `STAGE2_IDENTITY_CHECK.md` or `VALIDATION_REPORT_N01_N07.md` §Limitations.
- **Recommended correction:** Separate the two facts cleanly: *"File-identity check confirmed byte-identical 10M-row reads across 5 tool paths (SHA-256/CRC32 verified); a separate single-validator recomputation pass (`v12`) passed 59 of 62 checks across N01–N07 (0 NOT VERIFIED; 3 small-group MW z differences of |Δz| ≤ 0.028 from ranking/reference-group formulation; N08–N10 await validation)."* Remove *"across 5 independent readers"* from Slide 17.
- **Required source file or calculation:** `STAGE2_IDENTITY_CHECK.md`; `VALIDATION_REPORT_N01_N07.md`; `V_match_matrix.csv`; `v12_validate.py`.
- **Independently reproduced:** Yes (all 62 match-matrix rows and z-deltas recomputed; scripts audited line-by-line).
- **Final status:** Open

---

### CRIT-07 — Broken Route Ellipsis Literal (`"…"` vs `"..."`) & Dashboard KPI Unit Error (`767k hidden hops` vs `767,204 gapped rows`)

- **Severity:** Critical
- **Location:** Slides page 6 (`RULE`); Dashboard page 1 (KPI 4, `D3` Register); Dashboard page 3 (`RECONSTRUCTED RULE`, KPI 2)
- **Metric or claim:** Reconstructed hidden-hop string formula and executive KPI count of hidden hops vs gapped rows
- **Current wording/value:**
  - Slide 6 `RULE` & Dashboard p. 1 `D3` & Dashboard p. 3 `RULE`: `hidden_hops = count("…" in route string)` (single-character Unicode horizontal ellipsis `U+2026`)
  - Dashboard p. 3 KPI 2: `767,204 rows carry “…” markers`
  - Dashboard p. 1 KPI 4: `12.05M FX + 767k hidden hops`
- **Expected evidence:** Exact delimiter token in `BIC8_PATH` (`01_structural_identities_r1_r10.sql`, `03_residual_gapped_r4.sql`, `v12_validate.py`, `R7_duration_max_row.csv`) and sum of hidden hops from `V_N05_gap_hop_profile.csv`.
- **Evidence actually found:**
  1. **Exact ellipsis literal:** `01_structural_identities_r1_r10.sql` lines 83 & 99 (`strpos(BIC8_PATH, '...')`, `replace(BIC8_PATH, '...', '')`), `03_residual_gapped_r4.sql` line 301 (`WHERE a <> '...'`), `v12_validate.py` line 226 (`string_split(BIC8_PATH, '...')`), and raw `BIC8_PATH` in `R7_duration_max_row.csv` (`0022ESM0;...;0010DEF0`) all prove the dataset uses **three ASCII period characters `'...'`**, NOT the Unicode single character `'…'`.
  2. **Hidden hops vs gapped rows:** Recomputing from `V_N05_gap_hop_profile.csv`:
     - **Gapped payment rows (`CONTINUITY_QFLAG = 'N'`):** `708,037 + 54,648 + 4,188 + 302 + 28 + 1` = **`767,204` rows** (`7.67%` of 10M)
     - **Total hidden hops (`'...'` markers):** `1(708,037) + 2(54,648) + 3(4,188) + 4(302) + 5(28) + 6(1)` = **`831,251` hidden hops**.
- **Calculation or methodological concern:** (1) Running `count("…")` on the raw CSV returns `0` on every row, failing the competition rubric's reproducibility criterion (*"specific enough that another team could use them to reproduce the behaviour in the data"*). (2) Labeling `767k` as *"hidden hops"* undercounts total hidden hops by `64,047` (`7.7%`) due to unit confusion between rows and hops.
- **Impact on interpretation:** Breaks exact rule reproducibility and misstates a headline KPI unit on Dashboard Page 1.
- **Recommended correction:** Replace `"…"` with exact ASCII `"..."` in all rule expressions (`hidden_hops = count("..." in BIC8_PATH)` / `carry "..." markers`), and change Dashboard Page 1 KPI 4 subtitle to `12.05M FX + 767k gapped rows (831k hidden hops)`.
- **Required source file or calculation:** `01_structural_identities_r1_r10.sql`; `03_residual_gapped_r4.sql`; `V_N05_gap_hop_profile.csv`.
- **Independently reproduced:** Yes (total `831,251` hidden hops recomputed from `V_N05_gap_hop_profile.csv`; `'...'` literal verified in SQL/Python/CSV).
- **Final status:** Open

---

## C. High-Priority Issues

### HIGH-01 — Flag A: Bank-Pair Mean/Median Attached to Repeat Pairs (Mathematically Impossible Median 1)

- **Severity:** High
- **Location:** Slides page 12 (`RULE`); Dashboard page 8 (KPI 5)
- **Metric or claim:** Mean and median transactions per bank pair (`7.7` and `1`)
- **Current wording/value:** Slide 12 `RULE`: *"623,167 repeat pairs carry 93.3% of rows (mean 7.7, median 1)."* Dashboard Page 8 KPI 5: *"Rows / Pair: 7.7 / 1 — Mean 7.7 · median 1 · max 20,005"*.
- **Expected evidence:** Pair frequency distribution split across all distinct pairs vs repeated pairs (`count >= 2`) from `D3_repeat_pair_share.csv`, `V_N07_pairs_recalc.csv`, and `v12_validate.py`.
- **Evidence actually found:** From `V_N07_pairs_recalc.csv` and `v12_validate.py` lines 321–333:
  - All distinct `(ORDERING_BIC8, BENEFICIARY_BIC8)` pairs: **`1,293,631`** (`10,000,000` rows) → **mean = `7.730` (`7.7`)**, **median = `1.0`** (verified in SQL line 332 across all pairs).
  - Singleton pairs (`count = 1`): `1,293,631 - 623,167` = **`670,464` pairs** (`51.83%` of all pairs; `670,464` rows = `6.705%` of rows). Because `> 50%` of all distinct pairs are singletons, the all-pairs median is necessarily `1`.
  - Repeated pairs (`count >= 2`): **`623,167` pairs** (`48.17%` of all pairs), carrying **`9,329,536` rows** (`93.295%` of all rows) → **mean = `9,329,536 / 623,167` = `14.971` (`15.0`)**.
  - **Median for repeated pairs only:** `UNVERIFIED — SOURCE OR CALCULATION NOT CONFIRMED` (absent from all evidence CSVs; requires raw 10M-row dataset). *(Note: `VALIDATION_REPORT_N01_N07.md` line 151 erroneously printed `median pair size ≈ 7 rows` in prose despite its own `V_N07_pairs_recalc.csv` outputting `1.0`.)*
- **Calculation or methodological concern:** Attaching the all-pairs mean (`7.7`) and median (`1`) directly inside a parenthetical modifying *"623,167 repeat pairs"* is mathematically impossible (`count >= 2` cannot have median `1`, and its mean is `15.0`, not `7.7`).
- **Impact on interpretation:** Understates corridor concentration within active repeat pairs by ~2× (`7.7` vs `15.0` rows/pair) and signals carelessness with denominators.
- **Recommended correction:** Slide 12: *"Across all 1,293,631 distinct pairs (mean 7.7, median 1; 670,464 singletons), 623,167 repeat pairs (count ≥ 2) carry 93.3% of rows (repeat-pair mean 15.0; max 20,005)."* Dashboard Page 8 KPI 5: label explicitly as *"Rows / Pair (All 1.29M): 7.7 / 1 — All pairs mean 7.7, med 1 · repeat mean 15.0"*.
- **Required source file or calculation:** `V_N07_pairs_recalc.csv`; `D3_repeat_pair_share.csv`; raw 10M-row file if repeat-pair-only median is desired.
- **Independently reproduced:** Partially (all-pairs mean `7.73`, singleton count `670,464`, repeat-pair mean `14.97`, and repeat share `93.30%` recomputed; repeat-pair-only median blocked by missing raw data).
- **Final status:** Requires team confirmation (if repeat-pair-only median is wanted; confirmed wording fix above is ready immediately)

---

### HIGH-02 — Flag B: Linear & Causal `+150 s / hop` Claim & Missing Gapped-Only Population Scope

- **Severity:** High
- **Location:** Slides pages 8 (`RULE`, `ECONOMICS`) and 14 (`EVIDENCE IN DATA`); Dashboard pages 1 (`D3 Register`) and 3 (`RECONSTRUCTED RULE`, KPI 3, `ECONOMIC LOGIC`)
- **Metric or claim:** Hidden-hop duration relationship (`+150 s/hop`) and causal mechanism wording
- **Current wording/value:**
  - Dashboard p. 3 `RULE`: *"Each hidden hop adds ≈ 150 s median latency"*; KPI 3: *"Duration Step / Hop: ≈ +150 s"*.
  - Slide 14: *"Hidden hops add roughly 150 s median latency each"*.
  - Slide 8 `ECONOMICS` & Dashboard p. 3 `ECONOMIC LOGIC`: *"Each added correspondent bank introduces sanctions screening, batch queueing, and cut-off delays"* / *"every hop adds AML screening, queueing & cut-off friction"*.
- **Expected evidence:** `V_N05_gap_hop_profile.csv`, `D1_gap_extra_profile.csv`, `R13_duration_ladder_definitions.csv`, and `VALIDATION_REPORT_N01_N07.md` §N05.
- **Evidence actually found:** From `V_N05_gap_hop_profile.csv` (strictly within the **767,204 gapped rows** where `CONTINUITY_QFLAG = 'N'`, `extra_hops = hidden hops`):
  - 1 hidden hop (`n = 708,037`): `140.0 s`
  - 2 hidden hops (`n = 54,648`): `293.0 s` (`+153.0 s` vs hop 1)
  - 3 hidden hops (`n = 4,188`): `455.5 s` (`+162.5 s` vs hop 2)
  - 4 hidden hops (`n = 302`): `505.5 s` (`+50.0 s` vs hop 3 — **step drops by two-thirds**)
  - 5 hidden hops (`n = 28`): `382.0 s` (`-123.5 s`)
  - 6 hidden hops (`n = 1`): `52.0 s` (`-330.0 s`)
  - No linear regression was fitted anywhere in the scripts (`v11b_compute.py`, `v12_validate.py`, `04_statistical_testing.R` only ran Spearman $\rho = 0.235$ across all 10M rows on `PARTICIPANT_COUNT`). Meanwhile, across all 10M rows (`R13_duration_ladder_definitions.csv`), pooled median durations by `PARTICIPANT_COUNT` are `39 s` (2), `126 s` (3), `418 s` (4), `590 s` (5).
- **Calculation or methodological concern:** Implies a constant linear causal addition (`+150 s` per hop) unsupported by any regression model and contradicted by the `+50.0 s` step at hop 4 and declines at hops 5–6; also omits that these medians describe **hidden hops within gapped paths only (7.67% of data)**.
- **Impact on interpretation:** Violates Flag B and `VALIDATION_REPORT_N01_N07.md` §N05's mandatory non-causal wording.
- **Recommended correction:** Adopt the non-linear, scoped, associational wording on Slide 8, Slide 14, Dashboard p. 1, and Dashboard p. 3: *"Within the 767,204 gapped paths, median settlement duration increases non-linearly with hidden-hop count, rising from 140.0 s (1 hop) to 293.0 s (2), 455.5 s (3), and 505.5 s (4; small-n declines at hops 5–6)."* Frame correspondent screening/queueing explicitly as *"Real-world context (CPMI SRC-08): additional intermediaries may introduce screening, queueing, and cut-off delays."*
- **Required source file or calculation:** `V_N05_gap_hop_profile.csv`; `R13_duration_ladder_definitions.csv`.
- **Independently reproduced:** Yes (all adjacent differences recomputed from `V_N05_gap_hop_profile.csv`; absence of regression verified across all repo scripts).
- **Final status:** Open

---

### HIGH-03 — Flag E: Non-Significant Weekend Test (`p = 0.067`) Presented as Proof of Equal Risk + Causal EU–US Overlap Claim

- **Severity:** High
- **Location:** Slides pages 11 (headline, `RULE`) and 14 (`OPERATING RHYTHM`); Dashboard page 7 (`RECONSTRUCTED RULE`, `ECONOMIC LOGIC`, Chart 3 & Chart 4 subtitles)
- **Metric or claim:** Statistical interpretation of weekend vs weekday labelled rates (`z = 1.84, p = 0.067`) and 15:00 UTC peak cause
- **Current wording/value:**
  - Slide 11 headline: *"CALENDAR DRIVES VOLUME, NOT WEEKEND RISK"*
  - Slide 14: *"Neither alters error or fraud rates."*
  - Dashboard p. 7 `RULE`: *"Calendar drives operational volume (3.25× weekday/weekend; 2.69× intraday), not risk"*
  - Dashboard p. 7 Chart 4 subtitle: *"Overlapping CIs confirm calendar is not an independent risk signal"*
  - Dashboard p. 7 Chart 3 subtitle: *"Shaded EU–US trading overlap drives 15:00 UTC peak"*
- **Expected evidence:** `V_N06_weekend_vs_weekday.csv`, `D2_daily_series.csv`, `stat_chisquare_results.csv`, and Flag E rules (§5).
- **Evidence actually found:**
  - Recomputed from `D2_daily_series.csv` (93 days): Weekday `6,174 / 8,881,524` = `0.0695%` (Wilson `[0.0678%, 0.0713%]`); Weekend `832 / 1,118,476` = `0.0744%` (Wilson `[0.0695%, 0.0796%]`); pooled two-sided two-proportion $z = 1.8351$, $p = 0.066486$.
  - Sensitivity excluding the 2 partial boundary days (`2023-04-30` & `2023-07-31`, 91 full days): Weekday `0.0695%` vs Weekend `0.0745%`, $z = 1.8856$, $p = 0.059346$ — still non-significant at $\alpha = 0.05$, yet even closer to `0.05`.
  - In `stat_chisquare_results.csv`, 7-day DOW × Labelled ($\chi^2 = 30.56, df = 6, p = 3.08 \times 10^{-5}, V = 0.00175$) and 24-hour Hour × Labelled ($\chi^2 = 115.62, df = 23, p = 2.53 \times 10^{-14}, V = 0.00340$) reject exact uniformity with negligible effect sizes.
  - No dataset field identifies trading-session origin; the EU–US overlap explanation is purely contextual interpretation.
- **Calculation or methodological concern:** Treating $p = 0.067$ as *"confirming"* equal risk or *"neither alters rates"* commits the classic statistical fallacy of accepting the null hypothesis; attributing `15:00 UTC` to EU–US overlap with *"drives"* asserts unproven causation on synthetic data.
- **Impact on interpretation:** Overstates what a borderline non-significant test (`p = 0.0665`, `0.0593` on full days) proves and violates Flag E & §8.4.
- **Recommended correction:** Reframe to *"Calendar strongly shapes volume; no statistically significant weekend risk uplift is detected (0.0744% vs 0.0695%; two-sided z = 1.84, p = 0.067; difference = +0.0049 pp, not significant at α = 0.05)"*. On Chart 4: *"Overlapping 95% Wilson CIs and p = 0.067 do not establish a statistically significant weekend risk uplift (not proof of identical rates)."* On Chart 3: *"15:00 UTC peak aligns contextually with EU–US market overlap hours (observational context, not proven causation)."*
- **Required source file or calculation:** `V_N06_weekend_vs_weekday.csv`; `D2_daily_series.csv`; `stat_chisquare_results.csv`.
- **Independently reproduced:** Yes (both 93-day and 91-full-day two-proportion $z$, $p$, and Wilson CIs independently recomputed).
- **Final status:** Open

---

### HIGH-04 — Unsupported Four-Eyes ROI & Risk-Reduction Claims

- **Severity:** High
- **Location:** Slides page 9 (`ECONOMICS`); Dashboard page 5 (`ECONOMIC LOGIC`)
- **Metric or claim:** Return on investment (ROI) and risk-reduction efficacy of four-eyes review on the 299 payments `≥ $100M`
- **Current wording/value:**
  - Slide 9 `ECONOMICS`: *"...making four-eyes tail checks high-ROI."*
  - Dashboard p. 5 `ECONOMIC LOGIC`: *"...four-eyes checks on 299 extreme rows deliver massive risk-reduction ROI (BCBS)."*
- **Expected evidence:** Quantitative cost/benefit ROI calculation and supporting quote from BCBS `SRC-07`.
- **Evidence actually found:** Zero cost, staffing, false-positive friction, or ROI calculations exist anywhere in the repository (`01`–`06`). BCBS `SRC-07` (*Principles for Operational Resilience*, `03_REAL_WORLD_RESEARCH.md` lines 80–89) provides a qualitative resilience framework for operational-risk events and does **not** quantify four-eyes ROI.
- **Calculation or methodological concern:** Directly breaches §6 Slide 16 (*"Do not claim measurable risk reduction or ROI unless the project actually calculates it"*) and §7 Dashboard Page 5 item 8 (*"Confirm the operational recommendation does not imply proven ROI"*).
- **Impact on interpretation:** Claims unproven commercial/financial returns and misattributes an uncalculated ROI figure to BCBS.
- **Recommended correction:** Replace ROI assertions with exact dataset review-surface math + external frame: *"Reviewing the 299 rows ≥ \$100M (~3.2/day over 93 days) covers 162 labelled extreme-tail rows (54.18% labelled), offering a compact proposed review surface consistent with BCBS operational-resilience governance (SRC-07; actual operational ROI not calculated)."*
- **Required source file or calculation:** `V_N02_labeled_share_by_threshold.csv`; `03_REAL_WORLD_RESEARCH.md` (`SRC-07`).
- **Independently reproduced:** Yes (verified absence of any ROI model in repository and inspected `SRC-07` text).
- **Final status:** Open

---

### HIGH-05 — Flag F: Mischaracterization of FTC `SRC-05` Romance Scam Evidence ("Retail Personal-Balance Limits")

- **Severity:** High
- **Location:** Slides pages 10 (`ECONOMICS`) and 14 (`INCENTIVES BEHIND ANOMALIES`); Dashboard page 6 (`ECONOMIC LOGIC`)
- **Metric or claim:** Attribution of synthetic romance scam small amounts (`$109.45` median) to *"retail personal-balance limits (FTC SRC-05)"*
- **Current wording/value:**
  - Slide 10 `ECONOMICS`: *"...whereas romance scams face retail personal-balance limits (FTC SRC-05)."*
  - Slide 14: *"...while romance scams face retail balance caps."*
  - Dashboard p. 6 `ECONOMIC LOGIC`: *"...romance scams hit retail balances (FTC)."*
- **Expected evidence:** Exact verified text of FTC `SRC-05` in `03_REAL_WORLD_RESEARCH.md` and `02_FINDING_BY_FINDING_ASSESSMENT.md` §4.3.4.
- **Evidence actually found:** `03_REAL_WORLD_RESEARCH.md` lines 65–70 quotes FTC `SRC-05` (Emma Fletcher, 9 Feb 2023):
  - Overall median reported loss: **`$4,400`**
  - Gift cards (most frequent method, 24% of victims): **`$700`** median
  - Payment apps: **`$650`** median
  - **Bank transfer / wire: `$10,000` median** (and cryptocurrency `$10,079`, together > 60% of losses).
  - `02_FINDING_BY_FINDING_ASSESSMENT.md` §4.3.4 explicitly documents this conflict: real-world romance scams mix repeated smaller payment-app/gift-card transfers (`$650–$700`) with large bank transfers (`$10,000` median), and our synthetic `$109.45` sits far below *all* FTC medians. `SRC-05` never invokes *"retail personal-balance limits"*.
- **Calculation or methodological concern:** Misrepresents an external source to smooth over a documented real-world vs synthetic discrepancy, violating Flag F and §10.
- **Impact on interpretation:** If a judge knows FTC romance-scam statistics (where wire-transfer losses average/median in the thousands of dollars), citing FTC `SRC-05` for *"retail balance limits"* appears inaccurate.
- **Recommended correction:** Accurately anchor to `SRC-05` and disclose the synthetic gap: *"Real-world context (FTC SRC-05): romance scams span small repeated transfers (gift-card/app medians \$650–\$700) alongside larger bank wires (\$10,000 median; \$4,400 overall). The synthetic dataset's \$109.45 median reflects its small-ticket generator profile rather than real-world wire loss magnitudes."*
- **Required source file or calculation:** `05_business_insights/03_REAL_WORLD_RESEARCH.md` (`SRC-05`); `02_FINDING_BY_FINDING_ASSESSMENT.md` §4.3.4.
- **Independently reproduced:** Yes (verified directly against verbatim `SRC-05` quotes in repo).
- **Final status:** Open

---

### HIGH-06 — Incomplete FX Rule Edge-Case Disclosures (`NR` 3-Row EUR Sensitivity, Unmapped `ER` Sentinel, & `NA` Pandas Hazard)

- **Severity:** High
- **Location:** Slides pages 4 and 7; Dashboard page 4
- **Metric or claim:** Deterministic FX rule closure (`12,045,967 = 12,045,967`, `0 exceptions`) and `228-row` home-currency map
- **Current wording/value:** Slide 7 & Dashboard p. 4 state *"0 exceptions on 9,232,796 continuous paths"* and *"Caveat: Nauru (NR) has a home-currency tie between AUD and EUR. The tie-break convention changes the exception count and is openly disclosed."* Neither page specifies which tie-break was adopted, the exact alternative exception count, the unmapped `ER` sentinel, or the `NA` pandas hazard.
- **Expected evidence:** `R11_H13_NR_tiebreak_summary.csv`, `R11_fx_rule_exceptions.csv`, `R11_map_coverage_NA_ER.csv`, `R11_unmapped_ER_segment_rows.csv`, `02_fx_rule_r11.sql`, `MANIFEST.md`.
- **Evidence actually found:**
  1. **NR tie-break (`R11_H13_NR_tiebreak_summary.csv` & `R11_fx_rule_exceptions.csv`):** Under the adopted alphabetical tie-break **`NR → AUD`**, there are **`0` exceptions** (`12,045,967 = 12,045,967`). Under the alternative **`NR → EUR`**, there are **`3` exception rows** (`0.0000325%` of continuous paths; predicted sum `12,045,964` vs observed `12,045,967`).
  2. **Unmapped `ER` (Eritrea) (`R11_map_coverage_NA_ER.csv` & `R11_unmapped_ER_segment_rows.csv`):** `ER` has `0` Direct ordering rows and is **absent from the 228-row map** (`F2_home_currency_AUD_tiebreak.csv`). It appears in **2 visible-path rows** (`0002MOM0;0000ERA0` and `0033PTP0;0000ERA0`), which close only because the SQL rule assigns unmapped countries a `'?'` sentinel (`unknown != known → 1 conversion`).
  3. **Namibia `NA` pandas hazard (`F05`, `MANIFEST.md`):** `NA → NAD` (`2,677` Direct rows; `11,375` continuous + `1,125` gapped segment occurrences) is silently nulled unless `keep_default_na=False` is passed in pandas.
- **Calculation or methodological concern:** Leaving the adopted tie-break (`AUD`), alternative count (`3` rows under `EUR`), and `'?'` sentinel (`2` `ER` rows) unstated makes *"0 exceptions"* appear unconditional rather than convention-dependent.
- **Impact on interpretation:** A judge testing the rule from `F2_home_currency_AUD_tiebreak.csv` without the `'?'` sentinel or with `NR → EUR` / default pandas parsing will get non-zero exceptions unless these three conventions are disclosed.
- **Recommended correction:** Update Slide 7 and Dashboard p. 4 caveat text to: *"Adopted alphabetical tie-break NR→AUD yields 0 exceptions (NR→EUR yields 3 exceptions, 0.00003%); 2 unmapped ER segments use a '?' sentinel; map requires `keep_default_na=False` for NA→NAD (F05)."*
- **Required source file or calculation:** `R11_H13_NR_tiebreak_summary.csv`; `R11_fx_rule_exceptions.csv`; `R11_map_coverage_NA_ER.csv`; `02_fx_rule_r11.sql`.
- **Independently reproduced:** Partially (all CSVs and SQL logic audited; raw 10M-row re-execution blocked).
- **Final status:** Open

---

### HIGH-07 — Missing Calendar Year (`2023`) Across All 27 Pages & Omitted Second Partial Boundary Day (`31 July 2023`)

- **Severity:** High
- **Location:** Slides pages 2, 3, 11, 17; Dashboard pages 1–8 (header pill `Apr 30–Jul 31`) and page 7
- **Metric or claim:** Observation window dates (`93 calendar days`) and partial boundary-day completeness
- **Current wording/value:**
  - Dashboard pp. 1–8 header pill: `10M Rows · Apr 30–Jul 31` (no year).
  - Slides pp. 2–3: `93 calendar days` (no dates or year).
  - Slide 11 chart & `ECONOMICS`: *"30 Apr = 1 partial day (6,161 rows)"* — completely omits **`31 July 2023`**!
  - Dashboard p. 7: omits any partial-boundary-day disclosure (only Dashboard p. 1 mentions *"2 partial boundary days"*).
- **Expected evidence:** `R15_window_calendar.csv`, `eda_time_range.csv`, `D2_daily_series.csv`, `05_window_weekday_r15_r16_r17.sql`.
- **Evidence actually found:**
  - Exact UTC range (`05_window_weekday_r15_r16_r17.sql` & `eda_time_range.csv`): **`2023-04-30T11:22:26Z` to `2023-07-31T09:56:01Z` (year `2023`, NOT `2026`!)**.
  - **Both boundary days are partial:**
    - First day `2023-04-30` (Sunday, starts `11:22:26 UTC`, ~12.6 h): **`6,161` rows** (`3` labelled).
    - Last day `2023-07-31` (Monday, ends `09:56:01 UTC`, ~9.9 h): **`2,311` rows** (`2` labelled).
  - **Impact on daily averages (recomputed):** Across all 93 calendar days (`66` weekdays, `27` weekend days), daily averages are `134,568.5` vs `41,425.0` (`3.249×`). Excluding the 2 partial boundary days (`65` full weekdays, `26` full weekend days), full-day averages are `136,603.3` vs `42,781.3` (`3.193×`).
- **Calculation or methodological concern:** Omitting `2023` inside a "Datathon 2026" submission directly misleads readers into assuming 2026 dates (even the Master Audit Spec §4.1 table listed `30 April 2026 – 31 July 2026`!). Disclosing only `30 Apr` on Slide 11 while ignoring `31 Jul` (`2,311` rows — even smaller than `30 Apr`!) is an incomplete boundary disclosure.
- **Impact on interpretation:** Confuses the dataset timeline and slightly distorts weekday/weekend per-day mean denominators (`66/27` vs `65/26`) without disclosure.
- **Recommended correction:** Display **`30 Apr – 31 Jul 2023 (UTC)`** in Dashboard header pills and Slides pp. 2, 3, 11. On Slide 11 and Dashboard p. 7, disclose **both** partial boundary days: *"2 partial boundary days: 30 Apr 2023 (6,161 rows) and 31 Jul 2023 (2,311 rows); full 91-day volume ratio is 3.19× (vs 3.25× across all 93 days)."*
- **Required source file or calculation:** `D2_daily_series.csv`; `R15_window_calendar.csv`; `eda_time_range.csv`.
- **Independently reproduced:** Yes (93-day and 91-full-day averages, ratios, and rates independently recomputed from `D2_daily_series.csv`).
- **Final status:** Open

---

### HIGH-08 — Competition-Rule Non-Compliance on Reference Format (APA + Full URLs) & Overstated "VERIFIED" Status on Slide 18

- **Severity:** High
- **Location:** Slides page 18 (title, chip, and all 8 citation blocks)
- **Metric or claim:** External reference formatting, full URL inclusion, and verification status of `SRC-01`–`SRC-11`
- **Current wording/value:** Title: `VERIFIED REAL-WORLD REFERENCES`; chip: `REFERENCES · VERIFIED`. Citations use non-APA shorthand (`SRC-05 · Emma Fletcher · 9 Feb 2023 · ftc.gov`; `SRC-08 · bis.org`; `SRC-09 · bis.org`; `SRC-10 · fatf-gafi.org`) omitting full URLs.
- **Expected evidence:** `Datathon 2026 Rules and Regulations.pdf` §2.5, `Datathon 2026 Handbook.pdf` §3.4, and `03_REAL_WORLD_RESEARCH.md`.
- **Evidence actually found:**
  1. **Official Competition Rule (`Rules and Regulations.pdf` §2.5 & `Handbook.pdf` §3.4):** *"Participants must properly acknowledge all external references using the APA format. External URLs to any web-searched content must be embedded in the citation."* Truncated root domains (`ftc.gov`, `bis.org`, `fatf-gafi.org`) violate this explicit rule.
  2. **Verification overstatement (`03_REAL_WORLD_RESEARCH.md`):**
     - `SRC-09` (CPMI Brief 12, 27 Apr 2026): **`URL VERIFIED (existence)` ONLY — item was NEVER opened** (`"item not opened — open before quoting"`). Yet Slide 18 headlines all references as `VERIFIED REAL-WORLD REFERENCES` and `REFERENCES · VERIFIED`.
     - `SRC-10` (FATF Correspondent Banking Guidance): verified via Wayback captures (2023-01-18 / 2025-01-22), and its `2016` date is explicitly **`DATE UNVERIFIED`** (Slide 18 properly notes `date unverified` inside the card, which conflicts with the unqualified `REFERENCES · VERIFIED` footer chip).
     - *Timeline note:* `SRC-08` (27 May 2026) and `SRC-09` (27 Apr 2026) dates are accurately transcribed from `03_REAL_WORLD_RESEARCH.md` (fetched 17 Nov 2026 under the competition's Nov 2026 calendar).
- **Calculation or methodological concern:** Formal rule non-compliance (APA + embedded URLs) plus header/chip overstatement for an unopened source (`SRC-09`).
- **Impact on interpretation:** Risks losing points under Judging Criterion 3.4 (*Responsible data use & compliance*) and misstates verification coverage for `SRC-09`.
- **Recommended correction:** Reformat all 8 references on Slide 18 into concise **APA 7th edition citations with complete embedded clickable URLs** (copied verbatim from `03_REAL_WORLD_RESEARCH.md`), change title to `REAL-WORLD REFERENCES & VERIFICATION STATUS` and chip to `REFERENCES · MIXED VERIFICATION`, and explicitly consider removing `SRC-09` (unopened) or clearly marking it `URL EXISTENCE ONLY (UNOPENED)`.
- **Required source file or calculation:** `05_business_insights/03_REAL_WORLD_RESEARCH.md`; `00_official_brief/Datathon 2026 Rules and Regulations.pdf` §2.5.
- **Independently reproduced:** Yes (verified directly against official brief PDFs and source register).
- **Final status:** Open

---

### HIGH-09 — Dashboard Page 6 Value Share `0.0%` Truncation, Baseline Median Discrepancy (`$3,661.90` vs `$3,662.58`), & Undisclosed Bootstrap Method

- **Severity:** High
- **Location:** Slides page 10 (chart `s10_forest`); Dashboard page 6 (table, chart `forest_d`, KPIs)
- **Metric or claim:** Per-typology USD value shares, unlabelled baseline median, and 95% bootstrap ratio CIs
- **Current wording/value:**
  - Dashboard p. 6 table `SHARE OF VALUE`: displays `0.0%` for Romance Scam, Duplicate Payment, Account Replacement, and Customer Recall, and `0.1%` for CEO Scam.
  - Slide 10 chart `s10_forest` labels the 1× baseline as **`baseline $3,661.90`**.
  - Dashboard p. 6 chart `forest_d` labels the 1× baseline as **`$3,662`**, while Dashboard p. 6 table (on the same page!) lists `Unlabelled Baseline` median as **`$3,663`**.
  - Neither page documents the bootstrap resampling unit, replicate count, seed, or whether the ratio denominator was fixed.
- **Expected evidence:** `D1_anomaly_amount_profile.csv`, `D4_amount_moments.csv`, `V_N02N03N04_anomaly_median_mw.csv`, and `v12_validate.py` lines 116–131.
- **Evidence actually found:**
  1. **Exact USD value shares (recomputed from `D1_anomaly_amount_profile.csv`, total `$972,041,020,382.09`):**
     - `UNLABELED`: `$795.425B` (`81.830%`)
     - `FAT_FINGER_MISTAKE`: `$175.137B` (`18.017%`)
     - `CEO_SCAM`: `$1.309B` (`0.135%`)
     - `DUPLICATE_PAYMENT`: `$96.7M` (`0.0099%`)
     - `ACCOUNT_REPLACEMENT_SCAM`: `$37.2M` (`0.0038%`)
     - `CUSTOMER_RECALL`: `$31.2M` (`0.0032%`)
     - `ROMANCE_SCAM`: `$4.8M` (`0.0005%`)
     - Displaying `0.0%` hides **`$169.9M`** across four non-zero categories (explicitly flagged in Audit Spec §7 Dashboard Page 6).
  2. **Baseline median mismatch:** All-10M-rows median = **`$3,661.895`** (`$3,661.90`, `D4_amount_moments.csv`). **Unlabelled-only (`n = 9,992,994`) median = `$3,662.58`** (`$3,663` rounded to integer, `D1_anomaly_amount_profile.csv` & `V_N02N03N04_anomaly_median_mw.csv`). Every plotted `median_ratio` (`71.054×`, `5.625×`, `1.086×`, `0.864×`, `0.789×`, `0.0299×`) and ratio CI divides by **`$3,662.58`** (NOT `$3,661.90`)!
  3. **Bootstrap procedure (`v12_validate.py` lines 125–127):** 10,000 percentile bootstrap resamples (seed `2026`, 2.5th–97.5th percentiles) drawn **within each anomaly typology's rows only**, then divided by the **fixed** unlabelled baseline median `$3,662.58` (not jointly resampling the 9.99M baseline).
- **Calculation or methodological concern:** Misleading `0.0%` truncation on non-zero shares; mislabelled ratio denominator on Slide 10 (`$3,661.90` vs `$3,662.58`) and inconsistent integer rounding (`$3,662` vs `$3,663`) on Dashboard p. 6; missing bootstrap specification required by §8.1.
- **Impact on interpretation:** Readers cannot reconcile `260,241.23 / 3,661.90 = 71.067×` against plotted `71.05×`, and `0.0%` visually implies zero dollar exposure across four typologies.
- **Recommended correction:** Display 4 decimal places (or `<0.01%` with exact USD, e.g. `0.0005% ($4.8M)`) in Dashboard p. 6 `SHARE OF VALUE`; standardize the unlabelled ratio baseline label to **`$3,662.58` (`$3,663` rounded)** across Slide 10 and Dashboard p. 6 (while explicitly noting overall 10M median = `$3,661.90` when referencing all rows); and footnote the bootstrap method (`10,000 percentile resamples of typology amounts, seed 2026, ÷ fixed unlabelled median $3,662.58`).
- **Required source file or calculation:** `D1_anomaly_amount_profile.csv`; `V_N02N03N04_anomaly_median_mw.csv`; `v12_validate.py`.
- **Independently reproduced:** Yes (all shares, ratios, and ratio CIs recomputed from CSVs; bootstrap code verified in `v12_validate.py`).
- **Final status:** Open

---

### HIGH-10 — Cross-Document Structural Mismatch (7 vs 8 Findings, False "1-to-1" Mapping Claim, & Feature-Group Slide Compliance)

- **Severity:** High
- **Location:** Slides pages 5–14 (especially Slide 13 headline & `COMBINED` box, Slide 14 headline); Dashboard page 1 (`Business-Rule Register`)
- **Metric or claim:** Number of findings (7 vs 8) and 1-to-1 structural mapping between Slides and Dashboard
- **Current wording/value:**
  - Slides 5–12 are numbered `FINDING 01` through `FINDING 08` (8 findings).
  - Slide 13 headline: **`SEVEN FINDINGS FORM ONE MONITORING LOGIC`** (lists I1–I7, omitting Calendar Finding 07) AND `COMBINED` box claims: *"mapped 1-to-1 to our 8-page Dashboard Set"*.
  - Slide 14 headline: **`THREE ECONOMIC FORCES EXPLAIN ALL EIGHT RULES`**.
  - Dashboard p. 1 Register lists **7 feature dashboards (`D2`–`D8`)** plus `D1` Overview (`8 pages` total), where `D3 Routing & Hops` merges **both Slide 6 (Finding 02) and Slide 8 (Finding 04)**.
- **Expected evidence:** Slide and Dashboard page structures plus Official Brief requirement (`Swift Case Study Preliminary Round.pdf` p. 2).
- **Evidence actually found:**
  - The 7 insights `I1–I7` on Slide 13 came from `01_EXECUTIVE_SUMMARY.md` §2 (which classified N06 Calendar as Tier-3 context outside I1–I7), while Slides 5–12 expanded to 8 finding slides.
  - Because 8 Finding slides map onto 7 Feature Dashboard pages (`D2–D8`, with `D3` combining Slides 6 and 8), the mapping is **8-to-7 (not 1-to-1)**, and Slide 13 contradicts both Slides 5–12 (8 findings) and Slide 14 (`ALL EIGHT RULES`).
  - Official Brief (`Swift Case Study Preliminary Round.pdf` p. 2) states: *"Each dataset feature group can have at most one slide summarizing the rules/insights related to that group."* Framing Slide 6 strictly as **Feature Group: Payment Routing (`BIC8_PATH` / `CONTINUITY_QFLAG`)** and Slide 8 strictly as **Feature Group: Transaction Duration (`TOTAL_DURATION`)** (matching `FINDINGS_SUMMARY.xlsx → COVERAGE_MATRIX`) satisfies this rule cleanly.
- **Calculation or methodological concern:** Internal structural self-contradiction between consecutive slides (`SEVEN FINDINGS` on Slide 13 vs `ALL EIGHT RULES` on Slide 14) and an inaccurate `"1-to-1"` cross-document mapping claim.
- **Impact on interpretation:** Confuses judges comparing the Slide Deck against the Dashboard PDF and invites scrutiny under the "at most one slide per feature group" competition rule.
- **Recommended correction:** Change Slide 13 headline to **`EIGHT FINDINGS FORM ONE MONITORING LOGIC`** (or explicitly explain *"7 core insights + 1 calendar capacity baseline across 8 feature-group slides"*), replace *"mapped 1-to-1 to our 8-page Dashboard Set"* with *"mapped across our 8-page Dashboard Set (Overview + 7 feature dashboards; Routing & Duration paired on D3)"*, and label Slides 6 and 8 explicitly as distinct feature groups (`Payment Routing` vs `Transaction Duration`).
- **Required source file or calculation:** `Sigma_IsoMorph_X_Slides.pdf` pp. 5–14; `Sigma_IsoMorph_X_Dashboard.pdf` p. 1; `Swift Case Study Preliminary Round.pdf` p. 2.
- **Independently reproduced:** Yes (direct structural audit of all 27 pages and official brief).
- **Final status:** Open

---

### HIGH-11 — Missing Synthetic-Threshold Disclaimer on Slide 15 & Unsupported Causal Wording Across Economic Summaries

- **Severity:** High
- **Location:** Slides pages 7, 14, 15; Dashboard pages 4 and 8
- **Metric or claim:** Empirical validity of proposed monitoring thresholds (`≥ $100M`, `≥ $1M`) and causal economic wording
- **Current wording/value:**
  - Slide 15: proposes `≥ $100M four-eyes gate` and `≥ $1M enhanced tier` with no disclaimer that these thresholds are reconstructed from synthetic data and are not empirically validated real-world bank thresholds.
  - Slide 14 subtitle: *"The synthetic generator mirrors correspondent-banking economics: structure follows cost, anomalies follow incentives, and volume follows the clock."*
  - Dashboard p. 8 `ECONOMIC LOGIC`: *"Fixed KYC/AML due-diligence & nostro liquidity costs force banks to reuse corridors"*.
  - Slide 7 `ECONOMICS` & Dashboard p. 4 `ECONOMIC LOGIC`: *"A deterministic FX rule plus a disclosed tie-break reduces silent operational errors (BCBS SRC-07)"*.
- **Expected evidence:** Audit Principles §2.3 & §2.4, §6 Slide 15, and Flag F.
- **Evidence actually found:** None of these causal mechanisms or production thresholds were empirically tested on real-world bank transaction logs; the dataset is entirely synthetic.
- **Calculation or methodological concern:** Violates §2.3 (synthetic vs real-world boundary), §2.4 (prohibited causal verbs like *force*, *reduces*, *mirrors* without qualification), and §6 Slide 15 (*"A threshold reconstructed from synthetic data must not be described as an empirically validated real-world threshold"*).
- **Impact on interpretation:** Blurs proposed design concepts with proven real-world banking controls and overstates causal inference.
- **Recommended correction:** Add explicit qualification on Slide 15: *"Thresholds (≥ \$100M, ≥ \$1M) are calibrated to this synthetic dataset for prioritization illustration only and must be recalibrated to an institution's real traffic before production use."* Soften causal verbs: *"is consistent with"* (Slide 14), *"are consistent with corridor reuse"* instead of *"force"* (Dashboard p. 8), *"aligns with operational-resilience controls aimed at detecting unexpected FX anomalies"* instead of *"reduces silent operational errors"* (Slide 7 & Dashboard p. 4).
- **Required source file or calculation:** Audit Specification §§2.3, 2.4, 5 (Flag F), 6 (Slide 15).
- **Independently reproduced:** Yes (direct text audit across both PDFs).
- **Final status:** Open

---

### HIGH-12 — Undisclosed Methodological Defect in `v12_validate.py` Mann-Whitney Rank Pool & Missing Multiple-Comparisons Disclosure

- **Severity:** High
- **Location:** Underlying validation script `04_validation_and_outline/build/v12_validate.py` (lines 105, 114–124), affecting reported `MW z` values and match-matrix explanation on Slides pp. 4, 10 and Dashboard pp. 1, 6
- **Metric or claim:** Mann-Whitney $z$-scores (`36.1`, `17.6`, `−54.6`, and 3 non-passing small-group $z$-values) and multiple-comparisons treatment
- **Current wording/value:** Slide 4 & Dashboard p. 1 attribute the 3 non-passing checks (`mw_z_DUPLICATE_PAYMENT`, `mw_z_ACCOUNT_REPLACEMENT_SCAM`, `mw_z_CUSTOMER_RECALL`) solely to *"rank tie-handling differences (|Δz| ≤ 0.03)"*. No page discloses multiple-comparisons handling.
- **Expected evidence:** Exact rank formulas in `v11b_compute.py` (lines 68–80), `v12_validate.py` (lines 100–131), `V_tie_structure.csv`, and `04_statistical_testing.R` (lines 189–194).
- **Evidence actually found:** Line-by-line code inspection uncovered three substantive methodological details:
  1. **Reference-population & rank-pool mismatch:** `v11b_compute.py` ranked all `N = 10,000,000` rows using `row_number()` (arbitrary tie-breaking) and tested each anomaly against **all other `N - n1` rows** (including the other 5 anomaly categories). `v12_validate.py` computed midranks over **all `N = 10,000,000` rows**, but set `n2 = 9,992,994` (**unlabelled only**), so `n1 + n2 < N` while `var_plain` still used `N + 1 = 10,000,001`! Because the other 5 anomalies (especially 1,940 high-rank Fat-Finger and 2,476 low-rank Romance rows) remained in the global rank array, every `v12` $z$-score shifted positively by `+0.021` to `+0.047` relative to `v11` (e.g., Fat-Finger `+0.047`, CEO `+0.038`, Duplicate `+0.027`). Meanwhile, tie-variance correction itself altered `z` by `< 0.00001` (`V_tie_structure.csv`: `var_tie / var_plain = 0.9999999`).
  2. **Minor +1 rank offset in `v12_validate.py` line 105:** `mid = run_start + (run_len + 1) / 2.0 + 1.0` uses 0-based `run_start` plus `(1+1)/2 + 1 = 2` (2-based instead of 1-based), shifting `R1` by `+n1` and `z` by `~+1.7 × 10^-5` (numerically negligible, does not affect conclusions, but a genuine bug in `v12_validate.py`).
  3. **Multiple comparisons (§8.2):** Teammate's `04_statistical_testing.R` applied **Bonferroni correction** to the 15 pairwise Wilcoxon tests among labelled typologies (`stat_pairwise_amount_anomaly.csv`), whereas `v11`/`v12` Mann-Whitney tests (6 tests) and two-proportion $z$-tests (hop-3, weekend) applied **no multiple-comparisons correction**. *(Note: Even under Bonferroni across 8 tests, `α_adj = 0.00625`, Fat-Finger, CEO, Romance, and Hop-3 `p = 0.0004` remain highly significant; Duplicate `z ≈ −2.3` becomes non-significant — which matches the team's decision to treat Duplicate as baseline-neutral!)*
- **Calculation or methodological concern:** Misdiagnosing a reference-group/ranking formulation difference as *"tie-handling (|Δz| ≤ 0.03)"* is technically inaccurate; leaving the rank-pool inconsistency and unadjusted p-values undisclosed weakens methodological rigor.
- **Impact on interpretation:** Does **not** overturn any directional or practical finding (Fat-Finger `+36.1`, CEO `+17.6`, Romance `−54.6` remain overwhelming, and process anomalies remain near 1×), but requires accurate methodological disclosure on Slide 4 / Slide 17.
- **Recommended correction:** Update Slide 4 explanation from *"rank tie-handling differences (|Δz| ≤ 0.03)"* to *"Mann-Whitney ranking and comparator-group formulation differences (|Δz| ≤ 0.028 on the 3 near-zero process labels; ≤ 0.047 overall; directional conclusions unchanged)"*, and add a concise note in methodology/limitations that Bonferroni adjustment was applied in R pairwise tests while `v12` proportion/MW tests are unadjusted (with all major signals far below Bonferroni thresholds).
- **Required source file or calculation:** `v11b_compute.py`; `v12_validate.py`; `V_tie_structure.csv`; `04_statistical_testing.R`.
- **Independently reproduced:** Yes (code-level proof verified directly in all three scripts + `V_match_matrix.csv`).
- **Final status:** Open

---

## D. Medium- and Low-Priority Issues

### Medium-Priority Issues (11 Issues)

| Issue ID | Location | Metric / Claim | Current Presentation | Evidence & Exact Value | Recommended Correction | Independently Reproduced | Status |
|---|---|---|---|---|---|---|---|
| **MED-01** | Slide 11 (subtitle) | Weekday average rows/day | `134,565 rows/day` | `8,881,524 / 66 = 134,568.55` → **`134,569`** (`D2_daily_series.csv`; `VALIDATION_REPORT_N01_N07.md` line 135) | Correct `134,565` to **`134,569`** | Yes | Open |
| **MED-02** | Slides p. 9, 15 vs Dashboard p. 1 | Fat-Finger `18.0%` value share population | Slides p. 9 & 15: `1,118 FF rows ≥ $100k` (`0.011%` of rows); Dashboard p. 1: `0.019% of rows` (`1,940` all FF rows) | All 1,940 FF = `$175.137B` (`18.017%`); 1,118 FF `≥ $100k` = `$175.125B` (`18.016%`). Both round to `$175.1B` / `18.0%`, but row counts differ (`0.011%` vs `0.019%`) | Standardize population definition across both PDFs (state *"1,940 FF rows [0.019% of rows; 1,118 ≥ \$100k account for 99.99% of FF value] carry \$175.1B = 18.0% of total value"*) | Yes | Open |
| **MED-03** | Dashboard p. 5 (KPI 1 & Table) | `≥ $100M` baseline multiplier (`774×`) and Table rates (`0.7%`, `0.2%`) | KPI 1: `774× baseline`; Table: `≥ $1M = 0.7%`, `≥ $100k = 0.2%` | `54.1806% / 0.07006% = 773.35×` → **`773×`** (`774×` used rounded `0.070%`); Table rounds `0.1623%` to `0.2%` (+23% relative distortion) and contradicts `0.73%` KPI on same page | Change KPI 1 to `773× baseline` and display 2 decimals in Table: `0.73%` (`≥ $1M`) and `0.16%` (`≥ $100k`), `54.18%` (`≥ $100M`) | Yes | Open |
| **MED-04** | Dashboard p. 6 (Chart 1 `forest_d`) vs KPIs & Slide 10 | Median ratio rounding (`71.0×` / `5.62×`) | Chart `forest_d` prints `71.0×` and `5.62×`; KPIs print `71.05×` and `5.625×`; Slide 10 subtitle prints `71.05×` and `5.63×` | Exact ratios (`V_N02N03N04_anomaly_median_mw.csv`): `71.0541×` and `5.6250×`. Python round-half-to-even turned `71.05` into `71.0` and `5.625` into `5.62` | Format chart labels consistently as `71.05×` and `5.63×` (or `5.625×`) across Dashboard p. 6 and Slide 10 | Yes | Open |
| **MED-05** | Dashboard p. 8 (Chart 2, Table, KPIs) | HHI scale/threshold (`0.15`), hub overstatement, & Table precision (`8.9%`, `0.881`) | Chart: `HHI = 0.0020 / 0.0027 (≪ 0.15 concentrated)`, *"confirms multipolar network with zero dominant hub"*; Table: Ordering Top-10 `8.9%`, Beneficiary Gini `0.881` | HHI is on `0–1` scale over transaction-count shares (`0.15` = 2010 DOJ/FTC `1,500` moderate-concentration benchmark); exact Ordering Top-10 = `8.949%` (`8.95%`, printed on KPI 3); exact Beneficiary Gini = `0.88150` (`0.882` at 3 dp) | Specify `(0–1 scale, count shares; <0.15 unconcentrated per DOJ/FTC)`, replace *"zero dominant hub"* / *"rules out"* with *"no single-BIC volume dominance (does not preclude operationally important institutions)"*, and fix table to `8.95%` & `0.882` (or `0.8815`) | Yes (Table) / Evidence-only (HHI) | Open |
| **MED-06** | Slide 10 & Dashboard p. 6 | Romance frequency comparison (`4.95 vs 25.57 rows/account`) | Omits that `4.95` and `25.57` are **means**, and omits overall baseline median (`3.0`) | `V_N03_romance_frequency_probe.csv`: romance mean = `4.952` (`2,476 / 500`), baseline mean = `25.567` (`10M / 391,132`), **baseline median = `3.0`** (max `75,803`), while `A1_romance_multiplicity_buckets.csv` shows romance account **median = `5.0`** (range `2–8`) | Explicitly label `mean 4.95 vs baseline mean 25.57 rows/ordering account (baseline median 3.0; max 75,803)` so mean vs median skewness is transparent | Yes | Open |
| **MED-07** | Slides p. 3 & p. 17 | Incomplete method/tooling disclosure (p. 3) & incomplete limitations (p. 17) | Slide 3 omits software/scripts and test-to-finding mapping; Slide 17 omits `31 Jul` partial day, single-validator v12 limit, 1 exact duplicate row, `ER` sentinel, `NR` 3-row EUR sensitivity | Official Judging Criteria 3.4 requires disclosing tools/code; `validation_duplicate_rows.csv` confirms 1 exact duplicate (`DUPLICATE_PAYMENT`); `VALIDATION_REPORT_N01_N07.md` notes single-validator pass | Add compact tool/method badge on Slide 3 (`R data.table, DuckDB SQL, Python; exact identities, χ²/V, Wilson CI, MW + 10k bootstrap`) and add single-validator + boundary-day + `ER`/duplicate caveats on Slide 17 | Yes | Open |
| **MED-08** | Dashboard p. 3 (Chart 1 & Chart 2) | Missing Wilson CI whiskers on Chart 2 & log-axis `n=1` stub on Chart 1 | Chart 2 plots hop 1–3 rates with NO Wilson CI bars and omits `z = 3.53, p = 0.0004` (present on Slide 8); Chart 1 uses `ylim(0.35, 4e6)` so `n=1` at 6 hops renders as a bar above baseline `0.35` | `V_N05_gap_hop_profile.csv` & `V_N05_hop3_vs_rest.csv` provide exact Wilson CIs (`[0.113%, 0.408%]` at hop 3 vs `[0.065%, 0.078%]` at hop 1) and `z = 3.53, p = 0.0004` | Add 95% Wilson CI whiskers & `z = 3.53, p = 0.0004` annotation to Dashboard p. 3 Chart 2 (matching Slide 8) and footnote `y-axis floor = 0.35 so n = 1 (6 hops) remains visible` on Chart 1 | Yes | Open |
| **MED-09** | Slide 7 & Dashboard p. 4 | Settlement currency vs home currency clarity & Chart 2 denominator | Top-6/Top-10 settlement currency (`CURRENCY_CODE`) panels sit directly beside the `home_currency` FX rule without explicitly contrasting the two fields; Dashboard p. 4 Chart 2 omits `$972.0B` denominator label | `02_fx_rule_r11.sql` derives `home_currency` as modal `CURRENCY_CODE` of Direct ordering rows per country; settlement currency can differ (e.g., `13,713` third-currency Direct conv=0 rows, `H13`) | Add 1-line distinction (`Settlement CURRENCY_CODE ≠ bank home_currency derived from Direct ordering mode`) and annotate `Value share base = $972.0B` on Dashboard p. 4 Chart 2 | Yes | Open |
| **MED-10** | Slide 9 & Dashboard p. 5 | Missing bin-boundary definition, Top-100 ranking basis, & band-boundary genuine max caveat | Does not state `floor(log10(USD_AMOUNT))` half-open `[10^b, 10^(b+1))` bins, explicit USD-equivalent ranking for Top-100, or the `$1.395B` unlabelled genuine maximum boundary artefact | `v11b_compute.py` line 216 (`floor(log10(USD_AMOUNT))`); `D4_top100_amounts.csv` (`ORDER BY USD_AMOUNT DESC LIMIT 100`); `MANIFEST.md` line 80 (`$1,395,062,089.32` unlabelled genuine max sits on A4 band boundary) | Footnote `Bins = [10^b, 10^(b+1)) USD_AMOUNT; Top-100 ranked by USD_AMOUNT (all 100 valid >0); unlabelled max $1.395B sits on A4 band boundary` | Yes | Open |
| **MED-11** | Slide 16 | Operational controls lack explicit intended user, limitation, and `proposed (untested)` status | Lists 3 clean pillars (`Prioritise / Interpret / Validate`) without specifying owner/user, limitation, or proposed status per §6 Slide 16 | `04_BUSINESS_INSIGHT_MATRIX.xlsx → RECOMMENDATIONS` maps each control to owner, evidence, and limitation | Add concise `User / Limitation / Status: Proposed (untested in production)` micro-tag under each pillar on Slide 16 | Yes | Open |

### Low-Priority Issues (6 Issues)

- **`LOW-01` (Dashboard p. 1 Register `D7`):** Prints `Volume swings 3.2×` vs `3.25×` on Slide 11 & Dashboard p. 7 (`3.2485×`). Standardize to `3.25×`. *(Reproduced: Yes; Status: Open)*
- **`LOW-02` (Slide 11 & Dashboard pp. 1, 7):** Rolling 7-day labelled rate omits its exact formula in footnotes (`centered 7-calendar-day weighted ratio Σlabeled / Σn_rows`; 0 missing calendar dates inside 93-day span; first/last 3 days unplotted). Add 1-line footnote. *(Reproduced: Yes; Status: Open)*
- **`LOW-03` (Dashboard p. 7 Chart 2 & KPI 2):** Heatmap subtitle *"Mon–Fri business hours drive bulk"* uses mild causal verb `drive` and omits stating cell values are 93-day cumulative row counts; KPI 2 `15:00 UTC (586k)` should append `(93d total)` to prevent confusion with single-day counts. *(Reproduced: Yes; Status: Open)*
- **`LOW-04` (Slides pp. 2, 5, 8, 11, 12, 14 & Dashboard pp. 1, 2, 3, 4, 5, 6, 7, 8):** Footers mix repo CSV names (`D2_daily_series.csv`) with unlabelled Power BI table names (`rate_cis`, `hour_dow`, `gap_profile`, `bic_conc`) without consistent tagging, and Slide 14 cites `SRC-01/05/07/08/10/11` omitting `SRC-03` and `SRC-09` listed on Slide 18. Standardize footer convention `(PBI: ...)` and align SRC cross-references. *(Reproduced: Yes; Status: Open)*
- **`LOW-05` (Upstream Repo Internal Typos — Not Propagated to PDFs, Logged for Team Record):** `VALIDATION_REPORT_N01_N07.md` line 145 and `02_FINDING_BY_FINDING_ASSESSMENT.md` line 407 wrongly write `top-50 ≈ 36–39%` (actual CSVs `D3_bic_concentration_summary.csv` & `V_N07_bic_concentration_recalc.csv` = **`22.32%` ordering / `26.72%` beneficiary** — Dashboard p. 8 rightly used the CSV values!), and `VALIDATION_REPORT_N01_N07.md` line 151 wrongly writes `median pair size ≈ 7 rows` (`V_N07_pairs_recalc.csv` = `1.0`). *(Reproduced: Yes; Status: Informational)*
- **`LOW-06` (Dashboard p. 3 Table & Slide 2 Precision):** Dashboard p. 3 table displays `0.0%` for Hops 4–6 shares of gapped rows (`0.039%`, `0.004%`, `0.0001%` — suggest `<0.04%` / `<0.01%`); Slide 2 displays `0.070%` while Dashboard p. 1 displays `0.0701%` (both valid roundings of `0.07006%`, worth standardizing to `0.0701%` on KPI cards and `0.070%` in prose). *(Reproduced: Yes; Status: Open)*

---

## Investigation Summary of Mandatory High-Priority Flags (A–F)

### Flag A — Bank-Pair Mean & Median Ambiguity (Resolved; See `HIGH-01`)

Exact reconciled table required by Master Audit Spec §5 Flag A (`ORDERING_BIC8 → BENEFICIARY_BIC8` directed pair; sources: `D3_repeat_pair_share.csv`, `V_N07_pairs_recalc.csv`, `D3_pairs_top20_count.csv`):

| Pair Metric | Value | Denominator / Population | Validation Level |
|---|---:|---|---|
| **All distinct pairs** | **1,293,631** | All 10,000,000 rows | `EVIDENCE-ONLY` (`V_N07_pairs_recalc.csv`) |
| **Singleton pairs (`count = 1`)** | **670,464** (`51.83%` of pairs; `6.705%` of rows) | `1,293,631` pairs / `10,000,000` rows | `CSV-RECOMPUTED` (`1,293,631 − 623,167`) |
| **Repeated pairs (`count ≥ 2`)** | **623,167** (`48.17%` of pairs) | `1,293,631` distinct pairs | `EVIDENCE-ONLY` (`V_N07_pairs_recalc.csv`) |
| **Rows in repeated pairs** | **9,329,536** (`93.295%` ≈ `93.3%`) | `10,000,000` rows | `CSV-RECOMPUTED` (`9,329,536 / 10,000,000`) |
| **Mean frequency — all pairs** | **7.730** (`7.7`) | `10,000,000 / 1,293,631` | `CSV-RECOMPUTED` |
| **Median frequency — all pairs** | **1.0** | All `1,293,631` distinct pairs | `EVIDENCE-ONLY` (`v12_validate.py` SQL line 332) |
| **Mean frequency — repeated pairs only** | **14.971** (`15.0`) | `9,329,536 / 623,167` | `CSV-RECOMPUTED` |
| **Median frequency — repeated pairs only** | **`UNVERIFIED — SOURCE OR CALCULATION NOT CONFIRMED`** | `623,167` repeated pairs | `UNRESOLVED` (absent from CSVs; requires raw 10M-row file) |
| **Maximum pair frequency** | **20,005** (`0.200%` of all rows) | Pair `0001MQM0 → 0009TNT0` | `EVIDENCE-ONLY` (`D3_pairs_top20_count.csv`) |

### Flag B — Hop Duration & the `+150 s` Claim (Resolved; See `HIGH-02` & `CRIT-05`)
- **Variable meaning:** `extra_hops = len(string_split(BIC8_PATH, ';')) - PARTICIPANT_COUNT = count("..." in BIC8_PATH)` — strictly **hidden hops within the 767,204 gapped rows (`CONTINUITY_QFLAG = 'N'`)**, NOT total participants across all 10M rows.
- **Exact group sizes, medians, and adjacent differences (`V_N05_gap_hop_profile.csv`):** 1 hop (`n = 708,037`, `140.0 s`) → 2 hops (`n = 54,648`, `293.0 s`, **`+153.0 s`**) → 3 hops (`n = 4,188`, `455.5 s`, **`+162.5 s`**) → 4 hops (`n = 302`, `505.5 s`, **`+50.0 s`**) → 5 hops (`n = 28`, `382.0 s`, **`−123.5 s`**) → 6 hops (`n = 1`, `52.0 s`, **`−330.0 s`**).
- **Basis of `+150 s`:** Purely a loose descriptive rounding of the 1→2 and 2→3 median jumps; **no regression model exists**. Duration distributions are heavily right-skewed (`p50 = 56 s`, `p95 = 3,403 s`, `max = 21,649 s`). Replace with non-linear descriptive wording.

### Flag C — Top-100 Value Share (Verified; See `MED-10`)
- **Ranking & validity (`D4_top100_amounts.csv`, `v11b_compute.py` line 221):** Ranked by `USD_AMOUNT DESC LIMIT 100`; all 100 rows have valid `USD_AMOUNT > 0` (min in top-100 > `$500M`, max `$15,664,132,213.09`). Zero discrepancies between repo `D4_top100_amounts.csv` and Power BI `top100.csv` (`diff = $0.00`, ranks `1..100` contiguous).
- **Recomputed share:** Numerator = **`$156,801,828,915.25`** (`$156.80B`); Denominator = **`$972,041,020,382.09`** (`$972.04B`); Share = **`16.1312%`** (`16.1%`) — **RECONCILES EXACTLY**.
- **Composition:** **`88 / 100`** rows are labelled (row count, NOT value-weighted), Wilson 95% CI **`[80.19%, 93.00%]`**, and **all 88/88** labelled rows are `FAT_FINGER_MISTAKE` (quartile breakdown verified: Rank 1–25 = 24 FF / 1 unlabelled; 26–50 = 23 / 2; 51–75 = 20 / 5; 76–100 = 21 / 4). At `≥ $100M`: `162 / 299` (`54.18%`, all 162 Fat-Finger per `A4_fatfinger_bands_cutoffs.csv`: `138 + 24 = 162`).

### Flag D — Partial Verification Status & Complete 62-Check Breakdown (Issues Found; See `CRIT-05`, `CRIT-06`, `HIGH-12`)
- **All 62 checks in `V_match_matrix.csv` inspected:** `59 PASS`, `3 FAIL` (`0 NOT VERIFIED`).
- **The 3 non-passing checks (all near-zero process-anomaly Mann-Whitney $z$-scores):**
  1. `mw_z_DUPLICATE_PAYMENT`: `v11 = −2.321317` vs `v12 = −2.294` ($\Delta = +0.0273$, `tol = 0.005 × 2.294 = 0.0115`)
  2. `mw_z_ACCOUNT_REPLACEMENT_SCAM`: `v11 = +0.593140` vs `v12 = +0.621` ($\Delta = +0.0279$, `tol = 0.005 × 1.0 = 0.005`)
  3. `mw_z_CUSTOMER_RECALL`: `v11 = −0.444829` vs `v12 = −0.424` ($\Delta = +0.0208$, `tol = 0.005 × 1.0 = 0.005`)
- **All 3 passing MW $z$ checks (for full transparency):** `ROMANCE_SCAM` (`−54.596` vs `−54.569`, $\Delta = +0.0265$); `CEO_SCAM` (`+17.616` vs `+17.654`, **$\Delta = +0.0375$**); `FAT_FINGER_MISTAKE` (`+36.062` vs `+36.109`, **$\Delta = +0.0474$**). Root cause = ranking (`row_number` vs midranks) + comparator-pool mismatch (`n2 = N − n1` vs `n2 = n_unlabeled` in 10M rank pool), NOT tie-variance correction (`< 10^-5`).
- **Authoritative Finding Statuses:**
  - `AUDIT-VERIFIED`: `F01–F09` (note `F04` has disclosed `NR` tie: `0` exceptions under `NR→AUD`, `3` under `NR→EUR`, plus `2` `ER` sentinel rows).
  - `VERIFIED`: `N02`, `N04`, `N06`, `N07`.
  - `PARTIALLY VERIFIED`: `N01` (wording: no practically meaningful association, NOT independent), `N03` (wording: small-amount, NOT high-frequency), `N05` (wording: association, NOT driver; hops 4–6 not estimable).
  - `AWAITING VALIDATION` (`UNVERIFIED` / `EXPLORATORY`): `N08` (account counts recomputed in `V_N07_accounts_recalc.csv`, interpretation unvalidated), `N09`, `N10` — properly excluded from headlines.

### Flag E — Calendar Interpretation (Issues Found; See `HIGH-03`, `HIGH-07`, `MED-01`)
- **Test verified (`v12_validate.py` lines 35–41, 264–279):** Pooled two-proportion $z$-test, **two-sided**, comparing Weekend (`Sat+Sun`, `832 / 1,118,476 = 0.0744%`, Wilson 95% CI `[0.0695%, 0.0796%]`) vs Weekday (`Mon–Fri`, `6,174 / 8,881,524 = 0.0695%`, Wilson `[0.0678%, 0.0713%]`) on UTC calendar dates across 93 days (`2023-04-30`–`2023-07-31`): **$z = 1.8351$, $p = 0.0665$ (not significant at $\alpha = 0.05$)**.
- **Full-day sensitivity (91 complete days, excluding partial `2023-04-30` & `2023-07-31`):** Weekend `0.0745%` vs Weekday `0.0695%`, $z = 1.8856$, $p = 0.0593$ (still not significant at $\alpha = 0.05$); daily volume ratio adjusts from `3.249×` to `3.193×`.
- **Required wording fixes:** Remove *"confirm calendar is not an independent risk signal"*, *"NOT WEEKEND RISK"*, *"neither alters rates"*, and causal *"EU–US overlap drives 15:00 UTC peak"*.

### Flag F — Economic Interpretation & Causal Wording (Issues Found; See `HIGH-02`–`HIGH-05`, `HIGH-11`)
All 10 economic domains audited:
1. **Correspondent banking costs / nostro-vostro liquidity (Slides 5, 7, 12, 14; Dashboards 2, 4, 8):** Plausible real-world mechanism (`FATF SRC-10`), **but** Dashboard p. 8 uses causal *"force banks"* and Slide 14 states *"mirrors"* as fact → soften to contextual association.
2. **AML screening & cut-off delays (Slides 6, 8, 14; Dashboard 3):** Mechanism anchored by `SWIFT gpi SRC-11`, `FATF SRC-10`, `CPMI SRC-08`, **but** Slide 8 & Dashboard p. 3 assert causation (*"introduces" / "adds"*) without separating external context from synthetic data.
3. **FX spreads & deterministic FX controls (Slide 7, 14; Dashboard 4):** `BCBS SRC-07` supports operational-resilience governance, **but** *"reduces silent operational errors"* asserts unmeasured efficacy.
4. **Fraudster incentives & corporate BEC targets (Slides 10, 14; Dashboard 6):** Well supported by `FBI IC3 SRC-01` & `SWIFT gpi SRC-11`; keep synthetic vs real-world boundary explicit.
5. **Retail balance constraints for Romance Scams (Slides 10, 14; Dashboard 6):** **NOT supported by `FTC SRC-05`** (`HIGH-05`); must be corrected.
6. **Corridor reuse (Slide 12, 14; Dashboard 8):** Aligned with `FATF SRC-10` relationship-based risk management and de-risking warning; remove causal *"force"*.
7. **Clearing calendars & EU–US overlap (Slides 11, 14; Dashboard 7):** `CPMI SRC-09` was **not opened** (`URL VERIFIED` only) and is NOT a weekend-risk or EU–US overlap proof; treat EU–US overlap explicitly as unverified contextual interpretation.

---

## E. Page-by-Page Audit Results (All 27 Pages)

### Slides (`Sigma_IsoMorph_X_Slides.pdf` — 19 Pages)

| Page | Title / Focus | Rating | Key Findings & Issue IDs |
|---:|---|---|---|
| **Slide 1** | Cover | **PASS** | Title, team name (`TEAM Σ ISOMORPH X`), competition (`UMDAC DATATHON 2026`), and `10 MILLION CROSS-BORDER PAYMENTS` align cleanly with Dashboard and dataset profile. No unsupported claims or clutter. |
| **Slide 2** | Problem Statement | **PASS WITH CAVEAT** | Correctly frames reconstruction (not prediction), maintains *"unlabelled does not mean normal"*, and gets `10M`, `21` fields, `93` days, `7,006` (`0.070%`), and `767,204` routes right. **Caveats:** omits year `2023` (`HIGH-07`) and uses unlabelled PBI alias `rate_cis` in footer (`LOW-04`); `0.070%` vs `0.0701%` rounding (`LOW-06`). |
| **Slide 3** | Methodology | **PASS WITH CAVEAT** | Dataset profile (`10 M`, `93`, `21`, `7,006`) and 7 conceptual stages reflect the repo workflow. **Caveats:** omits `2023` (`HIGH-07`), does not disclose specific tools/code (`R`, `DuckDB`, `Python`) required by Judging Criteria 3.4, and does not distinguish which statistical method applies to which finding (`MED-07`). |
| **Slide 4** | Data Validation | **NEEDS CORRECTION** | `59/62`, `12,045,967`, `9,232,796`, `767,204` match evidence, **but** conflates Stage-2 file parsers with the single-validator v12 pass, overstates *"zero unverified findings"* despite N08–N10 awaiting validation, misstates `|Δz| ≤ 0.03` & tie-handling cause (`CRIT-06`, `HIGH-12`), and omits adopted `NR→AUD` / 3-row EUR detail (`HIGH-06`). |
| **Slide 5** | Finding 01: Transaction Type | **NEEDS CORRECTION** | Cramér's `V = 0.0032` & `0.7071`, counts (`4,395/6.32M`, `2,464/3.26M`, `147/0.42M`), and Direct/Indirect/Covered participant rules verify cleanly. **Errors:** `RULE` states *"generated independently of transaction type"* violating N01 (`CRIT-03`), and footer cites non-existent `V_N01_type_label_cramersV.csv` (`CRIT-04`). |
| **Slide 6** | Finding 02: Routing Behaviour | **NEEDS CORRECTION** | `9,232,796` continuous, `767,204` gapped (`7.7%`, `92.3%` 1-hop), and `0` identity exceptions verify. **Critical errors:** states `4.99% endpoint mismatch of gapped rows; 95.17% occur on cross-country routes` — wrong denominator + mixes last/first mismatch (`CRIT-01`); formula uses Unicode `"…"` instead of ASCII `"..."` (`CRIT-07`). |
| **Slide 7** | Finding 03: Currencies & FX Rule | **NEEDS CORRECTION** | `12,045,967 = 12,045,967`, `228-row` map, Top-6 currencies (`EUR 32.0%`, `USD 17.0%`, `GBP 8.7%`, `CHF 8.0%`, `SGD 3.7%`, `CNY 3.2%`), medians, `EUR+USD = 49.0%`, and `Top 12 = 81.4%` all verify cleanly. **Errors:** footer cites non-existent `R11_home_currency_map.csv` (`CRIT-04`); omits `NR→AUD` adopted / 3-row EUR / 2 `ER` sentinel / `NA` hazard (`HIGH-06`); causal *"reduces silent operational errors"* (`HIGH-11`); needs settlement vs home currency clarity (`MED-09`). |
| **Slide 8** | Finding 04: Duration & Complexity | **NEEDS CORRECTION** | Medians (`140.0 / 293.0 / 455.5 / 505.5 s`), sample sizes (`708,037 / 54,648 / 4,188 / 302`), hop-3 rate (`0.215%`, `9/4,188`, `z = 3.53, p = 0.0004`), Wilson CIs on chart, and `4–6 hops (n = 331, 0 labelled, not estimable)` all verify cleanly! **Errors:** `RULE` omits hop 4 (`+50.0 s`) and gapped-only scope (`767,204` rows); `ECONOMICS` states causal *"introduces"* without contextual framing (`HIGH-02`). |
| **Slide 9** | Finding 05: Payment Values & Extreme Tail | **NEEDS CORRECTION** | `≥ $100M` (`162/299 = 54.18%`), Top-100 (`88/100`, Wilson `80.2–93.0%`), `3 rows ≥ $10B all labelled`, and log-step histogram match CSVs exactly. **Errors:** subtitle says *"Only 0.73% reach ≥ \$1M"* (`CRIT-02`); `ECONOMICS` claims *"high-ROI"* (`HIGH-04`); `1,118 FF ≥ $100k` vs Dashboard `1,940` FF population mismatch (`MED-02`); missing bin/boundary footnote (`MED-10`). |
| **Slide 10** | Finding 06: Value & Anomaly Profiles | **NEEDS CORRECTION** | All 6 counts (`1,940 / 945 / 649 / 317 / 679 / 2,476 = 7,006`), median ratios (`71.05× / 5.625× / 1.086× / 0.8639× / 0.7887× / 0.02988×`), and bootstrap ratio CIs verify cleanly. **Errors:** mischaracterises FTC `SRC-05` as *"retail personal-balance limits"* (`HIGH-05`); chart labels baseline `$3,661.90` while ratios use unlabelled `$3,662.58`, and omits bootstrap specification (`HIGH-09`); omits mean-vs-median nuance on `4.95 vs 25.57` (`MED-06`). |
| **Slide 11** | Finding 07: Calendar & Timing | **NEEDS CORRECTION** | `23 Jun = 220,212`, peak week `19–23 Jun = 0.073%`, rates `0.0695%` vs `0.0744%`, `z = 1.84, p = 0.067` verify. **Errors:** headline `NOT WEEKEND RISK` overstates non-significance (`HIGH-03`); omits year `2023` AND omits `31 Jul` partial day (`2,311` rows) (`HIGH-07`); weekday average typo **`134,565`** instead of **`134,569`** (`MED-01`); undocumented rolling-average window (`LOW-02`). |
| **Slide 12** | Finding 08: Bank Network | **NEEDS CORRECTION** | `1,293,631` distinct pairs, `623,167` repeat pairs (`93.3%`), Top-20 pairs bar chart (`20,005` max), `HHI 0.0020 / 0.0027`, and Top-10 BIC shares (`8.95% / 11.30%`) match CSVs. **Error:** `RULE` attaches `(mean 7.7, median 1)` directly to `623,167 repeat pairs` (`HIGH-01`). |
| **Slide 13** | Synthesis | **NEEDS CORRECTION** | Summarized metrics match original finding slides with no invented numbers. **Error:** headline says `SEVEN FINDINGS` (omitting Calendar Finding 07) contradicting `FINDING 01–08` and Slide 14's `ALL EIGHT RULES`, and falsely states *"mapped 1-to-1 to our 8-page Dashboard Set"* (`HIGH-10`). |
| **Slide 14** | Economic Interpretation | **NEEDS CORRECTION** | Clean 3-force framing, **but** repeats 4 upstream errors: *"Hidden hops add roughly 150 s median latency each"* (`HIGH-02`), *"Neither alters error or fraud rates"* (`HIGH-03`), *"romance scams face retail balance caps"* (`HIGH-05`), *"mirrors correspondent-banking economics"* (`HIGH-11`), and `ALL EIGHT RULES` clashes with Slide 13's `SEVEN FINDINGS` (`HIGH-10`). |
| **Slide 15** | Monitoring Model | **NEEDS CORRECTION** | Properly retains *"Neither lane is an automated fraud detector"* and introduces no new numbers. **Errors:** omits synthetic-threshold disclaimer for `≥ $100M` / `≥ $1M` (`HIGH-11`); retains `1,118 FF rows ≥ $100k` population nuance (`MED-02`). |
| **Slide 16** | Practical Controls | **PASS WITH CAVEAT** | Evidence-linked 3-step control structure; appropriately avoids unsupported ROI claims and preserves human-judgement disclaimer. **Caveat:** should explicitly state intended user, limitation, and `Proposed (untested)` status per §6 Slide 16 (`MED-11`). |
| **Slide 17** | Limitations | **NEEDS CORRECTION** | Covers synthetic data, no SWIFT proof, no causation, no production precision/recall, unlabelled ≠ normal, hops 4–6 not estimable, N01/N03/N05 corrected wording, and NR tie-break. **Errors:** repeats *"across 5 independent readers"* (`CRIT-06`); omits `2023` & `31 Jul` partial day (`HIGH-07`), single-validator v12 limit, 1 exact duplicate row, `NR` 3-row EUR sensitivity, and `ER` sentinel (`MED-07`). |
| **Slide 18** | References | **NEEDS CORRECTION** | Properly discloses `SRC-09` not opened and `SRC-10/11` Wayback captures in footnote, **but** violates official APA + full-URL competition rule and overstates header/chip as `VERIFIED REAL-WORLD REFERENCES` / `REFERENCES · VERIFIED` despite unopened `SRC-09` and unverified `SRC-10` date (`HIGH-08`). |
| **Slide 19** | Closing | **PASS WITH CAVEAT** | Concise closing (`Monitor pairs, not nodes` / `Separate the lanes` / `Keep the chip`) with verified numbers (`93.3%`, `HHI 0.0020`, `54.18% ≥ $100M`) and no new claims. **Caveat:** `"Keep the chip"` is defensible only once Dashboard pp. 1 & 3 and Slide 18 chips are corrected (`CRIT-05`, `HIGH-08`). |

### Dashboard (`Sigma_IsoMorph_X_Dashboard.pdf` — 8 Pages)

| Page | Title / Focus | Rating | Key Findings & Issue IDs |
|---:|---|---|---|
| **Dash P1** | Executive Overview & Data Credibility | **NEEDS CORRECTION** | Core KPIs (`$972.0B`, `0.0701%`, `7,006`, `88/100`, `59/62`, `$795.4B` / `$175.1B` / `$1.47B`) verify cleanly. **Errors:** `D2` claims *"labels independent"* (`CRIT-03`); top chip `AUDIT-VERIFIED · 59/62`, `D3` = `AUDIT` with `+150 s/hop (0 exceptions)`, and `D6` = `VERIFIED` (`CRIT-05`); KPI 5 `5 readers · 3 tie Δz ≤ 0.03` (`CRIT-06`); KPI 4 `767k hidden hops` & `D3` `"…"` (`CRIT-07`); omits year `2023` (`HIGH-07`); `0.019%` FF vs Slides `0.011%` (`MED-02`); `3.2×` vs `3.25×` (`LOW-01`); rolling formula footnote (`LOW-02`). |
| **Dash P2** | Transaction Type | **NEEDS CORRECTION** | `V = 0.7071`, `V = 0.0032`, Direct/Indirect/Covered counts, shares, labelled rates, and Wilson CIs verify cleanly. **Errors:** `RECONSTRUCTED RULE` states *"generated independently"* AND Chart 2 subtitle falsely claims *"Every typology mirrors the ~63% / 33% / 4% baseline"* (`CRIT-03`); footer cites non-existent `V_N01_type_label_cramersV.csv` (`CRIT-04`); omits year `2023` (`HIGH-07`). |
| **Dash P3** | Routing Behaviour | **NEEDS CORRECTION** | All 6 hop counts (`708,037 / 54,648 / 4,188 / 302 / 28 / 1`), labelled counts (`503/29/9/0/0/0`), durations (`140 / 293 / 455.5 / 505.5 / 382 / 52 s`), median amounts (`$3,671`–`$10,000`), and `Not estimable` labels verify cleanly. **Errors:** KPI 5 `4.99%` omits 10M denominator & mixes first/last (`CRIT-01`); top chip `AUDIT-VERIFIED · F02/F06` omits `PARTIAL N05` (`CRIT-05`); formula & KPI 2 use `"…"` (`CRIT-07`); `+150 s` linear/causal wording (`HIGH-02`); omits `2023` (`HIGH-07`); Chart 2 lacks Wilson CI bars & `z/p` (`MED-08`); Table `0.0%` hop 4–6 shares (`LOW-06`). |
| **Dash P4** | Currencies & FX | **NEEDS CORRECTION** | `12,045,967`, `9.23M` (`92.3%`), `228 Rows`, `49.0%` (`EUR+USD`), Top-10 bar, Volume vs Value grouped bar, and Top-6 table counts/medians/totals/shares all verify cleanly! **Errors:** footer cites non-existent `R11_home_currency_map.csv` (`CRIT-04`); omits `NR→AUD` adopted / 3-row EUR / 2 `ER` sentinel / `NA` hazard (`HIGH-06`); omits `2023` (`HIGH-07`); causal FX control wording (`HIGH-11`); settlement vs home currency & `$972.0B` label (`MED-09`). |
| **Dash P5** | Payment Values & Extreme-Tail | **NEEDS CORRECTION** | `54.18%` (`162/299`), `88/100`, `16.1%` (`$156.8B`), `0.73%` (`953/130,141`), log-histogram rates (`4.58% / 0.0414% / 0.399% / 48.5% / 100%`), and Top-100 quartile chart (`24/23/20/21` FF) all verify cleanly! **Errors:** `ECONOMIC LOGIC` claims *"massive risk-reduction ROI (BCBS)"* (`HIGH-04`); omits `2023` (`HIGH-07`); KPI 1 prints `774×` instead of `773×` & Table prints `0.7%`/`0.2%` vs `0.73%`/`0.16%` (`MED-03`); missing bin/Top-100/genuine-max footnotes (`MED-10`). |
| **Dash P6** | Anomaly Typologies & Amount Signatures | **NEEDS CORRECTION** | All 6 counts summing to `7,006`, unlabelled baseline separated, IQRs (`$12–$916`, `$4,295–$6,442,821`, etc.), and header chip `VERIFIED N02/N04 · PARTIAL N03` verify cleanly! **Errors:** mischaracterises FTC `SRC-05` (`HIGH-05`); omits `2023` (`HIGH-07`); Table `0.0%` hides 4 non-zero value shares, baseline prints `$3,662` on chart vs `$3,663` in table, bootstrap undocumented (`HIGH-09`); Chart 1 rounds to `71.0×` & `5.62×` (`MED-04`); Romance mean-vs-median frequency caveat (`MED-06`). |
| **Dash P7** | Calendar & Timing | **NEEDS CORRECTION** | `3.25×` (`134.6k` vs `41.4k`), `2.69×` (`586k` vs `218k`), `0.0695% [0.0678–0.0713%]`, `0.0744% [0.0695–0.0796%]`, `z = 1.84, p = 0.067`, peak week `19–23 Jun (205–220k/day, 0.073%)`, and heatmap/intraday curves verify cleanly. **Errors:** overstates non-significance (*"confirm calendar is not an independent risk signal"*) & causal *"EU–US overlap drives"* (`HIGH-03`); omits `2023` AND omits both partial boundary days (`HIGH-07`); rolling formula & `586k (93d total)` clarity (`LOW-02`, `LOW-03`). |
| **Dash P8** | Bank Network | **NEEDS CORRECTION** | `93.3%` (`623,167` repeat pairs, `9.33M` rows), `1,293,631` distinct pairs, `8,392` / `8,266` BICs, `HHI 0.0020 / 0.0027`, Top-12 pairs (`20,005` max), and Top-1/5/10/50 bar chart (`1.5/5.6/8.9/22.3%` & `1.7/6.8/11.3/26.7%`) match CSVs! **Errors:** KPI 5 `Rows / Pair: 7.7 / 1` omits all-pairs denominator & repeat-pair mean `15.0` (`HIGH-01`); omits `2023` (`HIGH-07`); causal *"force banks"* (`HIGH-11`); HHI scale/threshold attribution, *"zero dominant hub"* overstatement, and Table rounding `8.9%` vs `8.95%` & Gini `0.881` vs `0.882` (`MED-05`). |

---

## F. Cross-Document Consistency Table

| Metric / Structural Element | Slides Value | Dashboard Value | Evidence Value | Reconciliation Status |
|---|---|---|---|---|
| **Total records** | `10,000,000` (pp. 1–4) | `10,000,000` (pp. 1–8) | `10,000,000` (`D1_anomaly_amount_profile.csv`) | **MATCH** |
| **Number of fields** | `21` (pp. 2–3) | `21` (p. 1) | `21` raw CSV columns (`column_map.csv`) | **MATCH** |
| **Date range & year** | `93 calendar days`; `30 Apr` only (pp. 2, 3, 11) | `93 Days`; `Apr 30–Jul 31` (no year, pp. 1–8); `2 partial boundary days` (p. 1 only) | `2023-04-30` to `2023-07-31` UTC (93 days; **2** partial days: `6,161` & `2,311` rows) | **MISMATCH (`HIGH-07`)** — year `2023` missing in both; `31 Jul` omitted on Slide 11 & Dash p. 7 |
| **Labelled rows & rate** | `7,006` (`0.070%`, pp. 2–3, 5, 9) | `7,006` (`0.0701%`, CI `0.068–0.072%`, p. 1) | `7,006` (`0.07006%`, CI `[0.0684%, 0.0717%]`) | **MATCH** (rounding nuance `LOW-06`) |
| **Total payment value** | `$175.1B = 18.0%` (implies `$972B`; total not stated explicitly) | `$972.0B` (p. 1) | `$972,041,020,382.09` (`$972.04B`) | **MATCH** |
| **Gapped routes & hidden hops** | `767,204` gapped (`7.7%`; `92.3%` 1-hop; `"…"` on p. 6) | `767,204` (`7.67%`, `"…"` p. 3); **`767k hidden hops`** (p. 1 KPI 4) | `767,204` gapped rows (`7.672%`); **`831,251` total hidden hops**; ASCII `'...'` | **MISMATCH (`CRIT-07`)** — KPI 4 unit error & wrong ellipsis literal in both |
| **Endpoint mismatch** | `4.99% of gapped rows; 95.17% cross-country` (p. 6) | `4.99%; 95.17% cross-country` (p. 3, no 10M base) | First: `498,399 / 10M` (`4.98%`, `95.17%` cross-country); Last: `499,265 / 10M` (`4.99%`) | **MISMATCH (`CRIT-01`)** — wrong denominator & mixed endpoints |
| **Continuous paths & FX closure** | `9,232,796`; `12,045,967 = 12,045,967`, `0 exceptions` (pp. 4, 7) | `9.23M` (`92.3%`); `12,045,967 = 12,045,967`, `0 errors` (pp. 1, 4) | `9,232,796`; `12,045,967` (`NR→AUD`: `0` exc; `NR→EUR`: `3` exc; `2` `ER` sentinel) | **PARTIAL (`HIGH-06`)** — numbers match; edge-case conventions omitted |
| **Top-100 labelled & value share** | `88/100` (CI `80.2–93.0%`, p. 9; value share not shown) | `88/100` (all FF, CI `80.2–93.0%`, `$156.8B = 16.1%`, pp. 1, 5) | `88/100` (all FF, CI `[80.19%, 93.00%]`, `$156.80B = 16.13%`) | **MATCH** |
| **`≥ $100M` labelled rate** | `54.18%` (`162/299`, pp. 9, 14–15, 19) | `54.18%` (`162/299`, `774×` baseline, p. 5; `54.2%` table) | `54.1806%` (`162/299`, **`773.3×`** baseline) | **MINOR MISMATCH (`MED-03`)** — `774×` vs `773×` |
| **`≥ $1M` share & labelled rate** | **`Only 0.73% reach ≥ $1M`** (p. 9 subtitle) | `0.73%` labelled rate (`953/130,141`, `1.3%` vol, p. 5 KPI; `0.7%` table) | `1.301%` of rows reach `≥ $1M`; `0.732%` of those are labelled | **CRITICAL MISMATCH (`CRIT-02`, `MED-03`)** |
| **Fat-Finger `18.0%` value share** | `1,118 FF rows ≥ $100k` (`0.011%` rows, `$175.1B`, pp. 9, 15) | `0.019% of rows` (`1,940` all FF, `$175.1B`, p. 1) | `1,118 ≥ $100k`: `$175.125B` (`18.016%`); all `1,940`: `$175.137B` (`18.017%`) | **POPULATION MISMATCH (`MED-02`)** |
| **Baseline median USD** | `$3,661.90` on ratio plot (p. 10) | `$3,662` (p. 5 KPI, p. 6 chart) vs `$3,663` (p. 6 table) | All 10M: `$3,661.90`; Unlabelled (`9,992,994`, ratio denominator): **`$3,662.58`** | **MISMATCH (`HIGH-09`)** |
| **Typology median ratios** | `71.05×`, `5.625×`/`5.63×`, `0.02988×`/`0.03×` (p. 10) | KPIs: `71.05×`, `5.625×`, `0.0299×`; Chart: `71.0×`, `5.62×`, `0.030×` (p. 6) | `71.054×`, `5.625×`, `0.02988×` (`V_N02N03N04_anomaly_median_mw.csv`) | **PRECISION MISMATCH (`MED-04`)** |
| **Weekday / weekend volume & rate** | `134,565` vs `41,425` (`3.25×`); `0.0695%` vs `0.0744%` (`z=1.84, p=0.067`, p. 11) | `134.6k` vs `41.4k` (`3.25×` p. 7; `3.2×` p. 1); `0.0695%` vs `0.0744%` (`z=1.84, p=0.067`) | **`134,569`** vs `41,425` (`3.249×`); `0.0695%` vs `0.0744%` (`z=1.835, p=0.0665`) | **MISMATCH (`MED-01`, `LOW-01`)** — Slide 11 typo `134,565` |
| **Hop duration medians** | `140.0 / 293.0 / 455.5 / 505.5 s` (p. 8); `≈150 s each` (p. 14) | `140 / 293 / 455.5 / 505.5 / 382 / 52 s` (p. 3); `+150 s/hop (0 exceptions)` (p. 1) | `140.0 / 293.0 / 455.5 / 505.5 / 382.0 / 52.0 s` (gapped rows only) | **MISMATCH (`CRIT-05`, `HIGH-02`)** |
| **Repeat-pair share & pair mean/med** | `93.3%` in `623,167` repeat pairs `(mean 7.7, median 1)` (p. 12) | `93.3%` (`623,167` repeat pairs); KPI 5 `Rows/Pair: 7.7 / 1` (p. 8) | All 1,293,631 pairs: mean `7.73`, med `1.0`; Repeat pairs only: mean **`14.97`**, med **unverified** | **MISMATCH (`HIGH-01`)** |
| **Ordering / Beneficiary HHI & Top-10** | HHI `0.0020 / 0.0027`; Top-10 `8.95% / 11.30%` (p. 12) | HHI `0.0020 / 0.0027`; KPI Top-10 `8.95% / 11.30%`; Table `8.9% / 11.3%` (p. 8) | HHI `0.00198 / 0.00269`; Top-10 `8.949% / 11.302%`; Gini `0.8620 / 0.8815` | **MINOR MISMATCH (`MED-05`)** — Table `8.9%` & `0.881` |
| **Validation checks & readers** | `59/62`; `5 independent readers`; `|Δz| ≤ 0.03` (p. 4) | `59/62`; `5 readers · 3 tie Δz ≤ 0.03` (p. 1) | `59/62` single-validator pass (`v12`); Stage-2 = file-identity parsers; max MW `|Δz| = 0.047` | **MISMATCH (`CRIT-06`, `HIGH-12`)** |
| **Verification chips (D3 & D6)** | Slide 8: `PARTIALLY VERIFIED (N05)`; Slide 10: `PARTIALLY VERIFIED (N03)` | Dash p. 1: **`D3 = AUDIT`**, **`D6 = VERIFIED`**; Dash p. 3: **`AUDIT-VERIFIED`**; Dash p. 6: `PARTIAL N03` | `N01`, `N03`, `N05` = `PARTIALLY VERIFIED` | **CRITICAL MISMATCH (`CRIT-05`)** |
| **Finding numbering & mapping** | `FINDING 01–08` (pp. 5–12); `SEVEN FINDINGS` & `"1-to-1"` (p. 13); `ALL EIGHT RULES` (p. 14) | Overview (`D1`) + 7 feature pages (`D2–D8`, merging Routing + Duration on `D3`) | 8 Finding slides map onto 7 Feature dashboards | **STRUCTURAL MISMATCH (`HIGH-10`)** |

---

## G. Master Metric Register

### G.1 Dataset Profile Reconciliation (§4.1 — Explicit Year Correction)

| Dataset Profile Metric | Audit Spec §4.1 Value | Slides / Dashboard Value | Authoritative Repo Evidence | Verdict |
|---|---:|---|---|---|
| Total records | 10,000,000 | 10,000,000 | `10,000,000` (`STAGE2_IDENTITY_CHECK.md`; `D1_anomaly_amount_profile.csv`) | **CONFIRMED (`EVIDENCE-ONLY`)** |
| Number of fields | 21 | 21 | `21` raw CSV fields (`column_map.csv`; +4 derived in R `analysis_data.rds`) | **CONFIRMED (`EVIDENCE-ONLY`)** |
| Labelled rows | 7,006 | 7,006 | `7,006` (`9,992,994` blank/unlabelled; `validation_missing_values.csv`) | **CONFIRMED (`CSV-RECOMPUTED`)** |
| Labelled anomaly rate | ~0.07006% | `0.070%` / `0.0701%` | `7,006 / 10,000,000 = 0.07006%`, Wilson 95% CI `[0.06844%, 0.07172%]` | **CONFIRMED (`CSV-RECOMPUTED`)** |
| Observation window | 93 calendar days | 93 calendar days | `93` distinct UTC dates (`R15_window_calendar.csv`), **2 partial boundary days** | **CONFIRMED (`CSV-RECOMPUTED`)** |
| First date | **30 April 2026** *(Spec)* | `Apr 30` *(no year)* | **`2023-04-30T11:22:26Z`** (`6,161` rows — partial Sunday; `eda_time_range.csv`) | **YEAR CORRECTION: `2023` (`HIGH-07`)** |
| Last date | **31 July 2026** *(Spec)* | `Jul 31` *(no year)* | **`2023-07-31T09:56:01Z`** (`2,311` rows — partial Monday; `eda_time_range.csv`) | **YEAR CORRECTION: `2023` (`HIGH-07`)** |
| Total payment value | \$972.0B | \$972.0B | **`$972,041,020,382.09`** (`SUM(USD_AMOUNT)`, pre-normalized USD field) | **CONFIRMED (`CSV-RECOMPUTED`)** |
| Missing & duplicate rows | — | Not disclosed | `0` missing in analytical fields (`DISCLAIMER` blank on 9,999,999; `ANOMALY_TYPE` blank on 9,992,994); **`1` exact duplicate row** (`DUPLICATE_PAYMENT`, `EUR $32.36`) | **VERIFIED (`EVIDENCE-ONLY`)** |

### G.2 Complete 56-Metric Register (§4.2)

*Reproduction Levels: `CSV-RECOMPUTED` (30 metrics) = independently recalculated from repo evidence CSVs; `EVIDENCE-ONLY` (22 metrics) = traced to repo CSVs + SQL/Python/R scripts (raw 10M-row re-run blocked); `UNRESOLVED` (4 metrics) = missing/uncalculated/unopened. Currency basis for all monetary metrics = dataset-supplied `USD_AMOUNT` (USD-normalized).*

| ID | Metric Name | Exact Definition / Formula | Numerator | Denominator | Unit | Population (Exclusions) | Authoritative Source & Script | Repro Level | Pages |
|---|---|---|---|---|---|---|---|---|---|
| M01 | Total records | `COUNT(*)` | 10,000,000 | — | rows | All rows (0 excl.) | `STAGE2_IDENTITY_CHECK.md`; `v10_csv_identity_check.py` | `EVIDENCE-ONLY` | S1–4, D1–8 |
| M02 | Schema column count | Raw CSV header width | 21 | — | columns | Raw CSV (excl. 4 R-derived) | `column_map.csv`; `01_load_and_map.R` | `EVIDENCE-ONLY` | S2–3, D1 |
| M03 | Exact duplicate rows | `SUM(duplicated(dt))` across 21 cols | 1 | 10,000,000 | rows | All rows (`DUPLICATE_PAYMENT`) | `validation_duplicate_rows.csv`; `02_data_validation.R` | `EVIDENCE-ONLY` | *(missing S17)* |
| M04 | Labelled rows | `COUNT(ANOMALY_TYPE IS NOT NULL)` | 7,006 | — | rows | All rows (9,992,994 blank) | `D1_anomaly_amount_profile.csv`; `v11b_compute.py` | `CSV-RECOMPUTED` | S2–3, D1–2, D6 |
| M05 | Overall labelled rate & Wilson CI | `7,006 / 10,000,000` (Wilson $z=1.96$) | 7,006 | 10,000,000 | % | All rows (`0.07006%`, `[0.0684, 0.0717%]`) | `D5_wilson_intervals.csv`; `v12_validate.py` | `CSV-RECOMPUTED` | S2–3,5,9,11, D1–2,5,7 |
| M06 | Total payment value (USD) | `SUM(USD_AMOUNT)` | \$972,041,020,382.09 | — | USD | All 10M rows (`USD_AMOUNT > 0`) | `D1_anomaly_amount_profile.csv`; `v11b_compute.py` | `CSV-RECOMPUTED` | D1, D4, D5 |
| M07 | Unlabelled USD value & share | `SUM(USD_AMOUNT \| NULL) / Total` | \$795.425B | \$972.041B | % / USD | 9,992,994 unlabelled (`81.83%`) | `D1_anomaly_amount_profile.csv` | `CSV-RECOMPUTED` | D1, D6 |
| M08 | Other 5 labelled categories USD | `SUM(USD \| labelled & != FF)` | \$1.4786B | \$972.041B | % / USD | 5,066 non-FF labelled (`0.152%`) | `D1_anomaly_amount_profile.csv` | `CSV-RECOMPUTED` | D1 |
| M09 | Observation window length | `COUNT(DISTINCT UTC DATE)` | 93 | — | days | `2023-04-30`–`2023-07-31` (2 partial) | `D2_daily_series.csv`; `05_window_weekday_*.sql` | `CSV-RECOMPUTED` | S2–3,11, D1–8 |
| M10 | Validation pass ratio | Checks passing `v11` vs `v12` tol | 59 | 62 | checks | N01–N07 checks (excl. N08–N10) | `V_match_matrix.csv`; `v12_validate.py` | `CSV-RECOMPUTED` | S4,13, D1–8 |
| M11 | Type × Anomaly Cramér's V (3×7) | $\sqrt{\chi^2 / (N \cdot 2)}$ | $\chi^2 = 204.26$ | $N=10^7$ | V (0–1) | All 10M (`V = 0.003196`) | `V_N01_type_anomaly_contingency.csv`; `v12_validate.py` | `CSV-RECOMPUTED` | S5,13,14, D1,2 |
| M12 | Type × Participant Cramér's V | $\sqrt{\chi^2 / (N \cdot 2)}$ | $\chi^2 = 1.00\times 10^7$ | $N=10^7$ | V (0–1) | All 10M (`V = 0.707108`) | `D1_type_participants_contingency.csv`; `v11b_compute.py` | `CSV-RECOMPUTED` | S5,13, D2 |
| M13 | Type counts & volume shares | Direct / Indirect / Covered rows | 6,323,280 / 3,260,758 / 415,962 | 10,000,000 | rows / % | All 10M (`63.23 / 32.61 / 4.16%`) | `V_N01_type_anomaly_contingency.csv`; `01_structural*.sql` | `CSV-RECOMPUTED` | S5, D2 |
| M14 | Per-type labelled rates & CIs | Labelled / type rows (Wilson) | 4,395 / 2,464 / 147 | Type totals | % | `0.0695 / 0.0756 / 0.0353%` | `V_N01_type_anomaly_contingency.csv` | `CSV-RECOMPUTED` | S5, D2 |
| M15 | Within-anomaly Covered share | Covered rows / typology rows | 3 / 7 / 88 / 31 / 3 / 15 | Typology $n$ | % | Labelled (`0.12%–4.73%`; $V=0.116$) | `V_N01_type_anomaly_contingency.csv`; `04_statistical*.R` | `CSV-RECOMPUTED` | D2 (Chart 2) |
| M16 | Continuous-path rows (`QFLAG=Y`) | `COUNT(CONTINUITY_QFLAG='Y')` | 9,232,796 | 10,000,000 | rows / % | All 10M (`92.328%`; 0 exceptions) | `validation_continuity.csv`; `01_structural*.sql` | `EVIDENCE-ONLY` | S4,6,7, D4 |
| M17 | Gapped-path rows (`QFLAG=N`) | `COUNT(CONTINUITY_QFLAG='N')` | 767,204 | 10,000,000 | rows / % | All 10M (`7.672%`; 0 `'...'` exc.) | `V_N05_gap_hop_profile.csv`; `01_structural*.sql` | `CSV-RECOMPUTED` | S2,4,6,13, D1,3 |
| M18 | Total hidden hops (`'...'` count) | $\sum h \cdot n_h$ over gapped rows | 831,251 | — | hops | 767,204 gapped rows | `V_N05_gap_hop_profile.csv` | `CSV-RECOMPUTED` | D1 (misstated) |
| M19 | 1-hidden-hop share of gapped | `708,037 / 767,204` | 708,037 | 767,204 | % | Gapped rows (`92.288%` ≈ `92.3%`) | `V_N05_gap_hop_profile.csv` | `CSV-RECOMPUTED` | S6, D3 |
| M20 | Endpoint mismatch (first / last / both) | First/last `BIC8_PATH` ≠ endpoint BIC | 498,399 / 499,265 / 24,693 | 10,000,000 | rows / % | All 10M (`4.98% / 4.99% / 0.247%`) | `R19_endpoint_mismatch_counts.csv`; `06_anomaly*.sql` | `EVIDENCE-ONLY` | S6, D3 |
| M21 | First-mismatch cross-country share | Country diff among first mismatches | 474,324 | 498,399 | % | First-mismatch rows (`95.17%`) | `R19_endpoint_mismatch_counts.csv`; `06_anomaly*.sql` | `CSV-RECOMPUTED` | S6, D3 |
| M22 | FX predicted vs observed conversions | Adjacent `home_ccy` changes (`QFLAG=Y`) | 12,045,967 | 12,045,967 | conversions | Continuous paths (`NR→AUD`: 0 exc.; `NR→EUR`: 3 exc.; 2 `ER` `'?'`) | `R11_H13_NR_tiebreak_summary.csv`; `02_fx_rule_r11.sql` | `EVIDENCE-ONLY` | S4,7,13, D1,4 |
| M23 | Home-currency map size | Distinct Direct-ordering countries | 228 | — | countries | Direct ordering rows (`NA→NAD`; `ER` absent) | `F2_home_currency_AUD_tiebreak.csv`; `02_fx_rule_r11.sql` | `EVIDENCE-ONLY` | S7, D4 |
| M24 | EUR + USD vehicle share | `(3,198,639 + 1,702,991) / 10M` | 4,901,630 | 10,000,000 | % | All 10M (`49.016%`: EUR `32.0%`, USD `17.0%`) | `D4_currency_profile.csv`; `v11b_compute.py` | `CSV-RECOMPUTED` | S7, D4 |
| M25 | Top-12 settlement currency coverage | Sum of top 12 `CURRENCY_CODE` | 8,137,560 | 10,000,000 | % | All 10M (`81.38%` rows; `89.49%` USD) | `D4_currency_profile.csv` | `CSV-RECOMPUTED` | S7, D4 |
| M26 | Top-6 currency medians & USD shares | Per-currency median & `usd_sum/Total` | EUR \$4,604 (`36.8%`)..CNY \$1,347 (`0.9%`) | \$972.041B | USD / % | Per currency (`n` in `D4_currency_profile.csv`) | `D4_currency_profile.csv` | `CSV-RECOMPUTED` | S7, D4 |
| M27 | Hidden-hop group counts & medians | `median(TOTAL_DURATION)` by `extra_hops` | 140 / 293 / 455.5 / 505.5 / 382 / 52 s | `n = 708k..1` | seconds | 767,204 gapped rows ONLY | `V_N05_gap_hop_profile.csv`; `v12_validate.py` | `EVIDENCE-ONLY` | S8,13,14, D1,3 |
| M28 | Hidden-hop 1–3 labelled rates & CIs | Labelled / hop group `n` (Wilson) | 503 / 29 / 9 | 708,037 / 54,648 / 4,188 | % | `0.0710 / 0.0531 / 0.2149%` | `V_N05_gap_hop_profile.csv` | `CSV-RECOMPUTED` | S8,13,15, D3 |
| M29 | Hop-3 vs rest-of-gapped test | Two-proportion $z$ (two-sided) | `9/4,188` vs `532/763,016` | 767,204 | $z, p$ | Gapped rows (`z = 3.530, p = 0.000416`) | `V_N05_hop3_vs_rest.csv`; `v12_validate.py` | `CSV-RECOMPUTED` | S8, D3 |
| M30 | Hops 4–6 combined sample | `302 + 28 + 1` rows; `0` labelled | 0 | 331 | rows / status | Gapped hops 4–6 (`NOT ESTIMABLE`; Wilson upper `1.15%`) | `V_N05_gap_hop_profile.csv` | `CSV-RECOMPUTED` | S8,17, D3 |
| M31 | Overall duration anchors | Min / Median / p95 / Max `TOTAL_DURATION` | 2 / 56 / 3,403 / 21,649 s | 10,000,000 | seconds | All 10M (CI `55–57 s`) | `R7_duration_min_tail.csv`; `D4_duration_quantiles.csv` | `EVIDENCE-ONLY` | *(ref context)* |
| M32 | `≥ $100M` tail labelled rate | `162 / 299` (Wilson 95% CI) | 162 | 299 | % | Rows `≥ $100M` (`54.18%`, `[48.5, 59.7%]`; `773.3×`) | `V_N02_labeled_share_by_threshold.csv`; `A4_fatfinger*.csv` | `CSV-RECOMPUTED` | S9,13–15,19, D1,5 |
| M33 | `≥ $1M` population share & rate | `130,141 / 10M` & `953 / 130,141` | 130,141 / 953 | 10M / 130,141 | % | `1.301%` vol; `0.732%` labelled (`[0.69, 0.78%]`) | `V_N02_labeled_share_by_threshold.csv` | `CSV-RECOMPUTED` | S9, D5 |
| M34 | `≥ $100k` & `≥ $10B` tier rates | `1,572 / 968,648` & `3 / 3` | 1,572 / 3 | 968,648 / 3 | % | `0.1623%` (`9.69%` vol) & `100.0%` (all FF) | `V_N02_labeled_share_by_threshold.csv`; `D4_log_amount*.csv` | `CSV-RECOMPUTED` | S9, D5 |
| M35 | Top-100 labelled count & Wilson CI | Labelled among top 100 `USD_AMOUNT` | 88 | 100 | count / % | Top 100 (`88.0%`, `[80.19, 93.00%]`, all FF) | `D4_top100_amounts.csv`; `V_N02_top100_composition.csv` | `CSV-RECOMPUTED` | S9,13,15, D1,5 |
| M36 | Top-100 USD value & share | `SUM(Top-100 USD) / Total USD` | \$156.8018B | \$972.0410B | USD / % | Top 100 (`16.131%` ≈ `16.1%`) | `D4_top100_amounts.csv`; `D1_anomaly_amount_profile.csv` | `CSV-RECOMPUTED` | D5 |
| M37 | Log10 amount histogram (13 bins) | `floor(log10(USD_AMOUNT))` (`b = -2..10`) | Bin counts & labelled | 10,000,000 | rows / % | All 10M (`4.58%` at 1¢ → `0.0414%` at \$1k → `100%` at \$10B) | `D4_log_amount_histogram.csv`; `v11b_compute.py` | `CSV-RECOMPUTED` | S9, D5 |
| M38 | Fat-Finger USD value share (all vs ≥\$100k) | `FF USD / Total USD` | \$175.137B (1,940) / \$175.125B (1,118) | \$972.041B | USD / % | `18.017%` (all FF) / `18.016%` (`1,118 ≥ $100k`) | `D1_anomaly_amount_profile.csv`; `V_N02_fatfinger*.csv` | `CSV-RECOMPUTED` | S9,13–15, D1,6 |
| M39 | Baseline median USD (all vs unlabelled) | `median(USD_AMOUNT)` | \$3,661.90 (all) / \$3,662.58 (unlab.) | 10M / 9,992,994 | USD | All 10M vs 9,992,994 unlabelled | `D4_amount_moments.csv`; `D1_anomaly_amount_profile.csv` | `EVIDENCE-ONLY` | S10, D5,6 |
| M40 | Per-typology counts, medians, IQRs | `n`, `P25`, `P50`, `P75` of `USD_AMOUNT` | 6 typologies (`Σ = 7,006`) | 7,006 | rows / USD | All 7,006 labelled + unlabelled baseline | `D1_anomaly_amount_profile.csv`; `v11b_compute.py` | `EVIDENCE-ONLY` | S10, D6 |
| M41 | Per-typology median ratios & bootstrap CIs | `typology_med / $3,662.58` (10k boot) | `71.05×`, `5.625×`, `0.0299×`, `1.09/0.86/0.79×` | \$3,662.58 | ratio | Each typology vs fixed unlabelled median | `V_N02N03N04_anomaly_median_mw.csv`; `v12_validate.py` | `CSV-RECOMPUTED` (ratios) / `EVIDENCE-ONLY` (boot) | S10,13–15, D1,6 |
| M42 | Mann-Whitney $z$-scores (6 typologies) | Global rank sum $U_1$ normal approx. | `36.1 / 17.6 / −54.6 / −2.29 / 0.62 / −0.42` | $N=10^7$ | $z$ | See `HIGH-12` (`v11` vs `v12` pool diff) | `V_N02N03N04_anomaly_median_mw.csv`; `D1_anomaly_mw_effect.csv` | `EVIDENCE-ONLY` | S4, D1,6 |
| M43 | Romance rows per ordering account | `2,476 / 500` vs `10M / 391,132` | Mean `4.952` (med `5.0`) vs `25.567` (med `3.0`) | 500 / 391,132 | rows/acct | Distinct ordering accounts (`max 8 vs 75,803`) | `V_N03_romance_frequency_probe.csv`; `A1_romance*.csv` | `CSV-RECOMPUTED` (means) / `EVIDENCE-ONLY` (counts) | S10,13–14, D6 |
| M44 | Weekday / weekend daily volume & ratio | `8,881,524/66` vs `1,118,476/27` | `134,568.5` vs `41,425.0` (`3.249×`) | 66 wd / 27 we | rows/day | 93 days (`3.193×` on 91 full days) | `D2_daily_series.csv`; `v12_validate.py` | `CSV-RECOMPUTED` | S11,14, D1,7 |
| M45 | Peak day & peak week metrics | Max daily row count; `19–23 Jun` | `220,212` (`2023-06-23`); `779/1,065,631 = 0.0731%` | Daily / 5-day | rows / % | Full 93-day UTC series | `D2_daily_series.csv` | `CSV-RECOMPUTED` | S11, D1,7 |
| M46 | Intraday hourly peak / trough & ratio | `SUM(rows)` by UTC hour (93d) | `585,888` (`15:00`) vs `218,010` (`03:00`) | 24 UTC hours | rows / ratio | All 10M (`2.687×`) | `D2_hour_dow_long.csv` | `CSV-RECOMPUTED` | S11,14, D7 |
| M47 | Weekday vs weekend rate test | Two-proportion $z$ (two-sided) | `832/1.12M` (`0.0744%`) vs `6,174/8.88M` (`0.0695%`) | 10,000,000 | %, $z, p$ | `z = 1.835, p = 0.0665` (`p = 0.0593` on 91d) | `V_N06_weekend_vs_weekday.csv`; `D2_daily_series.csv` | `CSV-RECOMPUTED` | S11,14, D1,7 |
| M48 | Distinct ordering / beneficiary BICs | `COUNT(DISTINCT BIC8)` | 8,392 / 8,266 | — | BICs | All 10M rows | `V_N07_bic_concentration_recalc.csv`; `v12_validate.py` | `EVIDENCE-ONLY` | D8 |
| M49 | BIC HHI, Gini, Top-1/5/10/50 shares | $\sum s_i^2$ (0–1 scale, count shares) | Ord: `0.00198 / 0.8620 / 1.54–22.32%`; Ben: `0.00269 / 0.8815 / 1.69–26.72%` | 10,000,000 | index / % | Ordering vs Beneficiary BICs | `V_N07_bic_concentration_recalc.csv`; `D3_bic_conc*.csv` | `EVIDENCE-ONLY` | S12–13,19, D1,8 |
| M50 | Distinct / repeat / singleton pairs & means | `(ORDERING_BIC8, BENEFICIARY_BIC8)` | `1,293,631` / `623,167` (`93.30%`) / `670,464`; all mean `7.73`, med `1.0`; rep mean `14.97` | 10M / pairs | pairs / rows | All pairs vs repeat pairs (`count ≥ 2`) | `V_N07_pairs_recalc.csv`; `D3_repeat_pair_share.csv` | `CSV-RECOMPUTED` (means/singletons) / `EVIDENCE-ONLY` (counts/med) | S12–15,19, D1,8 |
| M51 | **Repeat-pair-only median frequency** | `median(c)` for pairs with `c >= 2` | **UNAVAILABLE** | 623,167 | rows/pair | Repeated pairs only | Absent from all repo CSVs | **`UNRESOLVED`** | S12 (implied) |
| M52 | Top-20 / Top-12 bank pair counts | `ORDER BY c DESC LIMIT 20` | Max `20,005` (`0001MQM0→0009TNT0`, `0.20%`) | 10,000,000 | rows | Top directed pairs | `D3_pairs_top20_count.csv` | `EVIDENCE-ONLY` | S12, D8 |
| M53 | **Four-eyes tail check ROI** | Risk-reduction benefit / review cost | **NOT CALCULATED** | — | ROI | Uncalculated claim (`HIGH-04`) | No calculation in repo | **`UNRESOLVED`** | S9, D5 |
| M54 | **`SRC-09` CPMI Brief 12 content** | Calendar-seasonality claim support | **UNOPENED** | — | reference | URL HTTP 200 only (`HIGH-08`) | `03_REAL_WORLD_RESEARCH.md` line 106 | **`UNRESOLVED`** | S11, S18 |
| M55 | **`SRC-10` FATF publication date** | Document cover date (`2016`) | **DATE UNVERIFIED** | — | reference | Wayback page undated (`HIGH-08`) | `03_REAL_WORLD_RESEARCH.md` line 112 | **`UNRESOLVED`** | S18 |
| M56 | **Raw 10M-row end-to-end recomputation** | Independent execution of SQL/R/Python on raw CSV | **BLOCKED** | 10,000,000 | rows | Raw CSV / `.duckdb` / `.rds` absent from archive | Archive boundary (§0) | **`UNRESOLVED` (BLOCKED)** | Global |

*Verified Register Tally (exact sum = 56 metrics): `0` raw-dataset recomputed + `33` `CSV-RECOMPUTED` + `3` hybrid (`M41`, `M43`, `M50`) + `15` `EVIDENCE-ONLY` + `5` `UNRESOLVED` (`M51`, `M53`, `M54`, `M55`, `M56`).*

---

## Statistical Audit Register (§8)

| Test ID | Research Question | $H_0$ / $H_1$ | Population & $n$ | Method & Variables | Test Statistic & $p$-value | CI & Effect Size | Interpretation & Limitations |
|---|---|---|---|---|---|---|---|
| **ST-01** | Are anomaly labels associated with transaction type (N01)? | $H_0$: Type $\perp$ 7-level label; $H_1$: Dependent | All rows, $N=10^7$ | Pearson $\chi^2$ (3×7: `TRANSACTION_TYPE_CODE` × 7-level `ANOMALY_TYPE`) | $\chi^2 = 204.26$, $df=12$, $p < 10^{-36}$ | Cramér's $V = 0.0032$; $\min E = 13.19 \ge 5$ | Rejects exact independence, **practically negligible overall association**. Binary 3×2: $\chi^2=86.02, V=0.0029$. Within 7,006 labelled rows (3×6): $\chi^2=189.07, V=0.1162$ (Covered drops to `0.12%–0.74%` on scams). |
| **ST-02** | Is transaction type structurally tied to participant count (F01)? | $H_0$: Type $\perp$ `PARTICIPANT_COUNT`; $H_1$: Dependent | All rows, $N=10^7$ | Pearson $\chi^2$ (3×19) | $\chi^2 = 1.00\times 10^7$, $p \approx 0$ | Cramér's $V = 0.7071$ | Near-deterministic structural rule (`Direct ⇔ 2`; `Indirect/Covered ⇔ ≥3`, 0 violations). |
| **ST-03** | Do anomaly typologies differ in USD amount vs baseline (N02–N04)? | $H_0$: Stochastic equality vs baseline; $H_1$: Location shift | 6 typologies ($n_1=317..2,476$) vs baseline ($N=10^7$) | Global-rank Mann-Whitney $U$ (normal approx.) + 10k percentile bootstrap (seed 2026) | FF $z=+36.11$, CEO $z=+17.65$, Rom $z=-54.57$; Dup $-2.29$, Acct $+0.62$, Rec $-0.42$ | Median ratios & CIs: FF `71.05× [49.4–95.8]`, CEO `5.625× [3.97–7.92]`, Rom `0.0299× [0.0265–0.0347]` | Large practical separation for FF, CEO, Romance; process anomalies span 1×. **Limits:** `v12` rank-pool inconsistency (`HIGH-12`); bootstrap holds baseline fixed; unadjusted for 6 tests (all 3 large effects survive Bonferroni). |
| **ST-04** | Do amounts differ across the 6 labelled typologies (R script)? | $H_0$: Identical distributions across 6 labels; $H_1$: At least one differs | Labelled rows, $n=7,006$ | Kruskal-Wallis + pairwise Wilcoxon (**Bonferroni-adjusted**) | $H = 2,674.00$, $p \approx 0$ | Confirms massive cross-typology amount separation | Independently corroborates ST-03 within labelled rows only (`04_statistical_testing.R`). |
| **ST-05** | Is the 3-hidden-hop labelled rate elevated above other gapped rows (N05)? | $H_0: p_{\text{hop3}} = p_{\text{rest}}$; $H_1: p_{\text{hop3}} \ne p_{\text{rest}}$ | Gapped rows, $n=767,204$ (`4,188` vs `763,016`) | Pooled two-proportion $z$-test (two-sided) + Wilson 95% CIs | $z = 3.530$, $p = 0.000416$ | Hop-3 `0.215% [0.113, 0.408%]` vs Hop-1 `0.071% [0.065, 0.078%]` (non-overlapping) | Statistically robust 3× relative lift, **but** only `9` labelled events; absolute rate tiny (`0.215%`); hops 4–6 (`n=331, 0` labelled) **NOT ESTIMABLE** (Wilson upper `1.15%`). Unadjusted for multiple hop bands. |
| **ST-06** | Does weekend labelled rate differ from weekday rate (N06)? | $H_0: p_{\text{we}} = p_{\text{wd}}$; $H_1: p_{\text{we}} \ne p_{\text{wd}}$ | All rows, $N=10^7$ (`1.12M` vs `8.88M`) | Pooled two-proportion $z$-test (two-sided) + Wilson 95% CIs | $z = 1.835$, $p = 0.0665$ (91 full days: $z=1.886, p=0.0593$) | We `0.0744% [0.0695, 0.0796%]` vs Wd `0.0695% [0.0678, 0.0713%]`; $\Delta = +0.0049$ pp | **Not statistically significant at $\alpha = 0.05$** and practically negligible; **does NOT prove rates are identical**. Note 7-day DOW $\chi^2=30.56$ ($V=0.00175$) & 24-hour $\chi^2=115.62$ ($V=0.00340$). |
| **ST-07** | Does duration correlate monotonically with participants/conversions (R)? | $H_0: \rho_s = 0$; $H_1: \rho_s \ne 0$ | All rows, $N=10^7$ | Spearman rank correlation (`exact=FALSE`) | Parts $\rho_s = 0.2352$, Conv $\rho_s = 0.1878$ ($p \approx 0$) | Weak-to-moderate monotonic association | Observational association across all rows (`stat_spearman_results.csv`); does not imply linear `+150 s/hop`. |

- **§8.1 Confidence Intervals:** Wilson score 95% CIs (`z = 1.96`) are well suited for rare proportions (`0.035%–0.215%`) and finite tails (`n = 100`, `299`). Bootstrap 95% CIs in `v12` use `10,000` percentile resamples (`seed = 2026`, resampling typology rows only, divided by fixed unlabelled median `$3,662.58`); `v11` global medians (`D5_bootstrap_medians.csv`) used `1,000` subsamples of `200,000` rows (`seed = 42`, NOT standard $n$-out-of-$n$ bootstrap — correctly unused on slides).
- **§8.2 Multiple Comparisons:** Bonferroni correction was applied in `04_statistical_testing.R` (15 pairwise Wilcoxon tests) and NOT applied in `v12_validate.py`. Main headline effects (FF, CEO, Romance, Hop-3) easily survive Bonferroni; no retrospective recalculation is inserted into PDFs without disclosure.
- **§8.3 Small Samples:** Hops 4–6 (`n = 302, 28, 1`, `0` labelled), Covered scam cells (`3, 3, 7` rows), `≥ $10B` (`n = 3`), and `NR` Direct ordering rows (`n = 2`) are small-sample regimes requiring explicit caveats and `"not estimable"` handling where `0` events occur.
- **§8.4 Effect Size vs Significance:** Enforced throughout: $N = 10^7$ makes trivial differences (`V = 0.0032`) highly significant, while $p = 0.0665$ does not prove equality.

---

## H. Source-to-Claim Register (§10)

### H.1 Core Claims C01–C08 Mapping

| Claim ID | Claim | Internal Evidence | External Reference (Mechanism Only) | Evidence Supports Current Wording? |
|---|---|---|---|---|
| **C01** | Transaction type is structural, not an overall anomaly-risk shortcut | `V_N01_type_anomaly_contingency.csv`; `V_N01_effect_summary.csv`; `D1_type_participants_contingency.csv` (`F01`/`N01`) | `SRC-10` (FATF risk-based approach) | **NO (`CRIT-03`)** — current text falsely says *"independent"* and *"every typology mirrors ~4% Covered"*; must revise to *"practically negligible overall association (V = 0.0032)"* with Covered scam caveat. |
| **C02** | Hidden hops are exactly recoverable from route strings | `R4_dots_vs_extra_gapped.csv`; `01_structural_identities_r1_r10.sql`; `03_residual_gapped_r4.sql` (`F02`); `R19_endpoint_mismatch_counts.csv` (`F06`) | `SRC-11` (SWIFT gpi transparency); `SRC-10` (FATF) | **NO (`CRIT-01`, `CRIT-07`)** — formula uses Unicode `"…"` instead of ASCII `"..."`, Dashboard KPI says `767k hidden hops`, and Slide 6 attaches `4.99%` endpoint mismatch to gapped rows. |
| **C03** | FX conversion follows consecutive bank home-currency changes | `02_fx_rule_r11.sql`; `F2_home_currency_AUD_tiebreak.csv`; `R11_H13_NR_tiebreak_summary.csv`; `R11_fx_rule_exceptions.csv`; `R11_map_coverage_NA_ER.csv` (`F04`/`F05`) | `SRC-07` (BCBS operational resilience) | **PARTIAL (`CRIT-04`, `HIGH-06`, `HIGH-11`)** — closure math holds under `NR→AUD` + `'?'` sentinel (`2 ER` rows), **but** cites non-existent `R11_home_currency_map.csv`, omits 3-row `NR→EUR` sensitivity & `ER`/`NA` caveats, and claims causal error reduction. |
| **C04** | Settlement duration increases with hidden-hop complexity | `V_N05_gap_hop_profile.csv`; `V_N05_hop3_vs_rest.csv`; `D1_gap_extra_profile.csv` (`N05`) | `SRC-08` (CPMI Brief 13 G20 speed/transparency); `SRC-11` (SWIFT gpi) | **NO (`CRIT-05`, `HIGH-02`)** — `+150 s/hop` implies constant linear causation (and Dashboard p. 1 tags it `(0 exceptions)` / `AUDIT`); must state non-linear gapped-only association (`140 → 505.5 s`, hops 4–6 not estimable) and `PARTIAL N05` status. |
| **C05** | Extreme payment values concentrate labelled anomalies and dollar value | `V_N02_labeled_share_by_threshold.csv`; `V_N02_top100_composition.csv`; `V_N02_fatfinger_concentration.csv`; `D4_top100_amounts.csv`; `D4_log_amount_histogram.csv` (`N02`/`F08`) | `SRC-07` (BCBS operational resilience) | **NO (`CRIT-02`, `HIGH-04`, `MED-02`)** — Slide 9 misstates `0.73%` as share reaching `≥ $1M`; Slide 9 & Dashboard p. 5 claim unproven four-eyes ROI; Fat-Finger row base differs (`1,118` vs `1,940`). |
| **C06** | Anomaly typologies display distinct USD amount signatures | `V_N02N03N04_anomaly_median_mw.csv`; `D1_anomaly_amount_profile.csv`; `V_N03_romance_frequency_probe.csv` (`N02`/`N03`/`N04`) | `SRC-01` (FBI IC3 BEC); `SRC-03` (FBI IC3 PSA); `SRC-05` (FTC Romance Scams); `SRC-11` (SWIFT gpi Stop & Recall) | **NO (`HIGH-05`, `HIGH-09`, `MED-04`, `MED-06`)** — mischaracterises FTC `SRC-05` as *"retail personal-balance limits"*, mislabels ratio baseline `$3,661.90` on Slide 10, displays `0.0%` on 4 non-zero value shares, and omits bootstrap & mean-vs-median frequency details. |
| **C07** | Calendar drives operational volume without proven weekend risk uplift | `D2_daily_series.csv`; `D2_hour_dow_long.csv`; `V_N06_weekend_vs_weekday.csv`; `V_N06_sunday_vs_saturday_by_week.csv` (`N06`/`F07`) | `SRC-09` (CPMI Brief 12 — **UNOPENED, URL existence only**); `SRC-08` (operating hours context) | **NO (`HIGH-03`, `HIGH-07`, `MED-01`)** — overstates `p = 0.067` as proof of equal risk, uses causal *"EU–US overlap drives"*, omits year `2023` & `31 Jul` partial day, and contains `134,565` typo on Slide 11. |
| **C08** | Reused bank pairs dominate volume without single-node volume monopoly | `V_N07_pairs_recalc.csv`; `D3_repeat_pair_share.csv`; `D3_pairs_top20_count.csv`; `V_N07_bic_concentration_recalc.csv` (`N07`) | `SRC-10` (FATF correspondent banking & de-risking warning) | **NO (`HIGH-01`, `HIGH-11`, `MED-05`)** — Slide 12 attaches all-pairs `(mean 7.7, median 1)` to repeat pairs (`mean 15.0`), Dashboard p. 8 uses causal *"force banks"* and omits HHI scale/threshold attribution. |

### H.2 External Reference Audit (`03_REAL_WORLD_RESEARCH.md` vs Slide 18)

| SRC ID | Citation Summary | Repo Verification Status | Supports Claim? | Audit Issues Found |
|---|---|---|---|---|
| **SRC-01** | FBI IC3, *Business Email Compromise (BEC)*, n.d. (`https://www.ic3.gov/CrimeInfo/BEC`) | `VERIFIED (direct)` | **Yes** — BEC mechanism & recall/Hold Harmless | Missing APA formatting (`HIGH-08`) |
| **SRC-03** | FBI IC3, *PSA I-091919-PSA*, 19 Sep 2019 (`https://www.ic3.gov/PSA/2019/PSA190919`) | `VERIFIED (direct)` | **Yes** — elder romance scam mechanism | Missing APA formatting (`HIGH-08`); omitted from Slide 14 footer (`LOW-04`) |
| **SRC-05** | Fletcher, E. (FTC), *Romance scammers' favorite lies exposed*, 9 Feb 2023 (`https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2023/02/romance-scammers-favorite-lies-exposed`) | `VERIFIED (direct)` | **Partial — Misused (`HIGH-05`)** — supports mixed payment methods (`$650–$700` apps/gift cards vs `$10,000` bank wires), **NOT** *"retail personal-balance limits"* | Truncated URL `ftc.gov` & missing APA (`HIGH-08`); mischaracterised on Slides 10, 14 & Dash p. 6 (`HIGH-05`) |
| **SRC-07** | BCBS (BIS), *Principles for operational resilience*, 31 Mar 2021 (`https://www.bis.org/bcbs/publ/d516.htm`) | `VERIFIED (direct)` | **Partial — Overclaimed (`HIGH-04`)** — supports operational-risk governance frame, **NOT** *"massive four-eyes ROI"* or causal FX error reduction | Missing APA (`HIGH-08`); misused for ROI on Slide 9 & Dash p. 5 (`HIGH-04`) |
| **SRC-08** | Lammer, Leppanen & Semorile (CPMI, BIS), *CPMI Briefs No 13*, 27 May 2026 (`https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey`) | `VERIFIED (direct)` | **Yes** — G20 speed/transparency priority | Truncated URL `bis.org` & missing APA (`HIGH-08`) |
| **SRC-09** | Aksonthung, Kosse & Mustafi (CPMI, BIS), *CPMI Briefs No 12*, 27 Apr 2026 (`https://www.bis.org/publications/202604-commentary-red-book`) | **`URL VERIFIED (existence only — NOT OPENED)`** | **UNVERIFIED CONTENT** — never read; cannot substantiate calendar/overlap claims | Truncated URL & missing APA; contradicts Slide 18's `REFERENCES · VERIFIED` chip (`HIGH-08`) |
| **SRC-10** | FATF, *Guidance on Correspondent Banking Services*, **date unverified** (`https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Correspondent-banking-services.html`) | `VERIFIED (Wayback 2023-01-18 / 2025-01-22)` · **Date UNVERIFIED** | **Yes** — risk-based approach & de-risking warning | Truncated URL `fatf-gafi.org`, missing APA, and date unverified (`HIGH-08`) |
| **SRC-11** | SWIFT, *Swift GPI — The new norm in cross-border payments*, capture 4 Nov 2024 (`https://www.swift.com/our-solutions/swift-gpi`) | `VERIFIED (Wayback 2024-11-04)` | **Yes** — chain transparency & Stop-and-Recall | Missing APA (`HIGH-08`) |

*(Note: `UNV-1` FinCEN, `UNV-2` BIS Correspondent Data, `UNV-3` Bech/Atalay & Soramäki, `UNV-4` Mizuho fat-finger, and `UNV-5` unopened FTC items are properly excluded from both PDFs.)*

---

## Missing-Evidence, Data-Coverage & Impossible-to-Verify Audit (§11 & §17.11)

### Feature-Group Coverage Matrix (§11)

| Feature Group | Described? | Chart / Table? | Denominator Stated? | Rule Explicit? | Status Chip Accurate? | Limitation Shown? | Economic Context? | Practical Action? | Traceable Source? |
|---|---|---|---|---|---|---|---|---|---|
| **1. Transaction Type (`F01`/`N01`)** | Yes | Yes | Yes | **Needs fix** (`CRIT-03`) | Yes (Dash p. 2 / Slide 5) | Partial | Yes | Yes | **Broken filename** (`CRIT-04`) |
| **2. Routing & Hidden Hops (`F02`/`F06`)** | Yes | Yes | **Broken** (`CRIT-01`) | **Broken `"…"`** (`CRIT-07`) | **Wrong on Dash p. 1 & 3** (`CRIT-05`) | Partial | Needs framing | Yes | Yes |
| **3. Currencies & FX (`F04`/`F05`)** | Yes | Yes | Yes | Yes (needs `NR`/`ER` detail) | Yes | **Incomplete** (`HIGH-06`) | Needs framing | Yes | **Broken filename** (`CRIT-04`) |
| **4. Duration & Complexity (`F03`/`N05`)** | Yes | Yes | Partial (missing gapped-only note) | **Linear `+150s`** (`HIGH-02`) | **Wrong on Dash p. 1 & 3** (`CRIT-05`) | Yes (`4–6` not est.) | Needs framing | Yes | Yes |
| **5. Payment Values & Tail (`F08`/`N02`)** | Yes | Yes | **Broken Slide 9** (`CRIT-02`) | Yes | Yes | Partial (`MED-10`) | **False ROI** (`HIGH-04`) | Yes (needs synth tag) | Yes |
| **6. Anomaly Typologies (`N02`–`N04`)** | Yes | Yes | Yes (baseline mismatch `HIGH-09`) | Yes | **Wrong Dash p. 1** (`CRIT-05`) | Partial (`MED-06`) | **Misuses FTC** (`HIGH-05`) | Yes | Yes |
| **7. Calendar & Timing (`F07`/`N06`)** | Yes | Yes | Partial (`HIGH-07`) | **Overstates `p=0.067`** (`HIGH-03`) | Yes | **Omits `31 Jul`** (`HIGH-07`) | **Unopened `SRC-09`** | Yes | Yes |
| **8. Bank Network (`N07`)** | Yes | Yes | **Broken Flag A** (`HIGH-01`) | **Wrong repeat mean/med** | Yes | Partial (`MED-05`) | Causal `"force"` | Yes | Yes |

### Analytical Areas Present in Repo but Excluded from Headlines (Assessment)
- **`N08` (Account asymmetry: `391,132` ordering vs `2,590,877` beneficiary accounts), `N09` (skew `1,108`, kurtosis `1.45M`, round-1000 `1.94%`), `N10` (anomaly rate by conversion level: `0.040%` at conv 0 vs `0.073%–0.080%` at conv 1–3):** Classified as **`AWAITING VALIDATION` / Exploratory** — correctly excluded from final headlines!
- **`R14` (Party combos B→B `56.0%`, C→C `22.7%`, B→C `15.2%`, C→B `6.1%`), `R12` (Covered share by conversion level `15.8%` at conv 0 vs `10.6%` at conv 1), `F09/RH1` (IBAN prefix match `100%` strict), `A1/A2` (Romance closed-loop / CEO twin keys):** Useful optional backup material for Q&A; not essential to add to the 27 pages.
- **`F05` (`keep_default_na=False` Namibia `NA→NAD` hazard) & `validation_duplicate_rows.csv` (1 exact duplicate):** **Essential** brief governance disclosures to add to Slide 7/Dashboard p. 4 (`F05`) and Slide 17 (duplicate + single-validator disclosure).

### Explicit Inventory: What Remains IMPOSSIBLE to Verify in This Audit (§17.11)
1. **Direct raw-row recomputation of all 10,000,000 records:** Impossible because `swift_umdac_datathon_2026_fictitious_payment_data.csv`, `swift.duckdb`, `clean_data.rds`, and `analysis_data.rds` are absent from the uploaded archive (`isomorphx-labs-main.zip`). Every `EVIDENCE-ONLY` metric in Section G relies on the repository's exported CSVs, SHA-256 logs, and verified SQL/Python/R scripts rather than fresh raw-table execution.
2. **Repeat-pair-only median frequency (`count >= 2`):** Impossible to compute from any available CSV (`V_N07_pairs_recalc.csv` exports only all-pairs median `1.0`, `distinct_pairs`, `repeat_pairs`, and `rows_in_repeat_pairs`, while `D3_pairs_top20_count.csv` holds only the top 20 pairs). Requires raw data.
3. **True tie-free, clean-pool Mann-Whitney $z$-scores (`n1` vs `n_unlabeled` ranked strictly on `n1 + n_unlabeled`):** Impossible to recompute without raw `USD_AMOUNT` and `ANOMALY_TYPE` vectors (`HIGH-12`).
4. **Full text verification of `SRC-09` (CPMI Brief 12) and publication cover date of `SRC-10` (FATF Guidance):** Marked unopened / date unverified in `03_REAL_WORLD_RESEARCH.md` (no web fetch performed during this audit unless requested; must be opened manually or removed/qualified).
5. **Real-world operational ROI, false-positive rate, precision, or recall of proposed monitoring lanes:** Impossible because the dataset is synthetic with `99.93%` unlabelled rows and contains no cost or ground-truth normal labels.

---

## I. Required Corrections Summary

*(Complete before/after specifications, evidence citations, affected pages, and downstream impacts are provided in the companion [CORRECTION_PLAN.md](file:///C:/Users/fucha/.gemini/antigravity/brain/ad2cbf8b-79ca-4667-86b6-68553d856498/CORRECTION_PLAN.md).)*

### 1. Confirmed Factual Corrections (Must Apply)
- **`CRIT-01`:** Fix `4.99%` endpoint mismatch denominator (`4.98%` first-entry `498,399/10M`, `95.17%` cross-country; `4.99%` last-entry `499,265/10M`; flat across gapped/continuous) on Slide 6 & Dashboard p. 3.
- **`CRIT-02`:** Fix Slide 9 subtitle (`1.30%` of rows reach `≥ $1M`, and `0.73%` of those are labelled).
- **`CRIT-03`:** Fix Dashboard p. 2 Chart 2 subtitle (`Covered` drops to `0.12%–0.74%` on scam labels vs `4.5%–4.7%` on process errors).
- **`CRIT-04`:** Replace non-existent `V_N01_type_label_cramersV.csv` and `R11_home_currency_map.csv` with exact repo filenames on Slides pp. 5, 7 & Dashboard pp. 2, 4.
- **`CRIT-05`:** Correct verification chips on Dashboard p. 1 (`MIXED STATUS`, `D3 = AUDIT / PARTIAL`, `D6 = VERIFIED / PARTIAL`, remove `(0 exceptions)` from `+150 s/hop`) and Dashboard p. 3 (`AUDIT F02/F06 · PARTIAL N05`).
- **`CRIT-07`:** Fix route ellipsis literal from `"…"` to ASCII `"..."` (Slide 6, Dashboard pp. 1, 3) and fix Dashboard p. 1 KPI 4 from `767k hidden hops` to `767k gapped rows (831k hidden hops)`.
- **`HIGH-01`:** Separate all-pairs (`mean 7.7, median 1`) from repeat-pair (`mean 15.0`) statistics on Slide 12 & Dashboard p. 8.
- **`HIGH-09`:** Replace `0.0%` value shares on Dashboard p. 6 table with exact small-percentage precision (`0.0005%`–`0.0099%`), and align baseline median label to unlabelled `$3,662.58` (`$3,663`) on Slide 10 & Dashboard p. 6.
- **`HIGH-10`:** Reconcile Slide 13 (`SEVEN FINDINGS` & `"1-to-1"`) with Slides 5–12 (8 findings), Slide 14 (`ALL EIGHT RULES`), and Dashboard's 7 feature pages (`D2–D8`).
- **`MED-01`–`MED-05`:** Fix Slide 11 weekday typo (`134,569`), harmonize Fat-Finger `1,940` vs `1,118 ≥ $100k`, fix Dashboard p. 5 (`773×`, `0.73%`, `0.16%`), Dashboard p. 6 chart (`71.05×`, `5.63×`), and Dashboard p. 8 table (`8.95%`, `0.882`).

### 2. Wording Corrections (Must Apply)
- **`CRIT-03`:** Remove *"generated independently"* on Slide 5, Dashboard p. 1, Dashboard p. 2 → *"no practically meaningful overall association (V = 0.0032)"*.
- **`CRIT-06`:** Separate Stage-2 file-identity checks from single-validator `v12` 59/62 pass; scope *"0 NOT VERIFIED"* to `N01–N07`; remove *"across 5 independent readers"* from Slide 17; update `|Δz|` explanation (`HIGH-12`).
- **`HIGH-02`:** Replace linear/causal `+150 s/hop` wording with non-linear gapped-only association (`140.0 → 505.5 s` across 1–4 hidden hops) on Slides pp. 8, 14 & Dashboard pp. 1, 3.
- **`HIGH-03`:** Soften Slide 11, Slide 14, and Dashboard p. 7 so `p = 0.067` is described as *"no statistically significant weekend uplift detected (not proof of equal rates)"* and EU–US overlap is labelled contextual interpretation.
- **`HIGH-04`:** Remove *"high-ROI"* and *"massive risk-reduction ROI (BCBS)"* from Slide 9 & Dashboard p. 5.
- **`HIGH-05`:** Remove *"retail personal-balance limits (FTC SRC-05)"* from Slides pp. 10, 14 & Dashboard p. 6; accurately cite FTC `SRC-05` mixed payment medians (`$650–$700` vs `$10,000` bank wires) and disclose synthetic gap.
- **`HIGH-11`:** Soften causal verbs (*"force"*, *"reduces"*, *"mirrors"*) on Slides pp. 7, 14 & Dashboard pp. 4, 8; add synthetic-threshold disclaimer on Slide 15.

### 3. Missing Disclosures (Must Apply)
- **`HIGH-06`:** Disclose adopted `NR → AUD` (`0` exceptions) vs `NR → EUR` (`3` exceptions), `2` unmapped `ER` sentinel rows, and `NA → NAD` `keep_default_na=False` on Slide 7 & Dashboard p. 4.
- **`HIGH-07`:** Add year **`2023`** (`30 Apr – 31 Jul 2023 UTC`) across Slides & Dashboard pills, and disclose **both** partial boundary days (`30 Apr`: `6,161`; `31 Jul`: `2,311`) on Slide 11 & Dashboard p. 7.
- **`HIGH-08`:** Convert Slide 18 citations to **APA 7th edition with full embedded URLs** and change header/chip to reflect mixed verification (`SRC-09` unopened; `SRC-10` date unverified).
- **`HIGH-09` & `HIGH-12`:** Footnote exact bootstrap spec (`10k` replicates, seed `2026`, percentile, fixed baseline) and multiple-comparisons treatment.
- **`MED-05`–`MED-11`:** Add HHI `0–1` count-share scale & DOJ/FTC threshold note, Romance mean-vs-median frequency caveat, Slide 3 tool/method summary, Slide 17 completeness additions, Dashboard p. 3 Chart 2 Wilson CIs, settlement vs home currency note, bin/boundary-max footnote, and Slide 16 `User / Limitation / Proposed` micro-tags.

### 4. Optional Improvements
- **`LOW-01`–`LOW-06`:** Standardize `3.25×` on Dashboard p. 1, footnote centered 7-day weighted rolling rate, append `(93d total)` to `586k` on Dashboard p. 7 KPI 2, standardize `(PBI: ...)` footer notation, replace `0.0%` with `<0.04%` on Dashboard p. 3 table hops 4–6, and fix internal prose typos in repo `VALIDATION_REPORT_N01_N07.md` (`LOW-05`).

---

## Final Quality-Control Checklist (§16 — Current Pre-Correction State)

### Data
- [x] Total row count confirmed (`10,000,000` via Stage-2 & CSV evidence; raw re-run blocked).
- [x] Dataset schema confirmed (`21` raw CSV fields; `column_map.csv`).
- [ ] Observation window confirmed in PDFs — **FAIL** (year `2023` missing; `31 Jul` partial day omitted on Slide 11 & Dash p. 7; `HIGH-07`).
- [x] Label count confirmed (`7,006` = `0.07006%`, recomputed).
- [ ] All major headline metrics traced to valid sources — **FAIL** (2 non-existent filenames cited, `CRIT-04`; ROI uncalculated, `HIGH-04`).
- [ ] All denominators documented — **FAIL** (`CRIT-01`, `CRIT-02`, `CRIT-07`, `HIGH-01`).
- [x] Currency basis documented (`USD_AMOUNT` USD-normalized; minor label clarity `MED-09`).
- [x] Duplicate and missing-value handling checked (`0` missing analytical fields; `1` exact duplicate `DUPLICATE_PAYMENT`; needs Slide 17 note `MED-07`).

### Statistics
- [x] Statistical tests identified (`ST-01`–`ST-07`).
- [ ] Test populations confirmed without discrepancy — **FAIL** (`v11` vs `v12` MW rank-pool mismatch `HIGH-12`; `CRIT-01`/`CRIT-02`).
- [x] Sample sizes confirmed (`n` verified across all tests).
- [ ] Confidence intervals checked & displayed consistently — **FAIL** (Dash p. 3 Chart 2 omits Wilson CIs `MED-08`).
- [ ] Bootstrap procedures documented in PDFs — **FAIL** (missing on Slide 10 & Dash p. 6, `HIGH-09`).
- [x] Small samples disclosed (`4–6 hops` not estimable; Covered `147` noted; `NR` tie needs 3-row count `HIGH-06`).
- [ ] Non-significant results interpreted correctly — **FAIL** (`p = 0.067` overstated on Slide 11, 14 & Dash p. 7, `HIGH-03`).
- [ ] No unsupported causal claims — **FAIL** (`HIGH-02`, `HIGH-03`, `HIGH-11`).

### Reconstructed Rules
- [ ] Transaction type rule checked — **FAIL** (`CRIT-03` N01 wording & Covered mix).
- [ ] Hidden-hop rule checked — **FAIL** (`CRIT-07` `"…"` vs `"..."`; `CRIT-01` endpoint mismatch).
- [ ] FX rule checked — **FAIL** (`CRIT-04` filename; `HIGH-06` `NR`/`ER`/`NA` disclosures).
- [ ] Hop-duration interpretation checked — **FAIL** (`CRIT-05`, `HIGH-02`).
- [ ] Extreme-value thresholds checked — **FAIL** (`CRIT-02`, `HIGH-04`, `MED-03`).
- [ ] Anomaly typology profiles checked — **FAIL** (`HIGH-05`, `HIGH-09`, `MED-04`, `MED-06`).
- [ ] Calendar findings checked — **FAIL** (`HIGH-03`, `HIGH-07`, `MED-01`).
- [ ] Bank-pair and BIC concentration checked — **FAIL** (`HIGH-01`, `MED-05`).

### Slides, Dashboard & Cross-Document
- [x] All 19 Slide pages and all 8 Dashboard pages individually audited (`27 / 27`).
- [ ] Verification chips accurate — **FAIL** (`CRIT-05`, `HIGH-08`).
- [ ] References compliant & support claims — **FAIL** (`HIGH-05`, `HIGH-08`).
- [ ] Cross-document metrics, dates, terminology, and finding counts reconcile — **FAIL** (`CRIT-02`, `CRIT-05`, `HIGH-07`, `HIGH-09`, `HIGH-10`, `MED-02`).
- [x] Audit report saved; separate correction plan saved; remaining unresolved items listed; submission-readiness decision justified.

---

## J. Submission Readiness Assessment

### Verdict: **NOT READY**

> [!CAUTION]
> **Status: `NOT READY` — 7 unresolved Critical issues and 12 unresolved High-priority issues remain across the current 19-page Slides and 8-page Dashboard.**

**Justification:**
1. **Underlying analytical work is fundamentally sound:** Virtually all core numbers computed in the team's R, DuckDB SQL, and Python pipelines reconcile cleanly across the repository CSVs and Power BI model (`10,000,000` rows, `7,006` labels, `$972.04B` total value, `12,045,967` FX closure under `NR→AUD`, `767,204` gapped rows, `88/100` top-100 Fat-Finger `$156.8B = 16.1%`, `162/299 = 54.18%` at `≥ $100M`, `71.05× / 5.625× / 0.0299×` typology medians, `93.3%` repeat-pair share, `HHI 0.0020 / 0.0027`, and `z = 1.84, p = 0.067`).
2. **Presentation errors currently expose the team to avoidable judge penalties:** Submitting the PDFs as-is would place directly refutable errors on flagship pages — including a wrong denominator on `4.99%` endpoint mismatch (`CRIT-01`), an inverted `0.73%` threshold statistic contradicting the Dashboard (`CRIT-02`), the explicitly prohibited word *"independent"* on N01 (`CRIT-03`), two non-existent CSV filenames (`CRIT-04`), inaccurate `AUDIT`/`VERIFIED` status chips (`CRIT-05`), overstated `"5 independent readers"` assurance (`CRIT-06`), a non-executable `"…"` formula + `767k hidden hops` unit error (`CRIT-07`), impossible repeat-pair `median 1` wording (`HIGH-01`), unproven four-eyes ROI (`HIGH-04`), misquoted FTC `SRC-05` (`HIGH-05`), missing year `2023` (`HIGH-07`), and non-APA truncated URLs violating competition rules (`HIGH-08`).
3. **Clear path to `READY`:** Every single Critical and High issue can be resolved cleanly **without redesigning either PDF** by applying the targeted text, chip, footer, and chart-label updates itemized in [CORRECTION_PLAN.md](file:///C:/Users/fucha/.gemini/antigravity/brain/ad2cbf8b-79ca-4667-86b6-68553d856498/CORRECTION_PLAN.md). Once those confirmed corrections are applied and re-verified on rendered PDFs (with the two raw-data-blocked items explicitly kept out or disclosed), the submission will advance cleanly to **`READY`**.
