# Validation Report — Analysis Extension Findings N01–N07

**Package:** UMDAC Datathon 2026 · **Date:** 2026-11-16 · **Validator:** independent recomputation pass (v12/v12b)
**Source:** official CSV via `swift.duckdb` (read-only; CSV SHA-256 `86762A76…D8363`, 10,000,000 rows; DB fingerprint re-verified 2026-11-15/16)
**Principle:** every number below was recomputed with **fresh queries in a different formulation** and **re-implemented statistics** (numpy midranks + tie-corrected MW variance, fresh Wilson / two-proportion-z, bootstrap with seed 2026 instead of 42), then compared against the Analysis-Extension evidence CSVs (v11).

---

## Executive summary

| Finding | Claim (short) | Status | Key result |
|---|---|---|---|
| N01 | Anomaly labels vs transaction type | **PARTIALLY VERIFIED** | V = 0.0032 reproduces exactly; but "independent" is technically false — corrected wording provided |
| N02 | High-value rows vs anomaly labels | **VERIFIED** | All values reproduce; threshold gradient added; wording scoped to the extreme tail |
| N03 | Romance scam amount profile | **PARTIALLY VERIFIED** | Amount profile reproduces exactly; "high-frequency" wording **not supported** — frequency probe shows below-average frequency |
| N04 | CEO scam amount profile | **VERIFIED** | Ratio 5.6250 exact; bootstrap CI disclosed (n = 945) |
| N05 | Hidden hops vs duration & anomaly rate | **PARTIALLY VERIFIED** | All 6 hop cells reproduce; 3-hop elevation statistically real (p = 0.0004); causal "driver" wording corrected; hops 4–6 not estimable |
| N06 | Daily & weekday/weekend patterns | **VERIFIED** | 93 days, peak day, dow totals, weekend test all reproduce; weekend difference confirmed **not significant** |
| N07 | BIC concentration & repeated pairs | **VERIFIED** | HHI/Gini/top-10, pair counts, account counts all reproduce exactly |

**Metric-level match matrix: 59 of 62 checks PASS.** The 3 non-passes are z-value differences of ≤ 0.03 on three small anomaly groups, fully explained by tie-handling method (v11: `row_number` ranks + plain variance; v12: proper midranks + tie-corrected variance). No data discrepancy exists; no finding relies on those three z-values. Nothing was rated NOT VERIFIED or NOT REPRODUCIBLE.

---

## Method & provenance

- **Source chain:** official CSV (SHA-256 verified live) → `swift.duckdb` (read-only derived store; epoch fingerprint Σ = 16,869,273,737,817,294 re-verified). No CSV row was read or written directly; the original file was never modified.
- **Independence measures:** new DuckDB connection; `FILTER`-style and `string_split`-style queries instead of v11's `GROUP BY ... coalesce` shapes; MW re-implemented from a single global midrank pass; Wilson and two-proportion-z re-implemented from scratch; bootstrap seed changed 42 → 2026; daily series cross-checked row-by-row against the v11 CSV (0 mismatches).
- **Assumption diagnostics:** chi-square expected counts (min expected = 13.2 ≥ 5); MW tie structure (below); Wilson intervals on all proportions; bootstrap CIs on all reported medians of small groups.

### Tie-structure diagnostic (MW assumption check)

`USD_AMOUNT` has **3,464,639 distinct exact values** across 10,000,000 rows. Largest exact-tie runs are the round-amount grid: **$10,000 × 35,650 rows**, $1,000 × 32,630, $5,000 × 21,709, $100,000 × 16,995, $500 × 15,544; 76 runs ≥ 1,000 rows cover 276,337 rows. The tie-corrected MW variance factor is 1 − 1.049e-7, i.e. **tie correction changes variance by ~1e-7 — negligible**. Consequence: v11's plain-variance z values are essentially correct; midrank-vs-row_number handling explains the ≤ 0.03 z differences on small groups only. (During this check a double-counting bug in v12's first tie-corrected variance was found and fixed; corrected z_tie = z_plain to 2 decimals for every group.)

---

## N01 — Anomaly labels vs transaction type

**Claim as written (FINDINGS N01):** "Anomaly labels are independent of transaction type: Cramér's V = 0.0032 … Scams are spread evenly across Direct/Indirect/Covered." Why-field: "Type-based filtering will NOT enrich for fraud."

**Status: PARTIALLY VERIFIED** (values verified; claim wording technically false and corrected).

**Recalculated (independent):** contingency via `count(*) FILTER` per cell; χ² = 204.3 (v11: 204.3 ✓); Cramér's V = 0.003196 (v11: 0.0032 ✓); minimum expected cell count 13.2 (≥ 5, chi-square assumption satisfied). Evidence CSV: `V_N01_type_anomaly_contingency.csv`, `V_N01_effect_summary.csv`.

**Assumptions & limits:** with n = 10,000,000 the chi-square p-value is < 0.001 — the test **rejects exact independence**, yet V = 0.0032 is practically negligible. This is the inverse of the usual error and must be stated both ways: statistically detectable, practically nil.

**Wording issues:** "are independent of" is not supportable (independence was *rejected* by our own test). "Spread evenly" overstates symmetry beyond what V quantifies.

**Corrected wording:** "Anomaly labels show **no practically meaningful association with transaction type** (Cramér's V = 0.0032, χ² = 204.3, n = 10M). The formal test rejects exact independence at this sample size, but the effect is ~0; filtering by transaction type will not enrich anomaly yield in any useful way."

---

## N02 — High-value transactions vs anomaly labels

**Claim as written:** "FAT_FINGER_MISTAKE median = 71× baseline … Top-100 amounts: 88% carry an anomaly label (Wilson 95% CI 80.2–93.0%) vs 0.07% baseline." Why-field: "the extreme-value tail is essentially the anomaly population."

**Status: VERIFIED** (all values reproduce; one scoping refinement).

**Recalculated (independent):**
- Top-100: 88 labeled, all FAT_FINGER_MISTAKE; 12 unlabeled. Wilson 88.0% [80.2%, 93.0%]. (`V_N02_top100_composition.csv`)
- Fat-finger block: 1,940 rows; ≥ $100k = 1,118 (57.63%); ≥ $1M = 769 (39.64%); fat-finger rows ≥ $100k = **18.0% of total payment value**. (`V_N02_fatfinger_concentration.csv`)
- **New supporting evidence — labeled share by threshold** (`V_N02_labeled_share_by_threshold.csv`): ≥ $100k 0.16% [0.15, 0.17]; ≥ $1M 0.73% [0.69, 0.78]; ≥ $10M 6.12% [5.60, 6.68]; **≥ $100M 54.18% [48.5, 59.7]** (162/299 — exactly reconciles with audit A4 bands 138 + 24 = 162).
- Cross-check: audit's "all rows ≥ $100k = 968,648" matches; labeled ≥ $100k 1,572 = 1,118 FF + 454 other labels (consistent).

**Assumptions & limits:** top-100 is a n = 100 sample (Wilson interval wide, as disclosed); threshold shares show enrichment is concentrated at the **very** top: at p99 (≈ $1.2M) the labeled share is only 0.73%.

**Wording issues:** "the extreme-value tail is essentially the anomaly population" is supported **only for the extreme tail** (top-100; ≥ $100M). Generalized to "large amounts" it would be false (0.73% at ≥ $1M).

**Corrected wording:** "Labeled anomalies dominate the **extreme tail**: 88% of the top-100 amounts (all fat-finger) and 54% of rows ≥ $100M. Enrichment decays quickly below that (0.73% at ≥ $1M). Value-at-risk monitoring should target the extreme tail, and must not be generalized to all large transactions."

---

## N03 — Romance scam amount profile

**Claim as written:** "ROMANCE_SCAM median = 0.030× baseline (about $109); MW z = −54.6, r = 0.017 — strongly small-amount." Why-field: "Romance-scam detection should look at high-frequency small transfers, not value."

**Status: PARTIALLY VERIFIED** (amount profile verified; "high-frequency" wording **not supported**).

**Recalculated (independent):** median = $109.45 (bootstrap 95% CI [97.0, 127.0], 10,000 resamples, seed 2026); ratio = 0.0299 vs baseline median $3,661.90; MW z = −54.57 (plain and tie-corrected agree; midrank method). (`V_N02N03N04_anomaly_median_mw.csv`)

**Frequency probe (new, requested by brief):** romance rows per distinct ordering account = **4.95 vs baseline 25.57** — romance senders are **below-average frequency**; the busiest single romance account has **8 rows** vs a dataset maximum of 75,803. (`V_N03_romance_frequency_probe.csv`, `V_N03_romance_top_accounts.csv`)

**Assumptions & limits:** n = 2,476 rows; bootstrap CI disclosed; MW p-value meaningless at this n — the median ratio and CI carry the message. Account-level counts use the ordering account only; beneficiary-side multiplicity is covered descriptively by audit A1 and was not re-tested here.

**Wording issues:** the Why-field's "high-frequency small transfers" implies an established frequency pattern. The data shows the opposite direction at row level: romance accounts are *less* frequent than average. The recommendation is an untested hypothesis, not a finding.

**Corrected wording:** "Romance-scam rows are strongly **small-amount**: median ≈ $109 (0.03× the $3,662 baseline; bootstrap CI $97–$127), and per-account row counts are below average (≈ 5 rows/account vs 25.6 baseline). Value-based screening is therefore uninformative for this type; **frequency-based screening remains a hypothesis that this dataset's account-level evidence does not (yet) support** — it would need account-pair monitoring data beyond row counts."

---

## N04 — CEO scam amount profile

**Claim as written:** "CEO_SCAM median = 5.6× baseline (z = +17.6) — the only scam type biased toward large amounts."

**Status: VERIFIED.**

**Recalculated (independent):** median = $20,602.13; ratio = 5.6250 (exact match); MW z = +17.65 plain / +17.65 tie-corrected (v11: +17.62 — difference 0.03 from midrank handling, immaterial). **Bootstrap median CI (n = 945): [$14,529, $29,018]** — first disclosure, added here. (`V_N02N03N04_anomaly_median_mw.csv`)

**Assumptions & limits:** n = 945; the CI is wide — "5.6×" should be quoted with the interval. No causal or frequency claim is made, so no overinterpretation found.

**Corrected wording (additive):** "… median 5.6× baseline (bootstrap 95% CI ≈ $14.5k–$29.0k, n = 945) — the only labeled type biased toward large amounts."

---

## N05 — Hidden hops vs duration and anomaly rate

**Claim as written:** "Gapped paths: median duration climbs with hidden hops (140/293/455/505 s for 1–4 hops); anomaly rate peaks at 3 hops (0.215% vs 0.071% at 1 hop)." Why-field: "Path complexity is a duration driver and a weak anomaly signal."

**Status: PARTIALLY VERIFIED** (all numbers reproduce; causal wording corrected; small-cell limits added).

**Recalculated (independent, different formulation):** hops via `len(string_split(path,'…'))−1`; all six cells reproduce exactly (n = 708,037 / 54,648 / 4,188 / 302 / 28 / 1; labeled = 503 / 29 / 9 / 0 / 0 / 0; median durations 140 / 293 / 455.5 / 505.5 / 382 / 52 s); gapped total 767,204 ✓. (`V_N05_gap_hop_profile.csv`)

**Statistical check of the 3-hop spike:** 3-hop vs rest-of-gapped two-proportion z = **3.53, p = 0.0004**; Wilson hop-3 [0.113%, 0.408%] vs hop-1 [0.065%, 0.078%] — **non-overlapping intervals**, so the elevation is statistically robust, not noise. (`V_N05_hop3_vs_rest.csv`)

**Assumptions & limits:** hops 4–6 contain 0 labeled rows in 331 rows — no rate is estimable there (should be shown as "not estimable", not as 0%). Absolute anomaly rates remain tiny everywhere (≤ 0.215%); a 3× relative elevation is still a very rare event. The duration gradient is an association within gapped rows only (767,204 rows, 7.7% of data).

**Wording issues:** "duration driver" asserts causation from an observational cross-tab. Unsupportable.

**Corrected wording:** "Median duration **increases monotonically with hidden-hop count** (140 → 505 s across 1–4 hops; association, not an established causal effect). The 3-hop band shows a statistically elevated anomaly rate (0.215%, CI 0.113–0.408%, vs 0.071% at 1 hop; z = 3.53, p = 0.0004), though absolute rates remain rare; hops ≥ 4 are too few (n = 331, 0 labeled) to estimate."

---

## N06 — Daily and weekday/weekend patterns

**Claim as written:** "Peak 2023-06-23 (220,212 rows); weekend volume about 1/3 of weekday; Sunday consistently above Saturday. Weekend anomaly rate 0.0744% vs weekday 0.0695% (Wilson CIs overlap — suggestive, not significant)."

**Status: VERIFIED** (every number reproduces; the honest ns-caveat is already correct and is strengthened below).

**Recalculated (independent):** fresh daily series with `strftime` day names — 93 days, Σ = 10,000,000 ✓; **0 row-level mismatches** against the v11 `D2_daily_series.csv`. Peak day 2023-06-23, 220,212 rows ✓. Sat 434,935 / Sun 683,541 ✓ (also matches audit R16). Weekend pooled 832/1,118,476 = 0.0744% [0.0695, 0.0796]; weekday 6,174/8,881,524 = 0.0695% [0.0678, 0.0713]; two-proportion **z = 1.84, p = 0.0665 → not significant at 0.05**; CIs overlap ✓. (`V_N06_daily_series_fresh.csv`, `V_N06_weekend_vs_weekday.csv`)

**"Consistently above" check:** within every calendar week, Sunday volume exceeded that same week's Saturday volume — **13/13 weeks** (`V_N06_sunday_vs_saturday_by_week.csv`). Daily values do overlap across weeks (min Sunday 33,871 < max Saturday 52,092), so "consistently" holds at the within-week level, not day-by-day across weeks.

**Assumptions & limits:** the weekend uplift is ~0.005 pp — practically tiny even if it were significant; UTC day boundaries (data is UTC-timestamped) may shift local-weekend effects; April contributes a single day (Apr 30), which the monthly views already normalize (audit fig10).

**Corrected wording (refinement):** "Weekend volume is about one-third of weekday volume (41,425 vs 134,569 rows/day). Sunday exceeds Saturday in every calendar week (13/13). Weekend anomaly rate is 0.0744% vs 0.0695% on weekdays — **not statistically significant** (z = 1.84, p = 0.067, CIs overlap) and practically negligible; present as an observation, not as elevated weekend risk."

---

## N07 — BIC concentration and repeated transaction pairs

**Claim as written:** "8,392 ordering / 8,266 beneficiary BICs; HHI 0.0020 / 0.0027 (fragmented), Gini 0.86 / 0.88; top-10 carry 9.0% / 11.3% of rows. 1,293,631 distinct pairs; 93.3% of rows occur in repeat pairs."

**Status: VERIFIED** (all values reproduce exactly).

**Recalculated (independent):** HHI 0.00198 / 0.00269; Gini 0.8620 / 0.8815; top-1 1.54% / 1.69%; top-10 8.95% / 11.30%; top-50 ≈ 36–39% (both sides) — all match v11. Pairs: 1,293,631 distinct; repeat-row share 0.933 (rows in pairs with count ≥ 2). Accounts: 391,132 ordering / 2,590,877 beneficiary distinct. (`V_N07_bic_concentration_recalc.csv`, `V_N07_pairs_recalc.csv`, `V_N07_accounts_recalc.csv`)

**Assumptions & limits:** HHI near 0 confirms no single-institution dominance; Gini 0.86–0.88 measures skew across the 8k+ BICs (concentration among the many, not a hub). "Repeat pair" means count ≥ 2 — with a mean of ~7.7 rows/pair, a high repeat-row share is partly structural; it should not be read as suspicious behaviour by itself. Median rows per pair added in v12 output for context.

**Wording issues:** none material; add the definition of "repeat pair" to avoid misreading.

**Corrected wording (clarified):** "… 93.3% of rows occur in pairs that repeat at least twice (median pair size ≈ 7 rows) — relationship **reuse** is the norm in this network; pair-level views are more informative than node-level views. No causal or risk interpretation is implied by repetition alone."

---

## What was NOT validated in this round

- **N08–N10** (account asymmetry, heavy-tail moments, conversion-level anomaly rates): await a later validation pass; do not present them as validated.
- **F01–F09** (audit findings): verified inside the Audit Package's own QC (hashes, 23-stale/30-required string checks, SQL reproduction); treated as audit-verified, not re-audited here.
- Dashboard feed files and charts fig13–fig19 inherit the status of the findings they visualize.

## Reproduction

```
py -3.12 build/v12_validate.py        # full independent recomputation + match matrix (~4 min, read-only)
py -3.12 build/v12b_tie_diagnostic.py # tie-structure diagnostic (~2 min, read-only)
```
Outputs in `validation_evidence/` (14 CSVs + `V_match_matrix.csv` + `V_validation_summary.json`).

## Limitations of this validation

1. Single validator, single pass — for submission-grade assurance, a second pass by a teammate on a fresh environment is recommended (scripts are deterministic given seeds).
2. MW z comparisons across v11/v12 differ by ≤ 0.03 on 3 small groups purely from tie handling; both implementations agree on direction, magnitude class, and every practical conclusion.
3. Bootstrap CIs use 10,000 resamples (medians of small groups) and 1,000 × 200k subsamples (population medians, v11) — Monte-Carlo error on bounds ≈ ±1–2% of the bound width.
4. All tests are associational; no causal claim is made anywhere in this report.
