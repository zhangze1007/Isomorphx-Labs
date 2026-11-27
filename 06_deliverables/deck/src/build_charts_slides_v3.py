# -*- coding: utf-8 -*-
"""Full-width editorial SVG charts matching Team Σ IsoMorph X's exact slide chart aesthetic (Navy/Teal/Terracotta/Aqua)."""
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
OUT = r'C:\Users\fucha\.gemini\antigravity\scratch\umdac_datathon_2026\charts_v3'
os.makedirs(OUT, exist_ok=True)

NAVY   = '#1C3052'
TEAL   = '#1F9987'
CORAL  = '#DF6846'
AQUA   = '#BCE0E3'
SLATE  = '#8A95A5'
GRID   = '#ECEFF4'
INK    = '#1A1E2C'
MUTED  = '#5C6475'

plt.rcParams.update({
    'font.family': 'Inter',
    'font.size': 11,
    'svg.fonttype': 'none',
    'axes.edgecolor': '#D5DBE5',
    'axes.linewidth': 0.9,
    'axes.labelcolor': MUTED,
    'xtick.color': MUTED,
    'ytick.color': MUTED,
    'xtick.major.size': 0,
    'ytick.major.size': 0,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.color': GRID,
    'grid.linewidth': 0.85,
    'axes.axisbelow': True,
    'legend.frameon': False,
})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + '.svg'), bbox_inches='tight', pad_inches=0.06, transparent=True)
    plt.close(fig)

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

pct = lambda dec=2: FuncFormatter(lambda v, _: f'{v:.{dec}f}%')
thou = FuncFormatter(lambda v, _: f'{v/1e3:,.0f}k' if v >= 1e3 else f'{v:,.0f}')

ta = pd.read_csv(D + 'type_anomaly.csv'); ta['lab'] = ta.a != 'UNLABELED'
dv = pd.read_csv(D + 'daily_volume.csv', parse_dates=['d'])
ah = pd.read_csv(D + 'amount_hist.csv')
gp = pd.read_csv(D + 'gap_profile.csv')
tp = pd.read_csv(D + 'top_pairs.csv')
OVERALL = 7006 / 1e7 * 100

# 1. Slide 5: Transaction Type (matches user's exact P7 chart — sharper vector SVG)
def s5_type():
    g = ta.groupby(['t', 'lab']).c.sum().unstack().loc[['Direct', 'Indirect', 'Covered']]
    n = g.sum(1); k = g[True]; r = k / n * 100
    lo, hi = zip(*[wilson(k[i], n[i]) for i in g.index])
    fig, ax = plt.subplots(figsize=(10.8, 4.35))
    x = np.arange(3)
    ax.bar(x, r, color=[NAVY, TEAL, SLATE], width=0.52, zorder=3)
    ax.errorbar(x, r, yerr=[r - np.array(lo) * 100, np.array(hi) * 100 - r],
                fmt='none', ecolor='#4A5568', capsize=7, lw=1.4, zorder=4)
    ax.axhline(OVERALL, ls='--', color=CORAL, lw=1.4, zorder=2)
    ax.text(0.50, OVERALL + 0.0028, 'Overall 0.070%', color=CORAL, ha='center', fontsize=10, fontweight='bold')
    for i, idx in enumerate(g.index):
        ax.text(i, hi[i] * 100 + 0.0025, f'{r[idx]:.4f}%\n({k[idx]:,} / {n[idx]/1e6:.2f}M)',
                ha='center', va='bottom', fontsize=10.2, color=INK, fontweight='semibold')
    ax.set_xticks(x, [f'{idx}\n{n[idx]/1e6:.2f}M rows' for idx in g.index])
    ax.set_ylim(0, 0.095); ax.yaxis.set_major_formatter(pct(3))
    ax.set_ylabel('Labelled rate (%)', fontsize=10.5)
    ax.grid(axis='x', visible=False)
    save(fig, 's5_type')
s5_type()

# 2. Slide 8: Duration & Labelled Rate by Hidden Hops (matches user's P9 — ZERO overlaps!)
def s8_hops():
    g = gp[gp.extra_hops <= 4]
    fig, ax = plt.subplots(figsize=(10.8, 4.35))
    x = np.arange(4)
    ax.bar(x, g.med_dur, color=[NAVY, NAVY, CORAL, SLATE], width=0.50, zorder=3)
    for i, d in enumerate(g.med_dur):
        if i == 2:
            ax.text(i - 0.14, d + 14, f'{d:.1f} s', ha='right', fontsize=10.8, fontweight='bold', color=INK, zorder=5)
        elif i == 3:
            ax.text(i, d - 34, f'{d:.1f} s', ha='center', va='top', fontsize=11, fontweight='bold', color='white', zorder=5)
        else:
            ax.text(i, d + 14, f'{d:.1f} s', ha='center', fontsize=10.8, fontweight='bold', color=INK, zorder=5)
    ax.set_xticks(x, [f'{h} hop{"s" if h>1 else ""}\nn = {n:,}' for h, n in zip(g.extra_hops, g.n_rows)])
    ax.set_ylabel('Median settlement duration (s)', fontsize=10.5)
    ax.set_ylim(0, 640); ax.grid(axis='x', visible=False)

    ax2 = ax.twinx(); ax2.grid(False); ax2.spines['right'].set_color('#D5DBE5')
    rr = g.rate.values[:3] * 100
    lo = [wilson(int(r.labeled), int(r.n_rows))[0] * 100 for r in g.iloc[:3].itertuples()]
    hi = [wilson(int(r.labeled), int(r.n_rows))[1] * 100 for r in g.iloc[:3].itertuples()]
    ax2.plot(x[:3], rr, color='#C94824', lw=2.4, marker='o', ms=8, mec='white', mew=1.5, zorder=6)
    ax2.errorbar(x[:3], rr, yerr=[rr - np.array(lo), np.array(hi) - rr],
                 fmt='none', ecolor='#2D3748', capsize=5, lw=1.4, zorder=5)
    # Zero collision with x-axis, bars, or error bars
    offs = [(-44, 12), (46, 8), (52, 2)]
    for i, v in enumerate(rr):
        ax2.annotate(f'{v:.3f}%', (i, v), textcoords='offset points', xytext=offs[i], ha='center', va='center',
                     color='#B93815', fontsize=9.8, fontweight='bold',
                     bbox=dict(boxstyle='round,pad=0.25', fc='white', ec=CORAL, lw=0.9), zorder=7)
    ax2.annotate('z = 3.53 · p = 0.0004\n(9 / 4,188 labelled)', xy=(2, hi[2]), xytext=(1.05, 0.44),
                 fontsize=9.5, color=CORAL, fontweight='bold', ha='center',
                 arrowprops=dict(arrowstyle='->', color=CORAL, lw=1.1))
    ax2.text(3, 0.46, '4–6 hops\nn = 331 · 0 labelled\nnot estimable', ha='center', va='center', fontsize=9.2, color=MUTED,
             bbox=dict(boxstyle='round,pad=0.35', fc='#F8FAFC', ec='#CBD5E1'))
    ax2.set_ylim(0, 0.52); ax2.yaxis.set_major_formatter(pct(2))
    ax2.set_ylabel('Labelled rate (%)', color=CORAL, fontsize=10.5)
    ax2.tick_params(axis='y', colors=CORAL)
    save(fig, 's8_hops')
s8_hops()

# 3. Slide 9: Extreme-Value Tail Step Histogram (matches user's exact P10 Soft Aqua + Terracotta!)
def s9_tail():
    fig, ax = plt.subplots(figsize=(10.8, 4.15))
    x = np.arange(len(ah))
    edges = np.arange(len(ah) + 1)
    # step-filled look identical to user's P10!
    ax.stairs(ah.n_rows, edges, fill=True, color=AQUA, alpha=0.92, zorder=2, label='All rows')
    ax.stairs(ah.n_rows, edges, fill=False, color=NAVY, lw=1.6, zorder=3)
    ax.stairs(ah.labeled, edges, fill=True, color=CORAL, alpha=0.95, zorder=4, label='Labelled rows')
    ax.set_yscale('log'); ax.set_ylim(1, 5.5e6); ax.set_xlim(0, len(ah))
    ticks = [0, 2, 4, 6, 8, 10, 12]
    tlabs = ['$0.01', '$1', '$100', '$10k', '$1M', '$100M', '$10B']
    ax.set_xticks(ticks, tlabs)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:,.0f}' if v >= 1 else ''))
    ax.set_xlabel('USD amount (log scale)', fontsize=10.5)
    ax.set_ylabel('Rows (log scale)', fontsize=10.5)
    ax.grid(axis='x', color=GRID)
    # Clean callout boxes matching user's P10
    ax.text(0.25, 1.8e6, 'Top-100 amounts: 88 labelled\nWilson 95% CI 80.2–93.0%', fontsize=9.5, color=INK, fontweight='semibold',
            bbox=dict(boxstyle='round,pad=0.4', fc='white', ec='#D5DBE5', alpha=0.96), zorder=6)
    ax.text(0.25, 1.8e4, '1,118 fat-finger rows ≥ $100k\ncarry 18.0% of total payment value', fontsize=9.5, color=INK, fontweight='semibold',
            bbox=dict(boxstyle='round,pad=0.4', fc='white', ec='#D5DBE5', alpha=0.96), zorder=6)
    ax.annotate('≥ $100M tail: 162 / 299\n54.18% labelled', xy=(10.5, 264), xytext=(8.85, 8e4),
                fontsize=9.5, fontweight='bold', color=NAVY, ha='center',
                bbox=dict(boxstyle='round,pad=0.35', fc='#FFF8E6', ec='#F0D9A0'),
                arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.2), zorder=6)
    ax.annotate('3 rows ≥ $10B\nall labelled', xy=(12.4, 3.3), xytext=(10.9, 18),
                fontsize=9.2, fontweight='bold', color='#7A200B', ha='center',
                arrowprops=dict(arrowstyle='->', color='#4A5568', lw=1.1), zorder=6)
    ax.legend([Patch(fc=AQUA, ec=NAVY, lw=1.4), Patch(fc=CORAL)], ['All rows', 'Labelled rows'],
              loc='upper right', fontsize=10)
    save(fig, 's9_tail')
s9_tail()

# 4. Slide 10: Anomaly Forest Plot (matches user's exact P25 — crisp vector!)
FOREST = [('Fat-finger mistake', 1940, 71.05, 49.4, 95.8),
          ('CEO scam', 945, 5.625, 3.97, 7.92),
          ('Account replacement', 649, 1.086, 0.865, 1.41),
          ('Customer recall', 317, 0.8639, 0.563, 1.19),
          ('Duplicate payment', 679, 0.7887, 0.677, 1.2),
          ('Romance scam', 2476, 0.02988, 0.0265, 0.0347)]
def s10_forest():
    fig, ax = plt.subplots(figsize=(10.8, 4.35))
    ax.axvline(1, color=NAVY, ls='--', lw=1.4, zorder=2)
    for i, (nm, n, m, lo, hi) in enumerate(FOREST):
        c = CORAL if m >= 1 else TEAL
        ax.errorbar(m, i, xerr=[[m - lo], [hi - m]], fmt='o', color=c, ms=9.5, capsize=5.5, lw=2.3, zorder=4)
    ax.text(1.08, -0.45, 'baseline $3,661.90', fontsize=9.8, color=NAVY, fontweight='bold', va='center')
    ax.set_xscale('log'); ax.set_xlim(0.018, 130); ax.set_ylim(5.6, -0.75)
    ylabs = [f'{nm} · n = {n:,}\n{m:.4g}×  [{lo:g}–{hi:g}]' for nm, n, m, lo, hi in FOREST]
    ax.set_yticks(range(6), ylabs, fontsize=9.5)
    ax.set_xticks([0.03, 0.1, 0.3, 1, 3, 10, 30, 100])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}×'))
    ax.set_xlabel('Median amount ÷ baseline (log scale)', fontsize=10.5)
    ax.grid(axis='y', visible=False)
    save(fig, 's10_forest')
s10_forest()

# 5. Slide 11: Calendar Daily Volume + 7-Day Rate (matches user's exact P26!)
def s11_daily():
    d = dv.copy(); d['we'] = d.dow.isin(['Saturday', 'Sunday'])
    fig, ax = plt.subplots(figsize=(10.8, 4.25))
    ax.bar(d.d, d.n_rows, color=np.where(d.we, SLATE, NAVY), width=0.80, zorder=2)
    ax.set_ylabel('Rows per day (UTC)', fontsize=10.5); ax.yaxis.set_major_formatter(thou)
    ax.set_ylim(0, 248000); ax.grid(axis='x', visible=False)
    ax2 = ax.twinx(); ax2.grid(False); ax2.spines['right'].set_color('#D5DBE5')
    ax2.plot(d.d, d.rate * 100, color=CORAL, lw=0.8, alpha=0.35, zorder=3)
    roll = d.labeled.rolling(7, center=True).sum() / d.n_rows.rolling(7, center=True).sum() * 100
    ax2.plot(d.d, roll, color=CORAL, lw=2.4, zorder=4)
    ax2.axhline(OVERALL, color=NAVY, ls='--', lw=1.1, alpha=0.8, zorder=3)
    ax2.set_ylim(0, 0.145); ax2.yaxis.set_major_formatter(pct(3)); ax2.tick_params(axis='y', colors=CORAL)
    ax2.set_ylabel('Labelled rate (%)', color=CORAL, fontsize=10.5)
    ax.annotate('23 Jun · 220,212 rows', xy=(pd.Timestamp('2023-06-23'), 220212), xytext=(pd.Timestamp('2023-06-03'), 195000),
                fontsize=9.5, color=INK, fontweight='semibold', arrowprops=dict(arrowstyle='->', color=MUTED, lw=1))
    ax.text(pd.Timestamp('2023-07-04'), 232000, '30 Apr = 1 partial day (6,161 rows)', fontsize=9.2, color=MUTED, ha='center')
    ax.legend([Patch(color=NAVY), Patch(color=SLATE), Line2D([], [], color=CORAL, lw=2.4), Line2D([], [], color=NAVY, ls='--', lw=1.1)],
              ['Weekday rows', 'Weekend rows', '7-day average rate', 'Overall 0.070%'],
              loc='upper left', ncol=2, fontsize=9.2)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    save(fig, 's11_daily')
s11_daily()

# 6. Slide 12: Top 20 Routing Pairs (matches user's exact P27!)
def s12_pairs():
    t = tp.head(20)
    fig, ax = plt.subplots(figsize=(10.8, 4.35))
    ax.barh(t['Routing Pair'], t.c, color=[CORAL] + [NAVY] * 19, height=0.68, zorder=3)
    for i, v in enumerate(t.c):
        ax.text(v + 220, i, f'{v:,}', va='center', fontsize=8.8, color=INK, fontweight='bold' if i == 0 else 'normal')
    ax.invert_yaxis(); ax.set_xlim(0, 22500); ax.xaxis.set_major_formatter(thou)
    ax.set_xlabel('Rows in the pair', fontsize=10.5)
    ax.tick_params(axis='y', labelsize=8.5); ax.grid(axis='y', visible=False)
    save(fig, 's12_pairs')
s12_pairs()

print('v3 slide charts built!')
