# Σ IsoMorphX — Datathon 2026 Team Repository

**Private team workspace** · Synthetic dataset · Preliminary Round · README v2.0 (2026-11-18)

This repository is the single place where the team keeps every analysis artifact, every validated number, and every handover document for the Datathon 2026 preliminary round. It exists so that the **dashboard PDF** and the **slide deck PDF** are built from the same numbers, the same wording and the same evidence — without anyone re-deriving a statistic from the raw file.

> **Five-minute route:** §1 (Start here) → §2 (Who owns what) → §4 (Evidence rules).
> **Dashboard:** §7. **Deck:** §8.
> **Official structure of the deck:** `04_validation_and_outline/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx`, mapped to the old library in `04_validation_and_outline/SLIDE_MAP_19_to_17.md`.

---

## Contents

1. [Start here](#1-start-here)
2. [Team and ownership](#2-team-and-ownership)
3. [Repository map](#3-repository-map)
4. [Evidence rules — non-negotiable](#4-evidence-rules--non-negotiable)
5. [The seven business insights (complete)](#5-the-seven-business-insights-complete)
6. [Findings register](#6-findings-register)
7. [Cheryl — Power BI dashboard playbook](#7-cheryl--power-bi-dashboard-playbook)
8. [Deck playbook — joint build](#8-deck-playbook--joint-build)
9. [Shared Git workflow](#9-shared-git-workflow)
10. [Quality gates and definition of done](#10-quality-gates-and-definition-of-done)
11. [Glossary](#11-glossary)
12. [FAQ and troubleshooting](#12-faq-and-troubleshooting)
13. [Project status board](#13-project-status-board)
14. [Change log](#14-change-log)

---

## 1. Start here

### 1.1 Get the repository

```powershell
git clone https://github.com/zhangze1007/isomorphx-labs.git
cd isomorphx-labs
```

You need a GitHub account that has been added as a collaborator. Ask Zhang Ze if you get a 404 on clone.

### 1.2 The 60-second orientation

| You are | Read first | Then | Your data lives in |
|---|---|---|---|
| **Cheryl** — Power BI dashboard | `05/06_POWER_BI_INSIGHT_HANDOVER.md` | `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` → sheet `VISUALISATION_PLAN` | `03/evidence/` (12 feed CSVs) |
| **Yee Syuen** — analysis, validation, evidence pages | `01/README.md` | `04/VALIDATION_REPORT_N01_N07.md` + `04/SLIDE_MAP_19_to_17.md` | `04/validation_evidence/`, `02/audit/evidence/` |
| **Everyone** — deck pages | `04/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` | `04/SLIDE_MAP_19_to_17.md` | `03/evidence/`, `04/validation_evidence/` |

### 1.3 The two official deliverables

The Submission Format requires **two separate PDFs**:

| Deliverable | What it must contain | Judging weight |
|---|---|---|
| **Dashboard PDF** (or link) | Insights grouped by feature type; reconstructed business rule for each insight; at least one chart per feature group | Charts & supporting evidence **50%** · visual clarity **35%** · insight correctness **15%** |
| **Slide deck PDF** | Principal insights from the dashboard; rules restated; supporting charts referenced; real-world economic behaviour explained | **Methodology 65%** · economic explanation **20%** · overall quality **15%** |

**What this means in practice:** the dashboard is won or lost on **evidence per chart**, and the deck is won or lost on **methodology**. D03–D04 (pipeline + reproducibility) are the highest-value pages in the deck, not the KPI cards. The feature-group pages D05–D12 exist to prove breadth; D04 and D19 prove rigour.

The deck must have **10–20 slides**, and **each feature group may have at most one slide**. The current 19-page workbook satisfies this; see `04/SLIDE_MAP_19_to_17.md` §2.

### 1.4 Two numbering systems — do not mix them

| Code | Document | Role |
|---|---|---|
| **D01–D19** | `04/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` | **Current deck pages** |
| **S01–S17** | `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md` | **Content library** (evidence, caveats, wording, speaker notes) |

Build in **D-order**, take content from **S-pages**. Never write an S-number on a slide or in a deck comment — the audience sees D-numbers only. Full mapping: `04/SLIDE_MAP_19_to_17.md`.

### 1.5 Path shorthand

| Shorthand | Full path |
|---|---|
| `01/` | `01_teammate_analysis/` |
| `02/` | `02_audit_package/` |
| `03/` | `03_analysis_extension/` |
| `04/` | `04_validation_and_outline/` |
| `05/` | `05_business_insights/` |
| `06/` | `06_deliverables/` |

> Handover documents `05/05_…` and `05/06_…` still contain absolute Windows paths such as `C:\Users\fucha\Downloads\…`. Translate them with this table: they are `03/evidence/…` and `04/validation_evidence/…` in the repository.

### 1.6 What this repository is *not*

- It is **not** a copy of the raw dataset. The 4.6 GB source CSV is deliberately excluded (§4.5).
- It is **not** a place to invent numbers. Every statistic must already exist here with a status chip.
- It is **not** public. Do not share the link, the PDFs or the analysis outside the registered team while the competition is running.

---

## 2. Team and ownership

### 2.1 Who owns what

| Person | Owns | Produces | Reviewed by |
|---|---|---|---|
| **Zhang Ze** — Team Lead / Business Analyst | Insight layer I1–I7, narrative and methodology, deck pages D01–D04, D09–D10, D13–D15, D17–D19, final integration, repo administration | `05/`, deck first half + synthesis, final PDFs | Yee Syuen (evidence), Cheryl (visual consistency) |
| **Cheryl** — Power BI Lead | Dashboard data model, pages A–E, measures, status chips, wording on visuals, exported visuals for the deck | `06/dashboard/`, chart exports | Zhang Ze (numbers), Yee Syuen (story consistency) |
| **Yee Syuen** — Analysis & Validation | R track, N08–N10 follow-up, pair-level analysis, evidence pages D05–D08, D11–D12, D16 | `06/deck/` evidence blocks, `01/` follow-ups | Zhang Ze (narrative), Cheryl (dashboard alignment) |

### 2.2 The deck is jointly owned — with one lead per page

"Jointly owned" means no single person carries all 19 pages, and no page is written twice. Every page has **one lead** and **one reviewer** (`04/SLIDE_MAP_19_to_17.md` §1):

| Block | Pages | Lead | Reviewer |
|---|---|---|---|
| Framing, method, credibility | D01–D04 | Zhang Ze | Yee Syuen (D04 evidence) |
| Feature groups 1–4 | D05–D08 | Yee Syuen | Zhang Ze; Cheryl supplies charts |
| Value and anomaly profiles | D09–D10 | Zhang Ze | Yee Syuen (numbers); Cheryl supplies charts |
| Feature groups 5–6 | D11–D12 | Yee Syuen | Zhang Ze; Cheryl supplies charts |
| Synthesis, model, controls | D13–D15 | Zhang Ze | Yee Syuen (claim accuracy); Cheryl (consistency) |
| Limitations | D16 | Yee Syuen | Zhang Ze |
| References and closing | D17–D19 | Zhang Ze | Yee Syuen |

### 2.3 Who decides what

| Question | Decision rule |
|---|---|
| "Which number is correct?" | `04/` validation wins over `03/`, `03/` wins over `01/`, narratives never win (§4.4) |
| "How should this be worded?" | `05/05_SLIDE_CONTENT_HANDOVER.md` §0 and §4.3 of this README |
| "Which chart type / colour / layout?" | `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` → `VISUALISATION_PLAN` |
| "Can we add a new finding?" | Only with a validation pass; until then it carries `DESCRIPTIVE — awaiting validation` |
| "Which slide structure is current?" | The 19-page workbook (D-numbers), not the old 17-page outline |
| "Can we change a delivered package?" | The zips in `99_archives/` are immutable. Working copies may be corrected only for naming/typos, never for numbers, and the change must be stated in the commit message |

---

## 3. Repository map

### 3.1 Top level

```
00_official_brief/           Official documents (5 PDFs): handbook, judging criteria, rules,
                             submission format, case study. Read before arguing about scope.
01_teammate_analysis/        Yee Syuen's R track: handover_package (34 files), earliest a_DATATHON,
                             transaction-classification docx, column map, plus
                             followup_2026-11-18/ (drop folder for the pending N08–N10 artifacts).
02_audit_package/            Audit package: revised dossier, CHANGELOG, MANIFEST, 27 evidence CSVs,
                             7 SQL files, 12 charts, build scripts.
03_analysis_extension/       Analysis extension v11: FINDINGS_SUMMARY.xlsx (19 findings), D1–D5
                             evidence CSVs (including the 12 dashboard feeds), fig13–fig19.
04_validation_and_outline/   Validation v12 (59/62 PASS), the 19-page deck workbook, the S01–S17
                             content library, and the D↔S slide map.
05_business_insights/        Insight layer: executive summary, per-finding assessment, real-world
                             research, prioritisation matrix, slide handover, Power BI handover.
06_deliverables/             Your outputs: dashboard/ and deck/.
99_archives/                 Byte-identical original zips of every package (historical record).
```

### 3.2 Files you will actually open

| Path | File | Use it for |
|---|---|---|
| `02/MANIFEST.md` | manifest | Hashes, file inventory, provenance |
| `02/audit/evidence/` | 27 CSVs | Audit-grade evidence behind F-series numbers |
| `02/UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx` | dossier | Full rule-reconstruction write-up |
| `03/build/FINDINGS_SUMMARY.xlsx` | workbook | 19 findings + `PBI_FEED` + `STATS_ANNEX` |
| `03/evidence/` | 12 feed CSVs + context | **Dashboard data source** |
| `03/charts/` | fig13–fig19 | Reference charts |
| `04/VALIDATION_REPORT_N01_N07.md` | report | **Authoritative numbers and corrected wording** |
| `04/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` | workbook | **Current 19-page deck structure and copy** |
| `04/SLIDE_MAP_19_to_17.md` | map | D↔S mapping, page leads, compliance check, cut paths |
| `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md` | outline | **Content library** S01–S17 |
| `04/validation_evidence/` | 19 CSVs | Re-computation evidence for N01–N07 |
| `05/01_EXECUTIVE_SUMMARY.md` | summary | I1–I7 in one page |
| `05/02_FINDING_BY_FINDING_ASSESSMENT.md` | assessment | Per-finding business analysis (N01–N10, F01–F09) |
| `05/03_REAL_WORLD_RESEARCH.md` | research | SRC-01…SRC-11 (the only citable external sources) |
| `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` | matrix | Scores, prioritisation, visualisation plan, source register |
| `05/05_SLIDE_CONTENT_HANDOVER.md` | handover | S-numbered content, wording, speaker material |
| `05/06_POWER_BI_INSIGHT_HANDOVER.md` | handover | Dashboard sections A–E and build rules |

### 3.3 `06_deliverables/` naming

```
06/dashboard/  UMDAC_Dashboard_v1.pbix  ·  UMDAC_Dashboard_v1.pdf  ·  screenshots/A_overview.png
06/dashboard/charts/  A1–E3 PNGs · 00_contact_sheet.png · CHARTS_INDEX.md · build_charts.py
06/deck/       UMDAC_Deck_v1.pptx       ·  isomorphx_slides.pdf     ·  charts/D09_tail.png
```

Version with `v1`, `v2`, `v3`; never `final`, `final2`, `latest`. The commit history is the version control.

---

## 4. Evidence rules — non-negotiable

These rules exist because the strongest thing about this entry is not a finding — it is that **every number can be defended**. Breaking a rule costs more than any chart gains.

### 4.1 The dataset is synthetic

The file is fictitious payment data generated for the competition. Every statistic describes **the generator's behaviour**, not the real SWIFT network. Every dashboard page and every deck page carries this line:

> *All statistics describe the synthetic dataset (fictitious payment data) — not real SWIFT-network statistics.*

### 4.2 Every number carries a status chip

| Chip | Meaning | Applies to |
|---|---|---|
| `AUDIT-VERIFIED` | Reproduced inside the audit package QC (hashes, SQL, stale-string checks) | F01–F09 |
| `VERIFIED` | Independently recomputed in validation v12 (59/62 checks PASS) | N02, N04, N06, N07 |
| `PARTIALLY VERIFIED — corrected wording` | Number holds; the original interpretation does not | N01, N03, N05 |
| `REPORTED — artifact pending` | A teammate reported the result, but the script/output is not yet in this repository | N08–N10 follow-up, 494 pairs |
| `DESCRIPTIVE — awaiting validation` | Not rechecked; descriptive use only | N08–N10 as recorded in v12 |
| `CONTEXT (real world)` | External source, separated from dataset figures | SRC-01…SRC-11 |

### 4.3 Mandatory wordings (and their banned alternatives)

| Finding | Say this | Never say this | Why |
|---|---|---|---|
| **N01** | "practically negligible association" (V = 0.0032) | "independent of transaction type" | χ² is significant at n = 10 M; V is the honest measure |
| **N03** | "small-amount" | "high-frequency" | Romance accounts average **4.95** rows vs **25.57** baseline — below average |
| **N05** | "association, not a driver"; hops 4–6 "not estimable" | "duration driver"; "0% at 4–6 hops" | 331 rows, 0 labelled — nothing to estimate |
| **N06** | "not significant (z = 1.84, p = 0.067)" | "weekend risk", "weekend uplift" | The difference is 0.005 pp and not significant |
| **N07** | "relationship reuse is the norm" | "dominant hub" | HHI ≈ 0.002; no concentration exists |
| **Unlabelled rows** | "unlabelled" | "normal", "safe" | 99.93% of rows are unlabelled; the label set is not a complete risk census |

Grep both artifacts for: `high-frequency`, `independent of transaction type`, `driver`, `weekend risk`, `dominant hub`. **Zero hits allowed.**

### 4.4 Number authority ladder

```
1. 04/VALIDATION_REPORT_N01_N07.md          (v12, authoritative)
2. 03/build/FINDINGS_SUMMARY.xlsx + 03/evidence/
3. 01/handover_package/                      (parallel R track — corroboration only)
4. any narrative document, slide, chat message, or GPT draft
```

**Baseline median is always $3,661.90.** Never quote the unrounded 3661.815.

### 4.5 Version reconciliation — v12 vs follow-up

There are now **two validation layers**:

| Layer | Scope | Status |
|---|---|---|
| **v12** (`04/VALIDATION_REPORT_N01_N07.md`) | N01–N07, 59/62 checks | Authoritative and frozen |
| **Follow-up R rerun** (Yee Syuen, 2026-11-18) | N08–N10 + pair-level probe | **Reported, artifact not yet in repo** |

Rules:

1. **Never edit the v12 report** to make it look as if N08–N10 were part of it. Add an addendum instead.
2. A follow-up result becomes citable only when three files are committed: the **script**, its **output CSV/JSON**, and a **short report** stating the denominator.
3. Until then, the follow-up carries `REPORTED — artifact pending` and stays off headline visuals.
4. Do not average, reconcile or silently choose between two counts. If two numbers disagree, show the discrepancy and label it unresolved.

### 4.6 Raw data is not in this repository

- Official source file: `swift_umdac_datathon_2026_fictitious_payment_data.csv` — 10,000,000 rows, 21 columns, **4.6 GB**.
- SHA-256: `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`
- It exceeds GitHub's 100 MB per-file limit and is excluded by `.gitignore`. Ask Zhang Ze for the file.
- `1,048,575` is the **Excel row cap**, not a property of the data. Never round-trip through Excel. The file also has 83.8 M physical newlines because of embedded line breaks inside quoted fields.

### 4.7 External citations

Only `SRC-01` … `SRC-11` from `05/03_REAL_WORLD_RESEARCH.md` may be cited. The five `UNV-1…UNV-5` candidates are **unverified** and must never appear on a slide or dashboard. Cite by ID in a footnote, and keep real-world figures visually separate from dataset figures (never on the same axis).

### 4.8 Never commit

`*.rds` · `*.duckdb` · `*.RData` · raw or extracted source CSV · `~$*` Office lock files · anything over 100 MB. `.gitignore` already covers these; do not override it.

---

## 5. The seven business insights (complete)

This is the complete insight layer. Everything on the dashboard and the deck should trace back to one of these seven, or to a labelled context finding in §6.

| # | Insight | Status | Deck page | Library | Dashboard |
|---|---|---|---|---|---|
| **I1** | The extreme tail is the anomaly population | `VERIFIED` | D09 | S11 | Page D |
| **I2** | CEO scam is the large-amount fraud | `VERIFIED` | D10 | S10 | Page C |
| **I3** | Romance scam is small-amount — not high-frequency | `PARTIALLY VERIFIED` | D10 | S10 | Page C |
| **I4** | A web of reused relationships, not a hub | `VERIFIED` | D12 | S13 | Page E |
| **I5** | There is no type shortcut | `PARTIALLY VERIFIED` | D05 + D13 | S05/S15 | Page C |
| **I6** | Complexity has a price: the duration ladder | `PARTIALLY VERIFIED` | D08 | S08 | Page E |
| **I7** | The credibility frame: the rule chain closes | `AUDIT-VERIFIED` + `VERIFIED` | D01, D04, D07 | S01/S04/S06 | Page A |

---

### I1 · The extreme tail is the anomaly population

**Statement.** A ~0.011% sliver of rows moves 18% of all payment value, and the labelled anomalies sit exactly there.

**Numbers.**
- Top-100 amounts by value: **88 are labelled**, all fat-finger. Wilson CI **80.2%–93.0%**. **12 are unlabelled** — do not say "all".
- Rows ≥ $100 M: **162 of 299 labelled = 54.18%**.
- Threshold gradient: 0.16% labelled at ≥ $100 k → 0.73% at ≥ $1 M → 6.12% at ≥ $10 M → 54.18% at ≥ $100 M.
- Fat-finger rows ≥ $100 k: **1,118 rows** (0.011% of all rows) = **18.0% of total payment value**.
- Maximum genuine amount $1,395,062,089.32 sits on a band boundary and is unlabelled — disclose it.

**Why it matters.** Tail monitoring is the highest-yield, lowest-volume review surface in the dataset: roughly 3.2 rows per day above $100 M across 93 days.

**Show it like this.** Threshold-enrichment step line + log-scale amount histogram with labelled overlay. Deck D09, dashboard page D.

**Never say.** "Large transactions are anomalies." At ≥ $1 M only 0.73% are labelled. Enrichment is demonstrated **only at the extreme tail**.

**Files.** `03/evidence/D4_top100_amounts.csv`, `D4_log_amount_histogram.csv`; `04/validation_evidence/V_N02_labeled_share_by_threshold.csv`, `V_N02_top100_composition.csv`, `V_N02_fatfinger_concentration.csv`; audit `FF_concentration_above_100k.csv`; figures fig16, fig06.

---

### I2 · CEO scam is the large-amount fraud

**Statement.** CEO fraud is the only labelled type systematically biased toward large amounts, so value screening works for this label.

**Numbers.** Median **$20,602.13 = 5.6250×** the $3,661.90 baseline. Bootstrap CI **[$14,529, $29,018]**, n = **945**.

**Why it matters.** It justifies a value-based alert lane for this label — and only this label.

**Show it like this.** Median-ratio bars on a log x-axis with CI whiskers, baseline dashed at 1×. Deck D10, dashboard page C.

**Never say.** "5.6×" on its own. Always quote the interval and n. Amount profile ≠ classification ability.

**Files.** `03/evidence/D1_anomaly_mw_effect.csv`; `04/validation_evidence/V_N02N03N04_anomaly_median_mw.csv`; figure fig15.

---

### I3 · Romance scam is small-amount — not high-frequency

**Statement.** Romance rows are strongly small-amount. The data does **not** support a frequency claim.

**Numbers.** Median **$109.45 = 0.0299×** baseline, CI **[$97.02, $127.01]**, n = **2,476**. Frequency probe: **4.95 rows per ordering account vs 25.57** for the baseline — below average; the busiest romance account has 8 rows against a dataset maximum of 75,803.

**Why it matters.** Value thresholds are blind to this type, and the tempting "many small transfers" story is contradicted by the account-level evidence. Frequency screening remains an **untested hypothesis**.

**Show it like this.** The same log-scale ratio chart as I2, with the Romance bar highlighted. Deck D10, dashboard page C.

**Never say.** "High-frequency", "many small transfers per victim", "structuring". The FTC comparison (SRC-05) is context only, visually separated.

**Files.** `03/evidence/D1_anomaly_amount_profile.csv`; `04/validation_evidence/V_N03_romance_frequency_probe.csv`, `V_N03_romance_top_accounts.csv`.

**Open item.** A pair-level follow-up (494 pairs involving at least one Romance-labelled transaction) is **reported** but not yet in the repository; see §6.4. Do not put it on a slide before the definition and denominator are confirmed.

---

### I4 · A web of reused relationships, not a hub

**Statement.** There is no dominant node, but relationships repeat constantly — so monitor pairs, not nodes.

**Numbers.** HHI **0.0020 / 0.0027** across 8,392 / 8,266 BICs; Gini 0.8620 / 0.8815; top-1 share 1.54% / 1.69%; top-10 8.95% / 11.30%. **1,293,631 distinct pairs**; **93.3%** of rows belong to pairs that repeat (count ≥ 2); mean ≈ **7.7 rows per pair**, **median 1** — the typical pair occurs once, but repeat pairs carry almost all rows.

**Why it matters.** Pair-level watchlists are the natural monitoring unit; a "de-risk the big node" response has no target here (SRC-10).

**Show it like this.** Top-20 pairs bar (horizontal) + grouped concentration bars. Deck D12, dashboard page E.

**Never say.** "Dominant hub", "hub-and-spoke", or that repetition alone is suspicious — repetition is partly structural.

**Files.** `03/evidence/D3_pairs_top20_count.csv`, `D3_bic_concentration_summary.csv`; `04/validation_evidence/V_N07_pairs_recalc.csv`, `V_N07_bic_concentration_recalc.csv`; figures fig17, fig18.

---

### I5 · There is no type shortcut

**Statement.** Anomaly labels are practically unrelated to transaction type; filtering by type buys almost nothing. Classification, by contrast, is structural.

**Numbers.** Cramér's **V = 0.0032** for labels × type (χ² = 86.0, df = 2 — significant only because n = 10 M) versus **V = 0.7071** for type × participant count.

**Why it matters.** It kills the most intuitive dashboard idea ("filter by transaction type to find fraud") and redirects effort to amount profile, complexity, and relationships.

**Show it like this.** 100% stacked bar or matrix showing a near-equal labelled band across types, with both V values in the subtitle. Deck D05 and D13; dashboard page C.

**Never say.** "Independent" — say "practically negligible association". Do not describe V = 0.0032 as proof of no relationship.

**Files.** `03/evidence/D1_type_anomaly_contingency.csv`, `D1_type_participants_contingency.csv`; `04/validation_evidence/V_N01_effect_summary.csv`.

---

### I6 · Complexity has a price: the duration ladder

**Statement.** Median settlement time climbs monotonically with hidden hops, and the 3-hop band carries a rare but statistically real elevation in anomaly rate.

**Numbers.**
- Median duration by hop count: **140 / 293 / 455.5 / 505.5 s** for 1–4 hops.
- Hop-3 anomaly rate **0.215%** [0.113, 0.408] vs hop-1 **0.071%** [0.065, 0.078]; **z = 3.53, p = 0.0004**.
- Anchors: median duration 56 s [55, 57]; minimum 2 s (2,098 rows); maximum 21,649 s.
- Hops 4–6: n = 331, **0 labelled → not estimable**.

**Why it matters.** Capacity planning should expect longer settlement on multi-hop chains; the 3-hop band is a watchlist candidate, not a rule.

**Show it like this.** Combo chart: bars = median duration by hop, line = labelled rate with CI whiskers. Deck D08, dashboard page E.

**Never say.** "Driver", "causes", "0%" for hops 4–6, or a risk claim from an absolute rate of 0.215% on 7.7% of rows.

**Files.** `03/evidence/D1_gap_extra_profile.csv`; `04/validation_evidence/V_N05_gap_hop_profile.csv`, `V_N05_hop3_vs_rest.csv`; figure fig19.

---

### I7 · The credibility frame: the rule chain closes

**Statement.** Every structural rule was reconstructed and re-checked; every number in the deck can be reproduced.

**Numbers.**
- **5 independent readers** (DuckDB, pandas, Polars, csv module, derived DB) all return exactly **10,000,000 rows** on byte-identical files.
- FX rule: Σ predicted = Σ observed = **12,045,967**, **0 exceptions** on 9,232,796 continuous-path records. Home-currency map 228 rows including NA→NAD (n = 2,677). Alphabetical NR tie-break → AUD; the EUR alternative would change 3 rows.
- Hidden-hop identity: on all **767,204** gapped paths (7.7%), the number of `…` markers equals the hidden-hop count, **0 exceptions**.
- Endpoint mismatch affects **4.99%** of rows; **95.17%** of mismatches cross countries.
- Validation v12: **62 checks, 59 PASS, 3 method-level z differences (≤ 0.03), 0 NOT VERIFIED**.

**Why it matters.** It is the reason a judge should believe the other six insights. It is also the governance story: no Excel round-trips, `keep_default_na=False`, medians and log axes.

**Show it like this.** Validation scorecard + rule-closure strips + hash. Deck D01, D04, D07; dashboard page A.

**Never say.** That the 3 non-passes are data errors — they are tie-handling method differences, disclosed.

**Files.** `02/MANIFEST.md`, `02/audit/evidence/R11_fx_rule_exceptions.csv`, `R4_dots_vs_extra_gapped.csv`, `R19_*`; `04/validation_evidence/V_match_matrix.csv`, `V_validation_summary.json`.

---

### 5.1 One-line versions for cards and titles

1. **I1** — 88% of the top-100 amounts are labelled anomalies, and 1,118 fat-finger rows carry 18% of all value.
2. **I2** — CEO fraud is the only label that is genuinely large-amount: 5.6250× baseline, CI above 1×.
3. **I3** — Romance fraud is small-amount ($109.45 median) and *below* average frequency — value filters cannot see it.
4. **I4** — 1.29 M distinct pairs and 93.3% repeat rows: monitor relationships, not nodes.
5. **I5** — labels are practically unrelated to transaction type (V = 0.0032); no type filter finds fraud.
6. **I6** — median duration rises 140 → 505 s across 1–4 hops; the 3-hop band is a rare but real watchlist signal.
7. **I7** — 10 M rows, five readers, a closed FX rule and 59/62 validation checks: the numbers survive re-checking.

---

## 6. Findings register

### 6.1 Validated findings N01–N07

| ID | Finding | Headline number | Status | Where |
|---|---|---|---|---|
| **N01** | Labels × transaction type | V = 0.0032 (χ² = 86.0) | `PARTIALLY VERIFIED` — corrected wording | §4.1, D05/D13, page C |
| **N02** | Extreme-tail concentration | 88% top-100 labelled; 54.18% at ≥ $100 M; 18.0% of value in 1,118 FF rows | `VERIFIED` | §4.2, D09, page D |
| **N03** | Romance small-amount | $109.45 = 0.0299× [97.02, 127.01], n = 2,476 | `PARTIALLY VERIFIED` — corrected wording | §4.3, D10, page C |
| **N04** | CEO large-amount | $20,602.13 = 5.6250× [14,529, 29,018], n = 945 | `VERIFIED` | §4.4, D10, page C |
| **N05** | Hidden-hop duration + 3-hop signal | 140→505 s; 0.215% vs 0.071%; z = 3.53 | `PARTIALLY VERIFIED` — corrected wording | §4.5, D08, page E |
| **N06** | Calendar patterns | weekend 0.0744% vs weekday 0.0695%, p = 0.067 | `VERIFIED` (difference not significant) | §4.6, D11, page B |
| **N07** | Network structure | HHI 0.0020/0.0027; 1,293,631 pairs; 93.3% repeat | `VERIFIED` | §4.7, D12, page E |

### 6.2 Audit findings F01–F09 (all `AUDIT-VERIFIED`)

| ID | Finding | Headline number | Used on |
|---|---|---|---|
| **F01** | Classification is structural | Direct 63.2% / Indirect 32.6% / Covered 4.2%; type × participants V = 0.7071 | D05, page C context |
| **F02** | Hidden-hop identity | 767,204 gapped paths, 0 exceptions | D06, page E |
| **F03** | Duration anchors | median 56 s; 2 s – 21,649 s | D03, D08 |
| **F04** | FX rule closes exactly | Σ = 12,045,967, 0 exceptions | D07, page A |
| **F05** | `keep_default_na=False` hazard | Namibia "NA" → 2,677 rows | D07 |
| **F06** | Endpoint mismatch KPI | 4.99% of rows; 95.17% cross-country | D06 |
| **F07** | Analysis window | 93 days, 2023-04-30 → 2023-07-31; April = 1 day | D03, D11 |
| **F08** | Fat-finger value concentration | 1,118 rows ≥ $100 k = 18.0% of value | D09, page D |
| **F09** | IBAN-prefix broad vs strict | diagnostic only | backup |

### 6.3 N08–N10: what is actually established

The v12 report left N08–N10 `AWAITING VALIDATION`. On 2026-11-18 Yee Syuen reported a follow-up R rerun. **The report exists, but its script and output are not yet committed**, so the repository cannot independently check it.

| ID | v12 status | Follow-up (reported) | Repository handling |
|---|---|---|---|
| **N08** | Awaiting | Beneficiary account count **2,590,277** vs reference **2,590,877** — a difference of **600**; partially verified | `REPORTED — artifact pending`. Do not call PASS, do not pick one count. Disclose the discrepancy on D04/D16 if N08 is mentioned |
| **N09** | Awaiting | PASS in the follow-up R rerun | `REPORTED — artifact pending`. May be described as "reproduced in the follow-up R run" only after attribution and artifact |
| **N10** | Awaiting | PASS in the follow-up R rerun | Same as N09 |

**To upgrade any of these to `VERIFIED`**, commit under `01/followup_2026-11-18/` (requirements: `01/followup_2026-11-18/README.md`):

1. the R script (or notebook) that produces the result;
2. the output CSV/JSON with the denominator visible;
3. a 10–20 line report stating method, seed, and the 600-count explanation.

Until then, the follow-up may be mentioned **as a reported follow-up**, never as a repository-verified result.

### 6.4 The 494 Romance-related pairs

Yee Syuen's follow-up also reports **494 pairs involving at least one Romance-labelled transaction**. That is not the same as 494 Romance-only pairs.

Rules:

- Do not write "494 Romance-only pairs" unless exclusivity is proven.
- Always state the denominator (494 out of 1,293,631 pairs).
- Keep it as supporting detail on D12, not a headline insight.
- Status: `REPORTED — artifact pending`.

---

## 7. Cheryl — Power BI dashboard playbook

### 7.1 What you own

- The PBIX model, five pages, all measures, all text on visuals, tooltips, footer.
- Number fidelity: every figure on a visual must match the CSV it came from **and** the validation report.
- The wording guards (§4.3) inside the report — not just on slides.
- Exporting stable visuals for D05–D12.

You do **not** own the narrative arc, the prioritisation, or the decision to add a finding.

### 7.2 Build it in eight steps

1. **Get the files.** `git pull`, then open `03/evidence/`. Confirm all 12 feed CSVs are present. Do **not** look for the raw 4.6 GB CSV — you do not need it.
2. **Create the report.** Power BI Desktop → new file → `Get Data` → **Text/CSV**. Set locale `en-US`; do not use the Excel connector, do not paste from Excel.
3. **Load only the 12 feeds.** Rename each query exactly as the table name in §7.3. Verify row counts after load: `top100` = 100, `daily_volume` = 93, `hour_dow` = 24 rows (wide).
4. **Set data types.** Amounts = Decimal number; rates = Decimal (they are fractions, format as %); `n`, `labelled`, counts = Whole number; dates = Date.
5. **Add denominators.** Every rate visual shows `n` and the numerator; compute `rate = DIVIDE(labelled, n)`. If a table lacks `n`, stop and ask — do not invent a denominator.
6. **Build pages A → E in order** (§7.3). One insight per page; status chip in the page header.
7. **Apply wording and formatting.** Chips, corrected wording, log axes, thousands separators, seconds labelled `s`, synthetic-data footer, MANIFEST hash.
8. **QA against §7.5, export, commit.** Save as `06/dashboard/UMDAC_Dashboard_v1.pbix`. If over 25 MB, do not commit it — shared-drive link + PDF + screenshots.

### 7.3 Page specification (A–E)

Full specification: `05/06_POWER_BI_INSIGHT_HANDOVER.md`.

| Page | Purpose | Visuals | Feed CSV → table | Deck pages |
|---|---|---|---|---|
| **A · Overview & credibility** | Trust in one glance | 4 KPI cards with CIs; text cards (10 M rows, 5 readers, 59/62); FX closure card | `D5_wilson_intervals.csv` → `rate_cis` | D03–D04, D13 |
| **B · Volume & calendar** | Capacity baseline — **not** a risk page | Daily volume + rate line; hour × day heatmap; weekend strip | `D2_daily_series.csv` → `daily_volume`; `D2_hour_dow_wide.csv` → `hour_dow` | D11 |
| **C · Anomaly lenses** | Why one filter cannot work | Type × anomaly matrix; amount-profile table; median-ratio bars (log x) | `D1_type_anomaly_contingency.csv` → `type_anomaly`; `D1_anomaly_amount_profile.csv` → `anomaly_profile`; `D1_anomaly_mw_effect.csv` → `anomaly_effect` | D05, D10 |
| **D · Value & tail** | The headline page | Top-100 table with drill; log-y amount histogram; threshold enrichment; currency table | `D4_top100_amounts.csv` → `top100`; `D4_log_amount_histogram.csv` → `amount_hist`; `D4_currency_profile.csv` → `currency_profile`; optional `04/validation_evidence/V_N02_labeled_share_by_threshold.csv` | D09 |
| **E · Network & routing** | Relationships and complexity | Top-20 pairs barh; concentration grouped bar; gap/hop combo (bars + rate line, CI whiskers) | `D3_pairs_top20_count.csv` → `top_pairs`; `D3_bic_concentration_summary.csv` → `bic_conc`; `D1_gap_extra_profile.csv` → `gap_profile`; optional `04/validation_evidence/V_N05_hop3_vs_rest.csv` | D06, D08, D12 |

### 7.4 Measures and formatting

```DAX
Labelled rate = DIVIDE ( SUM ( feed[labelled] ), SUM ( feed[n] ) )
-- always display n in the tooltip; never show a rate without its denominator

Amount x baseline = DIVIDE ( [Median amount], 3661.90 )   -- baseline is a constant, not a measure
```

- **Log axes** for every amount visual. Amounts span $0.01 → $15.66 B.
- **Percentages** 3–4 decimals for rates (`0.070%`), 1–2 for shares (`93.3%`).
- **Currency** `$#,##0`. Durations in seconds, suffix `s`.
- **Colour** encodes one thing only. Valid/partial/pending is a **text chip**, not a colour scale.
- **Tooltips** carry `n`, denominator, CI, and status chip.

### 7.5 QA checklist before you publish

- [ ] All 12 tables loaded, row counts verified, no query errors.
- [ ] Every rate visual shows `n` and the denominator.
- [ ] Every amount visual uses a log axis.
- [ ] Page A weekend card shows `not significant (z = 1.84, p = 0.067)` **inside the same visual**.
- [ ] Page C matrix subtitle says "practically negligible association (V = 0.0032)" — not "independent".
- [ ] Page C Romance row says "small-amount"; the string "high-frequency" does not exist anywhere in the report.
- [ ] Page D carries the scope guard: at ≥ $1 M only 0.73% labelled; the $1,395,062,089.32 boundary row is disclosed.
- [ ] Page E gap chart shows hops 4–6 as "not estimable (n = 331)" — not 0%.
- [ ] Page E subtitle says "association", never "driver".
- [ ] No N08–N10 card without `REPORTED — artifact pending`.
- [ ] Footer: synthetic-data line + MANIFEST hash `86762A76…D8363`.
- [ ] Pages A / D / E match deck pages D04 / D09 / D08–D12.

### 7.6 When a visual needs a number that is not in a feed

Do not compute it and do not read a value off a screenshot. Do one of these:

1. Check `03/evidence/` again — `COVERAGE_MATRIX.csv` says which areas have evidence.
2. Check `04/validation_evidence/` — CIs, tie diagnostics, threshold tables.
3. Ask Yee Syuen whether a validated number exists.
4. If it genuinely does not exist, it is a **new finding**: it needs validation, and it ships as `DESCRIPTIVE — awaiting validation` or not at all.

---

## 8. Deck playbook — joint build

### 8.1 What "joint" means

Zhang Ze and Yee Syuen jointly own the 19-page deck. Each page has **one lead** and **one reviewer** (table in §8.4 and `04/SLIDE_MAP_19_to_17.md`). Cheryl supplies dashboard visuals for D05–D12 and checks page/deck consistency. No page is written by two people at once, and no page ships without its reviewer.

Cheryl's part is bounded: **charts only**. She does not rewrite narrative or re-interpret findings.

### 8.2 The one structural rule

> Build in **D-order** from `04/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx`; take evidence and wording from the **S-pages** in `05/05_SLIDE_CONTENT_HANDOVER.md`. Never put an S-number on a slide.

Why: the 19-page workbook is the current, official-length structure (10–20 allowed). The 17-page S-outline is a content library created earlier; its numbering is obsolete but its evidence notes and caveats remain the best material we have.

### 8.3 Build it in eight steps

1. **Read three documents, in this order:** the 19-page workbook (structure + copy), `04/SLIDE_MAP_19_to_17.md` (which S-page feeds which D-page), `04/VALIDATION_REPORT_N01_N07.md` (numbers).
2. **Create the deck skeleton:** 19 pages, titles exactly as D01–D19.
3. **Add the status chip placeholder** to every page header, and a source line to every footer (`file · chip`).
4. **Fill in narrative order:** credibility (D01–D04) → feature groups (D05–D12) → synthesis (D13–D15) → limits (D16) → references (D17–D18) → close (D19).
5. **Paste numbers, do not retype them.** Check the digits against §5 of this README after pasting.
6. **Attach charts.** Prefer `06/dashboard/charts/` (A1–E3, built from feeds), then `03/charts/` (fig13–fig19) and Cheryl's dashboard exports. If you build a chart, follow the axis rules and label the synthetic dataset.
7. **Write speaker notes in the deck**, one paragraph per page: claim first, caveat last.
8. **Pre-flight (§8.7), export PDF, commit** to `06/deck/`.

### 8.4 Page-by-page sheet

| D# | Page | Lead | Key numbers | Chip | Guard |
|---:|---|---|---|---|---|
| **D01** | From 10 M transactions to a reconstructed rule system | Zhang Ze | 10 M rows; hash `86762A76…` | framing | no KPIs on cover |
| **D02** | The challenge: how features depend on one another | Zhang Ze | no dataset statistics | `CONTEXT` | external figures separated |
| **D03** | A 10 M-row synthetic population, reproducible pipeline | Zhang Ze | 93 days; 21 fields; 7-stage pipeline | `AUDIT-VERIFIED` | April = 1 day; UTC |
| **D04** | The strongest claims are reproducible — caveats disclosed | Zhang Ze | 5 readers; 59/62; FX 12,045,967; dots 767,204 | `VERIFIED` | 3 z-diffs method-level; NR tie disclosed |
| **D05** | Transaction type = structure, not anomaly risk | Yee Syuen | 63.2 / 32.6 / 4.2%; V = 0.7071 vs 0.0032 | `AUDIT-VERIFIED` + `PARTIAL` | "practically negligible association" |
| **D06** | Visible and hidden route segments | Yee Syuen | 767,204 gapped (7.672%); 4.99% mismatch | `AUDIT-VERIFIED` | 321,148 no-visible-pair figure needs audit check |
| **D07** | Currency conversion rule on continuous paths | Yee Syuen | 9,232,796 records; Σ = 12,045,967; 155 currencies | `AUDIT-VERIFIED` | NR tie; hidden-path limit |
| **D08** | Duration rises with complexity — association only | Yee Syuen | 140→505.5 s; 0.215% vs 0.071%; z = 3.53 | `PARTIAL` + `AUDIT-VERIFIED` | hops 4–6 not estimable |
| **D09** | Extreme-value tail holds anomalies and value | Zhang Ze | 88% [80.2–93.0]; 54.18%; 18.0% | `VERIFIED` + `AUDIT-VERIFIED` | tail-only; 12 unlabelled |
| **D10** | Anomaly amount profiles; type is not a shortcut | Zhang Ze | 71.05× / 5.6250× / 0.0299×; 7,006 labelled | `VERIFIED` + `PARTIAL` | never "high-frequency"; unlabelled ≠ normal |
| **D11** | Calendar = volume, not weekend risk | Yee Syuen | 0.0744% vs 0.0695%; p = 0.067 | `VERIFIED` | "not statistically significant" |
| **D12** | A web of reused pairs, not a hub | Yee Syuen | HHI 0.0020/0.0027; 93.3%; 1,293,631 pairs | `VERIFIED` | reuse ≠ suspicion; 494 pairs pending |
| **D13** | Seven insights combine into one monitoring logic | Zhang Ze | five themes; no new numbers | mixed | reuse only D05–D12 figures |
| **D14** | Two-lane monitoring model | Zhang Ze | 162/299 ≥ $100 M; ~3.2 rows/day | `VERIFIED` | proposal, not production policy |
| **D15** | Practical controls without overstating proof | Zhang Ze | no new numbers | mixed | controls are proposals |
| **D16** | What the dataset can and cannot establish | Yee Syuen | 0.070% labelled; 99.93% unlabelled | status board | N08 600-count discrepancy if mentioned |
| **D17** | References 1/2 — fraud, consumer protection, operational risk | Zhang Ze | SRC-01/03/05/07 | `CONTEXT` | exact APA from register |
| **D18** | References 2/2 — cross-border payments, correspondent banking | Zhang Ze | SRC-08/09/10/11 | `CONTEXT` | SRC-10 date caveat |
| **D19** | A defensible rule chain creates a useful risk lens | Joint | no new numbers | — | closing statement, no KPI dump |

### 8.5 The three pages that must land

1. **D04 — methodology and validation.** 65% of the slide score is methodology. This page carries the five readers, the rule closures, the 59/62 and the disclosed caveats.
2. **D09 — I1.** 88% of top-100 amounts labelled; 1,118 rows carry 18% of value.
3. **D16 — limitations.** The honesty page. Judges reward teams that say what they cannot prove.

D05–D08 and D10–D12 are breadth; they must exist and be accurate, but they should not consume the time budget.

### 8.6 Cut paths

| Target | How | Still compliant |
|---|---|---|
| **17 pages** | Merge D14 + D15; merge D17 + D18 | Yes |
| **15 pages** | The 17-page cut, plus merge D13 into D19 | Yes |
| **12 pages** | Also fold D02 into D01 and merge D06 + D07 — check the one-slide-per-feature-group rule before submitting | Yes, with care |

Never cut D04, D09 or D16.

### 8.7 Pre-flight checklist

- [ ] 19 pages (or the approved cut), titles per D01–D19.
- [ ] Every number has a status chip and a source line in the footer.
- [ ] Every effect size quoted with its interval.
- [ ] Grep for `high-frequency`, `independent of transaction type`, `driver`, `weekend risk`, `dominant hub` — zero hits.
- [ ] External citations are SRC-IDs only; zero `UNV-` citations.
- [ ] Real-world figures never share an axis with dataset figures.
- [ ] N08–N10, if mentioned, carry `REPORTED — artifact pending`.
- [ ] Synthetic-data line on D03 and D16, and in the footer.
- [ ] April = 1 day noted; day boundaries stated as UTC.
- [ ] Dashboard and deck agree on I1, I2, I3, I4, I6.
- [ ] The cut (if used) has been re-checked against the one-slide-per-feature-group rule.

---

## 9. Shared Git workflow

### 9.1 Branches

| Work | Branch |
|---|---|
| Dashboard | `feat/dashboard-<topic>` |
| Deck | `deck/d<number>-<topic>` |
| Validation | `validation/v13-<topic>` |
| Docs / repo | `docs/<topic>` |

Never commit directly to `main` for anything that changes a number or a deliverable. Small typo fixes may go straight to `main`.

### 9.2 Commits

Format: `[area] short imperative description`

```
[dashboard] add threshold enrichment page D
[deck] populate D09 with top-100 table and Wilson CI
[validation] add follow-up N08-N10 script and outputs
[docs] correct teammate name in handover
[repo] add 19-page workbook and D-S slide map
```

One logical change per commit. If you changed a number, say which number and why in the body.

### 9.3 Daily commands

```powershell
git pull --rebase
git switch -c feat/dashboard-tail-page
# ... work ...
git add 06/dashboard/UMDAC_Dashboard_v1.pbix
git commit -m "[dashboard] add threshold enrichment page D"
git push -u origin feat/dashboard-tail-page
```

Then open a Pull Request. Ask for review in the PR description: `@zhangze1007 numbers`, `@cheryl consistency`. Squash-merge when approved.

**Never** force-push `main`. **Never** rewrite history that has already been pushed.

### 9.4 If a number looks wrong

1. **Stop.** Do not "fix" it locally.
2. Find it in `04/VALIDATION_REPORT_N01_N07.md`. If it differs, `04/` is right.
3. If `04/` itself looks wrong, open an issue with the number, the file and row, the computation, and the expected value.
4. Zhang Ze resolves it against the evidence CSVs and updates the documents in one commit — then tells both Cheryl and Yee Syuen, because two artifacts will need the same edit.

A silent local correction is the single most damaging thing that can happen to this repository.

### 9.5 Issues

Use GitHub Issues for anything that needs a decision or has an owner:

- Title: `[dashboard] page E hops 4-6 label clipped`
- Body: expected, actual, file/page, screenshot.
- Label: `dashboard`, `deck`, `validation`, `blocked`.

---

## 10. Quality gates and definition of done

### 10.1 Five gates

| Gate | Question | Evidence |
|---|---|---|
| **G1 Numbers** | Does every displayed number match `04/` (or `03/` where `04/` is silent)? | side-by-side check against §5 |
| **G2 Wording** | Are the five mandatory wordings used, and the banned phrases absent? | grep output pasted in the PR |
| **G3 Visual** | Log axes, denominators, CIs, synthetic footer, status chips | screenshots |
| **G4 Consistency** | Do dashboard pages A/D/E and deck pages D04/D09/D08+D12 agree? | one shared screenshot set |
| **G5 Reproducibility** | Can another teammate open the file and see the same numbers? | repo-relative paths; no raw CSV dependency |

### 10.2 Definition of done — dashboard

- Five pages A–E, each with a status chip and a one-sentence claim.
- 12 feeds loaded, table names exact, row counts verified.
- Every rate has `n`; every amount axis is log.
- Zero banned phrases in any text box, title, tooltip, or alt text.
- PBIX (or link + PDF) in `06/dashboard/`, PR approved.

### 10.3 Definition of done — deck

- 19 pages (or the approved cut), titles per D01–D19.
- Every number chipped and sourced in the footer.
- Speaker notes for all pages.
- Run-through timed; cut path chosen and documented.
- PDF exported to `06/deck/`, PR approved.
- Final read by Cheryl for dashboard/deck consistency.

---

## 11. Glossary

| Term | Plain meaning |
|---|---|
| **Anomaly label** | One of six fraud/error types attached to 7,006 rows; 99.93% of rows are unlabelled |
| **Baseline median** | $3,661.90 — median amount across all 10 M rows; the reference for every "× baseline" ratio |
| **BIC8** | First 8 characters of a SWIFT/BIC code; the node identifier used in the routing path |
| **Bootstrap CI** | Interval built by resampling; used for medians (CEO, FatFinger, Romance) |
| **Cramér's V** | Effect size for two categorical variables, 0 = no association, 1 = perfect. At n = 10 M, ignore p-values and read V |
| **Conversion count** | Number of currency conversions on a path |
| **Gapped path** | A path containing `…`, meaning hidden intermediate hops (767,204 rows) |
| **Gini** | Inequality measure across BIC volumes; 0.86/0.88 means volume is spread, not concentrated |
| **HHI** | Herfindahl–Hirschman index; ≈ 0.002 means no concentration, i.e. no dominant hub |
| **Hop** | One hidden intermediary inferred from a `…` marker; hops 1–4 are estimable, 4–6 are not |
| **Mann–Whitney / MW** | Rank test used for amount profiles; p-values are uninformative at this n — quote medians and CIs |
| **Ordering / beneficiary account** | Sender-side and receiver-side account identifiers |
| **Participant count** | Number of institutions on a path; Direct = 2, Indirect/Covered ≥ 3 |
| **Wilson interval** | Confidence interval for a proportion; used for rates (overall, weekend, top-100) |
| **`n`** | Denominator of a rate or the sample size of a group. If you cannot state `n`, you cannot show the rate |

---

## 12. FAQ and troubleshooting

**"Can I use the raw CSV to check something?"**
Yes for your own verification, if Zhang Ze gives it to you — but never commit it, never load it into Power BI, and never quote a number derived from it unless it is in `03/` or `04/`.

**"Which slide numbers do I use?"**
D01–D19. S01–S17 is the content library, not the deck. Mapping: `04/SLIDE_MAP_19_to_17.md`.

**"Why is the romance finding only PARTIALLY VERIFIED?"**
The amount profile is verified. The original interpretation ("high-frequency") is contradicted by the frequency probe (4.95 vs 25.57 rows per account). The number survives; the story does not. Use "small-amount".

**"Weekend anomaly rates are higher — can we show a weekend risk page?"**
No. The difference is 0.005 pp, z = 1.84, p = 0.067, and the CIs overlap. It is a volume/staffing observation.

**"Why can't I say 'driver'?"**
The analysis is observational. There is no causal identification. "Association" is the strongest defensible word.

**"N09/N10 passed in Yee Syuen's rerun — can I mark them VERIFIED?"**
Not yet. They are `REPORTED — artifact pending` until the script, output and short report are committed (§6.3). Do not edit the v12 report.

**"Where do I get a confidence interval?"**
`04/validation_evidence/V_N02N03N04_anomaly_median_mw.csv` (medians), `V_N02_*` (proportions), `D5_wilson_intervals.csv` (rates). If a CI does not exist, do not compute one on the fly — ask.

**"The PBIX is 60 MB. Can I commit it?"**
No. GitHub blocks files over 100 MB and warns above 50 MB. Put it on the shared drive, commit a PDF + screenshots + a link in `06/dashboard/README.md`.

**"Can I edit a file in `02/`, `03/`, or `04/`?"**
Only for typos or naming, never for numbers, and state it in the commit. The zips in `99_archives/` are immutable evidence of what was delivered.

**"I got a 404 cloning."**
Your GitHub account is not a collaborator yet, or you are signed into a different account.

**"Excel shows only 1,048,575 rows."**
That is the Excel row limit, not the dataset. The file has 10,000,000 rows and 83.8 M physical newlines.

**"Can I add a chart I built myself?"**
Yes, if it is built from a feed CSV or validation evidence, follows the axis/CI rules, and carries the right chip. Add it to `06/deck/charts/` or `06/dashboard/` and mention the source in the PR.

---

## 13. Project status board

| Item | Owner | Status | Notes |
|---|---|---|---|
| Insight layer I1–I7 | Zhang Ze | **Done** | `05/01`–`05/06`, matrix v2.0 |
| Validation N01–N07 (v12) | Zhang Ze / Yee Syuen | **Done** — 59/62 | 3 method-level z diffs disclosed |
| 19-page deck structure | Zhang Ze | **Done** — workbook in repo | `04/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` |
| D↔S slide map | Zhang Ze | **Done** | `04/SLIDE_MAP_19_to_17.md` |
| N08–N10 follow-up artifact | Yee Syuen | **Reported, not committed** | Script + output + short report needed |
| 494-pair definition | Yee Syuen | **Reported, not committed** | Definition and denominator needed |
| Power BI dashboard A–E | Cheryl | **Not started** | Spec ready in `05/06`; feeds ready |
| Deck pages D01–D19 | Zhang Ze + Yee Syuen | **Not started** | Workbook ready; mapping ready |
| Second validator re-run | Yee Syuen | **Not started** | `04/build/v12_validate.py` on a clean environment |
| Repository rename | Zhang Ze | **Done** | `isomorphx-labs` |

---

## 14. Change log

| Version | Date | Change |
|---|---|---|
| **v2.0** | 2026-11-18 | Merged the GPT/team status layer: Σ IsoMorphX name, two-PDF deliverables with judging weights, joint deck ownership with per-page leads, 19-page deck structure (D01–D19) with the 17-page outline demoted to a content library, D↔S map, N08–N10/494-pair `REPORTED — artifact pending` handling, version-reconciliation rules, `unlabelled ≠ normal`. |
| **v1.1** | 2026-11-18 | Rewrote README as a team handbook; corrected the slide owner name in `05/01`, `05/05`, `05/README` and the matrix. |
| **v1.0** | 2026-11-18 | Initial assembly: 214 files, 7 top-level folders, original zips archived, byte-identical staging. |

---

*Owner: Zhang Ze. If a rule here blocks you, raise an issue — do not route around it silently.*
