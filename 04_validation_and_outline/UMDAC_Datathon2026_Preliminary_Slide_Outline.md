# UMDAC Datathon 2026 — Preliminary Round Slide Outline

**File:** `UMDAC_Datathon2026_Preliminary_Slide_Outline.md` · **Built:** 2026-11-17 · **Deck size:** 17 slides (requirement: 10–20) + 5 backups
**Narrative:** user-provided 16-topic structure (Introduction → Methodology → Findings → Business interpretation → Conclusion), followed as the working mirror of the official Preliminary Round requirements. If the official rubric differs on ordering or mandatory sections, re-map slides without changing content — every slide below is self-contained.

**Status legend used throughout:**
- **AUDIT-VERIFIED** — F-series findings, checked inside the Audit Package QC (hashes, SQL reproduction, stale-string checks)
- **VERIFIED / PARTIALLY VERIFIED** — N-series, independently recomputed in `VALIDATION_REPORT_N01_N07.md` (v12, 59/62 metric checks PASS; 3 z-values differ ≤0.03 by tie-handling method, disclosed)
- **AWAITING VALIDATION** — N08–N10, not yet independently rechecked; present as descriptive only

**Rule for the team:** any number shown on a slide must carry its status chip; PARTIALLY VERIFIED slides must use the **corrected wording** from the validation report (not the original FINDINGS text).

---

### S01 · Title — "From 10,000,000 Transactions to a Closed Rule Chain"
- **Main message:** one dataset, fully reconstructed rules, every number reproducible.
- **Finding ID:** none (framing).
- **Evidence:** package MANIFEST (SHA-256 `86762A76…D8363`).
- **Visualisation:** title + three pillar icons: ✓ Data integrity · ⚙ Closed rules · ⚠ Risk lenses.
- **Business interpretation:** establishes the credibility frame judges score first.
- **Validation caveat:** none.

### S02 · Introduction & Business Context
- **Main message:** correspondent-banking payment data is where fraud, operational load and routing integrity meet; this analysis builds the monitoring lens.
- **Finding ID:** none (context).
- **Evidence:** — (dataset semantics; disclaimer field documented in the original CSV header).
- **Visualisation:** simple flow diagram: ordering bank → BIC8 path (visible + hidden hops) → beneficiary.
- **Business interpretation:** frames findings as monitoring capabilities, not just statistics.
- **Validation caveat:** none.

### S03 · Dataset Overview & Methodology
- **Main message:** 10M rows × 21 columns over a 93-day window (2023-04-30 → 2023-07-31); deterministic toolchain; effect-size-first statistics.
- **Finding ID:** F03 (anchors), F07 (window) — AUDIT-VERIFIED.
- **Evidence:** `audit/evidence/R15_window_calendar.csv`, `R7_duration_min_tail.csv`; package MANIFEST.
- **Visualisation:** data-dictionary snapshot + pipeline diagram (CSV → DuckDB (read-only) → SQL/Python → evidence CSVs → charts).
- **Business interpretation:** reproducibility is the deliverable, not a bonus.
- **Validation caveat:** April contributes a single day (Apr 30, 6,161 rows) — monthly views must normalize; all timestamps UTC.

### S04 · Data Reliability & Validation
- **Main message:** five independent readers return exactly 10,000,000 rows on byte-identical files; findings were then independently re-validated (59/62 checks pass).
- **Finding ID:** Stage-2 identity check + N01–N07 statuses.
- **Evidence:** `validation_evidence/V_match_matrix.csv`; Stage-2 report (DuckDB/pandas/Polars/csv-module/derived DB all = 10,000,000).
- **Visualisation:** 5-reader table (all → 10,000,000) + status chips: 4 VERIFIED · 3 PARTIALLY VERIFIED · 0 failed.
- **Business interpretation:** the team's numbers survive an adversarial re-check; also a gentle governance lesson — naive tools (Excel cap 1,048,576; 83.8M physical newlines) misread this file.
- **Validation caveat:** 3 z-value differences (≤0.03) are method-level (tie handling), disclosed in the report; no data discrepancy.

### S05 · Transaction Classification
- **Main message:** Direct 6,323,280 (63.2%) / Indirect 3,260,758 (32.6%) / Covered 415,962 (4.2%); type is near-deterministically tied to participant count (Cramér's V = 0.71).
- **Finding ID:** F01 — AUDIT-VERIFIED.
- **Evidence:** `D1_type_participants_contingency.csv`; `audit/evidence/R14_party_combo_counts_and_medians.csv` (combos 56.04/15.15/6.11/22.71%); fig11.
- **Visualisation:** stacked share bar + type × participants heatmap.
- **Business interpretation:** classification reflects routing structure, not behaviour — use it to segment operations, not risk.
- **Validation caveat:** none (audit QC).

### S06 · Participant Structure & Currency Conversion
- **Main message:** the reconstructed FX rule closes exactly — Σ predicted = Σ observed = 12,045,967, 0 exceptions (alphabetical NR tie-break → AUD); home-currency map = 228 rows incl. NA→NAD (n = 2,677).
- **Finding ID:** F04, F05 — AUDIT-VERIFIED.
- **Evidence:** `audit/evidence/R11_H13_NR_tiebreak_summary.csv`, `R11_fx_rule_exceptions.csv`, `F2_home_currency_AUD_tiebreak.csv`; fig01.
- **Visualisation:** "rule card" showing rule → predicted vs observed equality; map coverage snippet.
- **Business interpretation:** conversion accounting is fully explainable → audit-ready currency chain; the pandas `keep_default_na=False` hazard is a concrete governance point.
- **Validation caveat:** NR tie resolution is convention-dependent (EUR alternative = 3 rows); disclosed in dossier/CHANGELOG.

### S07 · Payment Routing & Hidden Intermediaries
- **Main message:** on all 767,204 gapped paths, the number of '…' markers equals the hidden-hop count exactly (identity, 0 exceptions); endpoint mismatch affects 4.99% of rows, 95.17% of mismatches cross countries.
- **Finding ID:** F02, F06 — AUDIT-VERIFIED.
- **Evidence:** `audit/evidence/R4_dots_vs_extra_gapped.csv`, `R19_endpoint_mismatch_counts.csv`, `R19_mismatch_composition.csv`; fig12.
- **Visualisation:** path anatomy (visible hops vs '…' hidden hops) + mismatch KPI bar.
- **Business interpretation:** routing transparency is measurable; hidden hops are recoverable, so path-level monitoring is feasible.
- **Validation caveat:** none (audit QC).

### S08 · Duration & Operational Complexity
- **Main message:** median duration 56 s (bootstrap CI 55–57), min 2 s (2,098 rows), max 21,649 s; median duration rises monotonically with hidden hops (140 → 505 s across 1–4); 3-hop band shows a statistically elevated anomaly rate (0.215%, CI 0.113–0.408% vs 0.071%; z = 3.53, p = 0.0004) — real, but rare.
- **Finding ID:** F03 (AUDIT-VERIFIED) + N05 (**PARTIALLY VERIFIED — use corrected wording**).
- **Evidence:** `validation_evidence/V_N05_gap_hop_profile.csv`, `V_N05_hop3_vs_rest.csv`; fig19, fig02, fig03.
- **Visualisation:** median-duration ladder by hop count (bar) + anomaly rate line with CI whiskers.
- **Business interpretation:** path complexity is an operational-load driver analogue and a weak (but real) screening signal; capacity planning should expect longer settlements on multi-hop chains.
- **Validation caveat:** association, not causation — no "complexity causes fraud"; hops 4–6 (n = 331, 0 labeled) not estimable; absolute rates remain ≤0.215%.

### S09 · Anomaly Overview
- **Main message:** 7,006 of 10,000,000 rows (0.070%, CI 0.068–0.072%) carry labels across six types — Romance 2,476 · FatFinger 1,940 · CEO 945 · Duplicate 679 · AcctReplace 649 · Recall 317; 99.93% unlabeled.
- **Finding ID:** label landscape (descriptive); audit A1/A2 referenced.
- **Evidence:** `D1_type_anomaly_contingency.csv`; fig05; `audit/evidence/A1_romance_multiplicity_buckets.csv`, `A2_unlabeled_twin_keys.csv`.
- **Visualisation:** labeled/unlabeled donut + six-type bar.
- **Business interpretation:** labeled data is a tiny elite sample — monitoring must not assume the labels cover the risk; unlabeled mass is the blind spot.
- **Validation caveat:** descriptive counts (audit-verified); labeling process/bias outside dataset scope.

### S10 · Anomaly Amount Profiles — "different scams, different lenses"
- **Main message:** FatFinger median 71× baseline (≈ $260k; boot CI $181k–$351k); CEO 5.6× (≈ $20.6k; CI $14.5k–$29.0k); Romance 0.03× (≈ $109; CI $97–$127); Duplicate/Recall/AccountReplacement ≈ baseline (0.79×/0.86×/1.09×).
- **Finding ID:** N02 (VERIFIED), N04 (VERIFIED), N03 (**PARTIALLY VERIFIED — corrected wording**).
- **Evidence:** `validation_evidence/V_N02N03N04_anomaly_median_mw.csv`; fig15.
- **Visualisation:** log-scale median-ratio barh with bootstrap CI whiskers, baseline dashed at 1×.
- **Business interpretation:** value-based screening is uninformative for Romance (small amounts) and essentially blind for baseline-like types; type-specific lenses are required.
- **Validation caveat:** do **not** say Romance is "high-frequency" — frequency probe shows romance senders are *below* average (4.95 rows/account vs 25.6; max 8 vs 75,803); frequency screening = untested hypothesis. MW p-values uninformative at n = 10M — quote medians + CIs.

### S11 · High-Value Transactions & Fat-Finger Patterns
- **Main message:** labeled anomalies dominate the extreme tail: 88% of the top-100 amounts are fat-finger (Wilson CI 80.2–93.0%); 54% of rows ≥ $100M are labeled (162/299); fat-finger rows ≥ $100k (1,118 rows) carry 18.0% of all payment value; distribution is extremely heavy-tailed (skew 1,108, kurtosis 1.45M, max $15.66B).
- **Finding ID:** N02 (VERIFIED) + F08 (AUDIT-VERIFIED).
- **Evidence:** `V_N02_top100_composition.csv`, `V_N02_labeled_share_by_threshold.csv`, `V_N02_fatfinger_concentration.csv`; `audit/evidence/FF_concentration_above_100k.csv`; fig16, fig06.
- **Visualisation:** threshold-enrichment curve (labeled share vs amount threshold) + log10 histogram with labeled overlay.
- **Business interpretation:** a 0.011% sliver of rows moves 18% of value — tail risk dominates; report medians/quantiles, never means.
- **Validation caveat:** enrichment is demonstrated only at the extreme tail (top-100; ≥ $100M) — at ≥ $1M only 0.73% labeled; do not generalize to "large transactions".

### S12 · Temporal Patterns
- **Main message:** daily volume peaks 2023-06-23 (220,212 rows); weekend volume ≈ one-third of weekday (41,425 vs 134,569 rows/day); Sunday exceeds Saturday in every calendar week (13/13); weekend anomaly rate 0.0744% vs weekday 0.0695% — **not significant** (z = 1.84, p = 0.067; CIs overlap).
- **Finding ID:** N06 (VERIFIED) + F07 (window, AUDIT-VERIFIED).
- **Evidence:** `V_N06_daily_series_fresh.csv`, `V_N06_weekend_vs_weekday.csv`, `V_N06_sunday_vs_saturday_by_week.csv`; fig13, fig14.
- **Visualisation:** daily bars (weekend highlighted) + anomaly-rate line; hour × day heatmap.
- **Business interpretation:** calendar baselines for capacity and staffing; anomaly operations are steady across the week — no weekend-risk signal to act on.
- **Validation caveat:** day boundaries are UTC; April = 1 day; present the weekend uplift as an observation only, never as elevated weekend risk.

### S13 · Network Structure & Repeated Transaction Pairs
- **Main message:** no dominant hub (HHI 0.0020/0.0027 across 8,392/8,266 BICs; top-10 carry 9.0%/11.3%) but strong relationship reuse: 1,293,631 distinct pairs, 93.3% of rows in pairs repeating ≥ twice (median pair ≈ 7 rows).
- **Finding ID:** N07 (VERIFIED); N08 (account asymmetry 391k vs 2.59M) — **AWAITING VALIDATION**, optional sub-point.
- **Evidence:** `V_N07_bic_concentration_recalc.csv`, `V_N07_pairs_recalc.csv`, `V_N07_accounts_recalc.csv`, `D3_pairs_top20_count.csv`; fig17, fig18.
- **Visualisation:** top-15 pairs barh + concentration grouped bars (top-1/5/10/50 shares).
- **Business interpretation:** monitor relationships (pairs), not individual nodes; no single-institution contagion story is supported.
- **Validation caveat:** "repeat" = count ≥ 2 and is partly structural — repetition alone carries no risk meaning (corrected wording).

### S14 · Currency & Amount Distribution
- **Main message:** EUR 3.20M / USD 1.70M / GBP 0.87M / CHF 0.80M rows lead a 155-currency mix; amounts span $0.01 → $15.66B with p50 $3,662 / p95 / p99 $1.22M / p99.9 $8.10M; round-1000 amounts = 1.94%; largest exact-tie: $10,000 × 35,650 rows.
- **Finding ID:** N09 (**AWAITING VALIDATION** — present as descriptive distribution only) + F04 context.
- **Evidence:** `D4_currency_profile.csv`, `D4_amount_quantiles.csv`, `D4_amount_moments.csv`, `D4_log_amount_histogram.csv`, `D4_round_amounts.csv`; fig16.
- **Visualisation:** currency table + log-x amount histogram + quantile table.
- **Business interpretation:** multi-currency exposure mix for the dashboard's currency filter; log-scale reporting policy for anything amount-based.
- **Validation caveat:** moments/quantiles not yet independently re-validated — label "descriptive".

### S15 · Key Business Insights (consolidation slide)
- **Main message:** five evidence-backed takeaways: (1) classification is structural (V = 0.71); (2) anomaly labels are practically independent of type (V = 0.0032) — no free filtering; (3) three monitoring lenses (71× / 5.6× / 0.03×); (4) the extreme tail is where the anomalies (and 18% of value) live; (5) the network is a repeat-relationship web, not a hub-and-spoke.
- **Finding ID:** F01, N01, N02, N04, N07.
- **Evidence:** `V_match_matrix.csv` (59/62 PASS).
- **Visualisation:** five KPI cards, each with its status chip.
- **Business interpretation:** this slide is the "so what" — judges should be able to stop here.
- **Validation caveat:** N01 must use corrected wording ("practically negligible association", not "independent").

### S16 · Risk Monitoring Implications
- **Main message:** four actions: (a) tail-focused value monitoring at the extreme quantiles (≥ $100M band, top-100 watchlist); (b) type-specific lenses — large-amount alerts for FatFinger/CEO, relationship-behaviour (not value) screening for Romance; (c) pair-level watchlists built on repeat relationships; (d) data-governance guardrails (no Excel round-trips; `keep_default_na=False`; medians/log axes).
- **Finding ID:** N02, N03 (corrected), N04, N07, F05.
- **Evidence:** findings as cited; validation report for every number.
- **Visualisation:** 2×2 action matrix (signal type × monitoring action).
- **Business interpretation:** turns statistics into an operating model the bank could actually run.
- **Validation caveat:** all associational — no causal claims; Romance frequency screening is a hypothesis the current account-level evidence does not support (it shows below-average frequency).

### S17 · Conclusion & Limitations
- **Main message:** the rule chain closes (FX 0 exceptions; dots identity; 10M rows verified); 4 findings VERIFIED, 3 PARTIALLY VERIFIED with corrected wording, 0 failed; next steps: validate N08–N10, semi-supervised exploration of the 99.93% unlabeled mass.
- **Finding ID:** all (status board).
- **Evidence:** `VALIDATION_REPORT_N01_N07.md`; `V_match_matrix.csv`; package MANIFEST.
- **Visualisation:** status board (VERIFIED / PARTIAL / AWAITING) + one-line roadmap.
- **Business interpretation:** honest limits are part of the deliverable — the analysis is auditable end-to-end.
- **Validation caveat:** single-validator pass to date; recommend one teammate re-run `build/v12_validate.py` on a fresh environment as a second check.

---

## Backup slides (Q&A)

- **B1 · Statistics annex** — MW effect table, Wilson CIs, bootstrap CIs (`FINDINGS_SUMMARY.xlsx → STATS_ANNEX`; `V_N02N03N04_anomaly_median_mw.csv`, `V_N06_weekend_vs_weekday.csv`).
- **B2 · Top-100 amounts table** — `D4_top100_amounts.csv` (88× FatFinger + 12 unlabeled).
- **B3 · Validation match matrix** — `V_match_matrix.csv`: 62 checks, 59 PASS, 3 method-level z diffs explained.
- **B4 · Reproducibility** — audit SQL package + `build/v12_validate.py` / `v12b_tie_diagnostic.py` commands; seeds disclosed (42 / 2026).
- **B5 · Coverage matrix** — 7 analytical areas × existing/new/open (`evidence/COVERAGE_MATRIX.csv`).

## Consolidation guide

- **Full (≈12 min):** S01–S17 as laid out.
- **10-slide cut:** S01, S03, S04, S05, S07, S10, S11, S15, S16, S17 (merge S06→S05, S08→S07, S09→S10, S12/S13/S14 → one "patterns" slide).
- Feature-group balance check: routing (S07), classification/participants (S05, S06), currency (S06, S14), duration (S08), amount (S11, S14), anomaly (S09–S11), temporal (S12), network (S13) — every feature group appears at least once, with business interpretation on each.
