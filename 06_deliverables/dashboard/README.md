# Analytical Dashboard — TEAM Σ ISOMORPH X (`8 Pages + Power BI .pbix`)

- **Final Dashboard PDF:** [`Sigma_IsoMorph_X_Dashboard_FINAL.pdf`](./Sigma_IsoMorph_X_Dashboard_FINAL.pdf) (`2.90 MB`, 8 pages)
- **Interactive Power BI File:** [`Sigma_IsoMorph_X_Dashboard.pbix`](./Sigma_IsoMorph_X_Dashboard.pbix) (`480 KB`, fed by the 12 validated CSV tables in [`../../03_analysis_extension/evidence/`](../../03_analysis_extension/evidence/))
- **Page-by-Page Previews:** [`preview/dash_p01.png`](./preview/dash_p01.png) through [`preview/dash_p08.png`](./preview/dash_p08.png)
- **Reproducible Source & Build Scripts:** [`src/build_dashboard_final_v3.py`](./src/build_dashboard_final_v3.py) · [`src/build_charts_dashboard_final.py`](./src/build_charts_dashboard_final.py) · [`src/dashboard_final_v3.html`](./src/dashboard_final_v3.html)

---

## Dashboard Page Index (`D1` to `D8`)

| Page | Feature Group / Focus | Headline Claim & Reconstructed Business Rule | Primary Evidence CSV Feeds | Verification Chip |
| :---: | :--- | :--- | :--- | :--- |
| **D1** | **Executive Overview** | 10M synthetic payments across 93 days (`30 Apr–31 Jul 2023 UTC`); `7,006` labelled rows (`0.0701%`); `59/62` single-validator `v12` checks passed; `12,045,967 = 12,045,967` FX closure (`NR → AUD`). | `V_validation_summary.json`, `D2_daily_series.csv`, `D5_wilson_intervals.csv` | `MIXED · 59/62 PASS (v12)` |
| **D2** | **Transaction Type** (`TRANSACTION_TYPE`) | Type is structural (`Direct` = 2 participants; `Indirect/Covered` ≥ 3, `V = 0.7071`), not a risk shortcut (`V = 0.0032` with anomaly labels). | `D1_type_anomaly_contingency.csv`, `V_N01_effect_summary.csv` | `PARTIALLY VERIFIED (N01)` |
| **D3** | **Routing & Duration** (`BIC8_PATH`, `TOTAL_DURATION`) | `hidden_hops = count("..." in BIC8_PATH)` closes on all `767,204` gapped rows (`831,251` hops, `0` exceptions); median duration rises non-linearly from `140.0 s` (1 hop) to `505.5 s` (4 hops); hop-3 rate `0.215%` (`z = 3.53`). | `R4_dots_vs_extra_gapped.csv`, `V_N05_gap_hop_profile.csv` | `AUDIT-VERIFIED (F02) · PARTIAL (N05)` |
| **D4** | **Currencies & FX Rule** (`CURRENCY_CODE`, `FX_PATH`) | On `9,232,796` continuous paths, FX triggers iff `home_ccy(bank_i) ≠ home_ccy(bank_{i+1})` using the 228-row Direct-ordering mode map (`12,045,967 = 12,045,967`, `0` exceptions under `NR → AUD`). | `R11_fx_rule_exceptions.csv`, `D4_currency_profile.csv` | `AUDIT-VERIFIED (F04, F05)` |
| **D5** | **Payment Values & Extreme Tail** (`USD_AMOUNT`) | U-shaped anomaly curve across log10 USD bins; `54.18%` labelled at `≥ $100M` (`162/299`, `773×` baseline); `88/100` top amounts labelled (all Fat-Finger); `1,940` FF rows move `18.0%` (`$175.1B`) of total value. | `D4_log_amount_histogram.csv`, `V_N02_labeled_share_by_threshold.csv` | `AUDIT-VERIFIED (F08) · VERIFIED (N02)` |
| **D6** | **Anomaly Amount Profiles** (`ANOMALY_TYPE`) | Distinct median USD ratios vs. fixed unlabelled baseline (`$3,662.58`): Fat-Finger `71.05×`, CEO Scam `5.625×`, Account Replacement `1.086×`, Recall `0.8639×`, Duplicate `0.7887×`, Romance Scam `0.0299×` (`$109.45`, mean `4.95` vs. `25.57` rows/account). | `V_N02N03N04_anomaly_median_mw.csv`, `V_N03_romance_frequency_probe.csv` | `VERIFIED (N02/N04) · PARTIAL (N03)` |
| **D7** | **Calendar & Operating Rhythm** (`TIMESTAMP_UTC`) | Weekday volume is `3.25×` weekend (`134,569` vs. `41,425` rows/day; `3.19×` on 91 full days) and peaks at `15:00 UTC` (`2.69×` trough), while weekend vs. weekday labelled rate (`0.0744%` vs. `0.0695%`, `p = 0.067`) is not statistically significant. | `D2_daily_series.csv`, `D2_hour_dow_long.csv`, `V_N06_weekend_vs_weekday.csv` | `VERIFIED (N06)` |
| **D8** | **Bank Network & Corridor Reuse** (`ORDERING_BIC8`, `BENEFICIARY_BIC8`) | Across `1,293,631` distinct bank pairs (all-pairs mean `7.7`, median `1`), `623,167` repeat pairs (`count ≥ 2`) carry `93.3%` of all payments (repeat-pair mean `15.0`); institutional HHI is unconcentrated (`0.0020` / `0.0027`). | `D3_pairs_top20_count.csv`, `V_N07_pairs_recalc.csv`, `D3_bic_concentration_summary.csv` | `VERIFIED (N07)` |
