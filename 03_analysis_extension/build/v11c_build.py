# -*- coding: utf-8 -*-
"""v11c: build charts + FINDINGS_SUMMARY.xlsx + coverage matrix + README for the
Analysis-Extension package. Reads only the v11 evidence CSVs (no DB access)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Analysis_Extension"
EV = os.path.join(ROOT, "evidence")
CH = os.path.join(ROOT, "charts")
os.makedirs(CH, exist_ok=True)

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10.5, "figure.dpi": 150})

def rd(name):
    return pd.read_csv(os.path.join(EV, name))

def snip(fig, name):
    p = os.path.join(CH, name)
    fig.tight_layout()
    fig.savefig(p)
    plt.close(fig)
    print("[chart]", name)

# ---------- c01 hour x dow heatmap ----------
w = rd("D2_hour_dow_wide.csv")
names = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}
w = w.rename(columns={str(k): v for k, v in names.items()})
mat = w[[v for _, v in names.items()]].values.astype(float)
fig, ax = plt.subplots(figsize=(5.6, 5.2))
im = ax.imshow(np.log10(mat + 1), aspect="auto", cmap="viridis", origin="upper")
ax.set_xticks(range(7)); ax.set_xticklabels([v for _, v in names.items()])
ax.set_yticks(range(0, 24, 2)); ax.set_yticklabels(range(0, 24, 2))
ax.set_xlabel("day of week (UTC)"); ax.set_ylabel("hour of day (UTC)")
ax.set_title("fig13 · Transaction count by hour x day (UTC), log colour")
fig.colorbar(im, ax=ax, label="log10(count+1)")
snip(fig, "fig13_hour_dow_heatmap.png")

# ---------- c02 daily trend ----------
d = rd("D2_daily_series.csv")
d["d"] = pd.to_datetime(d["d"])
weekend = d["dow"].isin(["Saturday", "Sunday"])
fig, ax = plt.subplots(figsize=(9.2, 3.6))
ax.bar(d["d"], d["n_rows"], color=["#e8873a" if x else "#4477aa" for x in weekend], width=1.0)
ax.set_ylabel("rows / day"); ax.set_title("fig14 · Daily volume, 2023-04-30 to 2023-07-93 days (orange = weekend)")
peak = d.loc[d["n_rows"].idxmax()]
ax.annotate(f"peak {peak['d'].date()}: {int(peak['n_rows']):,}",
            xy=(peak["d"], peak["n_rows"]), xytext=(peak["d"], peak["n_rows"] * 1.02),
            ha="center", fontsize=8)
ax2 = ax.twinx()
ax2.plot(d["d"], d["rate"] * 100, color="#222222", lw=1.1)
ax2.set_ylabel("anomaly rate (%)")
ax2.tick_params(axis="y")
snip(fig, "fig14_daily_trend_anomaly_rate.png")

# ---------- c03 anomaly amount profile ----------
p = rd("D1_anomaly_amount_profile.csv")
m = rd("D1_anomaly_mw_effect.csv")[["anomaly", "mw_r", "median_ratio", "n1"]]
base_med = float(p.loc[p["a"] == "UNLABELED", "med"].iloc[0])
m = m.sort_values("median_ratio")
fig, ax = plt.subplots(figsize=(6.4, 3.8))
colors = ["#c03a3a" if r > 1 else "#4477aa" for r in m["median_ratio"]]
ax.barh(m["anomaly"], m["median_ratio"], color=colors)
for i, (r, n1) in enumerate(zip(m["median_ratio"], m["n1"])):
    ax.text(r * 1.08, i, f"{r:.2f}x  (n={int(n1)})", va="center", fontsize=8)
ax.axvline(1, color="k", lw=0.8, ls="--")
ax.set_xscale("log")
ax.set_xlabel(f"median USD_AMOUNT vs unlabeled baseline (baseline = ${base_med:,.0f}, dashed)")
ax.set_title("fig15 · Labeled anomaly types: amount profile (red = above baseline)")
ax.set_xlim(0.01, 300)
snip(fig, "fig15_anomaly_amount_profile.png")

# ---------- c04 amount log10 histogram ----------
h = rd("D4_log_amount_histogram.csv")
fig, ax = plt.subplots(figsize=(6.8, 3.8))
ax.bar(h["b"], h["n_rows"], color="#4477aa", label="all rows")
ax.bar(h["b"], h["labeled"], color="#c03a3a", label="labeled anomaly rows")
ax.set_yscale("log")
ax.set_xticks(h["b"]); ax.set_xticklabels([f"1e{int(b)}" for b in h["b"]], rotation=45, fontsize=7)
ax.set_xlabel("USD_AMOUNT order of magnitude (log10 bucket)")
ax.set_ylabel("rows (log scale)")
ax.set_title("fig16 · Amount distribution: heavy tail; labeled rows pile up in high buckets")
ax.legend()
snip(fig, "fig16_amount_log10_hist.png")

# ---------- c05 top pairs ----------
t = rd("D3_pairs_top20_count.csv").head(15)
t["pair"] = t["o"] + " -> " + t["b"]
fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.barh(t["pair"][::-1], t["c"][::-1], color="#4477aa")
ax.set_xlabel("transaction count")
ax.set_title("fig17 · Top 15 ordering -> beneficiary BIC pairs (of 1,293,631 distinct pairs)")
snip(fig, "fig17_top_pairs.png")

# ---------- c06 BIC concentration ----------
c = rd("D3_bic_concentration_summary.csv")
metrics = ["top1_share", "top5_share", "top10_share", "top50_share"]
labels = ["top 1", "top 5", "top 10", "top 50"]
x = np.arange(len(metrics))
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for i, side in enumerate(["ordering", "beneficiary"]):
    row = c[c["side"] == side].iloc[0]
    ax.bar(x + (i - 0.5) * 0.35, [row[m] * 100 for m in metrics], 0.35, label=side)
ax.set_xticks(x); ax.set_xticklabels(labels)
ax.set_ylabel("% of all rows")
ax.set_title("fig18 · BIC concentration: fragmented tail (HHI 0.002) but top-50 still ~35-40%")
ax.legend()
for i, side in enumerate(["ordering", "beneficiary"]):
    row = c[c["side"] == side].iloc[0]
    for j, m_ in enumerate(metrics):
        ax.text(j + (i - 0.5) * 0.35, row[m_] * 100 + 0.4, f"{row[m_]*100:.1f}", ha="center", fontsize=7)
snip(fig, "fig18_bic_concentration.png")

# ---------- c07 gap extra profile ----------
g = rd("D1_gap_extra_profile.csv")
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.bar(g["extra_hops"].astype(int).astype(str), g["rate"] * 100, color="#4477aa")
ax.set_xlabel("hidden hops ('...' markers) in gapped path")
ax.set_ylabel("anomaly rate (%)")
ax2 = ax.twinx()
ax2.plot(range(len(g)), g["med_dur"], color="#c03a3a", marker="o", lw=1.2)
ax2.set_ylabel("median duration (s)", color="#c03a3a")
ax.set_title("fig19 · Gapped transactions: longer paths take longer; 3-hop spike in anomaly rate")
snip(fig, "fig19_gap_extra_profile.png")

# ================= FINDINGS_SUMMARY.xlsx =================
findings_rows = [
    dict(ID="F01", Area="Classification", What="Population split: Direct 6,323,280 (63.2%) / Indirect 3,260,758 (32.6%) / Covered 415,962 (4.2%). Type is near-deterministically tied to PARTICIPANT_COUNT (Cramer's V = 0.71).",
         Evidence="D1_type_participants_contingency.csv; audit R14_party_combo_counts_and_medians.csv (combos 56.04/15.15/6.11/22.71%)",
         Why="Confirms the generator's class definitions on the full population; any dashboard drill-down should treat type x participants as one structural dimension."),
    dict(ID="F02", Area="Routing", What="On ALL 767,204 gapped paths, the number of '...' markers equals the hidden-hop count exactly (0 exceptions).",
         Evidence="audit R4_dots_vs_extra_gapped.csv; v11 D1_gap_extra_profile.csv; fig12, fig19",
         Why="Gapped paths are fully recoverable - 'one marker per hidden hop' is an identity, not an approximation."),
    dict(ID="F03", Area="Duration", What="Duration spans 2 s (2,098 rows) to 21,649 s; median 56 s (bootstrap 95% CI 55-57). p95 = 3,403 s, p99 = 5,293 s.",
         Evidence="audit R7_duration_min_tail.csv; v11 D4_duration_quantiles.csv, D5_bootstrap_medians.csv",
         Why="Sets robust center/tail anchors for dashboard KPI cards."),
    dict(ID="F04", Area="FX", What="Reconstructed FX rule reproduces observed conversions exactly (sum predicted = sum observed = 12,045,967) with alphabetical NR tie-break (AUD); 0 exceptions; EUR alternative = 3 rows.",
         Evidence="audit R11_H13_NR_tiebreak_summary.csv, R11_fx_rule_exceptions.csv, F2_home_currency_AUD_tiebreak.csv",
         Why="The currency-conversion mechanism is fully explained - no unexplained conversion remains."),
    dict(ID="F05", Area="FX", What="Home-currency map has 228 rows; Namibia 'NA' maps to NAD (n=2,677). pandas default NA handling silently corrupts this - keep_default_na=False required.",
         Evidence="audit F2_home_currency_AUD_tiebreak.csv, R11_map_coverage_NA_ER.csv; MANIFEST caveat",
         Why="Data-engineering hazard for any teammate using pandas on this dataset."),
    dict(ID="F06", Area="Routing", What="499,265 rows (4.99%) have endpoint BIC mismatch between ORDERING_BIC8 and the path's first segment; 95.17% of mismatches are country-different; path endpoint absent in 99.59%.",
         Evidence="audit R19_endpoint_mismatch_counts.csv, R19_mismatch_composition.csv",
         Why="Quantifies how often the visible path disagrees with endpoints - a routing-integrity KPI."),
    dict(ID="F07", Area="Temporal", What="Window is 93 days (2023-04-30 to 2023-07-31); April contributes a single day (Apr 30, 6,161 rows). Sat 434,935 vs Sun 683,541 rows.",
         Evidence="audit R15_window_calendar.csv, R16_day_of_week_counts.csv; v11 D2_daily_series.csv (Apr 30 = 6,161 reconciled)",
         Why="Defines the analysis window; month-level views must normalize (audit fig10)."),
    dict(ID="F08", Area="Amount", What="Fat-finger (FF) rows: 1,940 labeled; 57.63% >= $100k, 39.64% >= $1M; FF rows >= $100k carry 18.0% of ALL payment value. Genuine max row $1,395,062,089.32 sits on a band boundary (disclosed).",
         Evidence="audit FF_concentration_above_100k.csv, A4_fatfinger_bands_cutoffs.csv; fig06",
         Why="A tiny sliver of rows dominates total value - risk reporting must not use plain averages."),
    dict(ID="F09", Area="Routing", What="IBAN-prefix match: broad vs strict rates by group quantified (RH1).",
         Evidence="audit RH1_broad_vs_strict.csv",
         Why="Supports account-integrity checks in the dashboard."),
    dict(ID="N01", Area="Anomaly x Type", What="Anomaly labels are independent of transaction type: Cramer's V = 0.0032 (chi2 = 204.3, n = 10M). Scams are spread evenly across Direct/Indirect/Covered.",
         Evidence="v11 D1_type_anomaly_contingency.csv",
         Why="Type-based filtering will NOT enrich for fraud; dashboards should not imply otherwise."),
    dict(ID="N02", Area="Amount x Anomaly", What="FAT_FINGER_MISTAKE median = 71x baseline (about $260k vs $3,662). Top-100 amounts: 88% carry an anomaly label (Wilson 95% CI 80.2-93.0%) vs 0.07% baseline.",
         Evidence="v11 D1_anomaly_mw_effect.csv, D4_top100_amounts.csv; fig15, fig16",
         Why="Extreme-value tail is essentially the anomaly population - value-at-risk view should flag top percentiles."),
    dict(ID="N03", Area="Amount x Anomaly", What="ROMANCE_SCAM median = 0.030x baseline (about $109); MW z = -54.6, r = 0.017 - strongly small-amount.",
         Evidence="v11 D1_anomaly_mw_effect.csv, D1_anomaly_amount_profile.csv",
         Why="Romance-scam detection should look at high-frequency small transfers, not value."),
    dict(ID="N04", Area="Amount x Anomaly", What="CEO_SCAM median = 5.6x baseline (z = +17.6) - the only scam type biased toward large amounts.",
         Evidence="v11 D1_anomaly_mw_effect.csv",
         Why="Different scam types need different monitoring lenses (value vs frequency)."),
    dict(ID="N05", Area="Routing x Duration", What="Gapped paths: median duration climbs with hidden hops (140/293/455/505 s for 1-4 hops); anomaly rate peaks at 3 hops (0.215% vs 0.071% at 1 hop).",
         Evidence="v11 D1_gap_extra_profile.csv; fig19",
         Why="Path complexity is a duration driver and a weak anomaly signal."),
    dict(ID="N06", Area="Temporal", What="Daily series: peak 2023-06-23 (220,212 rows); weekend volume about 1/3 of weekday; Sunday consistently above Saturday. Weekend anomaly rate 0.0744% vs weekday 0.0695% (Wilson CIs overlap - suggestive, not significant).",
         Evidence="v11 D2_daily_series.csv, D2_dow_totals.csv, D5_wilson_intervals.csv; fig14",
         Why="Calendar effects for dashboard baselines; weekend uptick worth a slide bullet (with the caveat)."),
    dict(ID="N07", Area="Network", What="8,392 ordering / 8,266 beneficiary BICs; HHI 0.0020 / 0.0027 (fragmented), Gini 0.86 / 0.88; top-10 carry 9.0% / 11.3% of rows. 1,293,631 distinct pairs; 93.3% of rows occur in repeat pairs.",
         Evidence="v11 D3_bic_concentration_summary.csv, D3_pairs_top20_count.csv, D3_repeat_pair_share.csv; fig17, fig18",
         Why="No dominant hub, but strong relationship reuse - network view should show pairs, not single nodes."),
    dict(ID="N08", Area="Network", What="Account asymmetry: 391,132 distinct ordering accounts vs 2,590,877 beneficiary accounts (6.6x) - few repeat senders, many one-off receivers.",
         Evidence="v11 D3_top_accounts.csv",
         Why="Sender-side aggregation is feasible; receiver-side is sparse - affects dashboard drill-down design."),
    dict(ID="N09", Area="Amount", What="Extreme heavy tail: skew 1,108, kurtosis 1.45M; p99 = $1.22M, p99.9 = $8.10M, max $15.66B. Round-1000 amounts only 1.94%.",
         Evidence="v11 D4_amount_moments.csv, D4_amount_quantiles.csv, D4_round_amounts.csv",
         Why="Use medians/log scales everywhere; means are meaningless."),
    dict(ID="N10", Area="FX x Anomaly", What="Anomaly rate by conversion level: 0 conversions 0.040% vs 1-3 conversions 0.073-0.080% (about 2x at 3+).",
         Evidence="v11 D1_anomaly_rate_by_conversion.csv",
         Why="Multi-hop FX chains carry elevated anomaly risk - a filterable dashboard dimension."),
]
findings_df = pd.DataFrame(findings_rows)

top100 = rd("D4_top100_amounts.csv")
tc = top100["ANOMALY_TYPE"].value_counts(dropna=False)

stats_annex = pd.concat([
    rd("D1_anomaly_mw_effect.csv"),
    rd("D5_wilson_intervals.csv"),
    rd("D5_bootstrap_medians.csv"),
], axis=0, ignore_index=True)
extra = pd.DataFrame([
    dict(anomaly="TYPE x ANOMALY", n1=10000000, U1="", z="", mw_r=0.0032, median_ratio="",
         metric="Cramer's V = 0.0032 (chi2 204.3, n=10M)", method="Cramer V"),
    dict(anomaly="TYPE x PARTICIPANTS", n1=10000000, U1="", z="", mw_r=0.7071, median_ratio="",
         metric="Cramer's V = 0.7071", method="Cramer V"),
])
stats_annex = pd.concat([stats_annex, extra], axis=0, ignore_index=True)

coverage = pd.DataFrame([
    dict(Area="Transaction Classification", Existing="(audit) R14 party combos, fig11", New="(v11) type x participants contingency, V=0.7071",
         Open="funnel visual type -> participants -> value"),
    dict(Area="Payment Routing", Existing="(audit) R4 dots==extra, R19 endpoint mismatch, RH1 IBAN, fig12",
         New="(v11) duration + anomaly by hidden hops (fig19)", Open="path-level routing map (needs PBI custom visual)"),
    dict(Area="Currency Conversion", Existing="(audit) F2 map, R11 rule + ties, fig01", New="(v11) anomaly rate by conversion level (N10)",
         Open="per-currency conversion chains"),
    dict(Area="Transaction Duration", Existing="(audit) R7 min/max, R13 ladder, fig02/03", New="(v11) median bootstrap CI; quantiles",
         Open="duration by hour-of-day (optional)"),
    dict(Area="Transaction Amount", Existing="(audit) A4 bands, FF concentration, fig06/11",
         New="(v11) skew/kurtosis, quantiles, round amounts, top-100 table", Open="none major"),
    dict(Area="Anomaly", Existing="(audit) A1 romance buckets, A2 twin keys, fig05",
         New="(v11) type independence (N01), amount profiles (N02-04), top-100 88% labeled", Open="unlabeled 99.93% - labeling narrative for slides"),
    dict(Area="Temporal", Existing="(audit) R15 calendar, R16 dow, fig07-10",
         New="(v11) daily series + hour x dow + weekend test (N06)", Open="month normalization already handled (fig10)"),
])

pbi_feed = pd.DataFrame([
    dict(File="D2_daily_series.csv", Table="daily_volume", Suggested_visual="line/bar: daily rows + anomaly rate"),
    dict(File="D2_hour_dow_wide.csv", Table="hour_dow", Suggested_visual="matrix heatmap"),
    dict(File="D1_type_anomaly_contingency.csv", Table="type_anomaly", Suggested_visual="stacked bar / matrix"),
    dict(File="D1_anomaly_amount_profile.csv", Table="anomaly_profile", Suggested_visual="table + conditional format"),
    dict(File="D1_anomaly_mw_effect.csv", Table="anomaly_effect", Suggested_visual="bar (median ratio, log axis)"),
    dict(File="D1_gap_extra_profile.csv", Table="gap_profile", Suggested_visual="combo bar + line"),
    dict(File="D3_pairs_top20_count.csv", Table="top_pairs", Suggested_visual="barh"),
    dict(File="D3_bic_concentration_summary.csv", Table="bic_conc", Suggested_visual="grouped bar"),
    dict(File="D4_top100_amounts.csv", Table="top100", Suggested_visual="table with drill"),
    dict(File="D4_log_amount_histogram.csv", Table="amount_hist", Suggested_visual="column (log y)"),
    dict(File="D4_currency_profile.csv", Table="currency_profile", Suggested_visual="table"),
    dict(File="D5_wilson_intervals.csv", Table="rate_cis", Suggested_visual="KPI cards with CI"),
])

readme_rows = pd.DataFrame({"note": [
    "UMDAC Datathon 2026 - Analysis Extension (v11), built 2026-11-16.",
    "Source: swift_umdac_datathon_2026_fictitious_payment_data.csv via swift.duckdb (SHA-256 86762A76...D8363, 10,000,000 rows, read-only).",
    "Complements UMDAC_Datathon2026_Audit_Package (audit findings prefixed F*, new analyses prefixed N*).",
    "Every finding row cites its evidence CSV; charts fig13-fig19 in charts/.",
    "Dashboard handoff: load the CSVs listed on sheet PBI_FEED directly into Power BI (Text/CSV connector).",
    "Do NOT open the raw 4.6 GB CSV in Excel/WPS (1,048,576-row cap) and do not round-trip via Excel.",
    "Statistics: n=10M makes p-values uninformative; effects are reported as Cramer's V, MW rank effects, Wilson CIs, bootstrap CIs.",
]})

xlsx_path = os.path.join(ROOT, "FINDINGS_SUMMARY.xlsx")
try:
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as xw:
        readme_rows.to_excel(xw, sheet_name="README", index=False)
        findings_df.to_excel(xw, sheet_name="FINDINGS", index=False)
        coverage.to_excel(xw, sheet_name="COVERAGE_MATRIX", index=False)
        stats_annex.to_excel(xw, sheet_name="STATS_ANNEX", index=False)
        pbi_feed.to_excel(xw, sheet_name="PBI_FEED", index=False)
        rd("D2_daily_series.csv").to_excel(xw, sheet_name="DAILY_SERIES", index=False)
        rd("D2_hour_dow_wide.csv").to_excel(xw, sheet_name="HOUR_DOW", index=False)
        rd("D4_top100_amounts.csv").to_excel(xw, sheet_name="TOP100_AMOUNTS", index=False)
        rd("D4_currency_profile.csv").to_excel(xw, sheet_name="CURRENCY_PROFILE", index=False)
        rd("D3_pairs_top20_value.csv").to_excel(xw, sheet_name="PAIRS_BY_VALUE", index=False)
    print("[xlsx]", xlsx_path)
except Exception as e:
    print("XLSX FAILED:", type(e).__name__, str(e)[:200])
    findings_df.to_csv(os.path.join(ROOT, "FINDINGS_SUMMARY.csv"), index=False)
    print("[fallback] FINDINGS_SUMMARY.csv written")

coverage.to_csv(os.path.join(EV, "COVERAGE_MATRIX.csv"), index=False)
save_note = dict(top100_anomaly_counts={str(k): int(v) for k, v in tc.items()},
                 weekday_days=int((~weekend).sum()), weekend_days=int(weekend.sum()),
                 weekday_mean_rows=float(d.loc[~weekend, "n_rows"].mean()),
                 weekend_mean_rows=float(d.loc[weekend, "n_rows"].mean()))
print("top100 anomaly counts:", dict(tc))
print("weekday mean rows:", round(save_note["weekday_mean_rows"], 0),
      "| weekend mean rows:", round(save_note["weekend_mean_rows"], 0))

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write("""# UMDAC Datathon 2026 - Analysis Extension (v11)

Built 2026-11-16. Complements (does not modify) `UMDAC_Datathon2026_Audit_Package`.

- **Source**: official CSV (SHA-256 `86762A76...D8363`, 10,000,000 rows), read-only via `swift.duckdb`.
- **Main deliverable**: `FINDINGS_SUMMARY.xlsx` - sheets README / FINDINGS (What-Evidence-Why per finding) / COVERAGE_MATRIX / STATS_ANNEX / PBI_FEED / data sheets.
- **Charts**: `charts/fig13..fig19` (hour x dow heatmap, daily trend + anomaly rate, anomaly amount profile, amount histogram, top pairs, BIC concentration, gapped-path profile).
- **Evidence**: `evidence/D1..D5_*.csv` + `COVERAGE_MATRIX.csv`.

## Division of labour
- BA (owner) + analysis engine: findings consolidation, new exploration, statistics, exports (this package).
- Data analyst / dashboard: assemble Power BI from `PBI_FEED` sheets; optionally cross-check 2-3 numbers.
- Data engineer: data access + reproducibility (audit SQL package remains authoritative).

## Statistics policy
With n = 10,000,000, classical p-values are uninformative. Reported instead:
Cramer's V (categorical association), Mann-Whitney rank effect r and median ratios (group shifts),
Wilson 95% CIs (proportions), bootstrap 95% CIs (medians).

## Reproduction
1. `build/v11a_schema_probe.py` - schema/value-domain probe (read-only).
2. `build/v11b_compute.py` + `build/v11b2_resume.py` - full compute pass -> `evidence/`.
3. `build/v11c_build.py` - charts + workbook + README.
""")
print("[readme] README.md written")
print("V11C DONE")
