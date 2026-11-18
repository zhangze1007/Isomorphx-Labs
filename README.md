# UMDAC Datathon 2026 — Team Repository

**Private working repository** · Synthetic dataset · Last updated 2026-11-18 (v1.1)

This repository is the single place where the team keeps **every analysis artifact, every validated number, and every handover document** for the UMDAC Datathon 2026 preliminary round. It exists so that the dashboard and the slide deck are built from **the same numbers, the same wording, and the same evidence** — without anyone re-deriving a statistic from the raw file.

> **Read this first if you only have five minutes:** §1 (Start here) → §2 (Who owns what) → §4 (Evidence rules).
> **If you are building the dashboard:** go straight to §7.
> **If you are building the deck:** go straight to §8.

---

## Contents

1. [Start here](#1-start-here)
2. [Team and ownership](#2-team-and-ownership)
3. [Repository map](#3-repository-map)
4. [Evidence rules — non-negotiable](#4-evidence-rules--non-negotiable)
5. [The seven business insights (complete)](#5-the-seven-business-insights-complete)
6. [Findings register N01–N10 and F01–F09](#6-findings-register)
7. [Cheryl — Power BI dashboard playbook](#7-cheryl--power-bi-dashboard-playbook)
8. [Yee Syuen — slide deck playbook](#8-yee-syuen--slide-deck-playbook)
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
git clone https://github.com/zhangze1007/UMDAC_Datathon2026_Team_Repository.git
cd UMDAC_Datathon2026_Team_Repository
```

You need a GitHub account that has been added as a collaborator. Ask Zhang Ze if you get a 404 on clone.

### 1.2 The 60-second orientation

| You are | Read first | Then | Your data lives in |
|---|---|---|---|
| **Cheryl** — Power BI dashboard | `05/06_POWER_BI_INSIGHT_HANDOVER.md` | `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` → sheet `VISUALISATION_PLAN` | `03/evidence/` (12 feed CSVs) |
| **Yee Syuen** — slide deck + validation | `05/05_SLIDE_CONTENT_HANDOVER.md` | `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md` (S01–S17) | `04/validation_evidence/` + `02/audit/evidence/` |
| **Zhang Ze** — insight layer, QA, repo admin | `05/01_EXECUTIVE_SUMMARY.md` | `05/02_FINDING_BY_FINDING_ASSESSMENT.md` | all of the above |

### 1.3 What this repository is *not*

- It is **not** a copy of the raw dataset. The 4.6 GB source CSV is deliberately excluded (see §4.5).
- It is **not** a place to invent new numbers. Every statistic you show must already exist in this repo with a status chip.
- It is **not** a public repository. It is private; do not share the link outside the team.

### 1.4 Path shorthand used throughout

| Shorthand | Full path |
|---|---|
| `01/` | `01_teammate_analysis/` |
| `02/` | `02_audit_package/` |
| `03/` | `03_analysis_extension/` |
| `04/` | `04_validation_and_outline/` |
| `05/` | `05_business_insights/` |
| `06/` | `06_deliverables/` (your working outputs go here) |

> **Old paths:** the handover documents `05/05_…` and `05/06_…` were written before the repository existed and still contain absolute Windows paths such as `C:\Users\fucha\Downloads\…`. **Translate them** using this table. In the repository, the same files are `03/evidence/…` and `04/validation_evidence/…`.

---

## 2. Team and ownership

### 2.1 Who owns what

| Person | Owns | Deliverable | Review by |
|---|---|---|---|
| **Cheryl** | Power BI dashboard: data model, all five pages, measures, formatting, wording on visuals | `06/dashboard/` — PBIX file or share link + exported PDF | Zhang Ze (numbers), Yee Syuen (story consistency) |
| **Yee Syuen** | Slide deck: S01–S17 + B1–B5 content, charts, speaker notes; plus the validation backlog (N08–N10) | `06/deck/` — PPTX/PDF + chart exports | Zhang Ze (numbers), Cheryl (dashboard alignment) |
| **Zhang Ze** | Insight layer (I1–I7), prioritisation matrix, real-world source register, repo administration, final QA | `05/` | whole team |

### 2.2 Division of labour, stated plainly

**Cheryl — dashboard (Power BI).**
You own the **interactive artifact**: the five pages A–E, the measures, the tooltips, the wording guards, the synthetic-data footer. You consume numbers; you do not re-derive them. If a visual needs a figure that is not in one of the 12 feed CSVs, that is a conversation, not an improvisation (§7.6).

**Yee Syuen — deck (slides) and validation.**
You own the **narrative artifact**: the 17-slide structure that already exists in `04/`, populated with the content and wording from `05/05_SLIDE_CONTENT_HANDOVER.md`. You also own the **evidence side**: the numbers must match `04/VALIDATION_REPORT_N01_N07.md`, and the open validation items (N08–N10) are yours to close in a v13 pass.

**Shared, and deliberately shared:**
- Slides S08, S10, S11 and S13 use the same visuals as dashboard pages C, D and E. Cheryl exports the visual; Yee Syuen places it. **Do not build the same chart twice with different numbers.**
- Any change to a headline number must be agreed by all three before it is committed (§9.4).

### 2.3 Who decides what

| Question | Decision rule |
|---|---|
| "Which number is correct?" | `04/` validation wins over `03/`, `03/` wins over `01/`, narratives never win (§4.4) |
| "How should this be worded?" | `05/05_SLIDE_CONTENT_HANDOVER.md` §0 and §4.3 of this README |
| "Which chart type / colour / layout?" | `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` → `VISUALISATION_PLAN` |
| "Can we add a new finding?" | Only with a validation pass; until then it carries `DESCRIPTIVE — awaiting validation` |
| "Can we change a delivered package?" | The zips in `99_archives/` are immutable. Working copies in `02/`–`05/` may be corrected only for **naming/typos**, never for numbers, and the change must be stated in the commit message |

---

## 3. Repository map

### 3.1 Top level

```
00_official_brief/           Official competition documents (5 PDFs): handbook, judging criteria,
                             rules, submission format, case study. Read these before arguing about scope.
01_teammate_analysis/        Yee Syuen's R/data.table analysis track: handover_package (34 files),
                             earliest a_DATATHON pass, transaction-classification docx, column map.
02_audit_package/            Audit package: revised rule-reconstruction dossier, CHANGELOG, MANIFEST,
                             27 evidence CSVs, 7 SQL files, 12 charts, build scripts.
03_analysis_extension/       Analysis extension v11: FINDINGS_SUMMARY.xlsx (19 findings), D1–D5
                             evidence CSVs (including the 12 PBI feed files), fig13–fig19.
04_validation_and_outline/   Validation v12 (59/62 PASS) + 17-slide outline + validation_evidence.
05_business_insights/        The insight layer: executive summary, per-finding assessment, real-world
                             research, prioritisation matrix, slide handover, Power BI handover.
06_deliverables/             Where your work goes: dashboard/ and deck/.
99_archives/                 Byte-identical original zips of every package (historical record).
```

### 3.2 Directory-by-directory: what you will actually open

| Path | File | Use it for |
|---|---|---|
| `02/MANIFEST.md` | manifest | Hashes, file inventory, provenance |
| `02/UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx` | dossier | The full rule-reconstruction write-up (F01–F09) |
| `02/audit/evidence/` | 27 CSVs | Audit-grade evidence behind F-series numbers |
| `03/build/FINDINGS_SUMMARY.xlsx` | workbook | 19 findings + `PBI_FEED` sheet + `STATS_ANNEX` |
| `03/evidence/` | 12 feed CSVs + context | **Dashboard data source** (§7.3) |
| `03/charts/` | fig13–fig19 | Reference charts, reusable in the deck |
| `04/VALIDATION_REPORT_N01_N07.md` | report | **Authoritative numbers and corrected wording** |
| `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md` | outline | **Slide structure S01–S17 + B1–B5** |
| `04/validation_evidence/` | 19 CSVs | Re-computation evidence for N01–N07 |
| `05/01_EXECUTIVE_SUMMARY.md` | summary | I1–I7 in one page |
| `05/02_FINDING_BY_FINDING_ASSESSMENT.md` | assessment | Per-finding business analysis (N01–N10, F01–F09) |
| `05/03_REAL_WORLD_RESEARCH.md` | research | SRC-01…SRC-11 (the only citable external sources) |
| `05/04_BUSINESS_INSIGHT_MATRIX.xlsx` | matrix | Scores, prioritisation, **visualisation plan**, source register |
| `05/05_SLIDE_CONTENT_HANDOVER.md` | handover | Slide-by-slide content and wording |
| `05/06_POWER_BI_INSIGHT_HANDOVER.md` | handover | Dashboard sections A–E and build rules |
| `06/dashboard/` | your output | PBIX / PDF / screenshots |
| `06/deck/` | your output | PPTX / PDF / exported charts |

### 3.3 `06_deliverables/` naming convention

```
06/dashboard/  UMDAC_Dashboard_v1.pbix  ·  UMDAC_Dashboard_v1.pdf  ·  screenshots/A_overview.png
06/deck/       UMDAC_Deck_v1.pptx       ·  UMDAC_Deck_v1.pdf       ·  charts/S11_top100.png
```

Version with `v1`, `v2`, `v3`; never `final`, `final2`, `latest`. The commit history is the real version control.

---

## 4. Evidence rules — non-negotiable

These six rules exist because the strongest thing about this entry is not a finding — it is that **every number can be defended**. Breaking a rule costs more than any single chart gains.

### 4.1 The dataset is synthetic

The file is fictitious payment data generated for the competition. Every statistic describes **the generator's behaviour**, not the real SWIFT network. Every dashboard page and every slide deck carries this line:

> *All statistics describe the synthetic dataset (fictitious payment data) — not real SWIFT-network statistics.*

### 4.2 Every number carries a status chip

| Chip | Meaning | Applies to |
|---|---|---|
| `AUDIT-VERIFIED` | Reproduced inside the audit package QC (hashes, SQL, stale-string checks) | F01–F09 |
| `VERIFIED` | Independently recomputed in validation v12 (59/62 checks PASS) | N02, N04, N06, N07 |
| `PARTIALLY VERIFIED — corrected wording` | Number holds; the original interpretation does not | N01, N03, N05 |
| `DESCRIPTIVE — awaiting validation` | Not yet rechecked; descriptive use only | N08, N09, N10 |
| `CONTEXT (real world)` | External source, separated from dataset figures | SRC-01…SRC-11 |

### 4.3 Five mandatory wordings (and their banned alternatives)

| Finding | Say this | Never say this | Why |
|---|---|---|---|
| **N01** | "practically negligible association" (V = 0.0032) | "independent of transaction type" | χ² is significant at n = 10M; V is the honest measure |
| **N03** | "small-amount" | "high-frequency" | Romance accounts average **4.95** rows vs **25.57** baseline — below average |
| **N05** | "association, not a driver"; hops 4–6 "not estimable" | "duration driver"; "0% at 4–6 hops" | 331 rows, 0 labelled — nothing to estimate |
| **N06** | "not significant (z = 1.84, p = 0.067)" | "weekend risk", "weekend uplift" | The difference is 0.005 pp and not significant |
| **N07** | "relationship reuse is the norm" | "dominant hub" | HHI ≈ 0.002; no concentration exists |

Grep your deck and your PBIX text for: `high-frequency`, `independent of transaction type`, `driver`, `weekend risk`, `dominant hub`. **Zero hits allowed.**

### 4.4 Number authority ladder

When two documents disagree, the higher line wins:

```
1. 04/VALIDATION_REPORT_N01_N07.md          (v12, authoritative)
2. 03/build/FINDINGS_SUMMARY.xlsx + 03/evidence/
3. 01/handover_package/                      (parallel R track — corroboration only)
4. any narrative document, slide, or chat message
```

**Baseline median is always $3,661.90.** Never quote the unrounded 3661.815.

### 4.5 Raw data is not in this repository

- The official source file is `swift_umdac_datathon_2026_fictitious_payment_data.csv` — 10,000,000 rows, 21 columns, **4.6 GB**.
- SHA-256: `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`
- It exceeds GitHub's 100 MB per-file limit and is excluded by `.gitignore`. Ask Zhang Ze for the file.
- `1,048,575` is the **Excel row cap**, not a property of the data. Never round-trip through Excel. The file also has 83.8 M physical newlines because of embedded line breaks inside quoted fields.

### 4.6 External citations

Only `SRC-01` … `SRC-11` from `05/03_REAL_WORLD_RESEARCH.md` may be cited. The five `UNV-1…UNV-5` candidates in that document are **unverified** and must never appear on a slide or dashboard. Cite by ID in a footnote, and keep real-world figures visually separate from dataset figures (never on the same axis).

### 4.7 Never commit

`*.rds` · `*.duckdb` · `*.RData` · raw or extracted source CSV · `~$*` Office lock files · anything over 100 MB. `.gitignore` already covers these; do not override it.

---

## 5. The seven business insights (complete)

This is the complete insight layer. Everything on the dashboard and the deck should trace back to one of these seven, or to a labelled context finding in §6. Full reasoning is in `05/02_FINDING_BY_FINDING_ASSESSMENT.md`; the one-page version is `05/01_EXECUTIVE_SUMMARY.md`.

| # | Insight | Status | Slide | Dashboard | Primary evidence |
|---|---|---|---|---|---|
| **I1** | The extreme tail is the anomaly population | `VERIFIED` | S11 | Page D | `04/validation_evidence/V_N02_*` |
| **I2** | CEO scam is the large-amount fraud | `VERIFIED` | S10 | Page C | `03/evidence/D1_anomaly_mw_effect.csv` |
| **I3** | Romance scam is small-amount — not high-frequency | `PARTIALLY VERIFIED` | S10 | Page C | `03/evidence/D1_anomaly_amount_profile.csv` |
| **I4** | A web of reused relationships, not a hub | `VERIFIED` | S13 | Page E | `03/evidence/D3_*` |
| **I5** | There is no type shortcut | `PARTIALLY VERIFIED` | S15 (also S05) | Page C | `03/evidence/D1_type_anomaly_contingency.csv` |
| **I6** | Complexity has a price: the duration ladder | `PARTIALLY VERIFIED` | S08 | Page E | `03/evidence/D1_gap_extra_profile.csv` |
| **I7** | The credibility frame: the rule chain closes | `AUDIT-VERIFIED` + `VERIFIED` | S01, S04, S06 | Page A | `02/audit/evidence/`, `04/validation_evidence/` |

---

### I1 · The extreme tail is the anomaly population

**Statement.** A ~0.011% sliver of rows moves 18% of all payment value, and the labelled anomalies sit exactly there.

**Numbers.**
- Top-100 amounts by value: **88 are labelled**, all fat-finger. Wilson CI **80.2%–93.0%**. **12 are unlabelled** — do not say "all".
- Rows ≥ $100 M: **162 of 299 labelled = 54.18%**.
- Threshold gradient: 0.16% labelled at ≥ $100 k → 0.73% at ≥ $1 M → 6.12% at ≥ $10 M → 54.18% at ≥ $100 M.
- Fat-finger rows ≥ $100 k: **1,118 rows** (0.011% of all rows) = **18.0% of total payment value**.
- Maximum genuine amount $1,395,062,089.32 sits on a band boundary and is unlabelled — disclose it.

**Why it matters.** Tail monitoring is the highest-yield, lowest-volume review surface in the dataset: roughly 3 rows per day above $100 M.

**Show it like this.** Threshold-enrichment curve (step line) + log-scale amount histogram with labelled overlay. Page D, slide S11.

**Never say.** "Large transactions are anomalies." At ≥ $1 M only 0.73% are labelled. Enrichment is demonstrated **only at the extreme tail**.

**Files.** `03/evidence/D4_top100_amounts.csv`, `D4_log_amount_histogram.csv`; `04/validation_evidence/V_N02_labeled_share_by_threshold.csv`, `V_N02_top100_composition.csv`, `V_N02_fatfinger_concentration.csv`; audit `FF_concentration_above_100k.csv`; figures fig16, fig06.

---

### I2 · CEO scam is the large-amount fraud

**Statement.** CEO fraud is the only labelled type systematically biased toward large amounts, so value screening works for this label.

**Numbers.** Median **$20,602.13 = 5.6250×** the $3,661.90 baseline. Bootstrap CI **[$14,529, $29,018]**, n = **945**.

**Why it matters.** It justifies a value-based alert lane for this label — and only this label.

**Show it like this.** Median-ratio bars on a log x-axis with CI whiskers, baseline dashed at 1×. Page C, slide S10.

**Never say.** "5.6×" on its own. Always quote the interval and n. Amount profile ≠ classification ability.

**Files.** `03/evidence/D1_anomaly_mw_effect.csv`; `04/validation_evidence/V_N02N03N04_anomaly_median_mw.csv`; figure fig15.

---

### I3 · Romance scam is small-amount — not high-frequency

**Statement.** Romance rows are strongly small-amount. The data does **not** support a frequency claim.

**Numbers.** Median **$109.45 = 0.0299×** baseline, CI **[$97.02, $127.01]**, n = **2,476**. Frequency probe: **4.95 rows per ordering account vs 25.57** for the baseline — below average; the busiest romance account has 8 rows against a dataset maximum of 75,803.

**Why it matters.** Value thresholds are blind to this type, and the tempting "many small transfers" story is contradicted by the account-level evidence. Frequency screening remains an **untested hypothesis**.

**Show it like this.** The same log-scale ratio chart as I2, with the Romance bar highlighted. Page C, slide S10.

**Never say.** "High-frequency", "many small transfers per victim", "structuring". The FTC comparison (SRC-05) is context only, visually separated.

**Files.** `03/evidence/D1_anomaly_amount_profile.csv`; `04/validation_evidence/V_N03_romance_frequency_probe.csv`, `V_N03_romance_top_accounts.csv`.

---

### I4 · A web of reused relationships, not a hub

**Statement.** There is no dominant node, but relationships repeat constantly — so monitor pairs, not nodes.

**Numbers.** HHI **0.0020 / 0.0027** across 8,392 / 8,266 BICs; Gini 0.8620 / 0.8815; top-1 share 1.54% / 1.69%; top-10 8.95% / 11.30%. **1,293,631 distinct pairs**; **93.3%** of rows belong to pairs that repeat (count ≥ 2); median ≈ **7 rows per pair**.

**Why it matters.** Pair-level watchlists are the natural monitoring unit; a "de-risk the big node" response has no target here (SRC-10).

**Show it like this.** Top-20 pairs bar (horizontal) + grouped concentration bars. Page E, slide S13.

**Never say.** "Dominant hub", "hub-and-spoke", or that repetition alone is suspicious — repetition is partly structural.

**Files.** `03/evidence/D3_pairs_top20_count.csv`, `D3_bic_concentration_summary.csv`; `04/validation_evidence/V_N07_pairs_recalc.csv`, `V_N07_bic_concentration_recalc.csv`; figures fig17, fig18.

---

### I5 · There is no type shortcut

**Statement.** Anomaly labels are practically unrelated to transaction type; filtering by type buys almost nothing. Classification, by contrast, is structural.

**Numbers.** Cramér's **V = 0.0032** for labels × type (χ² = 86.0, df = 2 — significant only because n = 10 M) versus **V = 0.7071** for type × participant count.

**Why it matters.** It kills the most intuitive dashboard idea ("filter by transaction type to find fraud") and redirects effort to amount profile, complexity, and relationships.

**Show it like this.** 100% stacked bar or matrix showing a near-equal labelled band across types, with the V values in the subtitle. Page C, slide S15 (structural half on S05).

**Never say.** "Independent" — say "practically negligible association". Do not describe V = 0.0032 as proof of no relationship.

**Files.** `03/evidence/D1_type_anomaly_contingency.csv`, `D1_type_participants_contingency.csv`; `04/validation_evidence/V_N01_effect_summary.csv`.

---

### I6 · Complexity has a price: the duration ladder

**Statement.** Median settlement time climbs monotonically with hidden hops, and the 3-hop band carries a rare but statistically real elevation in anomaly rate.

**Numbers.**
- Median duration by hop count: **140 / 293 / 455.5 / 505.5 s** for 1–4 hops.
- Hop-3 anomaly rate **0.215%** [0.113, 0.408] vs hop-1 **0.071%** [0.065, 0.078]; **z = 3.53, p = 0.0004**.
- Anchor numbers: median duration 56 s [55, 57]; minimum 2 s (2,098 rows); maximum 21,649 s.
- Hops 4–6: n = 331, **0 labelled → not estimable**.

**Why it matters.** Capacity planning should expect longer settlement on multi-hop chains; the 3-hop band is a watchlist candidate, not a rule.

**Show it like this.** Combo chart: bars = median duration by hop, line = labelled rate with CI whiskers. Page E, slide S08.

**Never say.** "Driver", "causes", "0%" for hops 4–6, or a risk claim from an absolute rate of 0.215% on 7.7% of rows.

**Files.** `03/evidence/D1_gap_extra_profile.csv`; `04/validation_evidence/V_N05_gap_hop_profile.csv`, `V_N05_hop3_vs_rest.csv`; figure fig19.

---

### I7 · The credibility frame: the rule chain closes

**Statement.** Every structural rule was reconstructed and re-checked; every number in the deck can be reproduced.

**Numbers.**
- **5 independent readers** (DuckDB, pandas, Polars, csv module, derived DB) all return exactly **10,000,000 rows** on byte-identical files.
- FX rule: Σ predicted = Σ observed = **12,045,967**, **0 exceptions**. Home-currency map 228 rows including NA→NAD (n = 2,677). Alphabetical NR tie-break → AUD; the EUR alternative would change 3 rows.
- Hidden-hop identity: on all **767,204** gapped paths (7.7%), the number of `…` markers equals the hidden-hop count, **0 exceptions**.
- Endpoint mismatch affects **4.99%** of rows; **95.17%** of mismatches cross countries.
- Validation v12: **62 checks, 59 PASS, 3 method-level z differences (≤ 0.03), 0 NOT VERIFIED**.

**Why it matters.** It is the reason a judge should believe the other six insights. It is also the governance story: no Excel round-trips, `keep_default_na=False`, medians and log axes.

**Show it like this.** Five-reader table + status board + hash. Page A, slides S01, S04, S06.

**Never say.** That the 3 non-passes are data errors — they are tie-handling method differences, disclosed.

**Files.** `02/MANIFEST.md`, `02/audit/evidence/R11_fx_rule_exceptions.csv`, `R4_dots_vs_extra_gapped.csv`, `R19_*`; `04/validation_evidence/V_match_matrix.csv`, `V_validation_summary.json`.

---

### 5.1 The one-line version of each insight

If you need a single sentence for a title or a KPI card:

1. **I1** — 88% of the top-100 amounts are labelled anomalies, and 1,118 fat-finger rows carry 18% of all value.
2. **I2** — CEO fraud is the only label that is genuinely large-amount: 5.6250× baseline, CI above 1×.
3. **I3** — Romance fraud is small-amount ($109.45 median) and *below* average frequency — value filters cannot see it.
4. **I4** — 1.29 M distinct pairs and 93.3% repeat rows: monitor relationships, not nodes.
5. **I5** — labels are practically unrelated to transaction type (V = 0.0032); there is no type filter that finds fraud.
6. **I6** — median duration rises 140 → 505 s across 1–4 hops; the 3-hop band is a rare but real watchlist signal.
7. **I7** — 10 M rows, five readers, a closed FX rule and 59/62 validation checks: the numbers survive re-checking.

---

## 6. Findings register

### 6.1 Validated findings N01–N07

| ID | Finding | Headline number | Status | Where |
|---|---|---|---|---|
| **N01** | Labels × transaction type | V = 0.0032 (χ² = 86.0) | `PARTIALLY VERIFIED` — corrected wording | §4.1, S15, page C |
| **N02** | Extreme-tail concentration | 88% top-100 labelled; 54.18% at ≥ $100 M; 18.0% of value in 1,118 FF rows | `VERIFIED` | §4.2, S11, page D |
| **N03** | Romance small-amount | $109.45 = 0.0299× [97.02, 127.01], n = 2,476 | `PARTIALLY VERIFIED` — corrected wording | §4.3, S10, page C |
| **N04** | CEO large-amount | $20,602.13 = 5.6250× [14,529, 29,018], n = 945 | `VERIFIED` | §4.4, S10, page C |
| **N05** | Hidden-hop duration + 3-hop signal | 140→505 s; 0.215% vs 0.071%; z = 3.53 | `PARTIALLY VERIFIED` — corrected wording | §4.5, S08, page E |
| **N06** | Calendar patterns | weekend 0.0744% vs weekday 0.0695%, p = 0.067 | `VERIFIED` (difference not significant) | §4.6, S12, page B |
| **N07** | Network structure | HHI 0.0020/0.0027; 1,293,631 pairs; 93.3% repeat | `VERIFIED` | §4.7, S13, page E |

### 6.2 Audit findings F01–F09 (all `AUDIT-VERIFIED`)

| ID | Finding | Headline number | Used on |
|---|---|---|---|
| **F01** | Classification is structural | Direct 63.2% / Indirect 32.6% / Covered 4.2%; type × participants V = 0.7071 | S05, page C context |
| **F02** | Hidden-hop identity | 767,204 gapped paths, 0 exceptions | S07, page E |
| **F03** | Duration anchors | median 56 s; 2 s – 21,649 s | S03, S08 |
| **F04** | FX rule closes exactly | Σ = 12,045,967, 0 exceptions | S06, page A |
| **F05** | `keep_default_na=False` hazard | Namibia "NA" → 2,677 rows | S06, §4.5 |
| **F06** | Endpoint mismatch KPI | 4.99% of rows; 95.17% cross-country | S07 |
| **F07** | Analysis window | 93 days, 2023-04-30 → 2023-07-31; April = 1 day | S03, S12 |
| **F08** | Fat-finger value concentration | 1,118 rows ≥ $100 k = 18.0% of value | S11, page D |
| **F09** | IBAN-prefix broad vs strict | diagnostic only | backup |

### 6.3 Not yet validated N08–N10

| ID | Claim | Status | Rule |
|---|---|---|---|
| **N08** | Account asymmetry: 391,132 ordering vs 2,590,877 beneficiary accounts (6.6×) | Counts recomputed and match; interpretation **not** validated | Optional S13 sub-point with `DESCRIPTIVE — awaiting validation`; keep the 6.6× narrative out of headlines |
| **N09** | Heavy tail moments: skew 1,108, kurtosis 1.45 M; p99 $1.22 M; p99.9 $8.10 M; max $15.66 B; round-1000 1.94% | Not re-validated | S14 may show the distribution as descriptive; **skew/kurtosis numbers stay off the slide** |
| **N10** | Conversion-level anomaly rates | Not re-validated | Descriptive only; do not rank channels |

> **The rule:** N08–N10 may appear **only** with the `DESCRIPTIVE — awaiting validation` chip. They may not carry a recommendation, a headline, or a colour that implies confidence.

---

## 7. Cheryl — Power BI dashboard playbook

### 7.1 What you own

- The PBIX model, five pages, all measures, all text on visuals, tooltips, footer.
- Number fidelity: every figure on a visual must match the CSV it came from **and** the validation report.
- The wording guards (§4.3) inside the report — not just on slides.
- Exporting stable visuals for Yee Syuen to drop into S10, S11, S13, S15, S16.

You do **not** own the narrative arc, the prioritisation, or the decision to add a finding.

### 7.2 Build it in eight steps

1. **Get the files.** `git pull`, then open `03/evidence/`. Confirm all 12 feed CSVs are present (table names in §7.3). Do **not** look for the raw 4.6 GB CSV — you do not need it.
2. **Create the report.** Power BI Desktop → new file → `Get Data` → **Text/CSV**. Set file origin and **locale `en-US`**; do not use the Excel connector, do not paste from Excel.
3. **Load only the 12 feeds.** Rename each query exactly as the table name in §7.3 (`daily_volume`, `hour_dow`, `type_anomaly`, …). Verify row counts after load: `top100` = 100, `daily_volume` = 93, `hour_dow` = 24 (wide), `rate_cis` = the CI rows.
4. **Set data types.** Amounts = Decimal number; rates = Decimal number (they are fractions, format as %); `n`, `labelled`, counts = Whole number; dates = Date. Check that no column silently became Text.
5. **Add the denominator columns.** For every rate visual, the feed already carries `n` and the numerator; compute `rate = DIVIDE(labelled, n)` and show `n` in the tooltip. If a table lacks `n`, stop and ask — do not invent a denominator.
6. **Build pages A → E in order** (§7.3). Keep one insight per page; put the status chip in the page header, not in a footnote.
7. **Apply the wording and formatting rules.** Chips, corrected wording, log axes, thousands separators, seconds labelled `s`, synthetic-data footer, MANIFEST hash.
8. **QA against §7.5, export, commit.** Save as `06/dashboard/UMDAC_Dashboard_v1.pbix`. If the file is over 25 MB, do not commit it — put it on the shared drive and commit a PDF + screenshots + the link in `06/dashboard/README.md`.

### 7.3 Page specification (A–E)

The full specification is `05/06_POWER_BI_INSIGHT_HANDOVER.md`. This is the build sheet.

| Page | Purpose | Visuals | Feed CSV → table |
|---|---|---|---|
| **A · Overview & credibility** | Trust in one glance | 4 KPI cards with CIs; text cards (10 M rows, 5 readers, 59/62); FX closure card | `D5_wilson_intervals.csv` → `rate_cis` |
| **B · Volume & calendar** | Capacity baseline — **not** a risk page | Daily volume + rate line; hour × day heatmap; weekend strip | `D2_daily_series.csv` → `daily_volume`; `D2_hour_dow_wide.csv` → `hour_dow` |
| **C · Anomaly lenses** | Why one filter cannot work | Type × anomaly matrix; amount-profile table; median-ratio bars (log x) | `D1_type_anomaly_contingency.csv` → `type_anomaly`; `D1_anomaly_amount_profile.csv` → `anomaly_profile`; `D1_anomaly_mw_effect.csv` → `anomaly_effect` |
| **D · Value & tail** | The headline page | Top-100 table with drill; log-y amount histogram; threshold enrichment (step); currency table | `D4_top100_amounts.csv` → `top100`; `D4_log_amount_histogram.csv` → `amount_hist`; `D4_currency_profile.csv` → `currency_profile`; optional `04/validation_evidence/V_N02_labeled_share_by_threshold.csv` |
| **E · Network & routing** | Relationships and complexity | Top-20 pairs barh; concentration grouped bar; gap/hop combo (bars + rate line, CI whiskers) | `D3_pairs_top20_count.csv` → `top_pairs`; `D3_bic_concentration_summary.csv` → `bic_conc`; `D1_gap_extra_profile.csv` → `gap_profile`; optional `04/validation_evidence/V_N05_hop3_vs_rest.csv` |

### 7.4 Measures and formatting that must be right

```DAX
Labelled rate = DIVIDE ( SUM ( feed[labelled] ), SUM ( feed[n] ) )
-- always display n in the tooltip; never show a rate without its denominator

Rate x baseline = DIVIDE ( [Median amount], 3661.90 )   -- baseline is a constant, not a measure
```

- **Log axes** for every amount visual (x for ratios, y for histograms). Amounts span $0.01 → $15.66 B; linear axes make the page unreadable.
- **Percentages** 3–4 decimals for rates (`0.070%`), 1–2 for shares (`93.3%`).
- **Currency** `$#,##0` with thousands separators. Durations in seconds, suffix `s`.
- **Colour** should encode one thing only. The valid/partial/awaiting distinction is a **text chip**, not a colour scale.
- **Tooltips** carry `n`, denominator, CI, and status chip. A judge hovering should get the full claim.

### 7.5 QA checklist before you publish

- [ ] All 12 tables loaded, row counts verified, no query folding errors.
- [ ] Every rate visual shows `n` and the denominator.
- [ ] Every amount visual uses a log axis.
- [ ] Page A weekend card shows `not significant (z = 1.84, p = 0.067)` **inside the same visual**.
- [ ] Page C matrix subtitle says "practically negligible association (V = 0.0032)" — not "independent".
- [ ] Page C Romance row says "small-amount" — the string "high-frequency" does not exist anywhere in the report.
- [ ] Page D carries the scope guard: at ≥ $1 M only 0.73% labelled; the $1,395,062,089.32 boundary row is disclosed.
- [ ] Page E gap chart shows hops 4–6 as "not estimable (n = 331)" — not 0%.
- [ ] Page E subtitle says "association", never "driver".
- [ ] No N08–N10 card without the `DESCRIPTIVE — awaiting validation` chip.
- [ ] Footer: synthetic-data line + MANIFEST hash `86762A76…D8363`.
- [ ] Cross-check pages A, D, E against slides S04, S11, S08/S13 — same numbers, same wording.

### 7.6 When a visual needs a number that is not in a feed

Do not compute it. Do not screenshot a chart from `02/charts/` and read a value off it. Do one of these:

1. Check `03/evidence/` again — most things exist there (`COVERAGE_MATRIX.csv` says which analysis areas have evidence).
2. Check `04/validation_evidence/` — CIs, tie diagnostics, threshold tables.
3. Ask Yee Syuen whether a validated number exists.
4. If it genuinely does not exist, it is a **new finding**. It needs a validation pass, and it ships with `DESCRIPTIVE — awaiting validation` or not at all.

---

## 8. Yee Syuen — slide deck playbook

### 8.1 What you own

- The 17-slide deck (S01–S17) plus backups B1–B5, built on the **existing** structure in `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md`.
- Slide content and wording, taken from `05/05_SLIDE_CONTENT_HANDOVER.md`.
- Charts and tables on slides, including the dashboard exports from Cheryl.
- Speaker notes and the timing cut (full ≈ 12 min, or the 10-slide cut).
- The validation backlog: N08–N10 (v13) and the pair-level romance frequency probe.

You do **not** need to invent a new structure. The outline is deliberately mirroring the official requirements; if the rubric forces a re-map, move content — do not rewrite it.

### 8.2 Build it in eight steps

1. **Read three documents, in this order:** `04/UMDAC_Datathon2026_Preliminary_Slide_Outline.md` (structure), `05/05_SLIDE_CONTENT_HANDOVER.md` (content + wording), `04/VALIDATION_REPORT_N01_N07.md` (numbers).
2. **Open the deck skeleton.** 17 slides + 5 backups, titles exactly as S01–S17. Add the status chip placeholder to every slide header.
3. **Fill slides in narrative order**, not in the order of the outline document: credibility (S01–S04) → structure (S05–S07) → behaviour (S08–S12) → network (S13–S14) → consolidation (S15) → operating model (S16) → limits (S17).
4. **Copy numbers from the handover, not from memory.** Every number in `05/05` is already validated; if you retype it, you will eventually mistype it. Paste, then check the digits against §5 of this README.
5. **Attach the evidence.** Each slide gets a footer line with the source file (e.g. `V_N05_hop3_vs_rest.csv · VERIFIED v12`). This is what wins Q&A.
6. **Build or reuse charts.** Prefer `03/charts/fig13–fig19` and Cheryl's dashboard exports. If you build a chart from a CSV, match the axis rules (§4.3, §7.4) and label the synthetic dataset.
7. **Write speaker notes** in the deck, not in a separate file: one paragraph per slide, opening with the claim and closing with the caveat.
8. **Run the pre-flight (§8.5), export PDF, commit** to `06/deck/`.

### 8.3 Slide-by-slide build sheet

| Slide | Title | Content source | Key numbers to show | Chip | Wording guard |
|---|---|---|---|---|---|
| **S01** | Title — From 10,000,000 Transactions to a Closed Rule Chain | `05/05` S01 | 10 M rows; hash `86762A76…` | framing | none |
| **S02** | Introduction & Business Context | `05/05` S02; SRC-08, SRC-11 | no dataset statistics | `CONTEXT` | external figures separated |
| **S03** | Dataset Overview & Methodology | `05/05` S03; `02/audit/evidence/R15_window_calendar.csv` | 93 days; median duration 56 s | `AUDIT-VERIFIED` | April = 1 day; UTC |
| **S04** | Data Reliability & Validation | `05/05` S04; `04/validation_evidence/V_match_matrix.csv` | 5 readers → 10,000,000; 59/62 PASS | `VERIFIED` | 3 z-diffs are method-level |
| **S05** | Transaction Classification | `05/05` S05; `D1_type_participants_contingency.csv` | 63.2 / 32.6 / 4.2%; V = 0.7071 | `AUDIT-VERIFIED` | classification ≠ risk |
| **S06** | Participant Structure & Currency Conversion | `05/05` S06; audit `R11_*` | Σ = 12,045,967; 0 exceptions | `AUDIT-VERIFIED` | EUR alternative = 3 rows |
| **S07** | Payment Routing & Hidden Intermediaries | `05/05` S07; audit `R4`, `R19` | 767,204 gapped paths; 4.99% mismatch | `AUDIT-VERIFIED` | 95.17% cross-country |
| **S08** | Duration & Operational Complexity | `05/05` S08; `D1_gap_extra_profile.csv` | 140→505 s; 0.215% vs 0.071%; z = 3.53 | `PARTIALLY VERIFIED` | "association"; hops 4–6 not estimable |
| **S09** | Anomaly Overview | `05/05` S09 | 7,006 labels = 0.070%; six types | `AUDIT-VERIFIED` | 99.93% unlabelled |
| **S10** | Anomaly Amount Profiles | `05/05` S10; `D1_anomaly_*` | 71.05× / 5.6250× / 0.0299× | `VERIFIED` + `PARTIALLY` | never "high-frequency" |
| **S11** | High-Value Transactions & Fat-Finger | `05/05` S11; `V_N02_*`, `D4_top100_amounts.csv` | 88% [80.2–93.0]; 54.18%; 18.0% | `VERIFIED` + `AUDIT-VERIFIED` | tail-only; 12 unlabelled |
| **S12** | Temporal Patterns | `05/05` S12; `V_N06_*` | 41,425 vs 134,569 rows/day; 0.0744 vs 0.0695% | `VERIFIED` | not significant (p = 0.067) |
| **S13** | Network Structure & Repeated Pairs | `05/05` S13; `V_N07_*` | HHI 0.0020/0.0027; 93.3%; 1,293,631 pairs | `VERIFIED` | reuse ≠ suspicion; no hub |
| **S14** | Currency & Amount Distribution | `05/05` S14; `D4_*` | 155 currencies; p50 $3,662; p99 $1.22 M | `DESCRIPTIVE` | skew/kurtosis off-slide |
| **S15** | Key Business Insights | `05/05` S15 | five cards, I1–I5 | mixed, per card | "practically negligible association" |
| **S16** | Risk Monitoring Implications | `05/05` S16 | four actions; ~3 rows/day above $100 M | mixed | all associational; no causal claims |
| **S17** | Conclusion & Limitations | `05/05` S17; `VALIDATION_REPORT` | 4 VERIFIED, 3 PARTIAL, 0 failed | status board | synthetic-data line |

Backups: **B1** statistics annex · **B2** top-100 table · **B3** validation matrix · **B4** reproducibility · **B5** coverage matrix.

### 8.4 The three slides that must land

If a judge remembers only three things, make it these:

1. **S11 — I1.** 88% of top-100 amounts are labelled; 1,118 rows carry 18% of value.
2. **S15 — the consolidation.** Five cards, five insight IDs, every chip visible.
3. **S16 — the operating model.** Two lanes: extreme-tail value watchlist + behavioural monitoring below the tail (amount profile, complexity, pairs).

Everything else is support. Do not let slides S05–S09 and S12–S14 consume the time budget.

### 8.5 Pre-flight checklist

- [ ] Every number has a status chip.
- [ ] Every effect size is quoted with its interval (CEO, FF, Romance, top-100, weekend rates).
- [ ] Grep for banned phrases: `high-frequency`, `independent of transaction type`, `driver`, `weekend risk`, `dominant hub`. **Zero hits.**
- [ ] External citations are SRC-IDs only; zero `UNV-` citations.
- [ ] Real-world figures never share an axis with dataset figures.
- [ ] N08–N10, if present, carry `DESCRIPTIVE — awaiting validation`.
- [ ] Synthetic-data line appears on S03 and S17 (and in the deck footer).
- [ ] April = 1 day noted wherever monthly views appear; day boundaries stated as UTC.
- [ ] Dashboard and deck give the same number for I1, I2, I3, I4, I6.
- [ ] A 10-slide cut exists and has been timed.

### 8.6 The 10-slide cut (if time is short)

`S01, S03, S04, S05, S07, S10, S11, S15, S16, S17` — merging S06 into S05, S08 into S07, S09 into S10, and S12–S14 into one patterns slide. Every feature group still appears once, with its business interpretation.

---

## 9. Shared Git workflow

### 9.1 Branches

| Work | Branch |
|---|---|
| Dashboard | `feat/dashboard-<topic>` |
| Deck | `deck/s<number>-<topic>` |
| Validation | `validation/v13-<topic>` |
| Docs / repo | `docs/<topic>` |

Never commit directly to `main` for anything that changes a number or a deliverable. Small typo fixes may go straight to `main`.

### 9.2 Commits

Format: `[area] short imperative description`

```
[dashboard] add threshold enrichment page D
[deck] populate S11 with top-100 table and Wilson CI
[validation] add v13 protocol for N08-N10
[docs] correct teammate name in handover
[repo] add deliverables folders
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

Then open a Pull Request on GitHub. Ask for review in the PR description: `@zhangze1007 numbers`, `@cheryl story`. Squash-merge when approved.

**Never** force-push `main`. **Never** rewrite history that has already been pushed.

### 9.4 If a number looks wrong

1. **Stop.** Do not "fix" it locally.
2. Find it in `04/VALIDATION_REPORT_N01_N07.md`. If it differs, `04/` is right.
3. If `04/` itself looks wrong, open an issue with: the number, the file and row, the computation you ran, and the expected value.
4. Zhang Ze resolves it against the evidence CSVs and updates the documents in one commit — then tells both Cheryl and Yee Syuen, because two artifacts will need the same edit.

A silent local correction is the single most damaging thing that can happen to this repository.

### 9.5 Issues

Use GitHub Issues for anything that needs a decision or has an owner:

- Title: `[dashboard] page E hops 4-6 label clipped`
- Body: what you expected, what happened, file/page, screenshot.
- Label: `dashboard`, `deck`, `validation`, `blocked`.

---

## 10. Quality gates and definition of done

### 10.1 Five gates

| Gate | Question | Evidence |
|---|---|---|
| **G1 Numbers** | Does every displayed number match `04/` (or `03/` where `04/` is silent)? | side-by-side check against §5 |
| **G2 Wording** | Are the five mandatory wordings used, and the banned phrases absent? | grep output pasted in the PR |
| **G3 Visual** | Log axes, denominators, CIs, synthetic footer, status chips | screenshots |
| **G4 Consistency** | Do dashboard pages A/D/E and slides S04/S11/S08/S13 agree? | one shared screenshot set |
| **G5 Reproducibility** | Can another teammate open the file and see the same numbers? | file paths are repo-relative; no raw CSV dependency |

### 10.2 Definition of done — dashboard

- Five pages A–E, each with a status chip and a one-sentence claim.
- 12 feeds loaded, table names exact, row counts verified.
- Every rate has `n`; every amount axis is log.
- Zero banned phrases in any text box, title, tooltip, or alt text.
- PBIX (or link + PDF) in `06/dashboard/`, PR approved.

### 10.3 Definition of done — deck

- 17 slides + 5 backups, titles per the outline.
- Every number chipped and sourced in the footer.
- Speaker notes written for all 17 slides.
- 12-minute run-through timed; 10-slide cut exists.
- PDF exported to `06/deck/`, PR approved.
- Final read by Cheryl for dashboard/deck consistency.

---

## 11. Glossary

| Term | Plain meaning |
|---|---|
| **Anomaly label** | One of six fraud/error types attached to 7,006 rows; 99.93% of rows are unlabelled |
| **Baseline median** | $3,661.90 — the median amount across all 10 M rows; the reference for every "× baseline" ratio |
| **BIC8** | First 8 characters of a SWIFT/BIC code; the node identifier used in the routing path |
| **Bootstrap CI** | Interval built by resampling; used for medians (CEO, FatFinger, Romance) |
| **Cramér's V** | Effect size for two categorical variables, 0 = no association, 1 = perfect. At n = 10 M, ignore p-values and read V |
| **Conversion count** | Number of currency conversions on a path |
| **Gapped path** | A path containing `…`, meaning hidden intermediate hops (767,204 rows) |
| **Gini** | Inequality measure across BIC volumes; 0.86/0.88 here means volume is spread, not concentrated |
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

**"Why is the romance finding only PARTIALLY VERIFIED?"**
The amount profile is verified. The *interpretation* in the original findings ("high-frequency") is contradicted by the frequency probe (4.95 vs 25.57 rows per account). The number survives; the story does not. Use "small-amount".

**"Weekend anomaly rates are higher — can we show a weekend risk page?"**
No. The difference is 0.005 pp, z = 1.84, p = 0.067, and the CIs overlap. It is a volume/staffing observation.

**"Why can't I say 'driver'?"**
The analysis is observational. There is no causal identification. "Association" is the strongest defensible word.

**"Where do I get a confidence interval?"**
`04/validation_evidence/V_N02N03N04_anomaly_median_mw.csv` (medians), `V_N02_*` (proportions), `D5_wilson_intervals.csv` (rates). If a CI does not exist, do not compute one on the fly — ask.

**"The PBIX is 60 MB. Can I commit it?"**
No. GitHub blocks files over 100 MB and warns above 50 MB. Put it on the shared drive, commit a PDF + screenshots + a link in `06/dashboard/README.md`.

**"Can I edit a file in `02/`, `03/`, or `04/`?"**
Only for typos or naming, never for numbers, and state it in the commit. The zips in `99_archives/` are immutable evidence of what was delivered.

**"Why are there two copies of the zips (`02/` and `99_archives/`)?"**
`02/` is the audit package as delivered — it embeds its own copies. `99_archives/` is the repository's archive of every package. Both are byte-identical; do not deduplicate them.

**"I got a 404 cloning."**
Your GitHub account is not a collaborator yet, or you are signed into a different account.

**"Excel shows only 1,048,575 rows."**
That is the Excel row limit, not the dataset. The file has 10,000,000 rows and 83.8 M physical newlines. Do not use Excel for anything except reading a small exported CSV.

**"Can I add a chart I built myself?"**
Yes, if it is built from a feed CSV or validation evidence, follows the axis/CI rules, and carries the right chip. Add it to `06/deck/charts/` or `06/dashboard/` and mention the source in the PR.

---

## 13. Project status board

| Item | Owner | Status | Notes |
|---|---|---|---|
| Insight layer I1–I7 | Zhang Ze | **Done** | `05/01`–`05/06`, matrix v1.1 |
| Validation N01–N07 (v12) | Yee Syuen / Zhang Ze | **Done** — 59/62 | 3 method-level z diffs disclosed |
| Validation N08–N10 (v13) | Yee Syuen | **Not started** | Same protocol as v12; blocks any headline use |
| Pair-level romance frequency probe | Yee Syuen | **Not started** | N03 hypothesis; do not pre-empt the result |
| Power BI dashboard A–E | Cheryl | **Not started** | Spec ready in `05/06`; feeds ready in `03/evidence` |
| Slide deck S01–S17 | Yee Syuen | **Not started** | Content ready in `05/05`; structure in `04/` |
| Second validator re-run | Yee Syuen | **Not started** | Run `04/build/v12_validate.py` on a clean environment |
| Repo name and description | Zhang Ze | **Pending** | Cosmetic; does not block work |

---

## 14. Change log

| Version | Date | Change |
|---|---|---|
| **v1.1** | 2026-11-18 | Rewrote this README as the team handbook: ownership split, full insight catalogue, dashboard and deck playbooks, Git workflow, glossary. Corrected the slide owner's name in `05/01`, `05/05`, `05/README`, and the `RECOMMENDATIONS` / `EXECUTIVE_SUMMARY` sheets of `04_BUSINESS_INSIGHT_MATRIX.xlsx`. |
| **v1.0** | 2026-11-18 | Initial assembly: 214 files, 7 top-level folders, original zips archived, byte-identical staging (`* -text`). |

---

*Owner of this document: Zhang Ze. If a rule here blocks you, raise an issue — do not route around it silently.*
