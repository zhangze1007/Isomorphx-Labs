<div align="center">

# TEAM Σ ISOMORPH X · UMDAC Datathon 2026
### Reconstructing the Rules Behind 10 Million Cross-Border Payments

[![Dataset](https://img.shields.io/badge/Synthetic_Dataset-10,000,000_Payments-1708B5?style=for-the-badge)](./02_audit_package/MANIFEST.md)
[![Validation](https://img.shields.io/badge/Single--Validator_v12-59_%2F_62_Checks_Passed-117556?style=for-the-badge)](./04_validation_and_outline/VALIDATION_REPORT_N01_N07.md)
[![FX Closure](https://img.shields.io/badge/FX_&_Routing_Closure-0_Exceptions-DF623A?style=for-the-badge)](./06_deliverables/audit/MASTER_AUDIT_REPORT.md)
[![Stack](https://img.shields.io/badge/Stack-R_%C2%B7_DuckDB_SQL_%C2%B7_Python_%C2%B7_Power_BI-0F1D45?style=for-the-badge)](./06_deliverables/)

**[📊 19-Slide Presentation Deck (PDF)](./06_deliverables/deck/Sigma_IsoMorph_X_Slides_FINAL.pdf)** &nbsp;·&nbsp;
**[📈 8-Page Analytical Dashboard (PDF)](./06_deliverables/dashboard/Sigma_IsoMorph_X_Dashboard_FINAL.pdf)** &nbsp;·&nbsp;
**[⚡ Power BI File (`.pbix`)](./06_deliverables/dashboard/Sigma_IsoMorph_X_Dashboard.pbix)** &nbsp;·&nbsp;
**[🛡️ Master Audit Report](./06_deliverables/audit/MASTER_AUDIT_REPORT.md)**

</div>

---

## Visual Overview of Final Deliverables

| 19-Slide Presentation Deck (`Sigma_IsoMorph_X_Slides_FINAL.pdf`) | 8-Page Analytical Dashboard (`Sigma_IsoMorph_X_Dashboard_FINAL.pdf`) |
| :---: | :---: |
| [![Presentation Cover](./06_deliverables/deck/preview/slide_p01.png)](./06_deliverables/deck/Sigma_IsoMorph_X_Slides_FINAL.pdf) | [![Dashboard Overview D1](./06_deliverables/dashboard/preview/dash_p01.png)](./06_deliverables/dashboard/Sigma_IsoMorph_X_Dashboard_FINAL.pdf) |
| *Click to open the full 19-slide presentation PDF (`2.02 MB`)* | *Click to open the full 8-page analytical dashboard PDF (`2.90 MB`)* |

> **Synthetic Dataset Disclaimer:** All statistics in this repository describe the UMDAC Datathon 2026 synthetic dataset (**10,000,000 fictitious cross-border payment records** spanning **30 Apr to 31 Jul 2023 UTC**, including 2 partial boundary days) and do **not** represent empirical SWIFT network statistics. Real-world correspondent-banking references (`SRC-01` to `SRC-11`) are cited strictly to anchor economic mechanisms and are never blended with synthetic figures.

---

## Table of Contents

1. [Executive Summary & Core Challenge](#1-executive-summary--core-challenge)
2. [Methodology & Independent Audit Pipeline (7 Stages)](#2-methodology--independent-audit-pipeline-7-stages)
3. [The 8 Reconstructed Findings & Business Rules](#3-the-8-reconstructed-findings--business-rules)
4. [Synthesis, Correspondent-Banking Economics & Operational Controls](#4-synthesis-correspondent-banking-economics--operational-controls)
5. [Evidentiary Boundaries & Disclosed Caveats](#5-evidentiary-boundaries--disclosed-caveats)
6. [8-Page Analytical Dashboard Gallery (`D1`–`D8`)](#6-8-page-analytical-dashboard-gallery-d1d8)
7. [Repository Architecture & Reproducibility Guide](#7-repository-architecture--reproducibility-guide)
8. [Real-World References & Verification Status (APA 7th)](#8-real-world-references--verification-status-apa-7th)
9. [Team Σ IsoMorph X](#9-team--isomorph-x)

---

## 1. Executive Summary & Core Challenge

Cross-border payment logs combine **deterministic infrastructure rules** (how banks route messages, obscure intermediaries, and convert currencies) with **behavioural risk signals** (how keying errors, corporate Business Email Compromise, and small-ticket scams distribute across payment amounts, corridors, and clearing schedules).

Given a **4.6 GB, 10,000,000-row synthetic payment log across 21 fields**, our objective was **rule reconstruction rather than black-box prediction**:

- **Extreme Label Sparsity:** Only **7,006 rows (`0.0701%`)** carry an anomaly label across six categories (`FAT_FINGER`, `CEO_SCAM`, `ACCOUNT_REPLACEMENT`, `CUSTOMER_RECALL`, `DUPLICATE_PAYMENT`, `ROMANCE_SCAM`). The remaining **99.9299% (`9,992,994` rows)** are **unlabelled**—which does not prove they are normal.
- **Hidden Intermediary Paths:** Exactly **767,204 payment routes (`7.67%`)** mask intermediary banks behind ASCII `"..."` tokens (`831,251` total hidden hops).
- **Zero-Exception Structural Closure:** By separating structural rules from statistical associations, we closed both the **hidden-hop identity (`767,204` rows)** and the **continuous-path home-currency FX trigger rule (`12,045,967 = 12,045,967` conversions across `9,232,796` continuous paths under `NR → AUD`)** with **0 exceptions**.

![Slide 02 — Problem Statement](./06_deliverables/deck/preview/slide_p02.png)

---

## 2. Methodology & Independent Audit Pipeline (7 Stages)

Every claim in our presentation and dashboard passes through a **7-stage analytical workflow** and carries an explicit verification status chip (`AUDIT-VERIFIED`, `VERIFIED`, or `PARTIALLY VERIFIED` with corrected wording):

1. **Data Integrity Checks:** Byte-identical `10,000,000`-row verification across team parsers (`SHA-256: 86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`; `CRC32` parity; 83.8M physical newlines handled cleanly without Excel 1,048,575-row truncation).
2. **Feature Profiling:** Systematic profiling of all 21 fields across 93 calendar days (`30 Apr to 31 Jul 2023 UTC`; 2 partial boundary days: 30 Apr with `6,161` rows and 31 Jul with `2,311` rows).
3. **Relationship Analysis:** Effect-size-first statistical testing ($\chi^2$ and Cramér's $V$, Wilson 95% score intervals, two-proportion $z$-tests, Mann-Whitney $U$, 10,000-draw percentile bootstrap with seed `2026`, and HHI/Gini concentration indices—never relying on $p$-values alone at $n = 10\text{M}$).
4. **Hypothesis Development:** Formulating falsifiable structural and behavioural hypotheses (`N01` to `N07`).
5. **Rule Reconstruction:** Closing deterministic 0-exception identities on transaction type, hidden hops (`"..."`), and home-currency FX conversion (`F01`–`F09`).
6. **Independent Validation (`v12`):** Single-validator recomputation passing **59 of 62 checks** across `N01`–`N07` (**0 checks classified as `NOT VERIFIED`**; the 3 non-passes are minor Mann-Whitney rank/comparator formulation differences on near-zero process labels where $|\Delta z| = 0.021\text{ to }0.028$, leaving all directional conclusions unchanged).
7. **Economic Interpretation:** Connecting synthetic findings to 7 verified correspondent-banking sources (`SRC-01` to `SRC-11`).

| Slide 03 — 7-Stage Analytical Pipeline | Slide 04 — 62-Check Validation Match Matrix (`v12`) |
| :---: | :---: |
| ![Slide 03 Methodology](./06_deliverables/deck/preview/slide_p03.png) | ![Slide 04 Validation](./06_deliverables/deck/preview/slide_p04.png) |

---

## 3. The 8 Reconstructed Findings & Business Rules

### 3.1 Master Evidence & Rule Summary Table

| # | Feature Group | Reconstructed Rule / Quantitative Finding | Statistical Effect & Denominator | Real-World Economic Context | Status Chip |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | **Transaction Type**<br>(`TRANSACTION_TYPE`) | `Direct` = 2 participants; `Indirect` & `Covered` ≥ 3 participants (**0 exceptions**). Type is structural, not an overall risk filter. | Type × Participants Cramér's $V = 0.7071$; Label × Type Cramér's $V = 0.0032$ (practically negligible across `10,000,000` rows). | Bilateral nostro/vostro account access drives direct vs. serial/cover routing (`FATF SRC-10`). | `PARTIALLY VERIFIED`<br>*(N01 wording)* |
| **02** | **Payment Routing**<br>(`BIC8_PATH`) | `hidden_hops = count("..." in BIC8_PATH)` recovers unrecorded intermediaries on **100% of gapped routes (`0` exceptions)**. | `767,204` gapped rows (`7.67%` of `10M`) carry `831,251` total hidden hops (`92.3%` hide 1 hop); `95.17%` cross-country. | Nested correspondent chains obscure intermediaries when banks lack direct accounts (`SWIFT gpi SRC-11`). | `AUDIT-VERIFIED`<br>*(F02, F06)* |
| **03** | **Currencies & FX**<br>(`CURRENCY_CODE`, `FX_PATH`) | On continuous paths, FX triggers iff `home_ccy(bank_i) ≠ home_ccy(bank_{i+1})` using the 228-row Direct-ordering mode map. | **`12,045,967 = 12,045,967`** predicted vs. observed FX conversions (**`0` exceptions** under `NR → AUD` on `9,232,796` continuous paths; `NR → EUR` yields 3 exc.; 2 `ER` `'?'` rows). `EUR + USD = 49.0%`. | Local-currency account settlement & vehicle-currency liquidity (`EUR`/`USD`); deterministic FX control governance (`BCBS SRC-07`). | `AUDIT-VERIFIED`<br>*(F04, F05)* |
| **04** | **Settlement Duration**<br>(`TOTAL_DURATION`) | Within gapped paths, median duration rises non-linearly across 1 to 4 hidden hops (`+153.0 s`, `+162.5 s`, `+50.0 s`). | `140.0 s` (1 hop, $n=708,037$) → `293.0 s` (2 hops) → `455.5 s` (3 hops) → `505.5 s` (4 hops). Hop-3 labelled rate `0.215%` ($9/4,188$, $z=3.53, p=0.0004$); hops 4–6 ($n=331$, 0 labelled) not estimable. | Added correspondents introduce sanctions screening, batch queueing, and cut-off delays (`CPMI SRC-08`; `SWIFT gpi SRC-11`). | `VERIFIED (HOP 1/2)`<br>`PARTIAL (N05)` |
| **05** | **Extreme Value Tail**<br>(`USD_AMOUNT`) | U-shaped anomaly rate across $\log_{10}(\text{USD})$ bins; extreme upper tail concentrates both labelled rows and dollar exposure. | At `≥ $100M` ($n=299$), **`54.18%` (`162`)** are labelled (`773×` baseline `0.0701%`), yet `45.82%` remain unlabelled. At `≥ $1M` (`1.30%` of rows), only `0.73%` are labelled. `1,940` Fat-Finger rows move **`18.0%` (`$175.1B`)** of all value. | Keying scale mistakes multiply financial exposure; reviewing `299` rows `≥ $100M` (~`3.2/day`) forms a compact four-eyes control surface (`BCBS SRC-07`). | `AUDIT-VERIFIED (F08)`<br>`VERIFIED (N02)` |
| **06** | **Anomaly Profiles**<br>(`ANOMALY_TYPE`) | Six labels separate into 3 amount regimes relative to the fixed unlabelled median baseline (**`$3,662.58`**; all-10M median `$3,661.90`). | **High:** Fat-Finger **`71.05×`** (`$260.2k`), CEO Scam **`5.625×`** (`$20.6k`). **Mid (~1×):** Account Replacement `1.086×`, Recall `0.8639×`, Duplicate `0.7887×`. **Low:** Romance Scam **`0.0299×`** (`$109.45`; mean `4.95` vs. `25.57` rows/account—**not** high-frequency). | Corporate BEC targets large single wires before recall (`FBI IC3 SRC-01`); real romance scams span `$650–$700` app/gift-card to `$10,000` wire medians (`FTC SRC-05`). | `VERIFIED (N02/N04)`<br>`PARTIAL (N03)` |
| **07** | **Calendar & Timing**<br>(`TIMESTAMP_UTC`) | Clearing schedules shape volume (`3.25×` weekday vs. weekend) without a statistically significant weekend risk uplift. | Weekday `134,569` vs. weekend `41,425` rows/day (`3.19×` on 91 full days); `15:00 UTC` peak `2.69×` trough. Labelled rate `0.0695%` weekday vs. `0.0744%` weekend (two-sided $z=1.84, p=0.067$, not significant at $\alpha=0.05$). | Volume follows clearing calendars and the `15:00 UTC` EU/US operating-hours overlap (`CPMI SRC-08`). | `VERIFIED`<br>*(N06)* |
| **08** | **Bank Network**<br>(`ORDERING_BIC8`, `BENEFICIARY_BIC8`) | The network runs on reused bilateral bank pairs rather than a dominant institutional hub. | Across `1,293,631` distinct pairs (all-pairs mean `7.7`, median `1`; `670,464` singletons), **`623,167` repeat pairs (`count ≥ 2`) carry `93.3%` of all payments** (repeat-pair mean `15.0`; max `20,005`). HHI is `0.0020` / `0.0027` (`0–1` scale). | Fixed KYC/AML due-diligence and nostro liquidity costs favour corridor reuse over ad-hoc routing (`FATF SRC-10`). | `VERIFIED`<br>*(N07)* |

---

### 3.2 Selected Analytical Visuals (Figures 1–8)

| Figure 1 — Transaction Type (`Slide 05`) | Figure 2 — Routing & Hidden Hops (`Slide 06`) |
| :---: | :---: |
| ![Slide 05 Transaction Type](./06_deliverables/deck/preview/slide_p05.png) | ![Slide 06 Payment Routing](./06_deliverables/deck/preview/slide_p06.png) |
| **Figure 3 — Deterministic FX Closure (`Slide 07`)** | **Figure 4 — Hidden Hops & Duration (`Slide 08`)** |
| ![Slide 07 FX Rule](./06_deliverables/deck/preview/slide_p07.png) | ![Slide 08 Duration](./06_deliverables/deck/preview/slide_p08.png) |
| **Figure 5 — Extreme Value Tail (`Slide 09`)** | **Figure 6 — Anomaly Amount Profiles (`Slide 10`)** |
| ![Slide 09 Extreme Tail](./06_deliverables/deck/preview/slide_p09.png) | ![Slide 10 Anomaly Profiles](./06_deliverables/deck/preview/slide_p10.png) |
| **Figure 7 — Calendar & Operating Rhythm (`Slide 11`)** | **Figure 8 — Bank Network Corridor Reuse (`Slide 12`)** |
| ![Slide 11 Calendar](./06_deliverables/deck/preview/slide_p11.png) | ![Slide 12 Bank Network](./06_deliverables/deck/preview/slide_p12.png) |

---

## 4. Synthesis, Correspondent-Banking Economics & Operational Controls

Our eight feature-group findings converge into a single coherent monitoring architecture supported by three correspondent-banking economic forces and translated into a governance-bounded **Two-Lane Monitoring Model** and **3-Step Practical Control Workflow**:

1. **Three Economic Forces (`Slide 14`):**
   - **Cost of Intermediation:** Added intermediaries and currency jumps introduce nostro/vostro liquidity requirements, FX spreads, AML screening, and cut-off latency (`Findings 01, 02, 03, 04, 08`).
   - **Incentives Behind Anomalies:** Corporate BEC targets large single wires before recall, operational fat-finger errors scale dollar exposure by orders of magnitude (`71.05×`), and synthetic romance scams follow a small-ticket generator profile (`Findings 05, 06`).
   - **Operating Rhythm:** Clearing calendars and the `15:00 UTC` EU/US overlap drive a `3.25×` weekday volume surge without a proven weekend anomaly-rate uplift (`Findings 01, 07`).
2. **Two-Lane Monitoring Framework (`Slide 15`):**
   - **Lane 01 (Extreme-Value Review):** Prioritises high-exposure wires (`≥ $100M` proposed four-eyes gate; `≥ $1M` enhanced tier) where `54.18%` of `≥ $100M` rows are labelled and `1,940` fat-finger rows carry `18.0%` (`$175.1B`) of total value.
   - **Lane 02 (Behavioural Context):** Evaluates route gaps (`"..."`), deterministic FX rule compliance, hop-adjusted settlement duration, typology amount ratios, and new vs. repeat bank corridors (`93.3%` repeat-pair baseline).
3. **Three-Step Practical Control Sequence (`Slide 16`):**
   - **Step 01 · Prioritise** → **Step 02 · Interpret** → **Step 03 · Validate** (keeping human analyst review mandatory and verification status chips attached to every metric).

| Slide 13 — 8-Finding Synthesis Matrix | Slide 14 — 3 Economic Forces Framework |
| :---: | :---: |
| ![Slide 13 Synthesis](./06_deliverables/deck/preview/slide_p13.png) | ![Slide 14 Economics](./06_deliverables/deck/preview/slide_p14.png) |
| **Slide 15 — 2-Lane Monitoring Framework** | **Slide 16 — 3-Step Practical Control Workflow** |
| ![Slide 15 Two-Lane Monitoring](./06_deliverables/deck/preview/slide_p15.png) | ![Slide 16 Practical Controls](./06_deliverables/deck/preview/slide_p16.png) |

---

## 5. Evidentiary Boundaries & Disclosed Caveats

A rigorous analytical submission must state what its data **cannot** prove as clearly as what it establishes:

| What Our Analysis **CAN Establish** | What Our Analysis **CANNOT Establish** |
| :--- | :--- |
| • **Exact structural rules** within the synthetic dataset (`0` exceptions on participant count, hidden-hop `"..."` recovery, and `NR → AUD` continuous-path FX conversion).<br>• **Reproducible statistical associations** with 95% confidence intervals and explicit effect sizes across all 10,000,000 rows.<br>• **Which features are ineffective shortcuts** (transaction type $V = 0.0032$; weekend calendar uplift $p = 0.067$).<br>• **Deterministic rule closure & single-validator (`v12`) recomputation** (`59/62` checks passed) on a hash-verified 10M-row file. | • **Empirical behaviour of the real SWIFT network** (the dataset is fictitious payment data).<br>• **Causal effects** between payment features (e.g., hidden hops *causing* anomaly risk).<br>• **Production fraud-detection precision, recall, or financial ROI** (proposed thresholds `≥ $100M` and `≥ $1M` are calibrated to synthetic data only).<br>• **That `unlabelled = normal`** (only `0.0701%` of rows carry labels; the maximum unlabelled payment of `$1.395B` sits on an `A4` band boundary). |

### Disclosed Audit Caveats (`Slide 17`)
- **Boundary Days:** The dataset spans `30 Apr to 31 Jul 2023 UTC` (`93` calendar days) with **2 partial boundary days** (`30 Apr`: `6,161` rows; `31 Jul`: `2,311` rows). Full-day weekday/weekend volume ratio across the 91 complete days is `3.19×` ($p = 0.059$).
- **FX Edge Cases:** Under the adopted alphabetical tie-break `NR → AUD`, continuous-path FX closure has `0` exceptions (`12,045,967 = 12,045,967`). Under `NR → EUR`, there are `3` exceptions (`0.00003%`). Two unmapped Eritrea (`ER`) rows use a `'?'` currency sentinel, and country-code loading requires `keep_default_na=False` so Namibia (`NA`) maps to `NAD`.
- **Upper Hidden-Hop Sparsity:** Hidden hops `4 to 6` contain only `331` gapped rows with `0` labelled anomalies; anomaly rates at `4–6` hops are disclosed as **not estimable** (never reported as `0%` risk).
- **Dataset Duplicate & Repeat-Pair Median:** The 10M-row dataset contains `1` exact duplicate record across all 21 columns (labelled `DUPLICATE_PAYMENT`). For the `1,293,631` distinct bank pairs, all-pairs mean is `7.7` (median `1`) and repeat-pair mean (`count ≥ 2`, `623,167` pairs) is `15.0` (repeat-pair-only median is not reported in the frozen validation outputs).
- **Validation Scope:** `N01`, `N03`, and `N05` carry corrected wording per `v12`; exploratory probes `N08` to `N10` await independent validation and are excluded from headline claims.

![Slide 17 — Limitations & Evidentiary Boundaries](./06_deliverables/deck/preview/slide_p17.png)

---

## 6. 8-Page Analytical Dashboard Gallery (`D1`–`D8`)

All 8 pages of [`Sigma_IsoMorph_X_Dashboard_FINAL.pdf`](./06_deliverables/dashboard/Sigma_IsoMorph_X_Dashboard_FINAL.pdf) (paired with the interactive [`Sigma_IsoMorph_X_Dashboard.pbix`](./06_deliverables/dashboard/Sigma_IsoMorph_X_Dashboard.pbix)) are built from the same validated CSV feeds as the presentation deck:

| Page D1 — Executive Overview | Page D2 — Transaction Type (`Finding 01`) |
| :---: | :---: |
| ![Dashboard D1](./06_deliverables/dashboard/preview/dash_p01.png) | ![Dashboard D2](./06_deliverables/dashboard/preview/dash_p02.png) |
| **Page D3 — Routing & Duration (`Findings 02 & 04`)** | **Page D4 — Currencies & FX Rule (`Finding 03`)** |
| ![Dashboard D3](./06_deliverables/dashboard/preview/dash_p03.png) | ![Dashboard D4](./06_deliverables/dashboard/preview/dash_p04.png) |
| **Page D5 — Extreme Value Tail (`Finding 05`)** | **Page D6 — Anomaly Profiles (`Finding 06`)** |
| ![Dashboard D5](./06_deliverables/dashboard/preview/dash_p05.png) | ![Dashboard D6](./06_deliverables/dashboard/preview/dash_p06.png) |
| **Page D7 — Calendar & Timing (`Finding 07`)** | **Page D8 — Bank Network Reuse (`Finding 08`)** |
| ![Dashboard D7](./06_deliverables/dashboard/preview/dash_p07.png) | ![Dashboard D8](./06_deliverables/dashboard/preview/dash_p08.png) |

---

## 7. Repository Architecture & Reproducibility Guide

### 7.1 Directory Structure

```text
isomorphx-labs/
├── 00_official_brief/              # Official UMDAC Datathon 2026 rules, judging criteria, case brief & archived team playbook
├── 01_teammate_analysis/           # Parallel R analysis track (01_load_and_map.R to 04_statistical_testing.R, column_map.csv)
├── 02_audit_package/               # Deterministic rule-reconstruction dossier, MANIFEST.md, 7 DuckDB SQL scripts & 27 evidence CSVs
├── 03_analysis_extension/          # Analysis extension v11 (FINDINGS_SUMMARY.xlsx, 12 Power BI & chart evidence CSV feeds in evidence/)
├── 04_validation_and_outline/      # Independent single-validator v12 report (59/62 PASS), 19 validation CSVs & slide outline workbooks
├── 05_business_insights/           # Executive summary (I1-I7), per-finding assessment, APA real-world research & PBI/Slide handovers
├── 06_deliverables/                # Final submission outputs & independent pre-submission audit reports
│   ├── deck/                       #   ├── Sigma_IsoMorph_X_Slides_FINAL.pdf (19 slides) + preview/ PNGs + src/ generator scripts
│   ├── dashboard/                  #   ├── Sigma_IsoMorph_X_Dashboard_FINAL.pdf (8 pages) + .pbix + preview/ PNGs + src/ scripts
│   └── audit/                      #   └── MASTER_AUDIT_REPORT.md + CORRECTION_PLAN.md + POST_CORRECTION_REPORT.md + verify_v5_final.py
└── 99_archives/                    # Immutable historical zip archives of each stage deliverable
```

### 7.2 Reproducing the Deliverables & Audit Verification

The raw source file (`swift_umdac_datathon_2026_fictitious_payment_data.csv`, `4.6 GB`, `10,000,000` rows, `SHA-256: 86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`) exceeds GitHub's 100 MB file limit and is excluded via `.gitignore`. However, **every summary table, validation output, and chart feed CSV is committed in `02_audit_package/`, `03_analysis_extension/evidence/`, and `04_validation_and_outline/validation_evidence/`**, allowing full reproduction of all charts, slides, dashboard pages, and audit checks without the 4.6 GB raw file:

```powershell
# 1. Clone the repository
git clone https://github.com/zhangze1007/isomorphx-labs.git
cd isomorphx-labs

# 2. Rebuild the presentation HTML & chart SVGs, or run the automated audit QC suite
python 06_deliverables/deck/src/build_slides_final_v5.py
python 06_deliverables/dashboard/src/build_dashboard_final_v3.py
python 06_deliverables/audit/verify_v5_final.py
```

---

## 8. Real-World References & Verification Status (APA 7th)

Per UMDAC Datathon 2026 Rules §2.5, all external domain references are formatted in **APA 7th edition** with full URLs and explicit verification disclosures (`SRC-09` was excluded under audit policy because its content was never opened during research):

| Source ID | Verification Status | APA 7th Citation & Embedded URL | Analytical Role in Presentation |
| :---: | :---: | :--- | :--- |
| **`SRC-01`** | `VERIFIED (DIRECT)` | Federal Bureau of Investigation, Internet Crime Complaint Center. (n.d.). *Business Email Compromise (BEC)*. https://www.ic3.gov/CrimeInfo/BEC | Mechanism for CEO scam, high-value corporate wires, and recall / Hold Harmless response (`Slides 10, 14, 18`). |
| **`SRC-03`** | `VERIFIED (DIRECT)` | Federal Bureau of Investigation, Internet Crime Complaint Center. (2019, September 19). *Perpetrators use various methods to deceive and defraud elderly victims for financial gain* (PSA I-091919-PSA). https://www.ic3.gov/PSA/2019/PSA190919 | Elder financial exploitation and romance-scam trust-building mechanism (`Slides 10, 18`). |
| **`SRC-05`** | `VERIFIED (DIRECT)` | Fletcher, E. (2023, February 9). *Romance scammers' favorite lies exposed*. Federal Trade Commission. https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2023/02/romance-scammers-favorite-lies-exposed | Real-world romance-scam loss medians (`$4,400` overall; `$650–$700` payment apps/gift cards; `$10,000` bank wires) contrasted against synthetic `$109.45` (`Slides 10, 14, 18`). |
| **`SRC-07`** | `VERIFIED (DIRECT)` | Basel Committee on Banking Supervision. (2021, March 31). *Principles for operational resilience*. Bank for International Settlements. https://www.bis.org/bcbs/publ/d516.htm | Operational-risk governance frame for extreme-tail keying errors and deterministic FX controls (`Slides 07, 09, 18`). |
| **`SRC-08`** | `VERIFIED (DIRECT)` | Lammer, T., Leppanen, F., & Semorile, F. (2026, May 27). *Enhancing cross-border payments step by step: Insights from the 2025 monitoring survey* (CPMI Briefs No. 13). Bank for International Settlements. https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey | G20 cross-border speed, transparency, and extended operating-hours context for duration and calendar findings (`Slides 08, 11, 18`). |
| **`SRC-10`** | `WAYBACK · DATE UNVERIFIED` | Financial Action Task Force. (n.d.; commonly cited 2016, date unverified). *Guidance on correspondent banking services*. https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Correspondent-banking-services.html | Risk-based approach to correspondent banking relationships and wholesale de-risking warning (`Slides 05, 06, 12, 18`). |
| **`SRC-11`** | `VERIFIED (WAYBACK)` | SWIFT. (n.d.; captured 2024, November 4). *Swift gpi: The new norm in cross-border payments*. https://www.swift.com/our-solutions/swift-gpi | Full payment-chain transparency and Stop-and-Recall operational mechanism (`Slides 06, 08, 18`). |

![Slide 18 — References & Verification Status](./06_deliverables/deck/preview/slide_p18.png)

---

## 9. Team Σ IsoMorph X

| Team Member | Role & Contributions |
| :--- | :--- |
| **Zhang Ze** | **Team Lead & Business Analyst** — Insight architecture (`I1`–`I7`), deterministic rule reconstruction (`F01`–`F09`), economic synthesis, presentation design & final integration. |
| **Cheryl** | **Power BI & Visual Analytics Lead** — Dashboard architecture (`D1`–`D8`), 12-feed data model, confidence-interval & status-chip visual design. |
| **Yee Syuen** | **Statistical Analysis & Validation Lead** — Parallel R statistical pipeline (`01_teammate_analysis/`), hypothesis testing (`N01`–`N07`), effect-size & pair-level network analysis. |

*(For the original internal competition workflow and task-handover playbook, see [`00_official_brief/TEAM_PLAYBOOK_INTERNAL.md`](./00_official_brief/TEAM_PLAYBOOK_INTERNAL.md).)*

![Slide 19 — Closing Conclusion](./06_deliverables/deck/preview/slide_p19.png)
