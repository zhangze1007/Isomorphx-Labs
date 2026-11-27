# SEPARATE CORRECTION PLAN
## TEAM Σ ISOMORPH X — UMDAC Datathon 2026
### Page-by-Page Remediation Specification (Section 15 Compliance)

**Companion Report:** [MASTER_AUDIT_REPORT.md](file:///C:/Users/fucha/.gemini/antigravity/brain/ad2cbf8b-79ca-4667-86b6-68553d856498/MASTER_AUDIT_REPORT.md)  
**Target Deliverables (NOT YET MODIFIED):**
- [Sigma_IsoMorph_X_Slides.pdf](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/Sigma_IsoMorph_X_Slides.pdf) (19 pages; built via [build_slides_v3.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_slides_v3.py) & [build_charts_slides_v3.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_charts_slides_v3.py))
- [Sigma_IsoMorph_X_Dashboard.pdf](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/Sigma_IsoMorph_X_Dashboard.pdf) (8 pages; built via [build_dashboard_v2.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_dashboard_v2.py) & [build_charts_v2.py](file:///C:/Users/fucha/.gemini/antigravity/scratch/umdac_datathon_2026/build_charts_v2.py))

> [!IMPORTANT]
> **Design Preservation Guarantee (§2.6 & §15):**  
> Zero redesigns will be performed. All replacements preserve the locked 19-slide and 8-dashboard page structures, visual identity, Pure Black `#000000` ALL CAPS Slide titles, Royal Blue `#1708B5` accents/Georgia Bold subtitles & numbers, and **zero em-dashes on Slides**. No unverified number is invented; blocked items are isolated in Part 5 for team confirmation.

---

## Part 1 — Confirmed Factual Corrections (Safe to Apply Immediately)

### CP-01 — Fix Endpoint Mismatch Denominator & First/Last Conflation (`CRIT-01`)
1. **Original wording / number:**
   - **Slide 6:** `4.99% endpoint mismatch — of gapped rows; 95.17% occur on cross-country routes`
   - **Dashboard p. 3 (KPI 5):** `Endpoint Mismatch: 4.99% — 95.17% occur on cross-country routes`
2. **Evidence:** `02_audit_package/audit/evidence/R19_endpoint_mismatch_counts.csv` and `06_anomaly_r19_a1_a2_rh1.sql`: `first_entry_mismatch = 498,399 / 10,000,000 (4.98%)`, `last_entry_mismatch = 499,265 / 10,000,000 (4.99%)`, `both = 24,693 (0.247%)`; `95.17%` (`474,324 / 498,399`) is conditioned strictly on **first-entry mismatches**; `QFLAG=N` accounts for `37,959 / 498,399 = 7.62%` (flat vs 7.67% dataset rate).
3. **Proposed replacement:**
   - **Slide 6 (callout card):** `4.98% / 4.99%` · `endpoint mismatch` · `first/last BIC mismatch across all 10M rows (95.17% of first mismatches are cross-country; flat across gapped/continuous)`
   - **Dashboard p. 3 (KPI 5):** `Endpoint Mismatch (All 10M)` · `4.98% / 4.99%` · `First (498k) / last (499k) BIC; 95.17% cross-country`
4. **Why necessary:** Corrects a false denominator (`of gapped rows` instead of `all 10M rows`) and eliminates mixing last-entry `4.99%` with first-entry `95.17%`.
5. **Pages & scripts affected:** Slide 6 (`build_slides_v3.py`), Dashboard p. 3 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on charts or other metrics; clarifies that endpoint mismatch is network-wide rather than unique to gapped paths.

---

### CP-02 — Fix Slide 9 `0.73%` Population-Share Inversion (`CRIT-02`)
1. **Original wording / number:**
   - **Slide 9 (subtitle):** `At ≥ $100M, 54.18% of rows are labelled versus 0.070% overall, yet 45.82% remain unlabelled. Only 0.73% reach ≥ $1M, so large value alone is not proof of an anomaly.`
2. **Evidence:** `V_N02_labeled_share_by_threshold.csv` & `D4_log_amount_histogram.csv`: `130,141 / 10,000,000 = 1.301%` of rows reach `≥ $1M`; `953 / 130,141 = 0.732%` (`[0.69%, 0.78%]`) of those `≥ $1M` rows are labelled.
3. **Proposed replacement:**
   - **Slide 9 (subtitle):** `At ≥ $100M, 54.18% of rows are labelled versus 0.070% overall, yet 45.82% remain unlabelled. At ≥ $1M (1.30% of all rows), only 0.73% are labelled, so large value alone is not proof of an anomaly.`
4. **Why necessary:** Eliminates a factual denominator inversion and direct contradiction with Dashboard Page 5 (`1.3% volume`, `0.73%` labelled rate).
5. **Pages & scripts affected:** Slide 9 (`build_slides_v3.py`).
6. **Downstream impact:** Reconciles Slide 9 with Dashboard Page 5 KPI 4 & Escalation Thresholds table; zero chart changes.

---

### CP-03 — Fix Dashboard Page 2 Chart 2 False Covered-Baseline Claim (`CRIT-03` Part B)
1. **Original wording / number:**
   - **Dashboard p. 2 (Chart 2 subtitle):** `Every typology mirrors the ~63% / 33% / 4% baseline`
2. **Evidence:** `V_N01_type_anomaly_contingency.csv` & `stat_chisquare_results.csv` (3×6 labelled table: $\chi^2 = 189.07, df = 10, V = 0.1162$): Covered share is **`0.12%`** on Romance (`3/2,476`), **`0.46%`** on Account Replacement (`3/649`), and **`0.74%`** on CEO (`7/945`), vs **`4.54%–4.73%`** on Fat-Finger, Duplicate, and Recall (baseline `4.16%`).
3. **Proposed replacement:**
   - **Dashboard p. 2 (Chart 2 subtitle):** `Direct/Indirect stay near 60–68% / 30–40%; Covered drops to 0.1–0.7% on scam labels vs 4.5–4.7% on process errors`
4. **Why necessary:** Replaces a factually refuted subtitle with the true pattern present in the stacked bar data (and transparently explains Covered's lower overall `0.0353%` labelled rate).
5. **Pages & scripts affected:** Dashboard p. 2 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on SVG bars (bars already plot exact `type_anomaly.csv` values); reinforces Chart 1's `0.0353%` Covered rate.

---

### CP-04 — Replace Non-Existent Source Filenames in Footers (`CRIT-04`)
1. **Original wording / number:**
   - **Slide 5 & Dashboard p. 2 footer:** `V_N01_type_label_cramersV.csv`
   - **Slide 7 & Dashboard p. 4 footer:** `R11_home_currency_map.csv`
2. **Evidence:** Exhaustive recursive scan of all 240 files in `isomorphx-labs-main.zip`: neither filename exists. Actual files are `V_N01_effect_summary.csv` & `V_N01_type_anomaly_contingency.csv`, and `F2_home_currency_AUD_tiebreak.csv`.
3. **Proposed replacement:**
   - **Slide 5 & Dashboard p. 2 footer:** `V_N01_effect_summary.csv; V_N01_type_anomaly_contingency.csv; D1_type_participants_contingency.csv (PBI: type_anomaly)`
   - **Slide 7 & Dashboard p. 4 footer:** `R11_fx_rule_exceptions.csv; R11_H13_NR_tiebreak_summary.csv; F2_home_currency_AUD_tiebreak.csv; D4_currency_profile.csv (PBI: currency_profile)`
4. **Why necessary:** Strictly enforces Audit Principle §2.5 (no fabricated filenames) and guarantees exact file traceability.
5. **Pages & scripts affected:** Slides pp. 5, 7 (`build_slides_v3.py`), Dashboard pp. 2, 4 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on numbers or charts.

---

### CP-05 — Fix Verification Status Chips & Remove `(0 exceptions)` from `+150 s/hop` (`CRIT-05`)
1. **Original wording / number:**
   - **Dashboard p. 1 (top chip):** `AUDIT-VERIFIED · 59/62`
   - **Dashboard p. 1 (`D3` Register):** `hidden_hops = count("…") · +150 s/hop (0 exceptions)` | Status: `AUDIT`
   - **Dashboard p. 1 (`D6` Register):** `FF 71× · CEO 5.6× · Romance 0.03× median` | Status: `VERIFIED`
   - **Dashboard p. 3 (top chip):** `AUDIT-VERIFIED · F02/F06`
2. **Evidence:** `VALIDATION_REPORT_N01_N07.md` & `04_BUSINESS_INSIGHT_MATRIX.xlsx`: `N01`, `N03`, and `N05` are **`PARTIALLY VERIFIED`**; only the `'...'` hidden-hop identity (`F02`) has 0 exceptions, not the non-linear duration ladder (`N05`).
3. **Proposed replacement:**
   - **Dashboard p. 1 (top chip):** `MIXED STATUS · 59/62 PASS`
   - **Dashboard p. 1 (`D3` Register):** `hidden_hops = count("...") (0 exc.); duration 140→505.5 s (1–4 hops)` | Status: `AUDIT / PARTIAL`
   - **Dashboard p. 1 (`D6` Register):** `FF 71.1× · CEO 5.6× · Romance 0.03× (mean 4.95/acct)` | Status: `VERIFIED / PARTIAL`
   - **Dashboard p. 3 (top chip):** `AUDIT F02/F06 · PARTIAL N05`
4. **Why necessary:** Prevents silent status upgrades (§2.2), eliminates the direct contradiction between Dashboard p. 1 and Dashboard p. 6, and removes a false `0 exceptions` claim on duration.
5. **Pages & scripts affected:** Dashboard pp. 1, 3 (`build_dashboard_v2.py`).
6. **Downstream impact:** Aligns Dashboard p. 1 with Slide 4, Slide 8, Slide 10, Slide 13 (`MIXED · SEE PAGE CHIPS`), and Dashboard p. 6.

---

### CP-06 — Fix Route Ellipsis Literal (`"..."`) & Dashboard Page 1 `767k` Unit Error (`CRIT-07`)
1. **Original wording / number:**
   - **Slide 6 `RULE`:** `hidden_hops = count("…" in route string) closes on all 767,204 gapped rows with 0 exceptions.`
   - **Dashboard p. 3 `RULE`:** `hidden_hops = count("…" in route) closes with 0 exceptions on 767,204 rows.`
   - **Dashboard p. 3 KPI 2:** `767,204 rows carry “…” markers`
   - **Dashboard p. 1 KPI 4:** `12.05M FX + 767k hidden hops`
2. **Evidence:** `01_structural_identities_r1_r10.sql` (`strpos(BIC8_PATH, '...')`), `v12_validate.py` line 226 (`string_split(BIC8_PATH, '...')`), `R7_duration_max_row.csv` (`...`), and `V_N05_gap_hop_profile.csv` (`sum(hops * n_rows) = 831,251` total hidden hops across `767,204` gapped rows).
3. **Proposed replacement:**
   - **Slide 6 `RULE`:** `hidden_hops = count("..." in BIC8_PATH) closes with 0 exceptions across all 767,204 gapped rows (831,251 total hidden hops).`
   - **Dashboard p. 3 `RULE`:** `hidden_hops = count("..." in BIC8_PATH) closes with 0 exceptions on 767,204 gapped rows (831,251 hidden hops).`
   - **Dashboard p. 3 KPI 2:** `767,204 gapped rows carry "..." markers`
   - **Dashboard p. 1 KPI 4:** `12.05M FX + 767k gapped rows (831k hidden hops)`
4. **Why necessary:** Makes the reconstructed formula executable on the raw CSV (`count("…")` returns `0`!) and fixes a 7.7% KPI unit error (`767k` rows vs `831k` hops).
5. **Pages & scripts affected:** Slide 6 (`build_slides_v3.py`), Dashboard pp. 1, 3 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on charts; aligns KPI units cleanly across both PDFs.

---

### CP-07 — Resolve Flag A Bank-Pair Mean/Median Denominator (`HIGH-01`)
1. **Original wording / number:**
   - **Slide 12 `RULE`:** `Monitor bank pairs instead of single nodes: 623,167 repeat pairs carry 93.3% of rows (mean 7.7, median 1). Top-10 BIC share is only 8.95% on ordering and 11.30% on beneficiary sides.`
   - **Dashboard p. 8 (KPI 5):** `Rows / Pair: 7.7 / 1 — Mean 7.7 · median 1 · max 20,005`
2. **Evidence:** `V_N07_pairs_recalc.csv` & `D3_repeat_pair_share.csv`: All `1,293,631` distinct pairs (`670,464` singletons + `623,167` repeats) → mean `7.73`, median `1.0`. Repeat pairs only (`count ≥ 2`, `9,329,536` rows) → **mean `14.97` (`15.0`)**; repeat-pair-only median is **unverified** (absent from CSVs).
3. **Proposed replacement:**
   - **Slide 12 `RULE`:** `Monitor bank pairs instead of single nodes: across 1,293,631 distinct pairs (all-pairs mean 7.7, median 1; 670,464 singletons), 623,167 repeat pairs (count ≥ 2) carry 93.3% of rows (repeat-pair mean 15.0; max 20,005).`
   - **Dashboard p. 8 (KPI 5):** `Rows / Pair (All 1.29M)` · `7.7 / 1` · `All pairs mean 7.7, med 1 · repeat mean 15.0 (max 20,005)`
4. **Why necessary:** Eliminates the mathematical impossibility of attaching `median 1` to pairs with `count ≥ 2`.
5. **Pages & scripts affected:** Slide 12 (`build_slides_v3.py`), Dashboard p. 8 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on charts; does NOT invent a repeat-pair-only median (see Part 5 Item B-1).

---

### CP-08 — Fix Dashboard Page 6 `0.0%` Value Shares, Baseline Median Label, & Chart Rounding (`HIGH-09`, `MED-04`)
1. **Original wording / number:**
   - **Slide 10 (chart `s10_forest`):** `baseline $3,661.90`
   - **Dashboard p. 6 (chart `forest_d`):** `Baseline = Unlabelled median ($3,662)`; bar labels `71.0×` and `5.62×`
   - **Dashboard p. 6 (table `SHARE OF VALUE`):** `Romance Scam: 0.0%`, `CEO Scam: 0.1%`, `Duplicate Payment: 0.0%`, `Account Replacement: 0.0%`, `Customer Recall: 0.0%`
2. **Evidence:** `D1_anomaly_amount_profile.csv` & `V_N02N03N04_anomaly_median_mw.csv`: Unlabelled baseline median (`n = 9,992,994`) = **`$3,662.58`** (rounds to **`$3,663`**; all-10M median = `$3,661.90`). Exact ratios = **`71.05×`** and **`5.625×` (`5.63×`)**. Exact USD value shares of `$972.041B`: CEO **`0.135%`** (`$1.31B`), Duplicate **`0.0099%`** (`$96.7M`), Account Replacement **`0.0038%`** (`$37.2M`), Customer Recall **`0.0032%`** (`$31.2M`), Romance **`0.0005%`** (`$4.8M`).
3. **Proposed replacement:**
   - **Slide 10 (chart `s10_forest`):** `unlabelled baseline $3,662.58` (add compact caption note: `10k percentile bootstrap on typology rows ÷ fixed unlabelled median $3,662.58; all-rows median = $3,661.90`).
   - **Dashboard p. 6 (chart `forest_d`):** `Baseline = Unlabelled median ($3,662.58)`; format ratio labels as **`71.05×`** and **`5.63×`** (matching KPIs and Slide 10).
   - **Dashboard p. 6 (table `SHARE OF VALUE`):** `Unlabelled: 81.83%`, `Fat-Finger: 18.02%`, `CEO Scam: 0.135%`, `Duplicate: 0.0099%`, `Account Replacement: 0.0038%`, `Customer Recall: 0.0032%`, `Romance Scam: 0.0005%`.
   - **Dashboard p. 5 (KPI 5):** Change `$3,662` to **`$3,663`** (`$3,662.58` unlabelled median) so Dashboard pp. 5 & 6 reconcile identically.
4. **Why necessary:** Prevents hiding `$169.9M` behind `0.0%`, aligns plotted ratio denominators (`$3,662.58`), fixes banker's rounding (`71.0×` / `5.62×`), and discloses the bootstrap method (§8.1).
5. **Pages & scripts affected:** Slide 10 (`build_charts_slides_v3.py`, `build_slides_v3.py`), Dashboard pp. 5–6 (`build_charts_v2.py`, `build_dashboard_v2.py`).
6. **Downstream impact:** Re-renders `s10_forest.svg` and `forest_d.svg`; all numbers reconcile across Slides 10 and Dashboard pp. 5–6.

---

### CP-09 — Fix Structural Finding Count (7 vs 8) & `"1-to-1"` Mapping Claim (`HIGH-10`)
1. **Original wording / number:**
   - **Slide 13 (headline):** `SEVEN FINDINGS FORM ONE MONITORING LOGIC`
   - **Slide 13 (`COMBINED` box):** `Routing + FX + Amount + Timing + Bank Pairs, mapped 1-to-1 to our 8-page Dashboard Set.`
2. **Evidence:** Slides 5–12 present 8 findings (`FINDING 01–08`); Slide 14 headlines `ALL EIGHT RULES`; Dashboard contains 1 Overview (`D1`) + 7 Feature Dashboards (`D2–D8`, where `D3` combines Routing Finding 02 and Duration Finding 04). Official brief caps each feature group at 1 slide.
3. **Proposed replacement:**
   - **Slide 13 (headline):** `EIGHT FINDINGS FORM ONE MONITORING LOGIC` (and add compact subtitle note: `Seven core risk/rule insights (I1 to I7) plus calendar capacity baseline (Finding 07) combine into one framework.`)
   - **Slide 13 (`COMBINED` box):** `All 8 feature-group findings map across our 8-page Dashboard Set (Overview D1 + 7 feature dashboards D2 to D8; Routing & Duration paired on D3).`
   - **Slide 6 kicker:** `FINDING 02 · PAYMENT ROUTING (BIC8_PATH)` and **Slide 8 kicker:** `FINDING 04 · TRANSACTION DURATION (TOTAL_DURATION)` (making feature-group separation explicit per competition rules).
4. **Why necessary:** Eliminates the direct contradiction between Slide 13 (`SEVEN`) and Slide 14 (`EIGHT`) / Slides 5–12 (`01–08`) and replaces an inaccurate `"1-to-1"` claim.
5. **Pages & scripts affected:** Slides pp. 6, 8, 13 (`build_slides_v3.py`).
6. **Downstream impact:** None on charts or Dashboard pages.

---

### CP-10 — Fix Slide 11 Weekday Typo (`134,565`), Fat-Finger Population Parity, & Dashboard p. 5 / p. 8 Table Precision (`MED-01`, `MED-02`, `MED-03`, `MED-05`)
1. **Original wording / number:**
   - **Slide 11 (subtitle):** `41,425 vs 134,565 rows/day`
   - **Slides p. 9 & 15 vs Dashboard p. 1:** `1,118 fat-finger rows ≥ $100k carry 18.0% ($175.1B)` vs `0.019% of rows (Fat-Finger) carry 18.0% ($175.1B)`
   - **Dashboard p. 5 (KPI 1 & Table):** `774× baseline`; Table `≥ $1M: 0.7%`, `≥ $100k: 0.2%`, `≥ $100M: 54.2%`
   - **Dashboard p. 8 (Table):** Ordering Top-10 `8.9%`; Beneficiary Gini `0.881`
2. **Evidence:**
   - `8,881,524 / 66 = 134,568.55` → **`134,569`** (`D2_daily_series.csv`).
   - All `1,940` FF rows (`0.0194%`) = `$175.137B` (`18.017%`); `1,118` FF `≥ $100k` (`0.0112%`) = `$175.125B` (`18.016%`).
   - `54.1806% / 0.07006% = 773.35×` → **`773×`**; `953 / 130,141 = 0.732%` (`0.73%`); `1,572 / 968,648 = 0.162%` (`0.16%`).
   - `V_N07_bic_concentration_recalc.csv`: Ordering Top-10 = **`8.95%`** (`8.9489%`); Beneficiary Gini = **`0.882`** (`0.88150`).
3. **Proposed replacement:**
   - **Slide 11:** `41,425 vs 134,569 rows/day`
   - **Slides p. 9 & 15 / Dashboard p. 1:** Harmonize to `1,940 fat-finger rows (0.019% of rows; 1,118 rows ≥ $100k account for 99.99% of FF value) carry $175.1B (18.0% of total USD value)`.
   - **Dashboard p. 5:** KPI 1 `773× baseline`; Table `54.18%`, `0.73%`, `0.16%`.
   - **Dashboard p. 8:** Table Ordering Top-10 `8.95%`, Beneficiary Top-10 `11.30%`, Beneficiary Gini `0.882` (or `0.8815`, Ordering `0.8620`).
4. **Why necessary:** Eliminates factual typos, 23% relative rounding distortion (`0.16% → 0.2%`), and cross-document population drift.
5. **Pages & scripts affected:** Slides pp. 9, 11, 15 (`build_slides_v3.py`, `build_charts_slides_v3.py`), Dashboard pp. 1, 5, 8 (`build_dashboard_v2.py`).
6. **Downstream impact:** Re-renders Slide 9 callout text inside `s9_tail.svg` to match harmonized FF wording.

---

## Part 2 — Confirmed Wording & Qualification Corrections (Safe to Apply Immediately)

### CP-11 — Enforce Mandatory N01 Wording ("No Practically Meaningful Association") (`CRIT-03` Part A)
1. **Original wording / number:**
   - **Slide 5 `RULE` & Dashboard p. 2 `RULE`:** `Anomaly labels are generated independently of transaction type.`
   - **Dashboard p. 1 (`D2` Register):** `Direct ⇔ 2 banks; labels independent (V = 0.0032)`
2. **Evidence:** `V_N01_effect_summary.csv` ($\chi^2 = 204.26, p < 10^{-36}, V = 0.0032$) & `VALIDATION_REPORT_N01_N07.md` §N01 explicitly reject mathematical independence.
3. **Proposed replacement:**
   - **Slide 5 `RULE` & Dashboard p. 2 `RULE`:** `Direct has 2 participants; Indirect and Covered have 3 or more participants. Anomaly labels show no practically meaningful overall association with transaction type (V = 0.0032; formal χ² rejects exact independence at n = 10M, effect ≈ 0).`
   - **Dashboard p. 1 (`D2` Register):** `Direct ⇔ 2 banks; negligible overall risk link (V = 0.0032)`
4. **Why necessary:** Fixes direct contradiction with the team's own $\chi^2$ test and enforces mandatory validation wording.
5. **Pages & scripts affected:** Slide 5 (`build_slides_v3.py`), Dashboard pp. 1, 2 (`build_dashboard_v2.py`).
6. **Downstream impact:** Aligns text with the existing `PARTIALLY VERIFIED (N01 WORDING)` chip.

---

### CP-12 — Accurately Separate Stage-2 File-Identity Checks from Single-Validator 62-Check Pass & Fix `|Δz|` Explanation (`CRIT-06`, `HIGH-12`)
1. **Original wording / number:**
   - **Slide 4 (subtitle):** `Five independent readers verified the 10M-row dataset, passing 59 of 62 checks with zero unverified findings.`
   - **Slide 4 (KPI 4):** `5 independent readers — byte-identical 10M-row reads across team tools`
   - **Slide 4 (body):** `The three non-passes come from rank tie-handling differences (|Δz| ≤ 0.03) and are disclosed openly.`
   - **Slide 17 (`CAN ESTABLISH` bullet 4):** `Evidence-based rule reconstruction across 5 independent readers`
   - **Dashboard p. 1 (KPI 5):** `59 / 62 — 5 readers · 3 tie Δz ≤ 0.03`
2. **Evidence:** `STAGE2_IDENTITY_CHECK.md` (5 integrity checks across pandas/csv/DuckDB/Polars + SHA-256/CRC32 for file identity & row count only); `VALIDATION_REPORT_N01_N07.md` line 171 (`Single validator, single pass`; `N08–N10` awaiting validation); `V_match_matrix.csv` & `v12_validate.py` (3 non-passes `|Δz| = 0.021–0.028`, max MW `|Δz| = 0.047` on Fat-Finger from midrank vs `row_number` + comparator-pool formulation, not tie variance).
3. **Proposed replacement:**
   - **Slide 4 (subtitle):** `Stage-2 file checks confirmed a byte-identical 10M-row dataset across team parsers, and a separate single-validator recomputation passed 59 of 62 checks across N01 to N07 (0 NOT VERIFIED).`
   - **Slide 4 (KPI 4):** `5-check` · `file-identity audit` · `SHA-256, CRC32 & 10M row count verified across pandas, csv, DuckDB, Polars & R`
   - **Slide 4 (body):** `The three non-passes occur on near-zero process labels (|Δz| = 0.021 to 0.028; max MW |Δz| = 0.047 across all 6 labels) due to Mann-Whitney ranking and comparator-group differences between v11 and v12 (conclusions unchanged). Single-validator pass; N08 to N10 await validation.`
   - **Slide 17 (`CAN ESTABLISH` bullet 4):** `Deterministic rule closure and single-validator recomputation on a hash-verified 10M-row file`
   - **Dashboard p. 1 (KPI 5):** `59 / 62` · `Single-pass v12 · 3 MW rank Δz ≤ 0.028`
4. **Why necessary:** Eliminates overclaiming analytical independence and corrects the root-cause diagnosis of the 3 non-passing checks.
5. **Pages & scripts affected:** Slides pp. 4, 17 (`build_slides_v3.py`), Dashboard p. 1 (`build_dashboard_v2.py`).
6. **Downstream impact:** Aligns Slides 4 & 17 with `VALIDATION_REPORT_N01_N07.md` §Limitations.

---

### CP-13 — Replace Linear/Causal `+150 s/hop` Wording with Non-Linear Gapped-Only Association (`HIGH-02`)
1. **Original wording / number:**
   - **Slide 8 `RULE`:** `Report settlement duration by hop count (+153 s at hop 2, +162.5 s at hop 3) instead of one network median.`
   - **Slide 8 `ECONOMICS`:** `Each added correspondent bank introduces sanctions screening, batch queueing, and cut-off delays.`
   - **Slide 14:** `Hidden hops add roughly 150 s median latency each`
   - **Dashboard p. 3 `RULE`:** `Each hidden hop adds ≈ 150 s median latency (benchmark SLAs by hop count).`
   - **Dashboard p. 3 KPI 3:** `Duration Step / Hop: ≈ +150 s — 140 s (1 hop) → 455.5 s (3 hops)`
   - **Dashboard p. 3 `ECONOMIC LOGIC`:** `every hop adds AML screening, queueing & cut-off friction.`
2. **Evidence:** `V_N05_gap_hop_profile.csv`: within the `767,204` gapped rows only, median duration rises `140.0 s` (1 hop) → `293.0 s` (`+153.0 s`) → `455.5 s` (`+162.5 s`) → `505.5 s` (`+50.0 s`), then drops (`382.0 s`, `52.0 s` on `n = 28, 1`). No linear regression exists.
3. **Proposed replacement:**
   - **Slide 8 `RULE`:** `Within the 767,204 gapped paths, median settlement duration climbs non-linearly from 140.0 s (1 hidden hop) to 293.0 s (2), 455.5 s (3), and 505.5 s (4; observational association). Hop 3 rate is 0.215% (z = 3.53, p = 0.0004); hops 4 to 6 (n = 331, 0 labelled) are not estimable.`
   - **Slide 8 `ECONOMICS`:** `Real-world context (CPMI SRC-08): added correspondent banks may introduce sanctions screening, batch queueing, and cut-off delays; cross-border speed and transparency remain core G20 priorities.`
   - **Slide 14:** `Within gapped paths, median duration rises non-linearly from 140.0 s (1 hidden hop) to 505.5 s (4 hidden hops)`
   - **Dashboard p. 3 `RULE`:** `Within 767,204 gapped rows, median duration rises non-linearly from 140.0 s (1 hop) to 505.5 s (4 hops; observational association, not linear causation).`
   - **Dashboard p. 3 KPI 3:** `Gapped Duration (1→4 Hops)` · `140 → 505.5 s` · `Non-linear (+153, +162.5, +50 s)`
   - **Dashboard p. 3 `ECONOMIC LOGIC`:** `Real-world context (SWIFT gpi / FATF / CPMI): nested intermediaries reduce visibility and may add screening, queueing & cut-off delays.`
4. **Why necessary:** Resolves Flag B completely by removing implied linear causation and making gapped-only scope explicit.
5. **Pages & scripts affected:** Slides pp. 8, 14 (`build_slides_v3.py`), Dashboard pp. 1, 3 (`build_dashboard_v2.py`).
6. **Downstream impact:** Aligns with `CP-05` chip update (`PARTIAL N05`) and `CP-19` Chart 2 Wilson CI addition.

---

### CP-14 — Qualify Non-Significant Calendar Test (`p = 0.067`) & Remove Causal EU–US Overlap Claim (`HIGH-03`)
1. **Original wording / number:**
   - **Slide 11 (headline):** `CALENDAR DRIVES VOLUME, NOT WEEKEND RISK`
   - **Slide 14:** `Neither alters error or fraud rates.`
   - **Dashboard p. 7 `RULE`:** `Calendar drives operational volume (3.25× weekday/weekend; 2.69× intraday), not risk — weekend rate difference is not significant (z = 1.84, p = 0.067).`
   - **Dashboard p. 7 (Chart 3 subtitle):** `Shaded EU–US trading overlap drives 15:00 UTC peak`
   - **Dashboard p. 7 (Chart 4 subtitle):** `Overlapping CIs confirm calendar is not an independent risk signal`
2. **Evidence:** `V_N06_weekend_vs_weekday.csv` (`z = 1.835, two-sided p = 0.0665`; `p = 0.0593` excluding 2 partial days) fails to reject $H_0$ at $\alpha = 0.05$ but does NOT prove identical rates; `stat_chisquare_results.csv` shows negligible-effect $p < 10^{-4}$ across 7 days / 24 hours.
3. **Proposed replacement:**
   - **Slide 11 (headline):** `CALENDAR SHAPES VOLUME WITHOUT PROVEN WEEKEND RISK UPLIFT`
   - **Slide 14:** `Neither shows a practically meaningful risk difference in this dataset (weekend p = 0.067; type V = 0.0032).`
   - **Dashboard p. 7 `RULE`:** `Calendar strongly shapes volume (3.25× weekday/weekend; 2.69× intraday); weekend vs weekday rate difference (+0.0049 pp) is not statistically significant (two-sided z = 1.84, p = 0.067; does not prove identical rates).`
   - **Dashboard p. 7 (Chart 3 subtitle):** `15:00 UTC peak aligns contextually with EU–US market overlap hours (observational context)`
   - **Dashboard p. 7 (Chart 4 subtitle):** `Overlapping 95% Wilson CIs and p = 0.067 show no statistically significant weekend uplift at α = 0.05`
4. **Why necessary:** Fixes Flag E's statistical fallacy of accepting the null hypothesis and removes causal phrasing on contextual overlap.
5. **Pages & scripts affected:** Slides pp. 11, 14 (`build_slides_v3.py`), Dashboard p. 7 (`build_dashboard_v2.py`).
6. **Downstream impact:** Zero chart data changes; strengthens statistical rigor.

---

### CP-15 — Remove Uncalculated Four-Eyes ROI Claims (`HIGH-04`)
1. **Original wording / number:**
   - **Slide 9 `ECONOMICS`:** `...making four-eyes tail checks high-ROI.`
   - **Dashboard p. 5 `ECONOMIC LOGIC`:** `...four-eyes checks on 299 extreme rows deliver massive risk-reduction ROI (BCBS).`
2. **Evidence:** No ROI calculation exists anywhere in the repo; BCBS `SRC-07` provides an operational-resilience framework, not four-eyes ROI statistics.
3. **Proposed replacement:**
   - **Slide 9 `ECONOMICS`:** `Keying errors scale financial exposure rapidly with payment size: 1,940 fat-finger rows (1,118 ≥ $100k) carry 18.0% ($175.1B) of total dataset value. Reviewing the 299 rows ≥ $100M (~3.2/day) offers a compact proposed four-eyes surface aligned with BCBS operational-resilience principles (SRC-07; actual ROI not calculated).`
   - **Dashboard p. 5 `ECONOMIC LOGIC`:** `Keying errors scale exposure rapidly; reviewing just 299 rows ≥ $100M (~3.2/day) is a compact proposed four-eyes review surface aligned with BCBS operational-resilience principles (SRC-07; ROI not calculated).`
4. **Why necessary:** Strictly complies with §6 Slide 16 and §7 Dashboard p. 5 item 8 (no uncalculated ROI claims).
5. **Pages & scripts affected:** Slide 9 (`build_slides_v3.py`), Dashboard p. 5 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on charts.

---

### CP-16 — Correct FTC `SRC-05` Romance Scam Attribution (`HIGH-05`)
1. **Original wording / number:**
   - **Slide 10 `ECONOMICS`:** `...whereas romance scams face retail personal-balance limits (FTC SRC-05).`
   - **Slide 14:** `...while romance scams face retail balance caps.`
   - **Dashboard p. 6 `ECONOMIC LOGIC`:** `...romance scams hit retail balances (FTC);`
2. **Evidence:** `03_REAL_WORLD_RESEARCH.md` (`SRC-05`, Emma Fletcher, 9 Feb 2023): FTC median reported losses are `$4,400` overall, `$700` gift cards, `$650` payment apps, and **`$10,000` bank transfers**. Synthetic `$109.45` is far below all real-world FTC medians (`02_FINDING_BY_FINDING_ASSESSMENT.md` §4.3.4).
3. **Proposed replacement:**
   - **Slide 10 `ECONOMICS`:** `Real-world context: corporate BEC targets large single wires before recall (FBI IC3 SRC-01), whereas real-world romance scams span smaller payment-app/gift-card transfers ($650 to $700 medians) and larger bank wires ($10,000 median, FTC SRC-05). The synthetic $109.45 median reflects this dataset's small-ticket generator profile. Unlabelled does not mean normal.`
   - **Slide 14:** `BEC targets larger corporate wires, whereas real-world romance scams mix smaller consumer transfers ($650 to $700) with larger wires ($10,000, FTC SRC-05); this synthetic dataset encodes romance as small-ticket ($109.45).`
   - **Dashboard p. 6 `ECONOMIC LOGIC`:** `Real-world context: BEC targets corporate wires (FBI IC3); romance scams span $650–$700 app/gift-card to $10,000 bank-wire medians (FTC SRC-05) — synthetic $109 reflects a small-ticket profile.`
4. **Why necessary:** Fixes a direct misattribution of `SRC-05` and upholds the synthetic-vs-real-world separation rule (§2.3).
5. **Pages & scripts affected:** Slides pp. 10, 14 (`build_slides_v3.py`), Dashboard p. 6 (`build_dashboard_v2.py`).
6. **Downstream impact:** Aligns cleanly with Slide 18's `SRC-05` citation card.

---

### CP-17 — Add Synthetic-Threshold Disclaimer on Slide 15 & Soften Remaining Causal Economic Verbs (`HIGH-11`)
1. **Original wording / number:**
   - **Slide 15 (bottom callout):** `Neither lane is an automated fraud detector. The two lanes allocate analyst attention; human review decides what each alert means.`
   - **Slide 14 (subtitle):** `The synthetic generator mirrors correspondent-banking economics: structure follows cost, anomalies follow incentives, and volume follows the clock.`
   - **Slide 7 `ECONOMICS`:** `A deterministic FX rule plus a disclosed tie-break reduces silent operational errors (BCBS SRC-07).`
   - **Dashboard p. 4 `ECONOMIC LOGIC`:** `unpredicted FX = control alert (BCBS).` *(acceptable)*
   - **Dashboard p. 8 `ECONOMIC LOGIC`:** `Fixed KYC/AML due-diligence & nostro liquidity costs force banks to reuse corridors;`
2. **Evidence:** Audit Principles §2.3, §2.4, §6 Slide 15 (thresholds from synthetic data are not empirically validated real-world thresholds).
3. **Proposed replacement:**
   - **Slide 15 (bottom callout):** `Neither lane is an automated fraud detector, and the ≥ $100M / ≥ $1M thresholds are calibrated to this synthetic dataset only (recalibration to real institutional traffic is required before operational use).`
   - **Slide 14 (subtitle):** `Observed synthetic patterns are consistent with three correspondent-banking mechanisms: intermediation friction, anomaly payoff structures, and clearing calendars.`
   - **Slide 7 `ECONOMICS`:** `Banks settle via local-currency nostro/vostro accounts, while EUR and USD act as vehicle currencies. A deterministic FX check with disclosed conventions aligns with BCBS operational-resilience governance (SRC-07).`
   - **Dashboard p. 8 `ECONOMIC LOGIC`:** `In real correspondent banking, fixed KYC/AML due-diligence & nostro liquidity costs are consistent with corridor reuse; monitor new pairs or sudden corridor shifts rather than wholesale node de-risking (FATF SRC-10).`
4. **Why necessary:** Removes unsupported causal language (*force*, *reduces*, *mirrors*) and fulfills Slide 15's mandatory synthetic-threshold boundary.
5. **Pages & scripts affected:** Slides pp. 7, 14, 15 (`build_slides_v3.py`), Dashboard p. 8 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on charts or metrics.

---

## Part 3 — Missing Disclosures & Competition-Rule Compliance Fixes (Safe to Apply Immediately)

### CP-18 — Disclose Full FX Rule Edge Cases (`NR→AUD` vs `3` `NR→EUR`, `2` `ER` Sentinel Rows, `NA` Pandas Hazard) & Settlement vs Home Currency (`HIGH-06`, `MED-09`)
1. **Original wording / number:**
   - **Slide 7 (caveat):** `Caveat: Nauru (NR) has a home-currency tie between AUD and EUR. The tie-break convention changes the exception count and is openly disclosed.`
   - **Dashboard p. 4 (`RULE` & KPI 5):** `Disclosed caveat: NR tie AUD vs EUR.` / `Nauru AUD vs EUR changes exceptions`
2. **Evidence:** `R11_H13_NR_tiebreak_summary.csv` (`NR→AUD`: `0` exc.; `NR→EUR`: `3` exc. = `0.0000325%`), `R11_unmapped_ER_segment_rows.csv` (`2` continuous rows using `'?'` sentinel), `R11_map_coverage_NA_ER.csv` (`NA→NAD`, `keep_default_na=False` hazard `F05`).
3. **Proposed replacement:**
   - **Slide 7 (caveat):** `Edge cases disclosed: adopted alphabetical tie-break NR → AUD yields 0 exceptions (NR → EUR yields 3 exceptions, 0.00003%); 2 unmapped ER rows use a '?' sentinel; map requires keep_default_na=False for NA → NAD (F05). Settlement CURRENCY_CODE differs from country home_currency.`
   - **Dashboard p. 4 (`RULE`):** `On continuous paths, FX triggers iff home_ccy(bank_i) ≠ home_ccy(bank_i+1) using the 228-row Direct-ordering mode map (12,045,967 = 12,045,967 under NR→AUD; NR→EUR = 3 exceptions; 2 ER rows use '?' sentinel; NA→NAD requires keep_default_na=False).`
   - **Dashboard p. 4 (KPI 5):** `NR→AUD (0 exc.)` · `NR→EUR = 3 exc.; 2 ER '?' rows`
   - **Dashboard p. 4 (Chart 2 subtitle):** `Value share base = $972.0B across all 10M rows (settlement CURRENCY_CODE ≠ home_currency)`
4. **Why necessary:** Ensures complete reproducibility of the deterministic FX rule and prevents confounding settlement currency with home currency.
5. **Pages & scripts affected:** Slides pp. 4, 7 (`build_slides_v3.py`), Dashboard p. 4 (`build_dashboard_v2.py`).
6. **Downstream impact:** None on numeric totals or charts.

---

### CP-19 — Add Year `2023` Globally & Disclose Both Partial Boundary Days (`30 Apr` & `31 Jul 2023`) (`HIGH-07`)
1. **Original wording / number:**
   - **Dashboard pp. 1–8 (header pill):** `10M Rows · Apr 30–Jul 31`
   - **Slides pp. 2, 3:** `93 calendar days` (no dates/year)
   - **Slide 11 (chart `s11_daily` & `ECONOMICS`):** `30 Apr = 1 partial day (6,161 rows)` / `April contains only 1 partial day (6,161 rows)`
   - **Dashboard p. 7:** No partial-boundary-day disclosure.
2. **Evidence:** `eda_time_range.csv`, `R15_window_calendar.csv`, `D2_daily_series.csv`: **`2023-04-30T11:22:26Z` to `2023-07-31T09:56:01Z` UTC**; partial boundary days: `30 Apr 2023` (`6,161` rows) AND `31 Jul 2023` (`2,311` rows). Excluding both shifts daily ratio from `3.25×` to `3.19×` (`p = 0.0593`).
3. **Proposed replacement:**
   - **Dashboard pp. 1–8 (header pill):** `10M Rows · 30 Apr–31 Jul 2023 (UTC)`
   - **Slides pp. 2, 3:** `93 calendar days (30 Apr to 31 Jul 2023 UTC; 2 partial boundary days)`
   - **Slide 11 (chart `s11_daily` & `ECONOMICS`):** `2 partial boundary days: 30 Apr 2023 (6,161 rows) & 31 Jul 2023 (2,311 rows)` (and note full 91-day ratio = `3.19×`, `p = 0.059`).
   - **Dashboard p. 7 (Chart 1 subtitle):** `Peak week 19–23 Jun (205–220k/day, 0.073% rate) · 2 partial boundary days: 30 Apr (6,161) & 31 Jul 2023 (2,311)`
4. **Why necessary:** Eliminates the `2023` vs `2026` timeline confusion and completes the boundary-day disclosure.
5. **Pages & scripts affected:** Slides pp. 2, 3, 11 (`build_slides_v3.py`, `build_charts_slides_v3.py`), Dashboard pp. 1–8 (`build_dashboard_v2.py`).
6. **Downstream impact:** Re-renders `s11_daily.svg` annotation text; no data series changes.

---

### CP-20 — Upgrade Slide 18 to Competition-Compliant APA Citations + Full Embedded URLs & Accurate Verification Header (`HIGH-08`)
1. **Original wording / number:**
   - **Slide 18 (title & chip):** `VERIFIED REAL-WORLD REFERENCES` / `REFERENCES · VERIFIED`
   - **Slide 18 (cards):** Shorthand format with truncated URLs (`ftc.gov`, `bis.org`, `fatf-gafi.org`).
2. **Evidence:** `Datathon 2026 Rules and Regulations.pdf` §2.5 & `Handbook.pdf` §3.4 (*"Participants must properly acknowledge all external references using the APA format. External URLs to any web-searched content must be embedded in the citation."*) and `03_REAL_WORLD_RESEARCH.md` (verbatim full URLs; `SRC-09` unopened; `SRC-10` date unverified).
3. **Proposed replacement:**
   - **Slide 18 (title & chip):** `REAL-WORLD REFERENCES & VERIFICATION STATUS` / `REFERENCES · MIXED VERIFICATION`
   - **Slide 18 (APA 7th edition cards with full clickable URLs):**
     - `SRC-01 [VERIFIED]:` Federal Bureau of Investigation, Internet Crime Complaint Center. (n.d.). *Business Email Compromise (BEC)*. `https://www.ic3.gov/CrimeInfo/BEC`
     - `SRC-03 [VERIFIED]:` Federal Bureau of Investigation, Internet Crime Complaint Center. (2019, September 19). *Perpetrators use various methods to deceive and defraud elderly victims for financial gain* (PSA I-091919-PSA). `https://www.ic3.gov/PSA/2019/PSA190919`
     - `SRC-05 [VERIFIED]:` Fletcher, E. (2023, February 9). *Romance scammers' favorite lies exposed*. Federal Trade Commission. `https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2023/02/romance-scammers-favorite-lies-exposed`
     - `SRC-07 [VERIFIED]:` Basel Committee on Banking Supervision. (2021, March 31). *Principles for operational resilience*. Bank for International Settlements. `https://www.bis.org/bcbs/publ/d516.htm`
     - `SRC-08 [VERIFIED]:` Lammer, T., Leppanen, F., & Semorile, F. (2026, May 27). *Enhancing cross-border payments step by step: Insights from the 2025 monitoring survey* (CPMI Briefs No. 13). Bank for International Settlements. `https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey`
     - `SRC-09 [URL EXISTENCE ONLY · UNOPENED]:` Aksonthung, C., Kosse, A., & Mustafi, I. (2026, April 27). *Tap a card, pay by phone, but cash still holds its own* (CPMI Briefs No. 12). Bank for International Settlements. `https://www.bis.org/publications/202604-commentary-red-book` *(or remove `SRC-09` per Team Decision B-2 below)*
     - `SRC-10 [VERIFIED VIA WAYBACK · DATE UNVERIFIED]:` Financial Action Task Force. (n.d., commonly cited 2016; date unverified). *Guidance on correspondent banking services*. `https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Correspondent-banking-services.html`
     - `SRC-11 [VERIFIED VIA WAYBACK 2024-11-04]:` SWIFT. (n.d.). *Swift gpi: The new norm in cross-border payments*. `https://www.swift.com/our-solutions/swift-gpi`
4. **Why necessary:** Restores strict compliance with competition citation rules and removes the misleading `REFERENCES · VERIFIED` badge while `SRC-09` remains unopened.
5. **Pages & scripts affected:** Slide 18 (`build_slides_v3.py`).
6. **Downstream impact:** None on numbers or charts; full URLs can be hyperlinked via `<a href="...">` inside HTML before headless Chrome PDF print so links are clickable in the PDF.

---

### CP-21 — Add Missing Statistical, Tooling, & Governance Disclosures (`MED-05`–`MED-11`)
1. **Original wording / number & Proposed targeted additions:**
   - **Slide 3 (`MED-07`):** Add concise tooling/method mapping strip: `Tools: R data.table, DuckDB SQL, Python (pandas/numpy). Methods by finding: deterministic rules (F01/F02/F04/F06), χ² & Cramér's V (N01), Wilson 95% CIs & two-proportion z (N02/N05/N06), Mann-Whitney & 10k percentile bootstrap (N02 to N04; Bonferroni applied in R pairwise tests), HHI/Gini (N07).`
   - **Slide 10 & Dashboard p. 6 (`MED-06`):** Specify `mean 4.95 vs baseline mean 25.57 rows/ordering account (baseline median 3.0; max 75,803)` so skewed mean-vs-median frequency comparison is transparent.
   - **Dashboard p. 3 (`MED-08`):** Add 95% Wilson CI whiskers and `z = 3.53, p = 0.0004 (9/4,188)` annotation to `hops_d.svg` (matching Slide 8), and footnote `y-axis floor = 0.35 so n = 1 (6 hops) stays visible` on `hop_vol_d.svg`.
   - **Slide 9 & Dashboard p. 5 (`MED-10`):** Add compact footnote: `Bins = [10^b, 10^(b+1)) USD_AMOUNT; Top-100 ranked by USD_AMOUNT (all 100 valid > 0); unlabelled max $1.395B sits on A4 band boundary.`
   - **Dashboard p. 8 (`MED-05`):** Update `bic_d.svg` callout to `HHI = 0.0020 / 0.0027 (0–1 scale, count shares; <0.15 unconcentrated, DOJ/FTC)` and change *"confirms multipolar network with zero dominant hub"* / *"rules out monopoly hub dominance"* to *"shows no single-BIC volume dominance (does not preclude operationally important banks)"*.
   - **Slide 16 (`MED-11`):** Add compact `Intended user · Limitation · Status: Proposed (untested in production)` micro-line to each of the 3 control cards.
   - **Slide 17 (`MED-07`):** Expand `IMPORTANT CAVEATS` to include: `2 partial boundary days (30 Apr & 31 Jul 2023); single-validator v12 pass; 1 exact duplicate row (DUPLICATE_PAYMENT); NR→EUR = 3 exceptions & 2 ER '?' sentinel rows; N08 to N10 await validation.`
2. **Evidence:** Verified directly in `02_data_validation.R`, `04_statistical_testing.R`, `v12_validate.py`, `V_N03_romance_frequency_probe.csv`, `V_N05_gap_hop_profile.csv`, `MANIFEST.md`, and `04_BUSINESS_INSIGHT_MATRIX.xlsx`.
3. **Why necessary:** Closes every Medium-priority statistical, methodological, and compliance disclosure gap identified in §§6–8 & §11.
4. **Pages & scripts affected:** Slides pp. 3, 9, 10, 16, 17 (`build_slides_v3.py`), Dashboard pp. 3, 5, 6, 8 (`build_dashboard_v2.py`, `build_charts_v2.py`).
5. **Downstream impact:** Re-renders `hops_d.svg` and `bic_d.svg`; zero changes to underlying numbers or layout grid.

---

## Part 4 — Optional Polish Improvements (`LOW-01`–`LOW-06`)

- **`CP-22` (`LOW-01`, `LOW-02`, `LOW-03`, `LOW-04`, `LOW-06`):**
  1. **Dashboard p. 1 (`D7` Register):** Change `3.2×` to **`3.25×`** (matches Slide 11 & Dashboard p. 7).
  2. **Slide 11 & Dashboard pp. 1, 7:** Add 1-line footnote `7-day rate = centered 7-calendar-day weighted ratio Σlabeled / Σn_rows (0 missing dates; boundary 3 days unplotted)`.
  3. **Dashboard p. 7 (Chart 2 & KPI 2):** Change heatmap subtitle *"Mon–Fri business hours drive bulk"* to *"Mon–Fri business hours hold the bulk of 93-day cumulative volume"* and KPI 2 `15:00 UTC (586k)` to `15:00 UTC (586k, 93d total)`.
  4. **Dashboard p. 3 (Table Hops 4–6):** Change `0.0%` share of gapped rows to `<0.04%` (hop 4), `<0.01%` (hop 5), `<0.001%` (hop 6).
  5. **All Footers (`LOW-04`):** Tag Power BI table aliases consistently as `(PBI: ...)` and align Slide 14's `SRC` reference list with Slide 18 (`SRC-01/03/05/07/08/10/11`).
  6. **Repository Hygiene (`LOW-05`, optional):** Note for team's internal repo record that `VALIDATION_REPORT_N01_N07.md` lines 145 & 151 contain prose typos (`top-50 ≈ 36–39%` vs actual `22.3% / 26.7%`, and `median pair size ≈ 7 rows` vs actual `1.0`).

---

## Part 5 — Blocked / Unverified Items Requiring Team Confirmation (DO NOT Fabricate)

Per Section 15 (*"If the correct value is unknown, leave the original content unchanged and mark it for team confirmation"*), the following 4 items **cannot** be resolved from the current archive and require a team decision or local rerun before finalization:

| Item ID | Blocked / Unverified Item | Why Blocked | Recommended Team Action |
|---|---|---|---|
| **B-1** | **Repeat-pair-only median frequency (`count ≥ 2`)** | Absent from all repo CSVs (`V_N07_pairs_recalc.csv` has all-pairs median `1.0` only; raw 10M CSV / `swift.duckdb` absent). | **Option A (No raw rerun needed):** Use `CP-07` exact phrasing (*all-pairs mean 7.7, median 1; repeat-pair mean 15.0*) and omit repeat-pair median. **Option B:** Run `SELECT median(c) FROM (SELECT count(*) c FROM payments GROUP BY ORDERING_BIC8, BENEFICIARY_BIC8 HAVING count(*) >= 2)` locally on `swift.duckdb`. |
| **B-2** | **Disposition of unopened `SRC-09` (CPMI Brief 12) & unverified `SRC-10` date** | `03_REAL_WORLD_RESEARCH.md` explicitly records `SRC-09` was never opened and `SRC-10`'s `2016` cover date was not verified. | **Recommended:** Remove `SRC-09` from Slide 11 & Slide 18 (calendar volume seasonality is purely dataset-derived; `SRC-08` already covers operating-hours context), OR open the BIS page/PDF manually to verify content. Confirm `October 2016` on FATF's PDF cover or keep `(n.d.; date unverified)`. |
| **B-3** | **Clean-pool Mann-Whitney recomputation (`HIGH-12`) & Teammate Fresh Validation Pass** | `v12_validate.py` ranked all 10M rows while setting `n2 = 9,992,994` (and had a negligible +1 rank offset); raw data is needed to re-execute cleanly. | **Optional for Final Round:** Current directional/practical conclusions are 100% unaffected (`CP-12` discloses the exact formulation difference honestly). For maximal rigor, have a second teammate rerun a patched `v12_validate.py` on local `swift.duckdb`. |
| **B-4** | **Validation of `N08–N10` (Account Asymmetry, Tail Moments, Conversion-Level Rates)** | Marked `AWAITING VALIDATION` in repo; currently excluded from both PDFs. | **Keep excluded** from Preliminary Round submission (do NOT add unvalidated claims). Revisit only if conducting a `v13` pass for the Physical Final Round. |

---

## Execution Readiness Summary

- **Safe, evidence-backed corrections ready to apply right now:** `CP-01` through `CP-22` (resolves **all 7 Critical**, **all 12 High**, **all 11 Medium**, and **all 6 Low** issues without fabricating any missing statistic).
- **Files that will be updated upon approval:** Only `build_slides_v3.py`, `build_charts_slides_v3.py`, `build_dashboard_v2.py`, and `build_charts_v2.py` (then re-rendered to `Sigma_IsoMorph_X_Slides.pdf` and `Sigma_IsoMorph_X_Dashboard.pdf` and visually/textually verified page-by-page).
- **Awaiting user confirmation** on:
  1. Approval to apply `CP-01` through `CP-22` to both PDFs.
  2. Decision on **B-1** (omit repeat-pair median using exact all-pairs `7.7/1` + repeat mean `15.0`, or supply local query value) and **B-2** (remove unopened `SRC-09` vs retain with `UNOPENED` tag).
