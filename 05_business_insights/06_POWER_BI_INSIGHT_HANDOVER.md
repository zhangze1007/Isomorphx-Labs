# Power BI Insight Handover — UMDAC Datathon 2026 (for Cheryl)

**Built:** 2026-11-17 · **Author:** Business Analyst · **Companion:** `01/02/03/04/05` in this folder
**Source of truth for visuals:** PBI_FEED sheet of `UMDAC_Datathon2026_Analysis_Extension\build\FINDINGS_SUMMARY.xlsx` — **12 feed CSVs, file → table → suggested visual** are fixed below; this handover adds the insight layer, denominators, wording rules and build precautions. No competing dashboard structure.
**Feed location:** `C:\Users\fucha\Downloads\UMDAC_Datathon2026_Analysis_Extension\evidence\` (D1–D5 CSVs).
**Validation-evidence extras (optional but recommended):** `C:\Users\fucha\Downloads\UMDAC_Datathon2026_Validation_and_Slide_Outline\validation_evidence\` — especially `V_N02_labeled_share_by_threshold.csv` (Section D) and `V_N05_hop3_vs_rest.csv` (Section E).

---

## 0. Global build rules

1. **Connect via Text/CSV connector** to the feed CSVs only. **Never** open or import the raw 4.6 GB source CSV (1,048,576-row Excel cap is a tool limit, not a data property; no Excel round-trips, ever).
2. **Denominators on every visual.** Rates here are tiny (0.070% overall) — each rate visual must show or tooltip its n and denominator.
3. **Log axes for anything amount-based.** Amounts span $0.01 → $15.66B; linear axes render the dashboard useless.
4. **Status chips as text labels** on card/heading visuals: `AUDIT-VERIFIED` / `VERIFIED` / `PARTIALLY VERIFIED (corrected wording)` / `DESCRIPTIVE (awaiting validation)`.
5. **Corrected wording inside the report text** (titles, subtitles, tooltips):
   - "practically negligible association" — never "independent" (N01).
   - "small-amount" — never "high-frequency" (N03).
   - "association" — never "driver"; hops 4–6 = "not estimable" (N05).
   - "not significant (z = 1.84, p = 0.067)" — never "weekend risk" (N06).
   - "relationship reuse is the norm" — no "dominant hub" (N07).
6. **Number formats:** USD whole numbers with thousands separators; rates as percentages with 3–4 decimals; durations in seconds (label "s").
7. **Synthetic-data note** in the report footer: "All statistics describe the synthetic dataset (fictitious payment data) — not real SWIFT-network statistics."

---

## Section A · Overview & Credibility (insight I7) — cover page

**Purpose:** establish trust in one glance: dataset identity, window, headline rates with intervals.

| Visual | Feed CSV → table | Form | Content / measures |
|---|---|---|---|
| KPI card row (4 cards) | `D5_wilson_intervals.csv` → `rate_cis` | Cards with CI | Overall labelled rate 0.070% [0.068–0.072]; weekday 0.0695% [0.0678–0.0713]; weekend 0.0744% [0.0695–0.0796] **+"not significant (p = 0.067)" label**; top-100 labelled 88% [80.2–93.0] |
| Headline cards (text) | — | Text boxes | 10,000,000 rows · 5 independent readers · validation 59/62 PASS · window 93 days (2023-04-30 → 2023-07-31) |
| FX closure card | — | Text box | "Σ predicted = Σ observed = 12,045,967 · 0 exceptions `AUDIT-VERIFIED` (F04)" |

**Cautions:** the weekend card must display its not-significant label in the same visual (never a bare 0.0744% next to 0.0695% without the p-value).

## Section B · Volume & Calendar (N06 + F07 — context layer)

**Purpose:** capacity/staffing baselines; explicitly NOT a risk page.

| Visual | Feed CSV → table | Form | Content / measures |
|---|---|---|---|
| Daily volume + rate | `D2_daily_series.csv` → `daily_volume` | Line (volume) + line on secondary axis (rate %) with CI band if added | Peak annotation 2023-06-23 (220,212 rows); weekend shading; April = 1 day note |
| Hour × dow heatmap | `D2_hour_dow_wide.csv` → `hour_dow` | Matrix heatmap, conditional colour | Columns = dow 1–7; annotate weekend totals Sat 434,935 / Sun 683,541 |
| Weekend comparison strip | — (from `rate_cis`) | Bar pair + text | 41,425 vs 134,569 rows/day (volume) and 0.0744% vs 0.0695% (rate, **ns**) |

**Wording guard:** page subtitle — "calendar effects are a volume question, not a risk question." Denominators: pooled 832/1,118,476 vs 6,174/8,881,524 in tooltip.

## Section C · Anomaly Lenses (insights I5, I2, I3) — the analytics page

**Purpose:** what the six labels look like, and why no single filter works.

| Visual | Feed CSV → table | Form | Content / measures |
|---|---|---|---|
| Type × anomaly matrix | `D1_type_anomaly_contingency.csv` → `type_anomaly` | 100% stacked bar / matrix | Near-equal labelled band (~0.07%) visible; subtitle: "practically negligible association (V = 0.0032) — no type shortcut `PARTIALLY VERIFIED (corrected wording)`" |
| Amount-profile table | `D1_anomaly_amount_profile.csv` → `anomaly_profile` | Table + conditional format | Six labels × medians; Romance row highlighted $109.45 [97.02–127.01] — "small-amount" wording only |
| Median-ratio bars | `D1_anomaly_mw_effect.csv` → `anomaly_effect` | Bar, **log x axis**, CI whiskers | 71.05× / 5.6250× / 0.0299× / 0.7887× / 1.0859× / 0.8639× vs baseline $3,661.90 dashed; n per type in tooltip (1,940/2,476/945/679/649/317) |

**Cautions:** no frequency visual for romance exists in the feed — do not improvise one from row counts (4.95 vs 25.57 rows/account is a probe result, quote it in a tooltip text box if needed, as an *untested-hypothesis* note). Amount profile ≠ classification ability (CEO card footnote).

## Section D · Value & Tail (insight I1) — headline page

**Purpose:** the extreme tail is the anomaly population.

| Visual | Feed CSV → table | Form | Content / measures |
|---|---|---|---|
| Top-100 table | `D4_top100_amounts.csv` → `top100` | Table with drill (rank, amount, currency, type, participants, label, duration) | 88 × FatFinger + 12 unlabeled; conditional colour by label; caption "Wilson 88% [80.2–93.0] `VERIFIED`" |
| Amount histogram | `D4_log_amount_histogram.csv` → `amount_hist` | Column, **log y** | Labelled overlay colour; footnote "18.0% of total payment value sits in 1,118 FF rows ≥ $100k `AUDIT-VERIFIED` (F08)" |
| Threshold enrichment (add) | `V_N02_labeled_share_by_threshold.csv` (validation evidence) | Step bar/line | 0.16% (≥ $100k) → 0.73% (≥ $1M) → 6.12% (≥ $10M) → **54.18% (≥ $100M, 162/299)**; denominators in tooltip |
| Currency table | `D4_currency_profile.csv` → `currency_profile` | Table | EUR 3.20M / USD 1.70M / GBP 0.87M / CHF 0.80M rows; medians + sums |

**Cautions:** "tail only" guard on the page (0.73% at ≥ $1M); band-boundary row ($1,395,062,089.32, unlabeled) disclosed in a footnote; never "all top-100 are anomalies".

## Section E · Network & Routing (insights I4, I6)

**Purpose:** relationships and complexity are the monitorable structure.

| Visual | Feed CSV → table | Form | Content / measures |
|---|---|---|---|
| Top pairs | `D3_pairs_top20_count.csv` → `top_pairs` | Barh | Top-20 pairs by row count; caption "93.3% of rows in repeat pairs (repeat = count ≥ 2; mean ≈ 7.7 rows/pair; median 1) — reuse is the norm `VERIFIED`" |
| Concentration | `D3_bic_concentration_summary.csv` → `bic_conc` | Grouped bar | Top-1/5/10/50 shares both sides (1.54/1.69%; 8.95/11.30%; …); HHI 0.0020/0.0027 in subtitle — "no dominant hub" |
| Gap/hop profile | `D1_gap_extra_profile.csv` → `gap_profile` | Combo bar + line | Bars = median duration 140/293/455.5/505.5 s (1–4 hops); line = labelled rate with CI whiskers; **hops 4–6 shown as "not estimable (n = 331)"** — never 0%; annotate hop-3 z = 3.53, p = 0.0004 |

**Cautions:** association-not-driver subtitle on gap_profile; gapped rows = 767,204 = 7.7% of data (denominator note); account-asymmetry numbers (N08) stay off this page or carry `DESCRIPTIVE — awaiting validation`.

---

## Build-order & QA checklist (Cheryl)

1. Load the 12 feed CSVs via Text/CSV; rename tables exactly as in PBI_FEED; verify row counts against source CSVs (e.g., `top100` = 100 rows; `daily_volume` = 93).
2. Build Sections A → E in order; every rate visual gets n + denominator in tooltip; every amount visual gets a log axis.
3. Insert the wording-guard subtitles verbatim (Section 0, rule 5).
4. Optional validation-evidence additions (`V_N02_labeled_share_by_threshold.csv`, `V_N05_hop3_vs_rest.csv`) — label them `VERIFIED (v12)`.
5. Footer: synthetic-data note + package MANIFEST hash `86762A76…D8363`.
6. Do **not** connect to the raw CSV, do not create Excel intermediates, do not add N08–N10 insight cards (N08–N10 remain `AWAITING VALIDATION` — descriptive/preliminary chip only until a v13 validation pass).
7. Cross-check the three dashboard pages a judge will click first (A, D, E) against `05_SLIDE_CONTENT_HANDOVER.md` — dashboard and deck must tell the same story with the same wording.
