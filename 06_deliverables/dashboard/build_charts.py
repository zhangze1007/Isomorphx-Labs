"""
Build the dashboard chart set (pages A-E) from the committed feed CSVs.

Run from anywhere:
    python 06_deliverables/dashboard/build_charts.py

Reads only:
    03_analysis_extension/evidence/*.csv
    04_validation_and_outline/validation_evidence/*.csv

Writes:
    06_deliverables/dashboard/charts/*.png
    06_deliverables/dashboard/charts/00_contact_sheet.png
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[2]
EVID = ROOT / "03_analysis_extension" / "evidence"
VAL = ROOT / "04_validation_and_outline" / "validation_evidence"
OUT = ROOT / "06_deliverables" / "dashboard" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

# ---------- design tokens ----------
NAVY = "#1D3557"
TEAL = "#2A9D8F"
AMBER = "#E9C46A"
CORAL = "#E76F51"
GREY = "#8D99AE"
PALE = "#EDF2F7"
LIGHT_NAVY = "#A8DADC"
INK = "#1B263B"
MUTED = "#5C677D"
FAINT = "#9AA5B1"
WHITE = "#FFFFFF"

SYNTH = ("All statistics describe the synthetic dataset (fictitious payment data) "
         "— not real SWIFT-network statistics.")
BASELINE = 3661.90

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "font.size": 10.5,
    "axes.edgecolor": "#D5DCE5",
    "axes.labelcolor": INK,
    "axes.titlecolor": INK,
    "axes.titleweight": "bold",
    "axes.titlesize": 12,
    "axes.grid": True,
    "grid.color": "#E6EAF0",
    "grid.linewidth": 0.8,
    "axes.axisbelow": True,
    "text.parse_math": False,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "figure.facecolor": WHITE,
    "axes.facecolor": WHITE,
    "savefig.facecolor": WHITE,
})


# ---------- helpers ----------
def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def header(fig, title: str, subtitle: str, page: str) -> None:
    fig.text(0.055, 0.958, title, fontsize=17.5, fontweight="bold", color=INK, va="top")
    fig.text(0.055, 0.905, textwrap.fill(subtitle, 128), fontsize=10.3,
             color=MUTED, va="top", linespacing=1.55)
    fig.text(0.945, 0.958, page, fontsize=9.5, fontweight="bold", color=TEAL,
             ha="right", va="top")


def footer(fig, source: str, chip: str) -> None:
    fig.text(0.055, 0.043, f"Source: {source}", fontsize=7.5, color="#6B7280")
    fig.text(0.945, 0.043, chip, fontsize=7.5, color=TEAL, ha="right",
             fontweight="bold")
    fig.text(0.055, 0.018, SYNTH, fontsize=7.0, color=FAINT)


def clean(ax, right: bool = False) -> None:
    ax.spines["top"].set_visible(False)
    if not right:
        ax.spines["right"].set_visible(False)
    ax.tick_params(length=0)


def save(fig, name: str) -> None:
    fig.savefig(OUT / name, dpi=200, facecolor=WHITE)
    plt.close(fig)
    print(f"  wrote {name}")


def pct(x, decimals=3):
    return f"{x:.{decimals}f}%"


# ---------- A1: rate CIs ----------
def a1_rate_cis() -> None:
    df = pd.read_csv(EVID / "D5_wilson_intervals.csv")
    rows = [
        ("Overall", "overall_anomaly_rate"),
        ("Weekday", "anomaly_rate_weekday"),
        ("Weekend", "anomaly_rate_weekend"),
    ]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(13.333, 7.5),
                                  gridspec_kw={"width_ratios": [1.55, 1]})
    fig.subplots_adjust(left=0.13, right=0.95, top=0.79, bottom=0.15, wspace=0.30)

    for i, (label, key) in enumerate(rows):
        r = df.loc[df.metric == key].iloc[0]
        y = len(rows) - 1 - i
        point = r.point * 100
        lo, hi = r.ci95_low * 100, r.ci95_high * 100
        colour = CORAL if key == "anomaly_rate_weekend" else (NAVY if key == "overall_anomaly_rate" else TEAL)
        ax.errorbar(point, y, xerr=[[point - lo], [hi - point]], fmt="o",
                    color=colour, ecolor=colour, ms=10, capsize=7, lw=2.2, zorder=3)
        decimals = 3 if key == "overall_anomaly_rate" else 4
        ax.text(hi + 0.00055, y, f"{point:.{decimals}f}%   ({int(r.k):,} / {int(r.n):,})",
                va="center", fontsize=9.2, color=INK)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=11)
    ax.set_xlim(0.062, 0.0835)
    ax.set_ylim(-0.65, 2.65)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.3f}%"))
    ax.set_xlabel("Labelled rate (share of rows)")
    ax.set_title("All rows · 95% Wilson intervals", loc="left", color=MUTED, fontsize=10.5)
    clean(ax)
    ax.grid(axis="y", visible=False)
    ax.text(0.063, -0.52, "Weekend vs weekday difference: not significant (z = 1.84, p = 0.067)",
            fontsize=8.6, color=CORAL, va="center")

    # top-100 panel
    r = df.loc[df.metric == "top100_amounts_labeled"].iloc[0]
    point, lo, hi = r.point * 100, r.ci95_low * 100, r.ci95_high * 100
    ax2.errorbar(point, 0, xerr=[[point - lo], [hi - point]], fmt="o",
                 color=CORAL, ecolor=CORAL, ms=13, capsize=9, lw=2.4, zorder=3)
    ax2.axvspan(lo, hi, color=CORAL, alpha=0.10, lw=0)
    ax2.text(point, 0.28, f"{point:.1f}%", ha="center", fontsize=15,
             fontweight="bold", color=CORAL)
    ax2.text(point, -0.30, f"{int(r.k)} of {int(r.n)} top amounts\nWilson 95% CI {lo:.1f}–{hi:.1f}",
             ha="center", fontsize=9.2, color=MUTED)
    ax2.set_xlim(76, 96)
    ax2.set_ylim(-0.75, 0.75)
    ax2.set_yticks([])
    ax2.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    ax2.set_xlabel("Share of top-100 amounts that are labelled")
    ax2.set_title("Top-100 amounts · the exception", loc="left", color=MUTED, fontsize=10.5)
    clean(ax2)
    ax2.grid(axis="y", visible=False)

    header(fig,
           "The labelled rate is stable — and very small",
           "Overall 0.070% [0.068–0.072]; weekday 0.0695%; weekend 0.0744%, a difference that is not "
           "significant. The top-100 amounts are the exception: 88 of 100 carry a label.",
           "PAGE A · D04")
    footer(fig, "D5_wilson_intervals.csv (Wilson intervals); V_validation_summary.json",
           "VERIFIED (v12) · N02/N06")
    save(fig, "A1_rate_cis.png")


# ---------- A2: validation scorecard ----------
def a2_validation_scorecard() -> None:
    fig = plt.figure(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.06, right=0.94, top=0.79, bottom=0.14)

    fig.text(0.07, 0.56, "59/62", fontsize=58, fontweight="bold", color=NAVY, va="center")
    fig.text(0.071, 0.44, "checks pass in independent validation v12", fontsize=13, color=MUTED, va="center")
    fig.text(0.071, 0.36, "3 method-level z differences  ·  0 NOT VERIFIED", fontsize=11,
             color=CORAL, va="center")
    fig.text(0.071, 0.28,
             "The three differences are tie-handling method differences (|Δz| ≤ 0.03),\n"
             "disclosed rather than hidden. They are not data errors.",
             fontsize=9.5, color=MUTED, va="center", linespacing=1.6)

    ax = fig.add_axes([0.47, 0.22, 0.48, 0.50])
    n_pass, n_diff = 59, 3
    cols = 16
    for i in range(62):
        row, col = divmod(i, cols)
        colour = AMBER if i >= n_pass else TEAL
        ax.scatter(col, 3 - row, s=300, marker="s", color=colour, edgecolor=WHITE, linewidth=1.5)
    ax.set_xlim(-0.7, cols - 0.3)
    ax.set_ylim(-0.7, 3.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(handles=[Patch(color=TEAL, label="PASS (59)"),
                       Patch(color=AMBER, label="Method-level difference (3)")],
              loc="lower center", bbox_to_anchor=(0.5, -0.16), ncol=2,
              frameon=False, fontsize=9.5, handlelength=1.2)

    header(fig,
           "Validation: 59 of 62 checks pass — and the exceptions are disclosed",
           "Independent recomputation of N01–N07; the three non-passes are z-method differences, "
           "not contradictions in the data. The FX rule closes with zero exceptions on 9,232,796 records.",
           "PAGE A · D04")
    footer(fig, "V_validation_summary.json; VALIDATION_REPORT_N01_N07.md",
           "VERIFIED (v12)")
    save(fig, "A2_validation_scorecard.png")


# ---------- B1: daily volume and rate ----------
def b1_daily_volume_rate() -> None:
    d = pd.read_csv(EVID / "D2_daily_series.csv", parse_dates=["d"]).sort_values("d")
    weekend = d.dow.isin(["Saturday", "Sunday"]).to_numpy()

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.075, right=0.925, top=0.78, bottom=0.15)
    ax2 = ax.twinx()

    ax.bar(d.d, d.n_rows, width=0.82, color=np.where(weekend, GREY, NAVY),
           alpha=0.92, linewidth=0, label="_nolegend_")
    ax2.plot(d.d, d.rate * 100, color=CORAL, lw=1.0, alpha=0.35, label="Daily rate")
    ax2.plot(d.d, d.rate.rolling(7, center=True).mean() * 100, color=CORAL, lw=2.6,
             label="7-day average")
    ax2.axhline(0.0701, color=NAVY, ls="--", lw=0.9, alpha=0.55)

    peak = d.loc[d.n_rows.idxmax()]
    ax.annotate(f"{peak.d:%d %b} · {int(peak.n_rows):,} rows",
                xy=(peak.d, peak.n_rows),
                xytext=(peak.d - pd.Timedelta(days=26), peak.n_rows * 0.88),
                fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))

    first = d.iloc[0]
    ax.text(d.d.min() + pd.Timedelta(days=58), 232_000,
            f"30 Apr = 1 day ({int(first.n_rows):,} rows)",
            fontsize=8.6, color=MUTED, va="center")

    ax.set_ylim(0, 245_000)
    ax2.set_ylim(0, 0.145)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.3f}%"))
    ax.set_ylabel("Rows per day (UTC)")
    ax2.set_ylabel("Labelled rate (%)", color=CORAL)
    ax2.tick_params(axis="y", colors=CORAL)
    ax.set_xlim(d.d.min() - pd.Timedelta(days=1), d.d.max() + pd.Timedelta(days=1))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=14))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    plt.setp(ax.get_xticklabels(), rotation=0, ha="center")
    clean(ax)
    clean(ax2)
    ax.grid(axis="x", visible=False)

    handles = [
        Patch(color=NAVY, label="Weekday rows"),
        Patch(color=GREY, label="Weekend rows"),
        Line2D([0], [0], color=CORAL, lw=2.6, label="7-day average rate"),
        Line2D([0], [0], color=NAVY, lw=1.0, ls="--", label="Overall 0.070%"),
    ]
    ax.legend(handles=handles, loc="upper left", ncol=2, frameon=False, fontsize=9)

    header(fig,
           "Calendar shapes volume — not the labelled rate",
           "Daily rows (bars) and labelled rate (line, 7-day average). Weekend volume is lower, "
           "but the weekend/weekday rate difference is not significant (z = 1.84, p = 0.067).",
           "PAGE B · D11")
    footer(fig, "D2_daily_series.csv; V_N06_weekend_vs_weekday.csv",
           "VERIFIED (N06) · AUDIT-VERIFIED (F07)")
    save(fig, "B1_daily_volume_rate.png")


# ---------- B2: hour x day heatmap ----------
def b2_hour_dow_heatmap() -> None:
    h = pd.read_csv(EVID / "D2_hour_dow_wide.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.085, right=0.90, top=0.78, bottom=0.13)

    im = ax.imshow(h.values, aspect="auto", cmap="YlGnBu", origin="lower")
    ax.set_xticks(range(7))
    ax.set_xticklabels(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], fontsize=10)
    ax.set_yticks(range(0, 24, 2))
    ax.set_yticklabels([f"{x:02d}:00" for x in range(0, 24, 2)], fontsize=9)
    ax.set_ylabel("Hour of day (UTC)")
    ax.set_xlabel("Day of week (UTC)")
    ax.grid(False)

    r, c = np.unravel_index(h.values.argmax(), h.shape)
    ax.scatter(c, r, s=150, facecolors="none", edgecolors=CORAL, linewidth=2.2)
    ax.annotate(f"Peak: Mon 15:00 · {h.values[r, c]:,} rows",
                xy=(c, r), xytext=(c + 0.55, r + 2.4),
                fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))

    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.015)
    cbar.set_label("Rows", fontsize=9)
    cbar.ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))

    header(fig,
           "Hour-of-day and day-of-week shape operational volume",
           "Rows by hour and day; weekend columns are Saturday and Sunday "
           "(Sat 434,935 · Sun 683,541 rows). Use this for capacity planning, not for risk scoring.",
           "PAGE B · D11")
    footer(fig, "D2_hour_dow_wide.csv; D2_dow_totals.csv",
           "AUDIT-VERIFIED (F07)")
    save(fig, "B2_hour_dow_heatmap.png")


# ---------- B3: weekend comparison ----------
def b3_weekend_compare() -> None:
    d = pd.read_csv(VAL / "V_N06_weekend_vs_weekday.csv").iloc[0]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.08, right=0.95, top=0.78, bottom=0.17, wspace=0.30)

    labels = ["Weekday", "Weekend"]
    volumes = [d.weekday_n / 66, d.weekend_n / 27]
    colours = [NAVY, CORAL]
    bars = ax1.bar(labels, volumes, color=colours, width=0.55)
    for b, v, n in zip(bars, volumes, [66, 27]):
        ax1.text(b.get_x() + b.get_width() / 2, v + 2500, f"{v:,.0f}", ha="center",
                 fontsize=11, fontweight="bold", color=INK)
        ax1.text(b.get_x() + b.get_width() / 2, 6500, f"{n} days", ha="center",
                 fontsize=9, color=WHITE)
    ax1.set_ylim(0, 160_000)
    ax1.set_ylabel("Rows per day")
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x/1000:.0f}k"))
    ax1.set_title("Volume per day", loc="left", color=MUTED, fontsize=11)
    clean(ax1)
    ax1.grid(axis="x", visible=False)

    rates = [d.weekday_rate * 100, d.weekend_rate * 100]
    errs = [[(d.weekday_rate - d.weekday_lo) * 100, (d.weekend_rate - d.weekend_lo) * 100],
            [(d.weekday_hi - d.weekday_rate) * 100, (d.weekend_hi - d.weekend_rate) * 100]]
    bars = ax2.bar(labels, rates, color=colours, width=0.55, yerr=errs,
                   capsize=8, error_kw=dict(ecolor=MUTED, lw=1.6))
    for b, v in zip(bars, rates):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.0035, f"{v:.4f}%", ha="center",
                 fontsize=11, fontweight="bold", color=INK)
    ax2.set_ylim(0.060, 0.086)
    ax2.set_ylabel("Labelled rate (%)")
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.3f}%"))
    ax2.set_title("Labelled rate (axis from 0.060%)", loc="left", color=MUTED, fontsize=11)
    ax2.text(0.5, 0.0835, "Difference not significant (z = 1.84, p = 0.067)",
             ha="center", fontsize=9.2, color=CORAL)
    ax2.text(0.5, 0.0805, "95% Wilson intervals overlap", ha="center", fontsize=8.8, color=MUTED)
    clean(ax2)
    ax2.grid(axis="x", visible=False)

    header(fig,
           "Weekend volume is lower — the labelled rate is not significantly different",
           "Weekend vs weekday volume per day and labelled rate with 95% Wilson intervals. "
           "Calendar is a capacity signal, not a risk signal.",
           "PAGE B · D11")
    footer(fig, "V_N06_weekend_vs_weekday.csv; D5_wilson_intervals.csv",
           "VERIFIED (N06)")
    save(fig, "B3_weekend_compare.png")


# ---------- C1: labelled rate by type ----------
def c1_type_labelled_rate() -> None:
    df = pd.read_csv(EVID / "D1_type_anomaly_contingency.csv")
    p = df.pivot(index="t", columns="a", values="c").fillna(0)
    p["_total"] = p.sum(axis=1)
    p["_labelled"] = p["_total"] - p["UNLABELED"]
    p = p.sort_values("_total", ascending=False)

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.09, right=0.95, top=0.78, bottom=0.18)

    rates, los, his = [], [], []
    for _, row in p.iterrows():
        lo, hi = wilson(int(row["_labelled"]), int(row["_total"]))
        rates.append(row["_labelled"] / row["_total"] * 100)
        los.append((row["_labelled"] / row["_total"] - lo) * 100)
        his.append((hi - row["_labelled"] / row["_total"]) * 100)

    x = np.arange(len(p))
    bars = ax.bar(x, rates, color=[NAVY, TEAL, GREY][:len(p)], width=0.56,
                  yerr=[los, his], capsize=9, error_kw=dict(ecolor=MUTED, lw=1.6))
    for b, rate, (_, row) in zip(bars, rates, p.iterrows()):
        ax.text(b.get_x() + b.get_width() / 2, rate + max(his) * 0.55 + 0.0035,
                f"{rate:.4f}%\n({int(row['_labelled']):,} / {row['_total']/1e6:.2f}M)",
                ha="center", va="bottom", fontsize=10, color=INK)
    ax.axhline(0.0701, color=CORAL, ls="--", lw=1.2)
    ax.text(0.5, 0.0728, "Overall 0.070%", color=CORAL, fontsize=9, ha="center")

    ax.set_xticks(x)
    ax.set_xticklabels([f"{i}\n{row['_total']/1e6:.2f}M rows" for i, row in p.iterrows()],
                       fontsize=11)
    ax.set_ylim(0, 0.095)
    ax.set_ylabel("Labelled rate (%)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.3f}%"))
    clean(ax)
    ax.grid(axis="x", visible=False)

    header(fig,
           "Transaction type changes structure — not labelled risk",
           "Labelled rate by transaction type. Cramér's V = 0.0032 for labels × type — a practically "
           "negligible association. Type × participant count gives V = 0.7071, so type describes structure.",
           "PAGE C · D05")
    footer(fig, "D1_type_anomaly_contingency.csv; D1_type_participants_contingency.csv; V_N01_effect_summary.csv",
           "PARTIALLY VERIFIED — corrected wording (N01)")
    save(fig, "C1_type_labelled_rate.png")


# ---------- C2: type x anomaly matrix ----------
def c2_type_anomaly_matrix() -> None:
    df = pd.read_csv(EVID / "D1_type_anomaly_contingency.csv")
    p = df.pivot(index="t", columns="a", values="c").fillna(0)
    p["_total"] = p.sum(axis=1)
    p = p.sort_values("_total", ascending=False)

    order = ["FAT_FINGER_MISTAKE", "CEO_SCAM", "ROMANCE_SCAM", "DUPLICATE_PAYMENT",
             "ACCOUNT_REPLACEMENT_SCAM", "CUSTOMER_RECALL"]
    order = [c for c in order if c in p.columns]
    mat = p[order].div(p["_total"], axis=0) * 100
    mat["ALL"] = p[order].sum(axis=1) / p["_total"] * 100
    overall_row = (p[order].sum() / p["_total"].sum() * 100).tolist()
    overall_row.append(p[order].sum().sum() / p["_total"].sum() * 100)
    mat.loc["ALL TYPES"] = overall_row
    values = mat.to_numpy()

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.16, right=0.91, top=0.78, bottom=0.20)

    im = ax.imshow(values, aspect="auto", cmap="Blues", vmin=0, vmax=values.max() * 1.05)
    ax.set_xticks(range(len(mat.columns)))
    pretty = {
        "FAT_FINGER_MISTAKE": "Fat-finger\nmistake",
        "CEO_SCAM": "CEO\nscam",
        "ROMANCE_SCAM": "Romance\nscam",
        "DUPLICATE_PAYMENT": "Duplicate\npayment",
        "ACCOUNT_REPLACEMENT_SCAM": "Account\nreplacement",
        "CUSTOMER_RECALL": "Customer\nrecall",
        "ALL": "All\nlabelled",
    }
    ax.set_xticklabels([pretty.get(c, c) for c in mat.columns], fontsize=9)
    ax.set_yticks(range(len(mat.index)))
    ylabels = [f"{i}\n({row['_total']/1e6:.2f}M rows)" for i, row in p.iterrows()]
    ylabels.append("All types\n(10.00M rows)")
    ax.set_yticklabels(ylabels, fontsize=10)
    ax.grid(False)

    for i in range(values.shape[0]):
        for j in range(values.shape[1]):
            v = values[i, j]
            colour = WHITE if v > values.max() * 0.60 else INK
            ax.text(j, i, f"{v:.4f}%", ha="center", va="center", fontsize=9,
                    color=colour, fontweight="bold" if j == len(mat.columns) - 1 else "normal")
    ax.axvline(len(order) - 0.5, color=WHITE, lw=5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.015)
    cbar.set_label("Share of rows (%)", fontsize=9)
    cbar.ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.2f}%"))

    header(fig,
           "Label mix varies — but every type × label rate is tiny",
           "Share of rows carrying each label, by transaction type. Cramér's V = 0.0032 "
           "(practically negligible association): a transaction-type filter does not isolate labelled rows.",
           "PAGE C · D05")
    footer(fig, "D1_type_anomaly_contingency.csv; V_N01_effect_summary.csv",
           "PARTIALLY VERIFIED — corrected wording (N01)")
    save(fig, "C2_type_anomaly_matrix.png")


# ---------- C3: median ratio CIs ----------
def c3_median_ratio_ci() -> None:
    df = pd.read_csv(VAL / "V_N02N03N04_anomaly_median_mw.csv")
    df = df.sort_values("median_ratio", ascending=False).reset_index(drop=True)
    base = df.baseline_median.iloc[0]
    df["lo_ratio"] = df.boot_median_lo / base
    df["hi_ratio"] = df.boot_median_hi / base

    names = {
        "FAT_FINGER_MISTAKE": "Fat-finger mistake",
        "CEO_SCAM": "CEO scam",
        "ACCOUNT_REPLACEMENT_SCAM": "Account replacement",
        "CUSTOMER_RECALL": "Customer recall",
        "DUPLICATE_PAYMENT": "Duplicate payment",
        "ROMANCE_SCAM": "Romance scam",
    }

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.27, right=0.95, top=0.78, bottom=0.15)

    for i, row in df.iterrows():
        colour = CORAL if row.median_ratio > 1 else TEAL
        ax.errorbar(row.median_ratio, i,
                    xerr=[[row.median_ratio - row.lo_ratio], [row.hi_ratio - row.median_ratio]],
                    fmt="o", color=colour, ecolor=colour, ms=10, capsize=6, lw=2.2, zorder=3)
    ax.axvline(1.0, color=NAVY, ls="--", lw=1.2)
    ax.text(1.04, -0.45, "baseline $3,661.90", fontsize=9, color=NAVY, ha="left", va="center")

    ax.set_yticks(range(len(df)))
    ax.set_yticklabels([
        f"{names.get(r.anomaly, r.anomaly)} · n = {int(r.n):,}\n"
        f"{r.median_ratio:.4g}×  [{r.lo_ratio:.3g}–{r.hi_ratio:.3g}]"
        for _, r in df.iterrows()
    ], fontsize=9.3)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(0.018, 140)
    ax.set_xticks([0.03, 0.1, 0.3, 1, 3, 10, 30, 100])
    ax.set_xticklabels(["0.03×", "0.1×", "0.3×", "1×", "3×", "10×", "30×", "100×"])
    ax.set_xlabel("Median amount ÷ baseline (log scale)")
    ax.set_ylim(len(df) - 0.4, -0.6)
    clean(ax)
    ax.grid(axis="y", visible=False)

    header(fig,
           "Amount profiles separate the labels — value screening works for CEO and fat-finger",
           "Median amount ÷ baseline ($3,661.90), log scale; whiskers are 95% bootstrap intervals. "
           "Romance scam is small-amount ($109.45 median), not a high-value target.",
           "PAGE C · D10")
    footer(fig, "V_N02N03N04_anomaly_median_mw.csv; D1_anomaly_amount_profile.csv",
           "VERIFIED (N02/N04) · PARTIALLY VERIFIED (N03)")
    save(fig, "C3_median_ratio_ci.png")


# ---------- D1: amount histogram ----------
def d1_amount_histogram() -> None:
    h = pd.read_csv(EVID / "D4_log_amount_histogram.csv")
    edges = 10.0 ** np.append(h.b.to_numpy(), h.b.iloc[-1] + 1)
    total = np.append(h.n_rows.to_numpy(), h.n_rows.iloc[-1])
    labelled = np.append(h.labeled.to_numpy(), h.labeled.iloc[-1])

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.085, right=0.95, top=0.78, bottom=0.16)

    ax.fill_between(edges, 1, total, step="post", color=LIGHT_NAVY, alpha=0.75, linewidth=0)
    ax.step(edges, total, where="post", color=NAVY, lw=1.6, label="All rows")
    ax.fill_between(edges, 1, labelled, step="post", color=CORAL, alpha=0.90, linewidth=0)
    ax.step(edges, labelled, where="post", color=CORAL, lw=1.4, label="Labelled rows")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e-2, 1e11)
    ax.set_ylim(1, 5e6)
    ax.set_xticks([1e-2, 1e0, 1e2, 1e4, 1e6, 1e8, 1e10])
    ax.set_xticklabels(["$0.01", "$1", "$100", "$10k", "$1M", "$100M", "$10B"])
    ax.set_xlabel("USD amount (log scale)")
    ax.set_ylabel("Rows (log scale)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))

    ax.annotate("3 rows ≥ $10B\nall labelled", xy=(1.5e10, 3), xytext=(1.2e8, 25),
                fontsize=8.8, color=INK,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.9))
    ax.text(1.4e-2, 1.4e6,
            "Top-100 amounts: 88 labelled\nWilson 95% CI 80.2–93.0",
            fontsize=9.4, color=INK, va="top",
            bbox=dict(boxstyle="round,pad=0.4", fc=WHITE, ec="#D5DCE5", lw=0.8))
    ax.text(1.4e-2, 4.5e3,
            "1,118 fat-finger rows ≥ $100k\ncarry 18.0% of total payment value",
            fontsize=9.4, color=INK, va="top",
            bbox=dict(boxstyle="round,pad=0.4", fc=WHITE, ec="#D5DCE5", lw=0.8))
    ax.legend(loc="upper right", frameon=False, fontsize=9.5)
    clean(ax)

    header(fig,
           "The extreme tail is where the labelled anomalies concentrate",
           "Amount distribution with labelled rows overlaid; both axes are log scale. The labels pile "
           "up in the highest buckets, but large amounts are not anomalies by themselves.",
           "PAGE D · D09")
    footer(fig, "D4_log_amount_histogram.csv; V_N02_fatfinger_concentration.csv; V_N02_top100_composition.csv",
           "AUDIT-VERIFIED (F08) · VERIFIED (N02)")
    save(fig, "D1_amount_histogram.png")


# ---------- D2: threshold enrichment ----------
def d2_threshold_enrichment() -> None:
    d = pd.read_csv(VAL / "V_N02_labeled_share_by_threshold.csv")
    x = np.array([1e5, 1e6, 1e7, 1e8])
    y = d.labeled_share.to_numpy() * 100
    lo = d.wilson_lo.to_numpy() * 100
    hi = d.wilson_hi.to_numpy() * 100

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.085, right=0.95, top=0.78, bottom=0.16)

    ax.errorbar(x, y, yerr=[y - lo, hi - y], fmt="o-", color=NAVY, ecolor=GREY,
                capsize=6, lw=2.2, ms=9, zorder=3)
    ax.axhline(0.0701, color=CORAL, ls="--", lw=1.1)
    ax.text(1.4e7, 3.5, "Overall 0.070%", fontsize=9, color=CORAL, ha="left")

    annotations = [
        ("0.162%", "1,572 / 968,648", 1e5, 0.162, 7.5),
        ("0.732%", "953 / 130,141", 1e6, 0.732, 7.5),
        ("6.12%", "464 / 7,586", 1e7, 6.12, 7.0),
        ("54.18%", "162 / 299", 1e8, 54.18, 6.0),
    ]
    for head, denom, xpos, ypos, offset in annotations:
        ax.annotate(f"{head}\n{denom}", xy=(xpos, ypos),
                    xytext=(xpos, min(ypos + offset, 68)),
                    ha="center", fontsize=9, color=INK,
                    arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.8))

    ax.set_xscale("log")
    ax.set_xlim(5e4, 2.2e8)
    ax.set_ylim(0, 72)
    ax.set_xticks([1e5, 1e6, 1e7, 1e8])
    ax.set_xticklabels(["≥ $100k", "≥ $1M", "≥ $10M", "≥ $100M"])
    ax.set_ylabel("Share of rows labelled (%)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    clean(ax)
    ax.grid(axis="x", visible=False)

    header(fig,
           "Enrichment appears only at the extreme tail",
           "Share of rows labelled, by amount threshold (log x); whiskers are 95% Wilson intervals. "
           "At ≥ $1M only 0.73% of rows are labelled — large amounts are not anomalies by themselves.",
           "PAGE D · D09")
    footer(fig, "V_N02_labeled_share_by_threshold.csv; V_N02_fatfinger_concentration.csv",
           "VERIFIED (v12, N02)")
    save(fig, "D2_threshold_enrichment.png")


# ---------- D3: top-100 composition ----------
def d3_top100_composition() -> None:
    d = pd.read_csv(VAL / "V_N02_top100_composition.csv")
    lab = int(d.loc[d.a == "FAT_FINGER_MISTAKE", "c"].iloc[0])
    unl = int(d.loc[d.a != "FAT_FINGER_MISTAKE", "c"].iloc[0])

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.10, right=0.90, top=0.78, bottom=0.14)

    wedges, _ = ax.pie([lab, unl], colors=[CORAL, GREY], startangle=90,
                       counterclock=False,
                       wedgeprops=dict(width=0.32, edgecolor=WHITE, linewidth=3))
    ax.text(0, 0.08, "100", ha="center", va="center", fontsize=44, fontweight="bold", color=NAVY)
    ax.text(0, -0.16, "top amounts", ha="center", va="center", fontsize=11, color=MUTED)
    ax.text(1.18, 0.20, f"{lab} labelled\nfat-finger", fontsize=13, color=CORAL,
            fontweight="bold", va="center")
    ax.text(1.18, -0.22, f"{unl} unlabelled", fontsize=13, color=MUTED, va="center")
    ax.text(-1.35, -0.22, "Wilson 95% CI\n80.2–93.0", fontsize=10, color=MUTED, va="center")
    ax.set_aspect("equal")

    header(fig,
           "88 of the top 100 amounts are labelled fat-finger",
           "The extreme-value tail is almost entirely labelled — but 12 rows remain unlabelled, so never "
           "say all top-100 amounts are anomalies. Maximum amount $15.66B.",
           "PAGE D · D09")
    footer(fig, "V_N02_top100_composition.csv; D4_top100_amounts.csv",
           "VERIFIED (N02)")
    save(fig, "D3_top100_composition.png")


# ---------- D4: currency profile ----------
def d4_currency_profile() -> None:
    d = pd.read_csv(EVID / "D4_currency_profile.csv").sort_values("n_rows", ascending=False)
    d = d.head(12).reset_index(drop=True)
    total_rows = 10_000_000

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.10, right=0.90, top=0.78, bottom=0.14)

    y = np.arange(len(d))
    colours = [NAVY if c in ("EUR", "USD") else GREY for c in d.CURRENCY_CODE]
    bars = ax.barh(y, d.n_rows, color=colours, height=0.62)
    for b, row in zip(bars, d.itertuples()):
        ax.text(b.get_width() + 30_000, b.get_y() + b.get_height() / 2,
                f"{row.n_rows/1e6:.2f}M rows · median ${row.med_usd:,.0f}",
                va="center", fontsize=9.0, color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels(d.CURRENCY_CODE, fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 4_100_000)
    ax.set_xticks([0, 1e6, 2e6, 3e6, 4e6])
    ax.set_xticklabels(["0", "1M", "2M", "3M", "4M"])
    ax.set_xlabel("Rows")
    clean(ax)
    ax.grid(axis="y", visible=False)

    covered = d.n_rows.sum() / total_rows * 100
    header(fig,
           "Five currencies cover most rows — medians vary by currency",
           f"Rows by currency (top 12 currencies; {d.n_rows.sum()/1e6:.2f}M rows = {covered:.1f}% of all rows). "
           "Median USD in labels. EUR and USD dominate the row count.",
           "PAGE D · context")
    footer(fig, "D4_currency_profile.csv",
           "DESCRIPTIVE — context")
    save(fig, "D4_currency_profile.png")


# ---------- E1: top pairs ----------
def e1_top_pairs() -> None:
    d = pd.read_csv(EVID / "D3_pairs_top20_count.csv").head(20).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.19, right=0.95, top=0.78, bottom=0.13)

    y = np.arange(len(d))
    colours = [CORAL if i == 0 else NAVY for i in range(len(d))]
    bars = ax.barh(y, d.c, color=colours, height=0.68)
    for b, v in zip(bars, d.c):
        ax.text(b.get_width() + 180, b.get_y() + b.get_height() / 2, f"{int(v):,}",
                va="center", fontsize=8.8, color=INK)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{o} → {b}" for o, b in zip(d.o, d.b)], fontsize=8.8)
    ax.invert_yaxis()
    ax.set_xlim(0, 22_500)
    ax.set_xticks([0, 5_000, 10_000, 15_000, 20_000])
    ax.set_xticklabels(["0", "5k", "10k", "15k", "20k"])
    ax.set_xlabel("Rows in the pair")
    clean(ax)
    ax.grid(axis="y", visible=False)

    header(fig,
           "The busiest relationships are reused pairs",
           "Top 20 ordering→beneficiary pairs by row count. 1,293,631 distinct pairs; 623,167 repeat pairs; "
           "93.3% of rows sit in pairs that repeat (count ≥ 2; mean ≈ 7.7 rows per pair). "
           "Reuse is the norm, not a suspicion signal.",
           "PAGE E · D12")
    footer(fig, "D3_pairs_top20_count.csv; D3_repeat_pair_share.csv; V_N07_pairs_recalc.csv",
           "VERIFIED (N07)")
    save(fig, "E1_top_pairs.png")


# ---------- E2: concentration ----------
def e2_concentration() -> None:
    d = pd.read_csv(EVID / "D3_bic_concentration_summary.csv")
    metrics = ["top1_share", "top5_share", "top10_share", "top50_share"]
    labels = ["Top 1", "Top 5", "Top 10", "Top 50"]

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.085, right=0.95, top=0.78, bottom=0.16)

    x = np.arange(len(metrics))
    width = 0.36
    ordering = d.loc[d.side == "ordering", metrics].iloc[0].to_numpy() * 100
    beneficiary = d.loc[d.side == "beneficiary", metrics].iloc[0].to_numpy() * 100
    b1 = ax.bar(x - width / 2, ordering, width, color=NAVY, label="Ordering side")
    b2 = ax.bar(x + width / 2, beneficiary, width, color=TEAL, label="Beneficiary side")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.45,
                    f"{b.get_height():.1f}%", ha="center", fontsize=9, color=INK)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10.5)
    ax.set_ylim(0, 32)
    ax.set_ylabel("Share of rows (%)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    clean(ax)
    ax.grid(axis="x", visible=False)

    header(fig,
           "Concentration is low on both sides — no dominant node",
           "Top-k share of rows by BIC. HHI 0.0020 ordering / 0.0027 beneficiary; Gini 0.862 / 0.882. "
           "Relationship reuse is the norm, so monitor pairs rather than a single hub.",
           "PAGE E · D12")
    footer(fig, "D3_bic_concentration_summary.csv; V_N07_bic_concentration_recalc.csv",
           "VERIFIED (N07)")
    save(fig, "E2_concentration.png")


# ---------- E3: gap / hop profile ----------
def e3_gap_hop() -> None:
    d = pd.read_csv(VAL / "V_N05_gap_hop_profile.csv")
    d = d[d.hops <= 4].reset_index(drop=True)
    hops = d.hops.to_numpy()
    dur = d.med_dur.to_numpy()
    rate = d.rate.to_numpy() * 100
    lo = d.wilson_lo.to_numpy() * 100
    hi = d.wilson_hi.to_numpy() * 100

    fig, ax = plt.subplots(figsize=(13.333, 7.5))
    fig.subplots_adjust(left=0.085, right=0.91, top=0.78, bottom=0.16)
    ax2 = ax.twinx()

    colours = [NAVY, NAVY, CORAL, GREY]
    bars = ax.bar(np.arange(len(hops)), dur, color=colours, width=0.55)
    for b, v in zip(bars, dur):
        ax.text(b.get_x() + b.get_width() / 2, v - 40, f"{v:.1f} s",
                ha="center", va="top", fontsize=10, color=WHITE, fontweight="bold")

    ax2.errorbar(np.arange(3), rate[:3], yerr=[rate[:3] - lo[:3], hi[:3] - rate[:3]],
                 fmt="o-", color=CORAL, ecolor=MUTED, capsize=5, lw=2.2, ms=8, zorder=5)
    for i, v in enumerate(rate[:3]):
        ax2.text(i, v - 0.025, f"{v:.3f}%", ha="center", va="top", fontsize=9, color=CORAL,
                 fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.18", fc=WHITE, ec="none", alpha=0.88))

    ax.text(3, 560, "4–6 hops\nn = 331 · 0 labelled\nnot estimable",
            ha="center", va="bottom", fontsize=8.6, color=MUTED,
            bbox=dict(boxstyle="round,pad=0.35", fc=WHITE, ec="#D5DCE5", lw=0.8))
    ax2.annotate("z = 3.53 · p = 0.0004", xy=(2, 0.225), xytext=(0.95, 0.43),
                 fontsize=8.8, color=CORAL,
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=0.9))

    ax.set_xticks(np.arange(len(hops)))
    ax.set_xticklabels([f"{int(h)} hop{'s' if h > 1 else ''}\nn={int(n):,}"
                        for h, n in zip(hops, d.n_rows)], fontsize=10.5)
    ax.set_ylim(0, 610)
    ax.set_ylabel("Median settlement duration (s)")
    ax2.set_ylim(0, 0.50)
    ax2.set_ylabel("Labelled rate (%)", color=CORAL)
    ax2.tick_params(axis="y", colors=CORAL)
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.2f}%"))
    clean(ax)
    clean(ax2)
    ax.grid(axis="x", visible=False)

    header(fig,
           "Duration rises with hidden hops — an association, not causation",
           "Median settlement time (bars) and labelled rate (line, 95% Wilson interval) by hidden hops. "
           "Hop 3 shows a small but statistically real elevation; hops 4–6 are not estimable.",
           "PAGE E · D08")
    footer(fig, "V_N05_gap_hop_profile.csv; V_N05_hop3_vs_rest.csv; D1_gap_extra_profile.csv",
           "VERIFIED (hop 1/2) · PARTIALLY VERIFIED (N05 wording)")
    save(fig, "E3_gap_hop.png")


# ---------- contact sheet ----------
def contact_sheet() -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception as exc:  # pragma: no cover
        print(f"  contact sheet skipped: {exc}")
        return

    files = sorted(p for p in OUT.glob("[A-E][0-9]_*.png"))
    if not files:
        return
    thumb_w, thumb_h = 640, 360
    cols = 3
    rows = int(np.ceil(len(files) / cols))
    sheet = Image.new("RGB", (cols * thumb_w, rows * (thumb_h + 34)), "white")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 16)
    except Exception:
        font = ImageFont.load_default()

    for i, f in enumerate(files):
        img = Image.open(f).convert("RGB")
        img.thumbnail((thumb_w, thumb_h))
        x = (i % cols) * thumb_w
        y = (i // cols) * (thumb_h + 34)
        sheet.paste(img, (x, y))
        draw.text((x + 8, y + thumb_h + 6), f.stem, fill="#1D3557", font=font)
    sheet.save(OUT / "00_contact_sheet.png")
    print("  wrote 00_contact_sheet.png")


def main() -> None:
    print(f"repo root: {ROOT}")
    print(f"output:    {OUT}")
    a1_rate_cis()
    a2_validation_scorecard()
    b1_daily_volume_rate()
    b2_hour_dow_heatmap()
    b3_weekend_compare()
    c1_type_labelled_rate()
    c2_type_anomaly_matrix()
    c3_median_ratio_ci()
    d1_amount_histogram()
    d2_threshold_enrichment()
    d3_top100_composition()
    d4_currency_profile()
    e1_top_pairs()
    e2_concentration()
    e3_gap_hop()
    contact_sheet()
    print("done.")


if __name__ == "__main__":
    main()
