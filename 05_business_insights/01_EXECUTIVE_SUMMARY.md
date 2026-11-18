# Executive Summary — UMDAC Datathon 2026 Business Insight Assessment

**Built:** 2026-11-17 · **Author:** Business Analyst
**Inputs:** Audit Package (F-series, audit-verified) · Analysis Extension v11 (N01–N10) · Validation Report v12 (N01–N07, 59/62 checks PASS, 0 NOT VERIFIED) · Real-world source register (SRC-01…SRC-11; 11 verified, 5 unverified candidates excluded from citation)
**Companions:** `02_FINDING_BY_FINDING_ASSESSMENT.md` (per-finding detail) · `03_REAL_WORLD_RESEARCH.md` · `04_BUSINESS_INSIGHT_MATRIX.xlsx` · `05_SLIDE_CONTENT_HANDOVER.md` · `06_POWER_BI_INSIGHT_HANDOVER.md`

**Standing reminder:** the dataset is **synthetic** ("fictitious payment data"). All statistics below describe the generator's behaviour — they are never real SWIFT-network statistics. External sources are used only to anchor real-world mechanisms.

---

## 1. Overall assessment

The team's evidence base is unusually strong for a datathon entry: **10,000,000 rows verified by five independent readers on byte-identical files**, a **closed rule chain** (FX reconstruction with 0 exceptions; hidden-hop identity with 0 exceptions), **19 findings** (F01–F09 audit-verified; N01–N07 independently validated), and a source register in which **every externally quoted item is verified or explicitly marked unverified**.

Our strongest material is not "we found fraud patterns" — it is **"we know exactly where the risk-relevant structure lives, we can prove how we know, and we are precise about what we cannot claim."** The final selection leans into that.

## 2. The seven selected insights (locked)

Six criteria scored each finding (evidence reliability, business relevance, practical significance, originality, presentation clarity, research support; totals in `04 → PRIORITISATION`). The final set contains **seven** insights — the eighth candidate (N06, weekend pattern) was deliberately kept as context because its risk reading is not statistically significant; an attractive narrative cannot compensate for weak evidence.

| # | Insight | One-line statement | Key numbers (all validated) | Status | Findings | Slide | PBI feed |
|---|---|---|---|---|---|---|---|
| **I1** | **The extreme tail is the anomaly population** | A ~0.011% sliver of rows moves 18% of all value, and the labelled anomalies sit exactly there | 88% of top-100 amounts labelled (all fat-finger; Wilson [80.2, 93.0]); 54% of rows ≥ $100M labelled (162/299); FF rows ≥ $100k = 18.0% of total value | VERIFIED | N02 + F08 | S11 | `top100`, `amount_hist` |
| **I2** | **CEO scam is the large-amount fraud** | The only fraud label biased toward large amounts — value screening works here | median $20,602.13 = 5.6250× baseline $3,661.90; bootstrap CI [$14,529, $29,018], n = 945 | VERIFIED | N04 | S10 | `anomaly_effect` |
| **I3** | **Romance scam rows are small-amount — and not "high-frequency"** | Value filters are blind to this type; frequency screening remains an untested hypothesis | median $109.45 = 0.0299× [CI $97.02–$127.01], n = 2,476; 4.95 rows/account vs 25.57 baseline (below average) | PARTIALLY VERIFIED (corrected wording) | N03 | S10 | `anomaly_profile` |
| **I4** | **A web of reused relationships, not a hub** | Monitor pairs, not nodes — reuse is the norm; no dominant hub exists | HHI 0.0020/0.0027; Gini 0.86/0.88; 1,293,631 pairs; 93.3% of rows in repeat pairs (median ≈ 7 rows/pair) | VERIFIED | N07 | S13 | `top_pairs`, `bic_conc` |
| **I5** | **There is no type shortcut** | Anomaly labels are practically unrelated to transaction type — filtering by type yields nothing | Cramér's V = 0.0032 (labels × type) vs V = 0.7071 (type × participants) | PARTIALLY VERIFIED (corrected wording) | N01 + F01 | S15 | `type_anomaly` |
| **I6** | **Complexity has a price: the duration ladder** | Median settlement climbs 140 → 505 s with hidden hops, and the 3-hop band carries a rare but statistically real anomaly elevation | hop-3 rate 0.215% [0.113, 0.408] vs hop-1 0.071%; z = 3.53, p = 0.0004; hops 4–6 not estimable | PARTIALLY VERIFIED (corrected wording) | N05 (+ F02, F03) | S08 | `gap_profile` |
| **I7** | **The credibility frame** | Every number survives adversarial re-checks — the rule chain closes | 5 readers → 10,000,000 rows; FX Σ predicted = Σ observed = 12,045,967, 0 exceptions; '…' identity 0 exceptions; validation 59/62 PASS | AUDIT-VERIFIED + VERIFIED | F02, F04, F05 (+ Stage-2) | S01, S04, S06 | narrative (no feed) |

Supporting/context material (Tier 2–3, on slides but not headline): F06 endpoint-mismatch KPI (4.99%, 95.17% country-different), F03 duration anchors (median 56 s, 2 s–21,649 s), F07 window (93 days, April = 1 day), F09 IBAN broad-vs-strict, and **N06 calendar patterns as baseline only** (weekend rate difference **not significant**, z = 1.84, p = 0.067).

## 3. What was deliberately left out — and why

- **N06 as a "weekend risk" story** — not significant (p = 0.067) and practically negligible (0.005 pp). It appears as a capacity/staffing baseline, never as risk.
- **N08–N10 (AWAITING VALIDATION)** — account-asymmetry narrative, heavy-tail moments, conversion-level rates. Counts of N08 were recomputed (verified) but the interpretation is unvalidated; N09/N10 not re-checked. Usable only with a "preliminary" chip; excluded from headlines. Recommended for a v13 validation pass.
- **Unverified external candidates** (FinCEN FIN-2016-A003, CPMI correspondent-services statistics, network-topology papers, named fat-finger incidents) — none may be quoted as support; see `03_REAL_WORLD_RESEARCH.md` §3.

## 4. Business implications at portfolio level

1. **Two-lane monitoring model.** Lane A — extreme-tail value watchlist (≥ $100M automatic, top-100 daily review; ~3 rows/day): highest yield, trivial volume (I1). Lane B — behavioural monitoring below the tail: type filters are worthless (I5); the useful dimensions are amount profile per label (I2 vs I3), hidden-hop complexity (I6), and relationship pairs (I4).
2. **Type-specific lenses are mandatory.** One threshold cannot serve all labels: 71×/5.6×/0.03× median profiles demand different screening logic per type (N02/N04/N03).
3. **Pair-level is the natural unit.** With HHI ≈ 0.002 and 93.3% pair reuse, relationship behaviour change — not node identity — is the monitorable signal (I4); de-risking-style node exits are the wrong response (SRC-10).
4. **Operational complexity is measurable and priced.** The duration ladder gives capacity planning a complexity-adjusted KPI set (I6), consistent with the G20 cross-border payments speed agenda (SRC-08).
5. **Governance guardrails are part of the product.** `keep_default_na=False` (F05), no Excel round-trips (row cap is not a data property), medians/log axes everywhere (F08/N09), status chips on every number (I7).

## 5. Limitations (state on the deck, per outline S17)

- Synthetic dataset — mechanism-level, not real-world-frequency, conclusions.
- Observational associations only; no causal claims anywhere.
- Label sparsity: 7,006/10M (0.070%); small-group CIs quoted throughout.
- N01/N03/N05 carry corrected wordings that are **mandatory** on slides ("practically negligible association"; "small-amount, not high-frequency"; "association, not driver"; hops 4–6 not estimable).
- Single-validator pass to date; N08–N10 awaiting validation.

## 6. Presentation direction

- **Narrative arc (mirrors the existing 17-slide outline):** credibility first (S01–S04) → structure (S05–S07) → behaviour (S08–S12) → network (S13–S14) → consolidation (S15) → operating model (S16) → honest limits (S17).
- **Lead with I1 (S11)** — the strongest verified statistic in the pack; **land on S15/S16** — the "so what" and the operating model.
- **Wording discipline:** every slide carries a status chip; the three PARTIALLY VERIFIED findings use corrected wording only; the romance slide never says "high-frequency".
- **Real-world anchoring:** one verified source per mechanism (FTC for romance, IC3 for CEO/BEC, BCBS for operational risk, CPMI/Swift GPI for speed & transparency, FATF for the relationship frame) — cited by SRC-ID from `03_REAL_WORLD_RESEARCH.md`.

## 7. Handover map

| Teammate | Deliverable | Entry point |
|---|---|---|
| **Shelley (slides)** | `05_SLIDE_CONTENT_HANDOVER.md` | Slide-by-slide content, mirroring S01–S17 of the Preliminary Slide Outline (no competing structure) |
| **Cheryl (Power BI)** | `06_POWER_BI_INSIGHT_HANDOVER.md` | 5 dashboard sections mapped to the 12 PBI_FEED CSVs |
| **Yee Syuen (analysis)** | next validation round | N08–N10 (v13 protocol), pair-level romance frequency probe (N03 hypothesis) |
