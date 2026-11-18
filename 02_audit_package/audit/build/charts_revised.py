# -*- coding: utf-8 -*-
"""Generate all dossier/dashboard charts (Times New Roman, PNG).

REVISED BUILD for the UMDAC Datathon 2026 audit package:
- outputs go to the package charts/ directory (original chart files untouched)
- fig03 title softened, fig04 title corrected (conversion levels NOT flat),
  fig09 April label corrected (1 calendar day)
See CHANGELOG.md (I-1, I-7, EXTRA-1) for the issue-by-issue mapping."""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 11
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 11
plt.rcParams["figure.dpi"] = 160
plt.rcParams["savefig.dpi"] = 160
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
PKG = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package"
CH = os.path.join(PKG, "charts")
os.makedirs(CH, exist_ok=True)

BLUE = "#1f4e79"
ORANGE = "#c55a11"
GRAY = "#7f7f7f"
GREEN = "#2e7d32"
RED = "#b71c1c"

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(CH, name), bbox_inches="tight")
    plt.close(fig)
    print("saved", name)

# ---------------------------------------------------------------- 1. FX confusion heatmap
f1 = pd.read_csv(os.path.join(BASE, "eda3", "F1_fx_confusion.csv"))
piv = f1.pivot(index="conv", columns="fx", values="n").fillna(0)
piv = piv.reindex(index=range(0, 16), columns=range(0, 16), fill_value=0)
fig, ax = plt.subplots(figsize=(7.2, 6.0))
cmap = LinearSegmentedColormap.from_list("blues2", ["#ffffff", "#cfe2f3", "#6fa8dc", "#1f4e79"])
im = ax.imshow(np.log10(piv.values + 1), cmap=cmap, aspect="equal")
ax.set_xticks(range(0, 16, 2)); ax.set_yticks(range(0, 16, 2))
ax.set_xlabel("Model-predicted conversions (adjacent-hop home-currency changes)")
ax.set_ylabel("Observed CURRENCY_CONVERSION_COUNT")
ax.set_title("FX rule confusion matrix, QFLAG=Y rows (n = 9,232,796)\nexact match rate 100.0%, 0 exceptions")
for i in range(16):
    for j in range(16):
        v = piv.values[i, j]
        if v > 0:
            ax.text(j, i, f"{int(v):,}" if v >= 1000 else f"{int(v)}",
                    ha="center", va="center", fontsize=6.5,
                    color="white" if v > 5e5 else "black")
fig.colorbar(im, ax=ax, label="log10(count + 1)", shrink=0.8)
save(fig, "fig01_fx_confusion_heatmap.png")

# ---------------------------------------------------------------- 2. duration heatmap (parts x conv)
dg = pd.read_csv(os.path.join(BASE, "eda1", "dur_grid.csv"))
piv = dg.pivot_table(index="PARTICIPANT_COUNT", columns="CURRENCY_CONVERSION_COUNT",
                     values="med_dur", aggfunc="mean")
fig, ax = plt.subplots(figsize=(8.4, 5.6))
im = ax.imshow(piv.values, cmap="YlOrRd", aspect="auto")
ax.set_xticks(range(piv.shape[1]))
ax.set_xticklabels(piv.columns)
ax.set_yticks(range(piv.shape[0]))
ax.set_yticklabels(piv.index)
ax.set_xlabel("CURRENCY_CONVERSION_COUNT")
ax.set_ylabel("PARTICIPANT_COUNT")
ax.set_title("Median TOTAL_DURATION (s) by participants x conversions\nall 10M transactions; max cell 21,649 s (21 participants, 15 conversions)")
fig.colorbar(im, ax=ax, label="median duration (s)")
save(fig, "fig02_duration_heatmap.png")

# ---------------------------------------------------------------- 3. duration by type x parts (lines)
d3 = pd.read_csv(os.path.join(BASE, "eda2", "12_duration_by_type_x_parts.csv"))
fig, ax = plt.subplots(figsize=(7.6, 4.8))
styles = {"Direct": (BLUE, "o"), "Indirect": (ORANGE, "s"), "Covered": (GREEN, "^")}
for tt, g in d3.groupby("TRANSACTION_TYPE_CODE"):
    g = g.sort_values("PARTICIPANT_COUNT")
    c, m = styles[tt]
    ax.plot(g["PARTICIPANT_COUNT"], g["med_dur"], marker=m, color=c, label=tt, lw=1.8, ms=4)
ax.set_xlabel("PARTICIPANT_COUNT")
ax.set_ylabel("median TOTAL_DURATION (s)")
ax.set_title("Median duration climbs monotonically with participants\n(hop count dominates; the type label matters only at small participant counts)")
ax.legend(frameon=False)
ax.set_ylim(0, None)
save(fig, "fig03_duration_by_type_parts.png")

# ---------------------------------------------------------------- 4. Covered share flat
a3 = pd.read_csv(os.path.join(BASE, "eda3", "A3_covered_share_by_parts.csv"))
a3m = a3[a3["PARTICIPANT_COUNT"] <= 12]
fig, ax = plt.subplots(figsize=(7.6, 4.4))
ax.bar(a3m["PARTICIPANT_COUNT"].astype(str), a3m["pct_covered"], color=BLUE)
ax.axhline(11.31, color=RED, ls="--", lw=1.4)
ax.text(0.02, 0.92, "overall Covered share among non-Direct: 11.31%", transform=ax.transAxes,
        color=RED, fontsize=10)
ax.set_xlabel("PARTICIPANT_COUNT (>= 3)")
ax.set_ylabel("share of Covered (%)")
ax.set_title("Covered vs Indirect is a constant 88.7 / 11.3 split\nflat across participants and QFLAG\n(but not conversion levels: 15.8% conv=0 vs 10.6% conv=1)")
save(fig, "fig04_covered_share_flat.png")

# ---------------------------------------------------------------- 5. anomaly rate per 100k by party group
c2 = pd.read_csv(os.path.join(BASE, "eda3", "C2_anomaly_rate_per100k.csv"))
groups = ["B-B", "B-C", "C-B", "C-C"]
c2["grp"] = c2["ORDERING_TYPE"] + "-" + c2["BENEFICIARY_TYPE"]
cols = [("romance_per100k", "ROMANCE_SCAM"), ("ceo_per100k", "CEO_SCAM"),
        ("acct_repl_per100k", "ACCOUNT_REPLACEMENT"), ("fatfinger_per100k", "FAT_FINGER"),
        ("duplicate_per100k", "DUPLICATE_PAYMENT"), ("recall_per100k", "CUSTOMER_RECALL")]
x = np.arange(len(groups))
w = 0.13
fig, ax = plt.subplots(figsize=(8.6, 4.8))
palette = [RED, "#4527a0", ORANGE, "#00838f", GRAY, GREEN]
for k, ((col, label), c) in enumerate(zip(cols, palette)):
    ax.bar(x + (k - 2.5) * w, c2.set_index("grp").loc[groups, col], w, label=label, color=c)
ax.set_xticks(x); ax.set_xticklabels(groups)
ax.set_xlabel("ordering type - beneficiary type")
ax.set_ylabel("labelled transactions per 100k")
ax.set_title("Anomaly rate per 100k by party group (not raw counts)\nROMANCE only from personal senders (C); CEO only from businesses (B); C-orderers carry 3x the anomaly rate")
ax.legend(frameon=False, fontsize=9, ncol=3)
save(fig, "fig05_anomaly_rate_per100k.png")

# ---------------------------------------------------------------- 6. FAT_FINGER log10 histogram
ff = pd.read_csv(os.path.join(BASE, "eda1", "fatfinger_log10.csv"))
piv = ff.pivot(index="lg", columns="g", values="n").fillna(0)
xs = sorted(piv.index)
fig, ax = plt.subplots(figsize=(8.4, 4.8))
w = 0.4
ax.bar([x - w / 2 for x in xs], piv["rest"].reindex(xs).fillna(0) / piv["rest"].sum() * 100,
       w, color=GRAY, label="all other payments")
ax.bar([x + w / 2 for x in xs], piv["fatfinger"].reindex(xs).fillna(0) / piv["fatfinger"].sum() * 100,
       w, color=RED, label="FAT_FINGER_MISTAKE")
ax.set_xlabel("floor(log10(USD_AMOUNT))")
ax.set_ylabel("share within group (%)")
ax.set_title("FAT_FINGER amounts are bimodal on the log scale\nhuge over-typed amounts (up to $15.7B vs $1.4B genuine max) plus a small-value tail")
ax.legend(frameon=False)
save(fig, "fig06_fatfinger_log10.png")

# ---------------------------------------------------------------- 7. day-of-week bars
dow = pd.read_csv(os.path.join(BASE, "eda1", "dow.csv"))
names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.bar([names[d] for d in dow["d"]], dow["n"] / 1e6, color=[GRAY, BLUE, BLUE, BLUE, BLUE, BLUE, GRAY])
for b, v in zip(bars, dow["n"] / 1e6):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.2f}M", ha="center", fontsize=9)
ax.set_ylabel("transactions (millions)")
ax.set_title("Weekly cycle: Saturday is the global low (0.43M)\nSunday (0.68M) is higher - business days in some regions fall on Sunday")
save(fig, "fig07_dow_bars.png")

# ---------------------------------------------------------------- 8. UTC hour line
hr = pd.read_csv(os.path.join(BASE, "eda1", "hour_utc.csv"))
fig, ax = plt.subplots(figsize=(8.4, 4.2))
ax.plot(hr["h"], hr["n"] / 1e3, color=BLUE, lw=1.8, marker="o", ms=3.5)
ax.fill_between(hr["h"], hr["n"] / 1e3, alpha=0.12, color=BLUE)
ax.set_xticks(range(0, 24, 2))
ax.set_xlabel("UTC hour"); ax.set_ylabel("transactions (thousands)")
ax.set_title("Intraday volume: multi-timezone composite (peaks 06-08, 12, 15-17 UTC)\ndips 03-04 UTC; not a single-country working day")
save(fig, "fig08_hour_utc.png")

# ---------------------------------------------------------------- 9. month bars
mo = pd.read_csv(os.path.join(BASE, "eda1", "month.csv"))
labels = {4: "Apr (1 day)", 5: "May", 6: "Jun", 7: "Jul"}
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.bar([labels[m] for m in mo["m"]], mo["n"] / 1e6, color=BLUE)
for b, v in zip(bars, mo["n"] / 1e6):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{v:.2f}M", ha="center", fontsize=9)
ax.set_ylabel("transactions (millions)")
ax.set_title("Monthly volume: Jun 4.05M > May 3.04M > Jul 2.90M\nNOT explained by the number of weekdays (May has more)")
save(fig, "fig09_month_bars.png")

# ---------------------------------------------------------------- 10. month normalized by weekday composition
e1 = pd.read_csv(os.path.join(BASE, "eda3", "E1_month_dow_counts.csv"))
piv = e1.pivot_table(index=["y", "m"], columns="d", values="n", aggfunc="sum").fillna(0)
piv.columns = [str(c) for c in piv.columns]
rows = []
for (y, m), g in piv.iterrows():
    wd = g[[str(d) for d in [1, 2, 3, 4, 5]]].sum() / g[[str(d) for d in [1, 2, 3, 4, 5]]].count()
    sat = g.get("6", 0); sun = g.get("0", 0)
    rows.append({"month": f"{y}-{m:02d}", "avg_weekday": wd, "sat": sat, "sun": sun})
nd = pd.DataFrame(rows)
nd = nd[nd["avg_weekday"] > 0]
fig, ax = plt.subplots(figsize=(7.6, 4.4))
xm = np.arange(len(nd))
ax.bar(xm - 0.22, nd["avg_weekday"] / 1e3, 0.4, color=BLUE, label="avg per weekday")
ax.bar(xm + 0.22, nd["sun"] / 1e3, 0.4, color=ORANGE, label="avg per Sunday")
if (nd["sat"] > 0).any():
    ax.bar(xm + 0.22, nd["sat"] / 1e3, 0.4, color=GRAY, label="avg per Saturday")
ax.set_xticks(xm); ax.set_xticklabels(nd["month"])
ax.set_ylabel("transactions (thousands)")
ax.set_title("Month effect survives weekday normalization\nJune runs ~40% hotter per comparable day than May / July")
ax.legend(frameon=False)
save(fig, "fig10_month_normalized.png")

# ---------------------------------------------------------------- 11. party-combo amount medians
ab = pd.read_csv(os.path.join(BASE, "eda2", "20_amount_baseline_by_party.csv"))
ab["grp"] = ab["ORDERING_TYPE"] + " -> " + ab["BENEFICIARY_TYPE"]
ab = ab.sort_values("med_amt_unlabeled", ascending=False)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.bar(ab["grp"], ab["med_amt_unlabeled"], color=[BLUE, ORANGE, ORANGE, GRAY])
for b, v, n in zip(bars, ab["med_amt_unlabeled"], ab["n"]):
    ax.text(b.get_x() + b.get_width() / 2, v * 1.06, f"${v:,.0f}", ha="center", fontsize=10)
    ax.text(b.get_x() + b.get_width() / 2, v * 0.5, f"n={n/1e6:.2f}M", ha="center", fontsize=9, color="white")
ax.set_yscale("log")
ax.set_ylabel("median USD_AMOUNT (log scale)")
ax.set_title("Unlabelled baseline medians by party combination\nbusiness-to-business is 49x consumer-to-consumer; party types anchor the amount scale")
save(fig, "fig11_party_amount.png")

# ---------------------------------------------------------------- 12. hidden hops (QFLAG=N extra entries)
qn = pd.read_csv(os.path.join(BASE, "eda1", "qflagN_seg.csv"))
qn["extra"] = qn["seg"] - qn["PARTICIPANT_COUNT"]
ex = qn.groupby("extra")["n"].sum().reset_index()
ex = ex[ex["extra"] >= 1].sort_values("extra")
fig, ax = plt.subplots(figsize=(7.6, 4.4))
bars = ax.bar(ex["extra"].astype(str), ex["n"], color=BLUE)
for b, v in zip(bars, ex["n"]):
    ax.text(b.get_x() + b.get_width() / 2, v + 8000, f"{v/1e3:.0f}k", ha="center", fontsize=9)
ax.set_xlabel("path segments - participants (= hidden '...' hops)")
ax.set_ylabel("transactions")
ax.set_title("Continuity gaps: 92.2% hide exactly one extra hop\nQFLAG=N <=> path contains '...'; hidden hops also incur FX conversions")
save(fig, "fig12_hidden_hops.png")

print("\nALL CHARTS DONE ->", CH)
