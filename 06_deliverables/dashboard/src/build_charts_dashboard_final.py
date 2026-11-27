# -*- coding: utf-8 -*-
"""Final Audit-Corrected Dashboard SVG Charts (preserves exact v2 FinTech Studio palette & layout)."""
import os, math
import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import matplotlib.dates as mdates

S = r'C:\Users\fucha\.gemini\antigravity\brain\ad2cbf8b-79ca-4667-86b6-68553d856498\scratch'
D = S + r'\pbix_tables\\'
OUT = r'C:\Users\fucha\.gemini\antigravity\scratch\umdac_datathon_2026\charts_dashboard_final'
os.makedirs(OUT, exist_ok=True)

OBSIDIAN = '#0B132B'
NAVY     = '#1E293B'
COBALT   = '#2563EB'
SKY      = '#60A5FA'
AMBER    = '#F59E0B'
CORAL    = '#F43F5E'
EMERALD  = '#10B981'
SLATE    = '#94A3B8'
SLATE_LT = '#CBD5E1'
GRID     = '#E8EDF5'
MUTED    = '#64748B'
INK      = '#0F172A'

plt.rcParams.update({
    'font.family': 'Inter',
    'font.size': 10.5,
    'svg.fonttype': 'none',
    'axes.edgecolor': '#CBD5E1',
    'axes.linewidth': 0.8,
    'axes.labelcolor': MUTED,
    'xtick.color': MUTED,
    'ytick.color': MUTED,
    'xtick.major.size': 0,
    'ytick.major.size': 0,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.spines.left': False,
    'axes.grid': True,
    'grid.color': GRID,
    'grid.linewidth': 0.9,
    'axes.axisbelow': True,
    'legend.frameon': False,
})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + '.svg'), bbox_inches='tight', pad_inches=0.06, transparent=True)
    plt.close(fig)

def wilson(k, n, z=1.959963985):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

pct = lambda dec=2: FuncFormatter(lambda v, _: f'{v:.{dec}f}%')
thou = FuncFormatter(lambda v, _: f'{v/1e3:,.0f}k' if v >= 1e3 else f'{v:,.0f}')
def fmt_usd_short(v, _):
    if v >= 1e6: return f'${v/1e6:g}M'
    if v >= 1e3: return f'${v/1e3:g}k'
    return f'${v:g}'

ta = pd.read_csv(D + 'type_anomaly.csv'); ta['lab'] = ta.a != 'UNLABELED'
dv = pd.read_csv(D + 'daily_volume.csv', parse_dates=['d'])
ah = pd.read_csv(D + 'amount_hist.csv')
ap = pd.read_csv(D + 'anomaly_profile.csv')
gp = pd.read_csv(D + 'gap_profile.csv')
hd = pd.read_csv(D + 'hour_dow.csv')
cp = pd.read_csv(D + 'currency_profile.csv')
bc = pd.read_csv(D + 'bic_conc.csv')
tp = pd.read_csv(D + 'top_pairs.csv')
t1 = pd.read_csv(D + 'top100.csv')
OVERALL = 7006 / 1e7 * 100

# 1. Transaction Type: Labelled Rate Bar with Wilson CI
def c_type_rate(w=5.8, h=3.2):
    g = ta.groupby(['t', 'lab']).c.sum().unstack().loc[['Direct', 'Indirect', 'Covered']]
    n = g.sum(1); k = g[True]; r = k / n * 100
    lo, hi = zip(*[wilson(k[i], n[i]) for i in g.index])
    fig, ax = plt.subplots(figsize=(w, h))
    cols = [COBALT, EMERALD, SLATE]
    x = np.arange(3)
    ax.bar(x, r, color=cols, width=0.50, zorder=3)
    ax.errorbar(x, r, yerr=[r - np.array(lo) * 100, np.array(hi) * 100 - r],
                fmt='none', ecolor=INK, capsize=6, lw=1.6, zorder=4)
    ax.axhline(OVERALL, ls='--', color=CORAL, lw=1.5, zorder=2)
    ax.text(2.42, OVERALL + 0.0025, 'Overall baseline: 0.0701%', color=CORAL, ha='right', fontsize=9.3, fontweight='bold')
    for i, idx in enumerate(g.index):
        ax.text(i, hi[i] * 100 + 0.004, f'{r[idx]:.4f}%', ha='center', fontsize=11, fontweight='bold', color=INK)
        ax.text(i, hi[i] * 100 + 0.0115, f'{k[idx]:,} / {n[idx]/1e6:.2f}M', ha='center', fontsize=8.8, color=MUTED)
    ax.set_xticks(x, ['Direct\n(2 banks)', 'Indirect\n(≥ 3 banks)', 'Covered\n(≥ 3 banks)'])
    ax.set_ylim(0, 0.106); ax.yaxis.set_major_formatter(pct(3))
    ax.set_ylabel('Labelled anomaly rate (95% Wilson CI)', fontsize=9.5)
    ax.grid(axis='x', visible=False)
    return fig
save(c_type_rate(), 'type_rate_d')

# 2. Type mix stacked horizontal bar (exact values; Covered labels shown for clarity where space permits)
def c_type_mix(w=6.2, h=3.2):
    lt = ta.pivot(index='a', columns='t', values='c').fillna(0)[['Direct', 'Indirect', 'Covered']]
    order = ['UNLABELED', 'FAT_FINGER_MISTAKE', 'CEO_SCAM', 'ROMANCE_SCAM', 'DUPLICATE_PAYMENT', 'ACCOUNT_REPLACEMENT_SCAM', 'CUSTOMER_RECALL']
    lt = lt.loc[order]; sh = lt.div(lt.sum(1), axis=0) * 100
    names = ['Unlabelled', 'Fat-finger', 'CEO scam', 'Romance scam', 'Duplicate', 'Acct replace', 'Cust recall']
    fig, ax = plt.subplots(figsize=(w, h))
    left = np.zeros(len(sh))
    for col, c in zip(['Direct', 'Indirect', 'Covered'], [COBALT, EMERALD, SLATE]):
        ax.barh(names, sh[col], left=left, color=c, label=col, height=0.60, edgecolor='white', lw=1.2)
        for i, v in enumerate(sh[col]):
            if v > 10:
                ax.text(left[i] + v / 2, i, f'{v:.0f}%', ha='center', va='center', color='white', fontsize=8.8, fontweight='bold')
        left += sh[col].values
    # Right-edge Covered % callout so the 0.1–0.7% vs 4.5–4.7% nuance is immediately visible
    for i, v in enumerate(sh['Covered']):
        ax.text(101.2, i, f'{v:.1f}%', va='center', ha='left', fontsize=8.0, color=CORAL if v < 1.0 else MUTED, fontweight='bold' if v < 1.0 else 'normal')
    ax.text(101.2, -0.78, 'Cov.%', va='center', ha='left', fontsize=7.8, color=MUTED, fontweight='bold')
    ax.invert_yaxis(); ax.set_xlim(0, 111); ax.set_xticks([0, 20, 40, 60, 80, 100]); ax.xaxis.set_major_formatter(pct(0))
    ax.grid(axis='y', visible=False); ax.spines['bottom'].set_visible(False)
    ax.legend(ncol=3, loc='lower center', bbox_to_anchor=(0.45, 1.02), fontsize=9.5)
    return fig
save(c_type_mix(), 'type_mix')

# 3. Hidden Hops Volume (log, CP-21 y-floor note for n=1)
def c_hop_vol(w=5.8, h=3.1):
    fig, ax = plt.subplots(figsize=(w, h))
    cols = [COBALT, '#3B82F6', CORAL, SLATE, SLATE_LT, SLATE_LT]
    x = np.arange(len(gp))
    ax.bar(x, gp.n_rows, color=cols, width=0.56, zorder=3)
    ax.set_yscale('log'); ax.set_ylim(0.35, 4e6)
    for i, v in enumerate(gp.n_rows):
        ax.text(i, v * 1.45, f'{v:,}', ha='center', fontsize=9.8, fontweight='bold', color=INK if i < 3 else MUTED)
    ax.set_xticks(x, [f'{h} hop{"s" if h>1 else ""}' for h in gp.extra_hops])
    ax.set_ylabel('Gapped rows (log, floor=0.35 for n=1)', fontsize=9.0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:,.0f}' if v >= 1 else ''))
    ax.grid(axis='x', visible=False)
    return fig
save(c_hop_vol(), 'hop_vol_d')

# 4. Duration & Anomaly Rate by Hidden Hops (CP-21: ADDED 95% Wilson CI whiskers + z/p annotation!)
def c_hops(w=5.8, h=3.1):
    g = gp[gp.extra_hops <= 4]
    fig, ax = plt.subplots(figsize=(w, h))
    cols = [NAVY, '#334155', CORAL, SLATE]
    x = np.arange(len(g))
    ax.bar(x, g.med_dur, color=cols, width=0.50, zorder=3)
    for i, d in enumerate(g.med_dur):
        if i == 2:
            ax.text(i - 0.16, d + 14, f'{d:g} s', ha='right', fontsize=9.8, fontweight='bold', color=INK, zorder=5)
        elif i == 3:
            ax.text(i, d - 34, f'{d:g} s', ha='center', va='top', fontsize=10.2, fontweight='bold', color='white', zorder=5)
        else:
            ax.text(i, d + 14, f'{d:g} s', ha='center', fontsize=10.2, fontweight='bold', color=INK, zorder=5)
    ax.set_xticks(x, [f'{h} hidden hop{"s" if h>1 else ""}\nn = {n:,}' for h, n in zip(g.extra_hops, g.n_rows)], fontsize=8.8)
    ax.set_ylabel('Median duration (s, gapped)', fontsize=9.0)
    ax.set_ylim(0, 640); ax.grid(axis='x', visible=False)

    ax2 = ax.twinx(); ax2.grid(False); ax2.spines['right'].set_visible(False)
    rr = g.rate.values[:3] * 100
    lo = [wilson(int(r.labeled), int(r.n_rows))[0] * 100 for r in g.iloc[:3].itertuples()]
    hi = [wilson(int(r.labeled), int(r.n_rows))[1] * 100 for r in g.iloc[:3].itertuples()]
    ax2.plot(x[:3], rr, color=AMBER, marker='o', lw=2.5, ms=7.8, mec='white', mew=1.6, zorder=6)
    ax2.errorbar(x[:3], rr, yerr=[rr - np.array(lo), np.array(hi) - rr],
                 fmt='none', ecolor=INK, capsize=4.5, lw=1.35, zorder=5)
    offs = [(38, 24), (34, -14), (42, -2)]
    for i, v in enumerate(rr):
        ax2.annotate(f'{v:.3f}%', (i, v), textcoords='offset points', xytext=offs[i], ha='center', va='center',
                     color='#B45309', fontsize=8.8, fontweight='bold',
                     bbox=dict(boxstyle='round,pad=0.22', fc='#FFFBEB', ec=AMBER, lw=0.9), zorder=7)
    ax2.annotate('z = 3.53 · p = 0.0004\n(9 / 4,188 labelled)', xy=(2, hi[2]), xytext=(0.95, 0.44),
                 fontsize=8.3, color='#B45309', fontweight='bold', ha='center',
                 arrowprops=dict(arrowstyle='->', color=AMBER, lw=1.1), zorder=7)
    ax2.text(3, 0.44, '4–6 hops\nn = 331 · 0 labels\n(not estimable)', ha='center', va='center', fontsize=8.0, color=INK,
             bbox=dict(boxstyle='round,pad=0.28', fc='white', ec=SLATE_LT, alpha=0.96), zorder=6)
    ax2.set_ylim(0, 0.52); ax2.yaxis.set_major_formatter(pct(2))
    ax2.set_ylabel('Labelled rate (95% Wilson CI)', color='#B45309', fontsize=9.0)
    ax2.tick_params(axis='y', colors='#B45309')
    return fig
save(c_hops(), 'hops_d')

# 5. Currencies
def c_ccy_bar(w=6.0, h=3.2):
    c = cp.head(10).copy(); c['share'] = c.n_rows / 1e7 * 100
    fig, ax = plt.subplots(figsize=(w, h))
    cols = [COBALT if x == 'EUR' else (AMBER if x == 'USD' else '#334155') for x in c.CURRENCY_CODE]
    ax.barh(c.CURRENCY_CODE, c.share, color=cols, height=0.62, zorder=3)
    for i, (s, m) in enumerate(zip(c.share, c.med_usd)):
        ax.text(s + 0.5, i, f'{s:.1f}%  (median ${m:,.0f})', va='center', fontsize=9.2, color=INK, fontweight='bold' if i < 2 else 'normal')
    ax.invert_yaxis(); ax.set_xlim(0, 48); ax.xaxis.set_major_formatter(pct(0))
    ax.set_xlabel('Share of all 10M payments', fontsize=9.5)
    ax.grid(axis='y', visible=False); ax.spines['bottom'].set_visible(False)
    return fig
save(c_ccy_bar(), 'ccy_bar_d')

def c_ccy_val_vs_vol(w=5.8, h=3.2):
    c = cp.head(10).copy(); tot = 972041020382.09
    c['vs'] = c.usd_sum / tot * 100; c['rs'] = c.n_rows / 1e7 * 100
    fig, ax = plt.subplots(figsize=(w, h)); x = np.arange(len(c)); wd = 0.38
    ax.bar(x - wd / 2, c.rs, wd, color=COBALT, label='Share of volume (10M)', zorder=3)
    ax.bar(x + wd / 2, c.vs, wd, color=AMBER, label='Share of USD value ($972.0B)', zorder=3)
    ax.set_xticks(x, c.CURRENCY_CODE, fontsize=9.2); ax.yaxis.set_major_formatter(pct(0))
    ax.legend(fontsize=8.8, loc='upper right'); ax.grid(axis='x', visible=False)
    return fig
save(c_ccy_val_vs_vol(), 'ccy_val_d')

# 6. Amount U-Shape Histogram + Labelled Rate (CP-21 half-open bin definition)
LBL = ['1¢', '10¢', '$1', '$10', '$100', '$1k', '$10k', '$100k', '$1M', '$10M', '$100M', '$1B', '$10B']
def c_amount(w=6.6, h=3.2):
    fig, ax = plt.subplots(figsize=(w, h)); x = np.arange(len(ah))
    ax.bar(x, ah.n_rows, color='#CBD8F5', width=0.76, label='All payments (left, log)', zorder=2)
    ax.bar(x, ah.labeled, color=CORAL, width=0.76, alpha=0.88, label='Labelled anomalies (left, log)', zorder=3)
    ax.set_yscale('log'); ax.set_ylim(1, 4e7)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:,.0f}' if v >= 1 else ''))
    ax.set_xticks(x, LBL, fontsize=8.8); ax.set_xlabel('USD_AMOUNT half-open bin [10^b, 10^(b+1)) (log10)', fontsize=9.2)
    ax.set_ylabel('Rows (log scale)', fontsize=9.5); ax.grid(axis='x', visible=False)
    ax.axvspan(9.55, 12.55, color='#FEF2F2', alpha=0.65, zorder=1)
    ax.text(11.1, 1.4e4, '≥ $100M Tail\n54.18% labelled', ha='center', va='center', fontsize=8.3, fontweight='bold', color=CORAL,
            bbox=dict(boxstyle='round,pad=0.22', fc='white', ec='#FECDD3', alpha=0.92), zorder=6)
    ax2 = ax.twinx(); ax2.grid(False); ax2.spines['right'].set_visible(False)
    rate = ah.labeled / ah.n_rows * 100
    ax2.plot(x, rate, color=COBALT, lw=2.8, marker='o', ms=6.2, mec='white', mew=1.5, label='Labelled rate % (right, log)', zorder=5)
    ax2.set_yscale('log'); ax2.set_ylim(0.015, 380); ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}%'))
    ax2.tick_params(axis='y', colors=COBALT); ax2.set_ylabel('Labelled rate (log)', color=COBALT, fontsize=9.5)
    pts = [(0, (10, 11)), (5, (0, -17)), (8, (-16, 10)), (10, (-20, 8)), (12, (-8, 11))]
    for i, off in pts:
        ax2.annotate(f'{rate[i]:.3g}%', (i, rate[i]), textcoords='offset points', xytext=off, ha='center',
                     color=COBALT, fontsize=9, fontweight='bold',
                     bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='#BFDBFE', lw=0.8), zorder=6)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc='lower center', bbox_to_anchor=(0.5, 1.02), ncol=3, fontsize=8.9, columnspacing=1.4)
    return fig
save(c_amount(), 'amount_u_d')

# 7. Top 100 composition
def c_top100(w=5.2, h=3.2):
    t = t1.copy(); t['lab'] = t.ANOMALY_TYPE.fillna('Unlabelled')
    t['bucket'] = pd.cut(t.rank_no, [0, 25, 50, 75, 100], labels=['Rank 1–25', '26–50', '51–75', '76–100'])
    g = t.groupby(['bucket', 'lab'], observed=False).size().unstack().fillna(0)
    fig, ax = plt.subplots(figsize=(w, h))
    ax.bar(g.index.astype(str), g['FAT_FINGER_MISTAKE'], color=CORAL, label='Fat-finger mistake', width=0.52, zorder=3)
    ax.bar(g.index.astype(str), g['Unlabelled'], bottom=g['FAT_FINGER_MISTAKE'], color=SLATE_LT, label='Unlabelled', width=0.52, zorder=3)
    for i, (a, b) in enumerate(zip(g['FAT_FINGER_MISTAKE'], g['Unlabelled'])):
        ax.text(i, a / 2, f'{a:.0f}', ha='center', va='center', color='white', fontweight='bold', fontsize=10.5, zorder=4)
        if b: ax.text(i, a + b / 2, f'{b:.0f}', ha='center', va='center', color=INK, fontweight='bold', fontsize=9.5, zorder=4)
    ax.set_ylim(0, 29); ax.set_ylabel('Payments in rank quartile', fontsize=9.5)
    ax.legend(loc='lower center', ncol=2, bbox_to_anchor=(0.5, 1.02), fontsize=9.2)
    ax.grid(axis='x', visible=False)
    return fig
save(c_top100(), 'top100_d')

# 8. Anomaly Forest Plot (CP-08 exact baseline $3,662.58 + fixed banker's rounding 71.05× / 5.625×)
FOREST = [('Fat-finger mistake', 1940, 71.054, 49.38, 95.80, '71.05×'),
          ('CEO scam', 945, 5.625, 3.97, 7.92, '5.625×'),
          ('Account replacement', 649, 1.086, 0.865, 1.41, '1.09×'),
          ('Customer recall', 317, 0.864, 0.563, 1.19, '0.86×'),
          ('Duplicate payment', 679, 0.789, 0.677, 1.20, '0.79×'),
          ('Romance scam', 2476, 0.02988, 0.0265, 0.0347, '0.0299×')]
def c_forest(w=6.0, h=3.25):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.axvspan(0.7, 1.45, color='#F1F5F9', alpha=0.85, zorder=1)
    ax.axvline(1, color=INK, ls='--', lw=1.2, zorder=2)
    for i, (nm, n, m, lo, hi, lbl) in enumerate(FOREST):
        c = CORAL if lo > 1 else (EMERALD if hi < 1 else SLATE)
        ax.errorbar(m, i, xerr=[[m - lo], [hi - m]], fmt='o', color=c, ms=9.5, mec='white', mew=1.4, capsize=5, lw=2.4, zorder=4)
        if m > 30:
            ax.text(lo * 0.82, i, lbl, color=c, fontsize=10.2, fontweight='bold', ha='right', va='center')
        elif m > 2:
            ax.text(hi * 1.20, i, lbl, color=c, fontsize=10.2, fontweight='bold', ha='left', va='center')
        elif m < 0.1:
            ax.text(hi * 1.22, i, lbl, color=c, fontsize=10.2, fontweight='bold', ha='left', va='center')
        else:
            ax.text(hi * 1.18, i, lbl, color=MUTED, fontsize=9.4, ha='left', va='center')
    ax.text(1.0, -0.55, 'Baseline = Unlabelled median ($3,662.58)', ha='center', va='bottom', fontsize=8.8, fontweight='bold', color=INK,
            bbox=dict(boxstyle='round,pad=0.22', fc='white', ec=SLATE_LT))
    ax.set_xscale('log'); ax.set_xlim(0.015, 160); ax.set_ylim(5.65, -0.95)
    ax.set_yticks(range(6), [f'{a}\n(n={b:,})' for a, b, *_ in FOREST])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}×'))
    ax.set_xlabel('Median USD ÷ fixed unlabelled $3,662.58 (log, 10k percentile bootstrap CI)', fontsize=8.8)
    ax.grid(axis='y', visible=False)
    return fig
save(c_forest(), 'forest_d')

# 9. Anomaly IQR Dumbbell
def c_iqr(w=6.0, h=3.25):
    a = ap.set_index('a').loc[['FAT_FINGER_MISTAKE', 'CEO_SCAM', 'ACCOUNT_REPLACEMENT_SCAM', 'UNLABELED', 'CUSTOMER_RECALL', 'DUPLICATE_PAYMENT', 'ROMANCE_SCAM']]
    names = ['Fat-finger', 'CEO scam', 'Acct replace', 'Unlabelled', 'Cust recall', 'Duplicate', 'Romance scam']
    fig, ax = plt.subplots(figsize=(w, h))
    for i, (idx, r) in enumerate(a.iterrows()):
        c = CORAL if idx in ('FAT_FINGER_MISTAKE', 'CEO_SCAM') else (EMERALD if idx == 'ROMANCE_SCAM' else (COBALT if idx == 'UNLABELED' else SLATE))
        ax.plot([r.p25, r.p75], [i, i], color=c, lw=10, solid_capstyle='round', alpha=0.82, zorder=3)
        ax.plot(r.med, i, 'o', color='white', mec=INK, mew=1.8, ms=7.5, zorder=4)
    ax.set_xscale('log'); ax.set_yticks(range(7), names); ax.invert_yaxis()
    ax.set_xticks([10, 100, 1e3, 1e4, 1e5, 1e6, 1e7])
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_usd_short))
    ax.set_xlabel('USD amount: interquartile range (P25–P75) and median (dot)', fontsize=9.2)
    ax.grid(axis='y', visible=False)
    return fig
save(c_iqr(), 'anomaly_iqr_d')

# 10. Daily Volume & 7-day Centered Weighted Rate (CP-19 2023 + CP-22 centered weighted)
def c_daily(w=6.2, h=2.75):
    d = dv.copy(); d['we'] = d.dow.isin(['Saturday', 'Sunday'])
    fig, ax = plt.subplots(figsize=(w, h))
    ax.bar(d.d, d.n_rows, color=np.where(d.we, '#CBD5E1', COBALT), alpha=0.86, width=0.78, zorder=2)
    ax.set_ylabel('Rows per day (UTC)', fontsize=9.5); ax.yaxis.set_major_formatter(thou); ax.grid(axis='x', visible=False)
    ax.set_ylim(0, 265000)
    ax2 = ax.twinx(); ax2.grid(False); ax2.spines['right'].set_visible(False)
    roll = d.labeled.rolling(7, center=True).sum() / d.n_rows.rolling(7, center=True).sum() * 100
    ax2.plot(d.d, roll, color=CORAL, lw=2.5, zorder=4)
    ax2.axhline(OVERALL, color=CORAL, ls='--', lw=1.2, alpha=0.75, zorder=3)
    ax2.set_ylim(0, 0.145); ax2.yaxis.set_major_formatter(pct(2)); ax2.tick_params(axis='y', colors=CORAL)
    ax2.set_ylabel('7d centered rate', color=CORAL, fontsize=9.2)
    ax.annotate('Peak: 23 Jun 2023 (220k)', (pd.Timestamp('2023-06-23'), 220212), xytext=(pd.Timestamp('2023-05-20'), 235000),
                fontsize=8.6, fontweight='bold', color=INK, arrowprops=dict(arrowstyle='->', color=MUTED, lw=1))
    ax.legend([Patch(color=COBALT, alpha=0.86), Patch(color='#CBD5E1'), Line2D([], [], color=CORAL, lw=2.5)],
              ['Weekday vol', 'Weekend vol', '7d centered weighted rate (right)'],
              loc='lower center', bbox_to_anchor=(0.5, 1.02), ncol=3, fontsize=8.6)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    return fig
save(c_daily(), 'daily_d')

# 11. Intraday Hourly Area Curve (CP-14 contextual EU-US label)
def c_hourly(w=6.2, h=2.5):
    p = hd.groupby('Hour').Transactions.sum()
    fig, ax = plt.subplots(figsize=(w, h))
    ax.axvspan(12, 18, color='#FEF3C7', alpha=0.6, zorder=1)
    ax.text(15, 695000, 'EU–US overlap (context)', ha='center', va='top', fontsize=8.3, fontweight='bold', color='#B45309')
    ax.fill_between(p.index, p.values, color='#BFDBFE', alpha=0.55, zorder=2)
    ax.plot(p.index, p.values, color=COBALT, lw=2.6, zorder=3)
    ax.plot(15, p[15], 'o', color=AMBER, mec='white', mew=1.8, ms=8, zorder=4)
    ax.plot(3, p[3], 'o', color=NAVY, mec='white', mew=1.8, ms=7, zorder=4)
    ax.annotate(f'Peak 15:00 ({p[15]/1e3:.0f}k)', (15, p[15]), xytext=(18.4, 520000), fontsize=8.6, fontweight='bold', color=INK,
                arrowprops=dict(arrowstyle='->', color=MUTED, lw=1))
    ax.annotate(f'Trough 03:00 ({p[3]/1e3:.0f}k)', (3, p[3]), xytext=(4.5, p[3] * 0.48), fontsize=8.8, color=MUTED,
                arrowprops=dict(arrowstyle='-', color=MUTED))
    ax.set_xticks(range(0, 24, 3), [f'{h:02d}:00' for h in range(0, 24, 3)])
    ax.set_xlabel('Hour of day (UTC)', fontsize=9); ax.set_ylabel('Total rows (93d)', fontsize=9)
    ax.yaxis.set_major_formatter(thou); ax.set_ylim(0, 710000); ax.grid(axis='x', visible=False)
    return fig
save(c_hourly(), 'hourly_d')

# 12. Hour x Weekday Heatmap
def c_heat(w=6.2, h=2.75):
    p = hd.pivot(index='DayOfWeek', columns='Hour', values='Transactions')
    fig, ax = plt.subplots(figsize=(w, h))
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list('fin', ['#F1F5F9', '#93C5FD', COBALT, OBSIDIAN])
    im = ax.imshow(p.values / 1e3, aspect='auto', cmap=cmap)
    ax.set_yticks(range(7), ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
    ax.set_xticks(range(0, 24, 3), [f'{h:02d}:00' for h in range(0, 24, 3)])
    ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]
    cb = fig.colorbar(im, ax=ax, fraction=0.032, pad=0.02); cb.set_label('k rows (93d)', color=MUTED, fontsize=8.6); cb.outline.set_visible(False)
    ax.set_xlabel('Hour of day (UTC)', fontsize=9)
    return fig
save(c_heat(), 'heatmap_d')

# 13. Weekday vs Weekend CI Dumbbell (CP-14 exact two-sided ns wording)
def c_week(w=6.2, h=2.5):
    rows = [('Weekday\n134.6k / day', 6174, 8881524, COBALT), ('Weekend\n41.4k / day', 832, 1118476, AMBER)]
    fig, ax = plt.subplots(figsize=(w, h))
    ax.axvline(OVERALL, color=SLATE, ls=':', lw=1.2)
    for i, (nm, k, n, c) in enumerate(rows):
        lo, hi = wilson(k, n); r = k / n * 100
        ax.errorbar(r, i, xerr=[[r - lo * 100], [hi * 100 - r]], fmt='o', color=c, ms=10, mec='white', mew=1.6, capsize=6, lw=2.6, zorder=4)
        ax.text(hi * 100 + 0.0008, i, f'{r:.4f}%  [{lo*100:.4f}–{hi*100:.4f}%]', va='center', fontsize=9.2, fontweight='bold', color=INK)
    ax.set_yticks([0, 1], [r[0] for r in rows]); ax.set_ylim(-0.65, 1.65); ax.invert_yaxis()
    ax.set_xlim(0.065, 0.095); ax.xaxis.set_major_formatter(pct(3))
    ax.set_xlabel('Labelled rate (95% Wilson CI) · two-sided z = 1.84, p = 0.067 (ns at α = 0.05)', fontsize=8.5)
    ax.grid(axis='y', visible=False)
    return fig
save(c_week(), 'weekrate_d')

# 14. Top BIC Pairs
def c_pairs(w=6.0, h=3.25, k=12):
    t = tp.head(k)
    fig, ax = plt.subplots(figsize=(w, h))
    cols = [AMBER, COBALT] + ['#334155'] * (k - 2)
    ax.barh(t['Routing Pair'], t.c, color=cols, height=0.62, zorder=3)
    for i, v in enumerate(t.c):
        ax.text(v + 260, i, f'{v:,}', va='center', fontsize=9.2, fontweight='bold' if i < 2 else 'normal', color=INK)
    ax.invert_yaxis(); ax.set_xlim(0, 23800); ax.xaxis.set_major_formatter(thou)
    ax.set_xlabel('Transactions in ordering → beneficiary pair', fontsize=9.2)
    ax.tick_params(axis='y', labelsize=8.8); ax.grid(axis='y', visible=False); ax.spines['bottom'].set_visible(False)
    return fig
save(c_pairs(), 'pairs_d')

# 15. BIC Concentration (CP-21 HHI 0-1 scale + DOJ/FTC threshold attribution)
def c_bic(w=6.0, h=3.25):
    cols = ['top1_share', 'top5_share', 'top10_share', 'top50_share']; labs = ['Top 1', 'Top 5', 'Top 10', 'Top 50']
    fig, ax = plt.subplots(figsize=(w, h)); x = np.arange(4); wd = 0.36
    for j, (side, c) in enumerate([('ordering', COBALT), ('beneficiary', AMBER)]):
        v = bc.set_index('side').loc[side, cols].values * 100
        ax.bar(x + (j - 0.5) * wd, v, wd, color=c, label=f'{side.title()} BICs ({int(bc.set_index("side").loc[side, "n_bics"]):,})', zorder=3)
        for i, vv in enumerate(v):
            ax.text(x[i] + (j - 0.5) * wd, vv + 0.7, f'{vv:.1f}%', ha='center', fontsize=8.8, fontweight='bold', color=INK)
    ax.set_xticks(x, labs); ax.yaxis.set_major_formatter(pct(0)); ax.set_ylabel('Share of rows (10M)', fontsize=9.2); ax.set_ylim(0, 34)
    ax.legend(fontsize=9, loc='upper left'); ax.grid(axis='x', visible=False)
    ax.text(0.02, 0.72, 'HHI = 0.0020 / 0.0027\n(0–1 count scale; <0.15 DOJ/FTC)', transform=ax.transAxes,
            ha='left', va='top', fontsize=8.4, fontweight='bold', color=NAVY,
            bbox=dict(boxstyle='round,pad=0.3', fc='#F8FAFC', ec=SLATE_LT))
    return fig
save(c_bic(), 'bic_d')

print('Final audit-corrected dashboard charts built in charts_dashboard_final!')
