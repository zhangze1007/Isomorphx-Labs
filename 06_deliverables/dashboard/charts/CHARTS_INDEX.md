# Dashboard chart set — index

**Built:** 2026-11-18 · **Script:** [`../build_charts.py`](../build_charts.py) · **Owner:** Zhang Ze (numbers), Cheryl (Power BI / deck placement)

15 publication-ready charts + one contact sheet, all 16:9 (13.333 × 7.5 in at 200 dpi ≈ 2667 × 1500 px), Segoe UI, white background. Every chart is generated from committed feed CSVs or validation evidence — **never** from the raw 4.6 GB source CSV.

---

## 1. Chart inventory

| File | Dashboard page | Deck page | On-chart claim | Source CSV(s) | Status chip |
|---|---|---|---|---|---|
| `A1_rate_cis.png` | A · Overview & credibility | D04 | The labelled rate is stable — and very small | `D5_wilson_intervals.csv`; `V_validation_summary.json` | `VERIFIED (v12) · N02/N06` |
| `A2_validation_scorecard.png` | A · Overview & credibility | D04 | Validation: 59 of 62 checks pass — and the exceptions are disclosed | `V_validation_summary.json`; `VALIDATION_REPORT_N01_N07.md` | `VERIFIED (v12)` |
| `B1_daily_volume_rate.png` | B · Volume & calendar | D11 | Calendar shapes volume — not the labelled rate | `D2_daily_series.csv`; `V_N06_weekend_vs_weekday.csv` | `VERIFIED (N06) · AUDIT-VERIFIED (F07)` |
| `B2_hour_dow_heatmap.png` | B · Volume & calendar | D11 | Hour-of-day and day-of-week shape operational volume | `D2_hour_dow_wide.csv`; `D2_dow_totals.csv` | `AUDIT-VERIFIED (F07)` |
| `B3_weekend_compare.png` | B · Volume & calendar | D11 | Weekend volume is lower — the labelled rate is not significantly different | `V_N06_weekend_vs_weekday.csv`; `D5_wilson_intervals.csv` | `VERIFIED (N06)` |
| `C1_type_labelled_rate.png` | C · Anomaly lenses | D05 | Transaction type changes structure — not labelled risk | `D1_type_anomaly_contingency.csv`; `D1_type_participants_contingency.csv`; `V_N01_effect_summary.csv` | `PARTIALLY VERIFIED — corrected wording (N01)` |
| `C2_type_anomaly_matrix.png` | C · Anomaly lenses | D05 | Label mix varies — but every type × label rate is tiny | `D1_type_anomaly_contingency.csv`; `V_N01_effect_summary.csv` | `PARTIALLY VERIFIED — corrected wording (N01)` |
| `C3_median_ratio_ci.png` | C · Anomaly lenses | D10 | Amount profiles separate the labels — value screening works for CEO and fat-finger | `V_N02N03N04_anomaly_median_mw.csv`; `D1_anomaly_amount_profile.csv` | `VERIFIED (N02/N04) · PARTIALLY VERIFIED (N03)` |
| `D1_amount_histogram.png` | D · Value & tail | D09 | The extreme tail is where the labelled anomalies concentrate | `D4_log_amount_histogram.csv`; `V_N02_fatfinger_concentration.csv`; `V_N02_top100_composition.csv` | `AUDIT-VERIFIED (F08) · VERIFIED (N02)` |
| `D2_threshold_enrichment.png` | D · Value & tail | D09 | Enrichment appears only at the extreme tail | `V_N02_labeled_share_by_threshold.csv`; `V_N02_fatfinger_concentration.csv` | `VERIFIED (v12, N02)` |
| `D3_top100_composition.png` | D · Value & tail | D09 | 88 of the top 100 amounts are labelled fat-finger | `V_N02_top100_composition.csv`; `D4_top100_amounts.csv` | `VERIFIED (N02)` |
| `D4_currency_profile.png` | D · Value & tail | — (context only) | Five currencies cover most rows — medians vary by currency | `D4_currency_profile.csv` | `DESCRIPTIVE — context` |
| `E1_top_pairs.png` | E · Network & routing | D12 | The busiest relationships are reused pairs | `D3_pairs_top20_count.csv`; `D3_repeat_pair_share.csv`; `V_N07_pairs_recalc.csv` | `VERIFIED (N07)` |
| `E2_concentration.png` | E · Network & routing | D12 | Concentration is low on both sides — no dominant node | `D3_bic_concentration_summary.csv`; `V_N07_bic_concentration_recalc.csv` | `VERIFIED (N07)` |
| `E3_gap_hop.png` | E · Network & routing | D08 | Duration rises with hidden hops — an association, not causation | `V_N05_gap_hop_profile.csv`; `V_N05_hop3_vs_rest.csv`; `D1_gap_extra_profile.csv` | `VERIFIED (hop 1/2) · PARTIALLY VERIFIED (N05 wording)` |

`00_contact_sheet.png` is a generated 3-column overview for review only — **do not place it in the deck or dashboard**.

---

## 2. Page plan coverage

| Page | Purpose | Charts | Deck pages |
|---|---|---|---|
| **A · Overview & credibility** | Trust in one glance | A1, A2 | D03–D04, D13 |
| **B · Volume & calendar** | Capacity baseline — **not** a risk page | B1, B2, B3 | D11 |
| **C · Anomaly lenses** | Why one filter cannot work | C1, C2, C3 | D05, D10 |
| **D · Value & tail** | The headline page | D1, D2, D3, D4 | D09 |
| **E · Network & routing** | Relationships and complexity | E1, E2, E3 | D06, D08, D12 |

D06 (visible vs hidden route segments, endpoint mismatch) is audit-sourced (`R4`, `R19`), not feed-sourced; it has no chart in this set. See §4.

---

## 3. Wording and encoding guardrails (already baked in)

- **N01:** Cramér's V = 0.0032 is called a **"practically negligible association"** — never "independent of transaction type".
- **N03:** Romance scam is **"small-amount"** ($109.45 median, 0.0299× baseline). The frequency hypothesis is *not* charted: the probe shows 4.95 rows per ordering account vs 25.57 baseline (below average).
- **N04:** CEO scam is the large-amount label: 5.6250× baseline, bootstrap CI [$14,529, $29,018], n = 945.
- **N05:** hop 3 is an **association** (0.215% [0.113–0.408], z = 3.53, p = 0.0004); hops 4–6 are labelled **"not estimable"** (n = 331, 0 labelled), never "0%".
- **N06:** weekend/weekday difference is **not significant** (z = 1.84, p = 0.067); calendar is a capacity signal.
- **N07:** **"reuse is the norm"**, not "dominant hub". E1 shows 1,293,631 distinct pairs, 623,167 repeat pairs, 93.3% of rows in repeat pairs, **mean ≈ 7.7 rows per pair**.
- **Unlabelled ≠ normal:** D1 says large amounts are not anomalies by themselves; D3 discloses the 12 unlabelled top-100 rows.
- **Denominators:** every rate prints `n / N` or the denominator in the annotation; every amount axis is log.
- **Synthetic-data footer** on every chart.

---

## 4. Corrections log and pending items

### 2026-11-18 — mean/median correction on pair reuse

`V_N07_pairs_recalc.csv` proves `median_rows_per_pair = 1.0`, while `10,000,000 / 1,293,631 = 7.7302` is the **mean**. Earlier text that said "median ≈ 7 rows per pair" confused mean with median. Corrected in this repository:

- `README.md` §I4
- `05_business_insights/01_EXECUTIVE_SUMMARY.md` (I4 row)
- `05_business_insights/02_FINDING_BY_FINDING_ASSESSMENT.md` (§4.7.2, §4.7.3, §4.7.6, §4.7.7)
- `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md` (D12 numbers and action c)
- `05_business_insights/06_POWER_BI_INSIGHT_HANDOVER.md` (top-pairs caption)
- `04_validation_and_outline/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` (D12 on-slide copy: now "Average reuse is approximately 7.7 records per pair; median 1 (most pairs occur once).")

The **frozen v12 validation report is not edited**. Its N07 text already says "mean of ~7.7 rows/pair" and refers to the v12 median output for context — no contradiction.

**Correct framing:** the typical distinct pair occurs once (median 1), but those one-off pairs carry only 6.7% of rows; 93.3% of rows sit in the 623,167 repeat pairs. Relationship reuse is therefore the norm **by row volume**, not by pair count.

### Pending — do not chart yet

- **N08–N10 and the 494-pair Romance definition** remain `REPORTED — artifact pending` until Yee Syuen's script, output CSV and short report are committed. No chart in this set uses them.
- **`321,148` gapped records** with no comparable visible adjacent BIC pair appears only in the workbook; it is not in committed audit evidence. Verify against `R4`/`R19` before D06 goes final. Not charted.
- **D06 endpoint mismatch** (4.99% endpoint mismatch, 95.17% country-different) is in the audit package; no feed CSV backs it, so no chart is generated here.

---

## 5. Build

From the repository root (or anywhere):

```powershell
python 06_deliverables/dashboard/build_charts.py
```

- **Reads only** `03_analysis_extension/evidence/*.csv` and `04_validation_and_outline/validation_evidence/*.csv`.
- **Writes** `06_deliverables/dashboard/charts/*.png` and regenerates `00_contact_sheet.png`.
- **Deterministic:** no sampling or random seeds; bootstrap CIs are read from the validation CSVs, not recomputed.
- **Requirements:** Python 3.12, pandas, numpy, matplotlib, Pillow. Segoe UI is used when installed; the script falls back to DejaVu Sans elsewhere.
- Expected console output lists all 15 charts plus the contact sheet, ending in `done.`

Do not hand-edit a PNG. Change the script, rerun it, and commit the script and the regenerated PNGs together.
