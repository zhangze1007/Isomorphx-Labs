# Slide Content Handover — UMDAC Datathon 2026 (for Yee Syuen)

**Built:** 2026-11-17 · **Author:** Business Analyst · **Companion:** `01/02/03/04/06` in this folder

> ⚠️ **Numbering note (2026-11-18).** This handover uses the **S01–S17 content-library numbering** from the old 17-page Preliminary Outline. It is **not** the current deck order. The authoritative deck structure is the **19-page workbook** (`04_validation_and_outline/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx`, pages **D01–D19**).
>
> **Build the deck in D-order; take content from these S-pages.** Full page-by-page mapping: `04_validation_and_outline/SLIDE_MAP_19_to_17.md`. Never put an S-number on a slide or in a deck comment.
>
> Everything below remains valid as **content**: wording, numbers, caveats, evidence files, speaker material. Only the numbering is superseded.

**Original structural rule (historical):** this handover mirrored the 17-slide Preliminary Outline (S01–S17 + B1–B5) and supplied the content, wording and evidence to populate it. The 17-page outline is now demoted to a content library; see the note above.

---

## 0. Global rules (apply to every slide)

1. **Status chip on every number.** `AUDIT-VERIFIED` (F-series) · `VERIFIED` (N-series, v12) · `PARTIALLY VERIFIED — corrected wording` (N01, N03, N05) · `DESCRIPTIVE — awaiting validation` (N08–N10, only if used) · `CONTEXT (real world)` for external figures.
2. **Corrected wording is mandatory.** The original FINDINGS text for N01/N03/N05 must **not** appear; use the corrected versions below.
3. **Quote intervals with effect sizes.** "5.6×" alone is incomplete; "$20,602.13 (5.6× baseline; CI $14.5k–$29.0k, n = 945)" is the format.
4. **Citations.** One verified source per real-world mechanism, cited by SRC-ID (full register: `03_REAL_WORLD_RESEARCH.md`). Never cite UNV-1…UNV-5.
5. **Synthetic-data reminder** appears on S03 (methodology) and S17 (limitations) — "all statistics describe the synthetic generator; never real SWIFT-network statistics".
6. **Baseline median = $3,661.90** (never 3661.815).
7. External real-world figures and dataset figures are always **side-by-side, never blended** on the same chart axis without separation.

---

## S01 · Title — "From 10,000,000 Transactions to a Closed Rule Chain"

- **Keep:** as outlined (three pillars: Data integrity · Closed rules · Risk lenses).
- **Business addition (opening line to speak):** "Every number in this deck survives an adversarial re-check — that is our risk lens I7 (credibility frame)."
- **Evidence on slide:** MANIFEST hash `86762A76…D8363`; 10,000,000 rows.
- **Chip:** framing only — no statistics.

## S02 · Introduction & Business Context

- **Keep:** flow diagram (ordering bank → BIC8 path with visible + hidden hops → beneficiary).
- **Business addition:** frame the deck as a **monitoring capability**, with one industry sentence each from SRC-08 ("The G20 Roadmap… aims to make cross-border payments cheaper, faster, more inclusive and more transparent") and SRC-11 (gpi: "full transparency over where a payment is at any given moment"; "Stop and recall" service). Both VERIFIED — cite SRC-IDs in footnote.
- **Caution:** no dataset statistics on this slide.

## S03 · Dataset Overview & Methodology

- **Keep:** 10M × 21 cols; 93-day window (2023-04-30 → 2023-07-31); pipeline diagram; effect-size-first statistics.
- **Business addition:** effect-size discipline is deliberate: "with n = 10M, p-values are uninformative — we report Cramér's V, rank effects, Wilson and bootstrap CIs."
- **Numbers:** median duration 56 s (CI 55–57) `AUDIT-VERIFIED`; April = 1 day (6,161 rows) — monthly views normalise; **synthetic-data reminder line here**.
- **Chip:** `AUDIT-VERIFIED` (F03, F07).

## S04 · Data Reliability & Validation

- **Keep:** 5-reader table (all → 10,000,000) + status chips (4 VERIFIED · 3 PARTIALLY VERIFIED · 0 failed).
- **Business addition (I7 payoff):** "59/62 checks PASS; the 3 non-passes are ≤0.03 z differences from tie-handling method — no data discrepancy exists; nothing was rated NOT VERIFIED."
- **Governance one-liner:** naive tools misread this file (Excel cap 1,048,576 is a tool limit, not a data property; 83.8M physical newlines).
- **Chip:** `VERIFIED` (Stage-2 + v12).

## S05 · Transaction Classification

- **Keep:** stacked share bar + type × participants heatmap (V = 0.7071).
- **Business addition:** "classification reflects routing structure, not behaviour — we segment operations by it, never risk" (this is the structural half of insight I5; the anomaly half lands on S15).
- **Numbers:** Direct 6,323,280 (63.2%) / Indirect 3,260,758 (32.6%) / Covered 415,962 (4.2%); combos 56.04/15.15/6.11/22.71%.
- **Chip:** `AUDIT-VERIFIED` (F01).

## S06 · Participant Structure & Currency Conversion

- **Keep:** rule card (Σ predicted = Σ observed = 12,045,967; 0 exceptions; alphabetical NR tie-break → AUD) + map-coverage snippet (228 rows; NA→NAD, n = 2,677).
- **Business addition (I7):** "the currency chain is fully explainable — audit-ready accounting." Disclose: EUR alternative = 3 rows (tie-break is convention-dependent).
- **Governance moment (F05):** show the one-line pandas hazard — `keep_default_na=False` or Namibia's "NA" silently becomes missing. Concrete, memorable, real.
- **Chip:** `AUDIT-VERIFIED` (F04, F05).

## S07 · Payment Routing & Hidden Intermediaries

- **Keep:** path anatomy (visible vs '…' hidden hops) + mismatch KPI bar.
- **Business addition:** "hidden hops are recoverable — one marker per hidden hop on all 767,204 gapped paths, 0 exceptions (F02). Routing complexity is therefore *measurable*, which is what makes S08's monitoring possible." Endpoint mismatch (F06): 4.99% of rows; 95.17% country-different; path endpoint absent 99.59% — "a standing routing-integrity KPI."
- **Chip:** `AUDIT-VERIFIED` (F02, F06).

## S08 · Duration & Operational Complexity — insight I6

- **Keep:** median-duration ladder by hop count + anomaly-rate line with CI whiskers.
- **Exact numbers:** ladder 140 / 293 / 455.5 / 505.5 s (1–4 hops); hop-3 rate 0.215% [0.113, 0.408] vs hop-1 0.071% [0.065, 0.078]; **z = 3.53, p = 0.0004**; anchors: median 56 s, min 2 s (2,098 rows), max 21,649 s (`AUDIT-VERIFIED`).
- **Wording (corrected — mandatory):** "**association**, not an established causal effect" — never "driver". Hops 4–6 (n = 331, 0 labelled): "**not estimable**" — never 0%.
- **Business line:** "capacity planning should expect longer settlement on multi-hop chains; the 3-hop band is a watchlist candidate, not a rule." Industry frame footnote: SRC-08 (speed is a G20 KPI).
- **Chip:** `PARTIALLY VERIFIED — corrected wording` (N05) + `AUDIT-VERIFIED` (F03).

## S09 · Anomaly Overview

- **Keep:** labelled/unlabeled donut + six-type bar.
- **Numbers:** 7,006 / 10,000,000 = 0.070% [0.068, 0.072]; Romance 2,476 · FatFinger 1,940 · CEO 945 · Duplicate 679 · AcctReplace 649 · Recall 317; 99.93% unlabeled.
- **Business line:** "labels are a tiny elite sample — monitoring must not assume they cover the risk; the unlabeled mass is the blind spot (next-step candidate: semi-supervised exploration)."
- **Chip:** `AUDIT-VERIFIED` (counts).

## S10 · Anomaly Amount Profiles — insights I2 + I3 ("different scams, different lenses")

- **Keep:** log-scale median-ratio barh with bootstrap CI whiskers, baseline dashed at 1× ($3,661.90).
- **Exact numbers:** FatFinger $260,241.23 = 71.05× [180,848–350,882] `VERIFIED`; CEO $20,602.13 = 5.6250× [14,529, 29,018] `VERIFIED`; Romance $109.45 = 0.0299× [97.02, 127.01] `PARTIALLY VERIFIED — corrected wording`; Duplicate 0.7887× / Recall 0.8639× / AcctReplace 1.0859×.
- **Wording (corrected — mandatory):** Romance is "**strongly small-amount**"; **never** "high-frequency". If frequency is mentioned: per-account rows are *below* average (4.95 vs 25.57; max romance account 8 vs dataset max 75,803) and frequency screening is "an untested hypothesis".
- **Real-world context block (separated, `CONTEXT (real world)`, SRC-05):** FTC 2022 romance medians — overall reported loss $4,400; gift cards $700 (24%, most frequent); bank transfer $10,000; crypto $10,079. One line: "our $109 synthetic median sits far below even the gift-card median — consistent with many small transfers per victim, which supports the small-amount profile but not any frequency claim."
- **Chip:** per-number as above.

## S11 · High-Value Transactions & Fat-Finger Patterns — insight I1 (headline slide)

- **Keep:** threshold-enrichment curve + log10 histogram with labelled overlay.
- **Exact numbers:** top-100: **88% labelled** (all fat-finger), Wilson [80.2, 93.0] — 12 unlabeled exist; **≥ $100M: 54.18% labelled (162/299)**; threshold gradient 0.16% (≥ $100k) → 0.73% (≥ $1M) → 6.12% (≥ $10M) → 54.18% (≥ $100M); FF rows ≥ $100k (1,118) = **18.0% of total payment value**; genuine max $1,395,062,089.32 on a band boundary (disclosed).
- **Business line:** "a ~0.011% sliver of rows moves 18% of all value — tail risk is the story; we report medians and quantiles, never means."
- **Scope guard (say it on-slide):** "enrichment is demonstrated at the extreme tail only — at ≥ $1M only 0.73% are labelled; do not generalise to 'large transactions'."
- **Chip:** `VERIFIED` (N02) + `AUDIT-VERIFIED` (F08).

## S12 · Temporal Patterns

- **Keep:** daily bars (weekend highlighted) + rate line; hour × dow heatmap.
- **Exact numbers:** peak 2023-06-23 (220,212); weekend ≈ 1/3 of weekday volume (41,425 vs 134,569 rows/day; Sat 434,935 / Sun 683,541); Sunday > Saturday in 13/13 calendar weeks; weekend rate 0.0744% [0.0695, 0.0796] vs weekday 0.0695% [0.0678, 0.0713].
- **Wording (mandatory):** "**not statistically significant** (z = 1.84, p = 0.067; CIs overlap)" — an observation; **never** "elevated weekend risk".
- **Business line:** "calendar effects are a volume/staffing question, not a risk question."
- **Caveats on-slide:** UTC boundaries; April = 1 day.
- **Chip:** `VERIFIED` (N06) + `AUDIT-VERIFIED` (F07).

## S13 · Network Structure & Repeated Transaction Pairs — insight I4

- **Keep:** top-15 pairs barh + concentration grouped bars.
- **Exact numbers:** HHI 0.0020/0.0027 (8,392/8,266 BICs); Gini 0.8620/0.8815; top-1 1.54%/1.69%; top-10 8.95%/11.30%; 1,293,631 distinct pairs; **93.3%** of rows in pairs repeating ≥ twice; mean ≈ 7.7 rows/pair (median 1 — most pairs occur once).
- **Wording (mandatory):** "**relationship reuse is the norm**" — no dominant-hub claim; "repeat = count ≥ 2, partly structural; repetition alone carries no risk meaning."
- **Business line:** "monitor relationships (pairs), not nodes; de-risking-style node exits are the wrong first response" (footnote SRC-10: correspondent relationships are "essential in the global payment system"; de-risking "can result in… less transparency").
- **Optional sub-point (as outlined):** account asymmetry 391,132 vs 2,590,877 — counts verified, interpretation pending; chip `DESCRIPTIVE — awaiting validation` or omit.
- **Chip:** `VERIFIED` (N07).

## S14 · Currency & Amount Distribution

- **Keep:** currency table + log-x histogram + quantile table.
- **Exact numbers:** EUR 3.20M / USD 1.70M / GBP 0.87M / CHF 0.80M rows (155-currency mix); amounts $0.01 → $15.66B; p50 $3,662; p99 $1.22M; p99.9 $8.10M; round-1000 = 1.94%; largest exact tie $10,000 × 35,650 rows.
- **Chip:** `DESCRIPTIVE — awaiting validation` (N09; present as descriptive distribution only; skew/kurtosis numbers stay off the slide). F04 context `AUDIT-VERIFIED`.
- **Business line:** "log-scale reporting policy for anything amount-based."

## S15 · Key Business Insights (consolidation — the "so what")

- **Keep:** five KPI cards with status chips; judges should be able to stop here.
- **Cards (with insight IDs):**
  1. Classification is structural — V = 0.7071 (F01, `AUDIT-VERIFIED`).
  2. **No free filtering** — labels × type V = 0.0032, "practically negligible association" (N01, corrected wording) → **I5**.
  3. Three monitoring lenses — 71× / 5.6× / 0.03× (N02/N04/N03) → **I1/I2/I3**.
  4. The extreme tail is where anomalies — and 18% of value — live → **I1**.
  5. A repeat-relationship web, not hub-and-spoke (N07) → **I4**.
- **Speak line:** "everything on this slide is either VERIFIED or AUDIT-VERIFIED — the three PARTIALLY VERIFIED wordings are corrected, and the negative result is stated both ways."

## S16 · Risk Monitoring Implications (the operating model)

- **Keep:** 2×2 action matrix (signal type × monitoring action).
- **Four actions, upgraded with insight IDs and evidence:**
  - (a) **Tail-focused value monitoring** (I1): ≥ $100M automatic flag; top-100 daily watchlist — highest yield, trivial volume (~3.2 rows/day).
  - (b) **Type-specific lenses** (I2+I3): large-amount alerts for FatFinger/CEO (5.6×, CI above baseline); for Romance, value filters are blind and frequency screening is untested — relationship-behaviour view instead.
  - (c) **Pair-level watchlists** (I4): built on repeat relationships (93.3% of rows; mean ≈ 7.7 rows/pair).
  - (d) **Data-governance guardrails** (I7): no Excel round-trips; `keep_default_na=False`; medians/log axes; status chips.
- **Caveat line (mandatory):** "all associational — no causal claims; Romance frequency screening is a hypothesis the current account-level evidence does not support."
- **Chip:** mixture per card; keep chips on every number.

## S17 · Conclusion & Limitations

- **Keep:** status board + one-line roadmap.
- **Status board:** 4 VERIFIED · 3 PARTIALLY VERIFIED (corrected wording) · 0 failed; F-series AUDIT-VERIFIED; N08–N10 AWAITING VALIDATION.
- **Rule-chain close:** FX 0 exceptions; '…' identity 0 exceptions; 10,000,000 rows × 5 readers.
- **Roadmap:** (1) validate N08–N10 (v13, same protocol); (2) pair-level romance frequency probe; (3) semi-supervised exploration of the 99.93% unlabeled mass; (4) second validator re-run of `build/v12_validate.py` on a fresh environment.
- **Synthetic-data limitation line** (standing reminder) + "honest limits are part of the deliverable."

---

## Backups (as outlined)

- **B1 Statistics annex** — STATS_ANNEX + `V_N02N03N04_anomaly_median_mw.csv`, `V_N06_weekend_vs_weekday.csv` (CIs on everything).
- **B2 Top-100 amounts table** — 88 × FatFinger + 12 unlabeled; band-boundary row disclosed.
- **B3 Validation match matrix** — 62 checks, 59 PASS, 3 method-level z diffs explained.
- **B4 Reproducibility** — audit SQL + v12/v12b commands; seeds 42 / 2026.
- **B5 Coverage matrix** — 7 areas × existing/new/open.

## Final pre-flight checklist (Yee Syuen)

1. Every number has a status chip; no number appears without its interval where one exists (CEO, FF, Romance, top-100, weekend rates).
2. Grep the deck for the banned phrases: "independent of transaction type", "high-frequency", "duration driver", "weekend risk", "dominant hub". None may survive.
3. Every external citation uses a SRC-ID from `03_REAL_WORLD_RESEARCH.md`; zero UNV-1…UNV-5 citations.
4. Real-world figures never share an axis with dataset figures without visual separation.
5. N08–N10, if present anywhere, carry `DESCRIPTIVE — awaiting validation`.
6. S11, S15, S16 are the three slides a judge must remember: I1 → operating model → credibility.
