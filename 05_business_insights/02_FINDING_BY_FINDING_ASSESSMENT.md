# Finding-by-Finding Business Assessment — UMDAC Datathon 2026

**Built:** 2026-11-17 · **Author:** Business Analyst (Business Insight Assessment stage)
**Companion documents:** `03_REAL_WORLD_RESEARCH.md` (source register SRC-01…SRC-11) · `01_EXECUTIVE_SUMMARY.md` · `04_BUSINESS_INSIGHT_MATRIX.xlsx` · `05_SLIDE_CONTENT_HANDOVER.md` · `06_POWER_BI_INSIGHT_HANDOVER.md`
**Upstream authority:** `FINDINGS_SUMMARY.xlsx` (Analysis Extension v11) and `VALIDATION_REPORT_N01_N07.md` (v12, 59/62 checks PASS, 0 NOT VERIFIED). Where this document quotes a number, that number is copied from those two documents — it is not recomputed here.

---

## 1. Purpose, scope and method

This document converts the validated finding set into **business-grade assessments**: what each finding means for a bank that monitors correspondent-banking payments, what real-world evidence supports that reading, what actions follow, and how it should be visualised. It adds **no new statistics** and reruns **no queries** on the 10,000,000-row source.

Per finding we assess seven dimensions (the **4.x.1–4.x.7 framework**):

| Sub-section | Question it answers |
|---|---|
| 4.x.1 Summary | What does the finding claim, in what status, at what priority tier? |
| 4.x.2 What the statistics show | Exact effect sizes, intervals, n's, assumptions and confounders |
| 4.x.3 Business behaviour | Observed / plausible / hypothesis — separated explicitly |
| 4.x.4 Real-world research | Verified external sources (SRC-IDs) anchoring the mechanism |
| 4.x.5 Business implications | Consequences for operations, risk, analytics, governance |
| 4.x.6 Recommendations | Issue → action → rationale → evidence → limitation |
| 4.x.7 Visualisation guidance | Chart, axes, denominator, caveats, destination slide + dashboard feed |

Then: §5 reviews the audit findings **F01–F09** at business level; §6 handles **N08–N10**, which are **AWAITING VALIDATION** and must not be presented as confirmed.

## 2. How to read this document

### 2.1 Evidence hierarchy (strict order when sources conflict)

1. **Dataset-derived statistics** (audit + extension evidence CSVs) — highest.
2. **Independent validation outputs** (`validation_evidence/V_*.csv`, match matrix).
3. **Analysis-Extension narratives** (FINDINGS What/Why fields) — authoritative for claims *as written*, but superseded by validation where wording was corrected.
4. **External research** (`03_REAL_WORLD_RESEARCH.md`) — used only to anchor real-world mechanisms, never to validate a dataset number.
5. **Prior narrative framings** (slide drafts, earlier summaries) — lowest; must yield to any of the above.

Known conflicts are documented inside the relevant finding (see N03 §4.3.4 for the frequency conflict) rather than silently resolved.

### 2.2 Standing wording rules (applied throughout)

- The dataset is **synthetic** ("fictitious payment data"; disclaimer field in the CSV header). Every statistic in this document describes behaviour the synthetic generator encodes — **never real SWIFT-network statistics**.
- Baseline median is quoted as **$3,661.90** (the STATS_ANNEX value 3661.815 is a bootstrap point estimate and is not quoted).
- N01: "**practically negligible association**" — never "independent" (independence was rejected by our own χ² test at n = 10M).
- N03: romance is "**small-amount**" — **never "high-frequency"** (4.95 rows/account vs 25.57 baseline).
- N05: "association" — never "driver" / causation; hops 4–6 shown as **not estimable**.
- N06: weekend difference is **not significant** (z = 1.84, p = 0.067) — an observation, not a risk signal.
- N07: 93.3% repeat-pair rows mean **relationship reuse is the norm** — not that a dominant hub exists (HHI ≈ 0.002).
- "1,048,575 rows" is an **Excel row cap**, not a property of the data (10,000,000 rows verified by five readers).
- Any pandas read of the source must use `keep_default_na=False` (Namibia's country code "NA" would otherwise be silently nulled — F05).

### 2.3 Status chips

- **VERIFIED** — every metric independently reproduced (v12).
- **PARTIALLY VERIFIED** — metrics reproduced; claim wording corrected; corrected wording is mandatory on slides.
- **AWAITING VALIDATION** — not independently rechecked; §6 only.

## 3. Priority tiers at a glance

Six criteria (evidence reliability · business relevance · practical significance · originality · presentation clarity · research support), scored 1–5 each, total 30. Scores below are the locked team matrix (detail in `04_BUSINESS_INSIGHT_MATRIX.xlsx → PRIORITISATION`).

| Tier | Findings (score) | Role in the presentation |
|---|---|---|
| **Tier 1 — core** | N02 (29) · N03 (28) · N04 (27) · N07 (24) | Carry the story; lead slides |
| **Tier 2 — supporting** | F01/F02/F04/F06/F08 (23) · N01 (22) · N05 (21) | Structural credibility + method depth |
| **Tier 3 — descriptive** | N06 (18) · F03/F05/F07/F09 | Context, baselines, governance notes |
| **Tier 4 — awaiting validation** | N08 · N09 · N10 | Optional; labelled preliminary only |

Final presentation set = **7 insights (I1–I7)**, defined in `01_EXECUTIVE_SUMMARY.md`; each finding below states which insight it feeds. A finding outside I1–I7 is not discarded — it remains dashboard/context material.

---

## 4. Finding-by-finding assessment (N01–N07)

### 4.1 N01 — Anomaly labels × transaction type: no type shortcut

#### 4.1.1 Summary

- **Claim as written (FINDINGS):** "Anomaly labels are independent of transaction type: Cramer's V = 0.0032 (chi2 = 204.3, n = 10M). Scams are spread evenly across Direct/Indirect/Covered." Why-field: "Type-based filtering will NOT enrich for fraud; dashboards should not imply otherwise."
- **Status:** PARTIALLY VERIFIED (values exact; wording corrected).
- **Tier 2 (22/30) · Feeds insight I5 ("no type shortcut").**
- **Evidence CSVs:** `D1_type_anomaly_contingency.csv` (v11); `V_N01_type_anomaly_contingency.csv`, `V_N01_effect_summary.csv` (v12).

#### 4.1.2 What the statistics show

- Cramér's V = 0.0032 (recomputed 0.003196), χ² = 204.3, n = 10,000,000; minimum expected cell count 13.2 ≥ 5 (chi-square assumption satisfied).
- **The inverse of the usual error:** at n = 10M the p-value is < 0.001, so the test *rejects exact independence* — yet the effect size is practically nil. Both facts must be stated together; either alone misleads.
- Contrast: transaction type × participant count has V = 0.7071 (STATS_ANNEX) — type is structural; the anomaly label is simply not attached to it.
- Confounder note: the six labels differ wildly in amount behaviour (N02–N04), so "no type association" does not mean "no structure at all" — the structure lives in amount/routing dimensions, not in the type field.

#### 4.1.3 Business behaviour

- **Observed:** labelled anomalies occur across Direct/Indirect/Covered at rates that are statistically distinguishable only in the third decimal.
- **Plausible (mechanism):** fraud and error ride normal payment rails; the rail type is chosen for delivery, not for legitimacy.
- **Hypothesis (ours, untested):** screening capacity allocated by transaction type would misallocate effort — resources belong on amount-tail and relationship-behaviour dimensions instead.

#### 4.1.4 Real-world research (external — mechanism anchor only)

- **SRC-10 (FATF, Guidance on Correspondent Banking Services, VERIFIED via Wayback):** "Since June 2015, the FATF has clarified the application of the risk-based approach to correspondent banking relationships." A risk-based (behaviour-based) approach — not a channel-type filter — is exactly the industry posture this negative result supports.
- **Strength: medium.** The negative result itself is dataset-derived; the FATF frame tells us the industry already organises monitoring around risk, not around product type. No source is cited as *evidence of the V value* — that is ours alone.

#### 4.1.5 Business implications

- **Fraud operations:** a "Direct-only scam review" queue would be near-useless; labelled yield is essentially flat across types (~0.07% everywhere).
- **Dashboard design:** the type×anomaly matrix must not be styled to imply risk differences; it is a *structural* segmentation.
- **Model design:** candidate features for any supervised/semi-supervised step should be behavioural (amount profile, hop count, pair recurrence), not the categorical type field.
- **Governance/presentation:** saying "independent" would hand a judge a factual error; the corrected phrase "practically negligible association" is also more impressive — it shows statistical literacy.

#### 4.1.6 Recommendations

- **Issue:** dashboards/slide narrative could imply type-based filtering enriches fraud detection.
- **Action:** drop any type-based enrichment message; present type×anomaly as a negative-control visual.
- **Rationale:** V = 0.0032 means a type filter adds ~nothing to labelled yield.
- **Evidence:** `V_N01_effect_summary.csv`; corrected wording in `VALIDATION_REPORT_N01_N07.md` §N01.
- **Limitation:** observational; the synthetic generator could encode type-dependence in real data even where absent here — do not claim universality.

#### 4.1.7 Visualisation guidance

- **Chart:** 100% stacked bar or matrix, transaction type × anomaly label (six labels + unlabeled).
- **Axes/encoding:** x = type; y = row share within type; highlight the labelled band (~0.07% each) with a reference line.
- **Denominator:** per-type rows (state n per type on the visual).
- **Caveats:** "practically negligible association (V = 0.0032) — test rejects exact independence at n = 10M, effect ≈ 0"; never "independent".
- **Destination:** Slide S09/S15 (S15 KPI card "no free filtering"); dashboard feed `D1_type_anomaly_contingency.csv` → table `type_anomaly` (stacked bar / matrix).

---

### 4.2 N02 — Extreme-tail concentration: where the anomalies (and the value) live

#### 4.2.1 Summary

- **Claim as written:** "FAT_FINGER_MISTAKE median = 71x baseline (about $260k vs $3,662). Top-100 amounts: 88% carry an anomaly label (Wilson 95% CI 80.2–93.0%) vs 0.07% baseline." Why-field: "Extreme-value tail is essentially the anomaly population — value-at-risk view should flag top percentiles."
- **Status:** VERIFIED (all values reproduce; one scoping refinement — tail-only).
- **Tier 1 (29/30) · Feeds insight I1 (tail concentration, with F08).**
- **Evidence CSVs:** `D1_anomaly_mw_effect.csv`, `D4_top100_amounts.csv` (v11); `V_N02_top100_composition.csv`, `V_N02_fatfinger_concentration.csv`, `V_N02_labeled_share_by_threshold.csv` (v12).

#### 4.2.2 What the statistics show

- Fat-finger block: n = 1,940; median **$260,241.23** = **71.05×** baseline (bootstrap 95% CI **$180,848–$350,882**); MW z ≈ 36.1 (STATS_ANNEX).
- Top-100 amounts: **88 labeled / 100**, all FAT_FINGER_MISTAKE; Wilson 95% CI **[80.2%, 93.0%]** vs 0.070% baseline rate. (The remaining 12 unlabeled top-100 rows exist — do not say "all top-100".)
- **Labeled share by threshold (v12):** ≥ $100k → 0.16% [0.15, 0.17]; ≥ $1M → 0.73% [0.69, 0.78]; ≥ $10M → 6.12% [5.60, 6.68]; **≥ $100M → 54.18% [48.5, 59.7]** = 162/299 (reconciles exactly with audit A4 bands 138 + 24).
- Value concentration (F08, audit-verified): FF rows ≥ $100k = 1,118 rows = **18.0% of total payment value**; FF ≥ $1M = 769 rows (39.64%); genuine (unlabeled) max row $1,395,062,089.32 sits **on a band boundary** — disclosed caveat, not an error.
- Scoping limit: enrichment is demonstrated **only at the extreme tail** (top-100; ≥ $100M). At ≥ $1M only 0.73% of rows are labelled — "large amounts are fraud" would be false.

#### 4.2.3 Business behaviour

- **Observed:** the extreme tail is essentially the anomaly population; a 0.011% sliver of rows moves 18% of value.
- **Plausible:** fat-finger errors (wrong magnitude digits) naturally produce absurd amounts; generators of operational-risk event data model the same way.
- **Hypothesis (ours):** a live value-at-risk monitor keyed to the extreme quantiles would catch the majority of labelled extreme events with trivial coverage cost (299 rows ≥ $100M across 93 days ≈ 3.2/day).

#### 4.2.4 Real-world research (external — mechanism anchor only)

- **SRC-07 (BCBS, Principles for operational resilience, 31 Mar 2021, VERIFIED direct):** "The principles aim to strengthen banks' ability to withstand operational risk-related events that could cause significant operational failures or wide-scale disruptions in financial markets…" — the official frame that treats operational-error events (our fat-finger analogue) as a supervised resilience concern, justifying critical-transaction limits and four-eyes controls.
- Widely reported individual fat-finger events (e.g., the 2005 Mizuho–J-Com trade) were **not verified** this session — presentations must keep examples generic under the SRC-07 operational-risk frame (see `03_REAL_WORLD_RESEARCH.md` §3).
- **Strength: medium-strong.** Frame verified; specific incidents not cited.

#### 4.2.5 Business implications

- **Risk:** value-at-risk reporting that uses plain averages is blind here — the tail *is* the story; medians/quantiles only.
- **Operations:** a hard critical-transaction limit (e.g., hold-and-call-back above a threshold) plus maker–checker on extreme amounts would intercept most of this population at near-zero friction cost.
- **Analytics:** the threshold curve (0.16% → 0.73% → 6.12% → 54.18%) is the correct visual — enrichment is a *gradient*, not a step.
- **Governance/presentation:** the strongest single slide statistic in the pack (88% of top-100; 18% of value in 1,118 rows); present with the tail-only scope to stay unimpeachable.

#### 4.2.6 Recommendations

- **Issue:** monitoring designed around row-count anomaly rates ignores that value concentrates in ~300 extreme rows.
- **Action:** adopt a two-lane operating model: (a) extreme-tail value watchlist (≥ $100M automatic; top-100 daily review), (b) normal-lane behavioural monitoring for everything below.
- **Rationale:** 54% labelled at ≥ $100M and 88% in the top-100 make the tail the highest-yield, lowest-volume review surface in the dataset.
- **Evidence:** `V_N02_labeled_share_by_threshold.csv`, `V_N02_top100_composition.csv`, `FF_concentration_above_100k.csv`.
- **Limitation:** band-boundary row ($1,395,062,089.32, unlabeled) is a disclosed generator artefact; top-100 is an n = 100 sample with a wide Wilson interval — quote the interval.

#### 4.2.7 Visualisation guidance

- **Chart:** (a) threshold-enrichment step curve — labeled share vs amount threshold; (b) log10 amount histogram with labelled overlay; (c) top-100 table with anomaly colour.
- **Axes/encoding:** x = threshold on log scale; y = labelled share with Wilson CI whiskers; annotate 162/299 and 88/100.
- **Denominator:** rows above each threshold (299; 100) — print them; "18.0% of value" must state its base (1,118 FF rows ≥ $100k vs total value).
- **Caveats:** tail-only scope (0.73% at ≥ $1M); band-boundary row disclosed; never generalise to "large transactions".
- **Destination:** Slide S11 (+ S16 action a); dashboard feeds `D4_top100_amounts.csv` → `top100` (table with drill), `D4_log_amount_histogram.csv` → `amount_hist` (column, log y).

---

### 4.3 N03 — Romance-scam rows are small-amount (and NOT high-frequency)

#### 4.3.1 Summary

- **Claim as written:** "ROMANCE_SCAM median = 0.030x baseline (about $109); MW z = -54.6, r = 0.017 - strongly small-amount." Why-field: "Romance-scam detection should look at high-frequency small transfers, not value."
- **Status:** PARTIALLY VERIFIED — amount profile exact; the "high-frequency" phrase is **not supported** and must not be used anywhere.
- **Tier 1 (28/30) · Feeds insight I3 (romance: small amounts; frequency = hypothesis).**
- **Evidence CSVs:** `D1_anomaly_mw_effect.csv`, `D1_anomaly_amount_profile.csv` (v11); `V_N02N03N04_anomaly_median_mw.csv`, `V_N03_romance_frequency_probe.csv`, `V_N03_romance_top_accounts.csv` (v12).

#### 4.3.2 What the statistics show

- n = 2,476 (largest labelled type); median **$109.45** = **0.0299×** baseline $3,661.90; bootstrap 95% CI **[$97.02, $127.01]** (10,000 resamples, seed 2026).
- MW z = −54.57 (plain = tie-corrected); rank effect r = 0.017 — strongly small-amount. MW p-values are uninformative at n = 10M; the median ratio + CI carry the message.
- **Frequency probe (v12):** romance rows per distinct ordering account = **4.95 vs baseline 25.57** — romance senders are *below-average frequency*; the busiest romance account has **8 rows** vs a dataset maximum of 75,803.
- Consequently "high-frequency small transfers" is unsupported at row/account level; frequency-based screening remains an **untested hypothesis** that would need account-pair monitoring data beyond row counts.

#### 4.3.3 Business behaviour

- **Observed:** small amounts, strongly; per-account row counts below average.
- **Plausible:** many small transfers per victim (the real-world gift-card/small-transfer pattern) — consistent with the small-amount profile.
- **Hypothesis (ours, explicitly untested):** if victim relationships accumulate many small transfers, the signal is in **per-account-pair accumulation**, not per-account row counts; testing it needs a pair-level probe (candidate next-step validation).

#### 4.3.4 Real-world research (external — strong support, with a documented conflict)

- **SRC-05 (FTC Data Spotlight, Emma Fletcher, 9 Feb 2023, VERIFIED direct):** "In 2022, nearly 70,000 people reported a romance scam, and reported losses hit a staggering $1.3 billion. The median reported loss: $4,400." Footnote 10: "the median individual reported loss was $700 when gift cards were identified as the payment method… $10,079 (cryptocurrency), $10,000 (bank transfer or payment), and $650 (payment app or service)." Gift cards were "the most frequently reported [method] – 24% of people who reported losing money".
- **SRC-03 (IC3 PSA I-091919-PSA, 19 Sep 2019, VERIFIED direct):** "Romance Scam: Perpetrators pose as interested romantic partners through dating websites to capitalize on their elderly victims' desire to find companions."
- **SRC-02 (IC3 Elder Fraud page, VERIFIED direct):** elder-fraud definition and recall guidance.
- **Documented conflict (do not smooth over):** real-world romance scams mix repeated small transfers (gift-card/payment-app medians $650–$700) with large wires ($10,000 median). Our synthetic median ($109.45) sits far below even the gift-card median — consistent with "many small transfers per victim", which *supports the small-amount profile* but does **not** license "high-frequency": our own frequency probe shows below-average per-account rows. Resolution: keep the amount claim, demote the frequency claim to hypothesis.
- Synthetic-vs-real discipline: $109.45 is a **dataset** figure; $4,400/$700/$10,000 are **FTC-reported real-world figures** — present side by side, never blended, and label the dataset as synthetic.

#### 4.3.5 Business implications

- **Fraud operations:** amount-threshold screening is uninformative for romance-type rows ($109 median is far below any alert threshold).
- **Customer protection:** the victim journey (trust built over time) suggests monitoring should watch *relationships*, which is the pair-level view — and pairs are where our hypothesis lives.
- **Analytics:** the correct current statement is "value-blind, frequency-unproven"; anything stronger needs the pair probe first.
- **Presentation:** this is the most attention-grabbing finding — and the one with the tightest wording constraints. "Small-amount" yes; "high-frequency" never.

#### 4.3.6 Recommendations

- **Issue:** the FINDINGS Why-field asserts frequency screening the data does not support.
- **Action:** present romance as *small-amount* with the frequency caveat; propose a pair-level accumulation probe as a next-step validation item.
- **Rationale:** amount profile verified; frequency probe shows 4.95 vs 25.57 rows/account (below baseline).
- **Evidence:** `V_N03_romance_frequency_probe.csv`; SRC-05 for the real-world payment-method mix.
- **Limitation:** account-level counts use ordering account only; beneficiary-side multiplicity is covered descriptively by audit A1 and was not re-tested; the dataset is synthetic.

#### 4.3.7 Visualisation guidance

- **Chart:** (a) median-ratio barh on log axis (romance 0.03× vs baseline 1×) with CI whiskers; (b) optionally the FTC comparison as a clearly separated "real-world context" annotation, not on the same numeric axis.
- **Axes/encoding:** log-scale amount axis mandatory; annotate $109.45 [97–127] and baseline $3,661.90.
- **Denominator:** n = 2,476 romance rows; frequency side states per-account units (4.95 vs 25.57 rows/account).
- **Caveats:** frequency screening = untested hypothesis; synthetic data; MW p-value not quoted.
- **Destination:** Slide S10 (+ S16 action b); dashboard feeds `D1_anomaly_amount_profile.csv` → `anomaly_profile` (table + conditional format), `D1_anomaly_mw_effect.csv` → `anomaly_effect` (bar, median ratio, log axis).

---

### 4.4 N04 — CEO scam: the only labelled type biased toward large amounts

#### 4.4.1 Summary

- **Claim as written:** "CEO_SCAM median = 5.6x baseline (z = +17.6) - the only scam type biased toward large amounts."
- **Status:** VERIFIED (ratio exact; bootstrap CI added by validation).
- **Tier 1 (27/30) · Feeds insight I2 (CEO 5.6×, CI $14.5k–$29.0k).**
- **Evidence CSVs:** `D1_anomaly_mw_effect.csv` (v11); `V_N02N03N04_anomaly_median_mw.csv` (v12).

#### 4.4.2 What the statistics show

- n = 945; median **$20,602.13** = **5.6250×** baseline (exact); MW z = +17.65 (v12) vs +17.62 (v11) — ≤ 0.03 difference, tie-handling method, immaterial.
- **Bootstrap median CI (first disclosed by v12): [$14,529, $29,018]** — wide because n = 945; always quote "5.6×" with this interval.
- Context: 71× (fat-finger) dwarfs it, but fat-finger is operational error, not fraud; CEO is the **largest-amount fraud label**. Duplicate (0.79×), Recall (0.86×), AccountReplacement (1.09×) sit at baseline.

#### 4.4.3 Business behaviour

- **Observed:** CEO-labelled amounts centre an order of magnitude above baseline.
- **Plausible:** executive-impersonation fraud requests a business-sized wire — matches the real-world BEC pattern.
- **Hypothesis (ours):** a value-escalation rule (any payment in the CEO-label neighbourhood above ~$15k attracts secondary approval) would interact with a large share of this population — but as an untested hypothesis, not a dataset result.

#### 4.4.4 Real-world research (external — strong support)

- **SRC-01 (IC3 BEC page, VERIFIED direct):** "Business Email Compromise (BEC) is a sophisticated scam targeting both businesses and individuals performing a transfer of funds… resulting in an unauthorized transfer of funds." Response guidance: "Contact the originating Financial Institution as soon as fraud is recognized to request a recall or reversal as well as a Hold Harmless Letter or Letter of Indemnity."
- **SRC-11 (Swift GPI page, VERIFIED via Wayback 2024-11-04):** "Stop and recall" is an actual gpi post-transaction service — the operational counterpart of our CUSTOMER_RECALL label and of BEC recovery practice; "$300+ bn Sent every day on gpi", "4,000+ Financial institutions signed up".
- **SRC-04 (IC3 annual reports index, URL-verified existence):** canonical annual BEC loss statistics exist at `https://www.ic3.gov/AnnualReport/Reports/2023_IC3Report.pdf` — pull manually before quoting any number from them (PDF not machine-read in this session).
- **Strength: strong** — mechanism and recovery process both verified. (FinCEN advisory FIN-2016-A003 remains UNVERIFIED — see register §3; not cited as support.)

#### 4.4.5 Business implications

- **Fraud operations:** for CEO-type risk, the value lens works (5.6×, CI entirely above baseline) — the opposite prescription to romance (N03).
- **Treasury/payments ops:** recall windows matter — SRC-01/SRC-11 show the industry mechanism; our CUSTOMER_RECALL label (median 0.86×, n = 317) is a plausible in-dataset echo of that flow.
- **Training/controls:** executive impersonation is the fraud archetype whose *cost* concentrates in single large transfers; approval workflow design is the lever.
- **Analytics:** the CI width is the honest story — direction certain, magnitude ±$7k.

#### 4.4.6 Recommendations

- **Issue:** "5.6×" alone understates both the certainty structure and the operational action.
- **Action:** quote 5.6× with CI [$14.5k, $29.0k]; pair it with the BEC response playbook (contact FI immediately, request recall + Hold Harmless Letter; gpi Stop-and-Recall as the industry tool).
- **Rationale:** value-based screening is informative for this type; recovery speed is where losses are actually saved.
- **Evidence:** `V_N02N03N04_anomaly_median_mw.csv`; SRC-01; SRC-11.
- **Limitation:** 5.6× is an amount profile, **not** classification ability; synthetic labels; n = 945.

#### 4.4.7 Visualisation guidance

- **Chart:** median-ratio barh (log x) with bootstrap CI whiskers for all six labelled types; CEO highlighted.
- **Axes/encoding:** x = median ratio (log); dashed baseline at 1× ($3,661.90); annotate CEO $20,602.13 [14,529–29,018].
- **Denominator:** n per type printed (945 for CEO).
- **Caveats:** amount profile ≠ classification power; synthetic data.
- **Destination:** Slide S10 (+ S16 action b); dashboard feed `D1_anomaly_mw_effect.csv` → `anomaly_effect`.

---

### 4.5 N05 — Hidden hops: duration gradient + a rare but real 3-hop signal

#### 4.5.1 Summary

- **Claim as written:** "Gapped paths: median duration climbs with hidden hops (140/293/455/505 s for 1–4 hops); anomaly rate peaks at 3 hops (0.215% vs 0.071% at 1 hop)." Why-field: "Path complexity is a duration driver and a weak anomaly signal."
- **Status:** PARTIALLY VERIFIED — all cells reproduce; "driver" (causal) corrected to association; hops 4–6 not estimable.
- **Tier 2 (21/30) · Feeds insight I6 (routing duration gradient + 3-hop elevation).**
- **Evidence CSVs:** `D1_gap_extra_profile.csv` (v11); `V_N05_gap_hop_profile.csv`, `V_N05_hop3_vs_rest.csv` (v12).

#### 4.5.2 What the statistics show

- Gapped paths = 767,204 rows (7.7% of data). Hop cells n = **708,037 / 54,648 / 4,188 / 302 / 28 / 1** (1–6 hops); labelled = 503 / 29 / 9 / 0 / 0 / 0; median durations **140 / 293 / 455.5 / 505.5 / 382 / 52 s**.
- 3-hop vs rest-of-gapped two-proportion z = **3.53, p = 0.0004**; Wilson hop-3 **[0.113%, 0.408%]** vs hop-1 **[0.065%, 0.078%]** — **non-overlapping** → the elevation is statistically robust, not noise.
- Rates: hop-1 0.071%, hop-2 0.053%, hop-3 0.215%. Absolute rates are tiny everywhere (≤ 0.215%) — a 3× relative elevation of a rare event is still a rare event.
- Hops 4–6: 331 rows, 0 labelled — **no rate estimable**; display "not estimable", never "0%".

#### 4.5.3 Business behaviour

- **Observed:** monotonic duration gradient 140 → 505 s across 1–4 hops; 3-hop band carries a higher labelled rate.
- **Plausible:** each intermediary adds processing steps → longer settlement; complex chains are also where opaque behaviour concentrates.
- **Hypothesis (ours):** a "3-hop review" queue would be a low-volume, elevated-yield surface — but the elevation is 9 labelled rows in 4,188; as an operational rule it needs cost-benefit framing.

#### 4.5.4 Real-world research (external — mechanism anchor)

- **SRC-08 (CPMI Brief No 13, 27 May 2026, VERIFIED direct):** "The G20 Roadmap for enhancing cross-border payments aims to make cross-border payments cheaper, faster, more inclusive and more transparent." Speed is a **global policy KPI** — duration gradients are exactly what supervisors watch. Also: "While it is unlikely that the G20 targets will be fully met by 2027…" (context: industry is behind on speed).
- **SRC-11 (Swift GPI, VERIFIED via Wayback):** "full transparency over where a payment is at any given moment" — hidden hops are precisely the visibility gap gpi-style infrastructure addresses.
- Chain-length benchmarks (CPMI correspondent-services statistics) were **not verified** this session — present our gradient as dataset-derived, with SRC-08/SRC-11 as the industry frame.
- **Strength: medium.**

#### 4.5.5 Business implications

- **Operations:** duration KPIs should be reported *by hop count* — a single network-wide median (56 s, F03) hides the 3.6× spread across complexity bands.
- **Transparency:** hidden hops are recoverable in this data (F02 identity: one '…' marker per hidden hop, 0 exceptions), so hop-count monitoring is feasible here in a way that often is not in production feeds.
- **Fraud:** 3-hop elevation is a *weak but real* screening signal — worth a watchlist, not a rule.
- **Presentation:** "driver" language must not appear; the association phrasing is already strong enough to carry the slide.

#### 4.5.6 Recommendations

- **Issue:** causal wording + invisible small-cell caveat could mislead both judges and dashboard users.
- **Action:** publish the duration-by-hop ladder and 3-hop CI pair; annotate hops 4–6 as "not estimable (n = 331, 0 labelled)".
- **Rationale:** every number reproduces; the corrected association wording keeps the claim airtight.
- **Evidence:** `V_N05_gap_hop_profile.csv`, `V_N05_hop3_vs_rest.csv`.
- **Limitation:** observational, within gapped rows only (7.7% of data); no causation; absolute rates ≤ 0.215%.

#### 4.5.7 Visualisation guidance

- **Chart:** combo — bars = median duration by hop count; line = labelled rate with Wilson CI whiskers (hops 1–3); hops 4–6 shown as "not estimable".
- **Axes/encoding:** x = hidden-hop count (1–6, categorical); left y = seconds; right y = rate %; annotate z = 3.53, p = 0.0004 and the two Wilson intervals.
- **Denominator:** per-hop n printed under the axis (708,037 / 54,648 / 4,188 / …).
- **Caveats:** association, not causation; gapped rows only; rare-event framing (≤ 0.215%).
- **Destination:** Slide S08; dashboard feed `D1_gap_extra_profile.csv` → `gap_profile` (combo bar + line).

---

### 4.6 N06 — Calendar patterns: big volume effects, no weekend risk signal

#### 4.6.1 Summary

- **Claim as written:** "Peak 2023-06-23 (220,212 rows); weekend volume about 1/3 of weekday; Sunday consistently above Saturday. Weekend anomaly rate 0.0744% vs weekday 0.0695% (Wilson CIs overlap - suggestive, not significant)."
- **Status:** VERIFIED (every number reproduces; honest ns-caveat strengthened: z = 1.84, p = 0.0665).
- **Tier 3 (18/30) · Not in the final 7 insights — baseline/context material for dashboards.**
- **Evidence CSVs:** `D2_daily_series.csv`, `D2_dow_totals.csv`, `D5_wilson_intervals.csv` (v11); `V_N06_daily_series_fresh.csv`, `V_N06_weekend_vs_weekday.csv`, `V_N06_sunday_vs_saturday_by_week.csv` (v12).

#### 4.6.2 What the statistics show

- 93 days (2023-04-30 → 2023-07-31), Σ = 10,000,000, **0 row-level mismatches** against the v11 daily series; April contributes a single day (Apr 30, 6,161 rows) — monthly views must normalise.
- Peak 2023-06-23 = 220,212 rows (Friday). Weekend vs weekday volume: **41,425 vs 134,569 rows/day** (Sat 434,935; Sun 683,541).
- **"Sunday > Saturday" is within-week:** 13/13 calendar weeks (daily values do overlap across weeks — min Sunday 33,871 < max Saturday 52,092).
- Weekend labelled rate 832/1,118,476 = **0.0744% [0.0695, 0.0796]** vs weekday 6,174/8,881,524 = **0.0695% [0.0678, 0.0713]**; two-proportion **z = 1.84, p = 0.0665 → not significant**; CIs overlap.
- Caveats: UTC day boundaries; uplift ≈ 0.005 pp — practically negligible even if significant.

#### 4.6.3 Business behaviour

- **Observed:** a strong weekly volume cycle; a rate difference that does not clear the significance bar.
- **Plausible:** business-day settlement cycle produces the volume shape.
- **Hypothesis (ours, and deliberately weak):** weekend staffing is a *volume* question, not a *risk* question — no action follows from the rate comparison.

#### 4.6.4 Real-world research (external — honest gap)

- **No direct benchmark verified.** SRC-09 (CPMI Brief No 12, URL-verified existence only) shows calendar patterns are a normal industry phenomenon, but it is **not** a weekend-risk benchmark and must not be cited as one.
- Presentation posture: "we found no evidence of elevated weekend risk in this dataset" — a clean negative, stated as dataset-derived.
- **Strength: weak (context only).**

#### 4.6.5 Business implications

- **Operations:** capacity/staffing baselines (≈ 134.6k weekday vs 41.4k weekend rows/day) are the useful output.
- **Dashboard:** hour×dow heatmap (fig13/`D2_hour_dow_wide.csv`) is a strong seasonal visual; anomaly-rate line should sit on its own scale.
- **Analytics:** keep UTC boundaries explicit; normalise April (single day).
- **Presentation:** tier 3 — one bullet with the caveat; never a "weekend risk" headline.

#### 4.6.6 Recommendations

- **Issue:** a tempting-but-unsupported "weekend anomaly uplift" narrative.
- **Action:** present volume calendar as baseline context; state the rate difference as not significant (z = 1.84, p = 0.067).
- **Rationale:** verified numbers + honest ns-caveat are already slide-ready; the uplift narrative would not survive scrutiny.
- **Evidence:** `V_N06_weekend_vs_weekday.csv`, `V_N06_sunday_vs_saturday_by_week.csv`.
- **Limitation:** UTC timestamps; single 93-day synthetic window; no repeat-year comparison possible.

#### 4.6.7 Visualisation guidance

- **Chart:** daily bars with weekend highlighting + labelled-rate line; hour×dow heatmap as secondary.
- **Axes/encoding:** annotate peak day (2023-06-23, 220,212); weekend shading; rate axis zoomed with CI bands shown overlapping.
- **Denominator:** daily n; weekend/weekday pooled n (832/1,118,476 vs 6,174/8,881,524) printed on the comparison.
- **Caveats:** not significant; UTC; April = 1 day; "Sunday > Saturday" is within-week (13/13).
- **Destination:** Slide S12; dashboard feeds `D2_daily_series.csv` → `daily_volume`, `D2_hour_dow_wide.csv` → `hour_dow` (matrix heatmap).

---

### 4.7 N07 — Network structure: no dominant hub, strong relationship reuse

#### 4.7.1 Summary

- **Claim as written:** "8,392 ordering / 8,266 beneficiary BICs; HHI 0.0020 / 0.0027 (fragmented), Gini 0.86 / 0.88; top-10 carry 9.0% / 11.3% of rows. 1,293,631 distinct pairs; 93.3% of rows occur in repeat pairs."
- **Status:** VERIFIED (all values reproduce exactly; wording clarified — reuse ≠ dominance, repetition ≠ risk).
- **Tier 1 (24/30) · Feeds insight I4 (relationship web).**
- **Evidence CSVs:** `D3_bic_concentration_summary.csv`, `D3_pairs_top20_count.csv`, `D3_repeat_pair_share.csv` (v11); `V_N07_bic_concentration_recalc.csv`, `V_N07_pairs_recalc.csv`, `V_N07_accounts_recalc.csv` (v12).

#### 4.7.2 What the statistics show

- HHI **0.00198 / 0.00269** (ordering/beneficiary) — no single-institution dominance; Gini **0.8620 / 0.8815** — high skew *across the many*; top-1 1.54%/1.69%; top-10 8.95%/11.30%; top-50 ≈ 36–39%.
- Pairs: **1,293,631** distinct (ordering BIC, beneficiary BIC); **93.3%** of rows occur in pairs repeating ≥ twice; mean ≈ 7.7 rows/pair, **median 1** (670,464 pairs occur once; 623,167 repeat pairs carry 93.3% of rows).
- Distinct accounts: 391,132 ordering / 2,590,877 beneficiary (6.6×) — counts recomputed and verified in v12, but their **interpretation** (N08) stays AWAITING VALIDATION (§6).
- Key distinction: **node concentration** (low — HHI) vs **pair reuse** (high — 93.3%); a "dominant hub" claim confuses the two and would be wrong.

#### 4.7.3 Business behaviour

- **Observed:** fragmented institution landscape; persistent, reused relationships.
- **Plausible:** correspondent relationships are contractual and stable — reuse is the designed behaviour of the system.
- **Hypothesis (ours):** monitoring economics favour pair-level aggregation (1.29M pairs; repeat pairs carry 93.3% of rows) over node-level views (8k+ BICs); behaviour change in a pair is the natural anomaly unit.

#### 4.7.4 Real-world research (external — mechanism anchor)

- **SRC-10 (FATF, Guidance on Correspondent Banking Services, VERIFIED via Wayback):** "Correspondent Banking relationships are essential in the global payment system and vital to international trade and the global economy as a whole…" and on de-risking: "financial institutions have increasingly decided to avoid, rather than to manage, possible money laundering or terrorist financing risks… This so-called 'de-risking' practice has negatively impacted correspondent banking… De-risking can result in financial exclusion, less transparency and greater exposure to money laundering and terrorist financing risks."
- Reading for us: the **relationship** is the industry's unit of analysis and of risk management — our pair-level recommendation is aligned, and the de-risking warning cautions against wholesale "cut the node" responses.
- Network-topology literature (Bech & Atalay 2010; Soramäki et al. 2007) remains UNVERIFIED — not cited.
- **Strength: medium.**

#### 4.7.5 Business implications

- **Network monitoring:** pair-level watchlists (top-20 pairs by count/value are in the feed) are the actionable surface.
- **KYC/relationship management:** concentration risk lives in relationships, not single institutions; de-risking-style node exits are the wrong first response.
- **Dashboard:** pairs visual (barh) + concentration grouped bars; avoid any "hub" styling.
- **Presentation:** "a web of reused relationships, not a hub-and-spoke" — accurate and memorable.

#### 4.7.6 Recommendations

- **Issue:** "93.3% repeat" could be misread as suspicious behaviour or hub dominance.
- **Action:** always attach the definition (repeat = count ≥ 2; mean ≈ 7.7 rows/pair, median 1 — reuse is structural) and the HHI (no dominance).
- **Rationale:** both facts together are the correct, defensible story.
- **Evidence:** `V_N07_pairs_recalc.csv`, `V_N07_bic_concentration_recalc.csv`.
- **Limitation:** repetition partly structural; pair concentration by value (not just count) is a sensible next probe.

#### 4.7.7 Visualisation guidance

- **Chart:** top-15/20 pairs barh + concentration grouped bars (top-1/5/10/50 shares, both sides).
- **Axes/encoding:** pairs by row count (and optionally value); annotate 93.3%, mean ≈ 7.7 rows/pair (median 1), HHI 0.0020/0.0027.
- **Denominator:** 1,293,631 pairs; 8,392/8,266 BICs printed.
- **Caveats:** repeat = count ≥ 2 (structural); no risk meaning from repetition alone; account asymmetry numbers belong to N08 (awaiting validation).
- **Destination:** Slide S13 (+ S16 action c); dashboard feeds `D3_pairs_top20_count.csv` → `top_pairs` (barh), `D3_bic_concentration_summary.csv` → `bic_conc` (grouped bar).

---

## 5. Audit findings F01–F09 — business review (audit-verified)

The F-series is the **credibility layer**: rule-chain closure, data-engineering hazards and structural definitions. Scores: Tier 2 = F01, F02, F04, F06, F08 (23/30); Tier 3 = F03, F05, F07, F09.

### 5.1 F01 — Classification structure (Tier 2)
Direct 6,323,280 (63.2%) / Indirect 3,260,758 (32.6%) / Covered 415,962 (4.2%); type × participant count V = 0.7071 (combos 56.04/15.15/6.11/22.71%). **Implication:** type is a routing-structure dimension — segment operations by it, not risk (pairs with N01's negative result). Slide S05; feed `D1_type_participants_contingency.csv`.

### 5.2 F02 — Hidden-hop identity (Tier 2)
On all 767,204 gapped paths, '…' markers = hidden-hop count exactly, 0 exceptions. **Implication:** path complexity is *measurable*, so the N05 gradient is monitorable — this identity is what makes hop-count analytics legitimate. Slide S07.

### 5.3 F03 — Duration anchors (Tier 3)
Median 56 s (bootstrap CI 55–57); min 2 s (2,098 rows); max 21,649 s; p95 3,403 s, p99 5,293 s. **Implication:** the robust centre/tail anchors every duration KPI card; note the audit MANIFEST correction (R7 "4 s" → 2 s). Slides S03/S08.

### 5.4 F04 — FX rule closes exactly (Tier 2)
Σ predicted = Σ observed = 12,045,967 conversions, 0 exceptions, alphabetical NR tie-break (AUD); EUR alternative = 3 rows (disclosed). **Implication:** the currency chain is fully explainable — audit-ready accounting; the tie-break is convention-dependent and must be labelled as such. Slide S06; feeds insight I7.

### 5.5 F05 — `keep_default_na=False` hazard (Tier 3)
Home-currency map = 228 rows; Namibia "NA" → NAD (n = 2,677); pandas default NA handling silently corrupts this. **Implication:** a concrete, demonstrable data-governance point — one wrong flag changes a country's data. Slide S06 (+ S16 governance); feeds insight I7.

### 5.6 F06 — Endpoint mismatch KPI (Tier 2)
499,265 rows (4.99%) mismatch between ORDERING_BIC8 and the path's first segment; 95.17% of mismatches are country-different; path endpoint absent in 99.59%. **Implication:** the visible path disagrees with endpoints often enough to be a standing routing-integrity KPI — a dashboard-ready metric with a clean definition. Slide S07.

### 5.7 F07 — Analysis window (Tier 3)
93 days (2023-04-30 → 2023-07-31); April = single day (6,161 rows); Sat 434,935 vs Sun 683,541. **Implication:** defines every temporal claim's scope; month-level views must normalise (audit fig10). Slides S03/S12.

### 5.8 F08 — Fat-finger value concentration (Tier 2)
FF 1,940 labelled; 57.63% ≥ $100k; 39.64% ≥ $1M; FF rows ≥ $100k carry **18.0% of all payment value**; genuine max $1,395,062,089.32 on a band boundary (disclosed). **Implication:** risk reporting must use medians/quantiles; merges with N02 into insight I1. Slide S11.

### 5.9 F09 — IBAN-prefix broad vs strict (Tier 3)
RH1 quantifies IBAN-prefix match rates broad vs strict by group. **Implication:** supports account-integrity checks in the dashboard; strict/broad definitions must accompany any displayed rate. No dedicated slide — carry as an S16 governance bullet or Q&A backup.

---

## 6. N08–N10 — AWAITING VALIDATION (do not present as confirmed)

These findings have **not** passed an independent validation round. Presentation rule: if used at all, label **"preliminary — awaiting validation"**; never cite them as support for another claim; exclude from KPI cards.

| ID | Content as written | Validation state | Handling |
|---|---|---|---|
| **N08** | Account asymmetry: 391,132 ordering vs 2,590,877 beneficiary accounts (6.6×) — "few repeat senders, many one-off receivers" | **Counts** were recomputed in v12 (`V_N07_accounts_recalc.csv`) and match; the **interpretation** (asymmetry behaviour, dashboard design claim) is not validated | Counts may be shown descriptively inside S13 with a "counts verified; interpretation pending" chip; the 6.6× narrative stays out of Tier 1–3 messaging |
| **N09** | Extreme heavy tail: skew 1,108, kurtosis 1.45M; p99 $1.22M, p99.9 $8.10M, max $15.66B; round-1000 amounts 1.94% | Not re-validated | S14 may show the distribution **as descriptive** ("label: descriptive — not yet re-validated"); skew/kurtosis numbers stay off slides |
| **N10** | Anomaly rate by conversion level: 0 conversions 0.040% vs 1–3 conversions 0.073–0.080% (≈ 2× at 3+) | Not re-validated | Hold out of slides and dashboard "insight" layer; acceptable as an optional filter dimension after validation |

Recommended next step: fold N08–N10 into a v13 validation pass (same independent-recomputation protocol), then re-tier them.

---

## 7. Cross-cutting limitations (applies to every assessment above)

1. **Synthetic data.** All statistics describe generator behaviour; external sources anchor real-world *mechanisms* only. No statistic in this pack may be presented as a real SWIFT-network property.
2. **Observational design.** Every association (N01, N05, N06, N07, N10) is cross-sectional; no causal claim is licensed.
3. **Label sparsity.** 7,006/10,000,000 rows labelled (0.070%); small labelled groups carry wide bootstrap CIs — always quote them.
4. **Single-validator status.** N01–N07 validated by one independent pass (59/62 PASS); a teammate re-run of `build/v12_validate.py` on a fresh environment is the recommended second check.
5. **Wording discipline is part of the deliverable.** The corrected wordings in §2.2 are mandatory on slides and in the dashboard; deviations reintroduce the exact errors the validation round eliminated.
