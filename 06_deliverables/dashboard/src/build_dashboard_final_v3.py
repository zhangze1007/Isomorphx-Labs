# -*- coding: utf-8 -*-
"""FINAL v3 Typography & Visual Polish — 8-Page Studio FinTech BI Dashboard for TEAM Σ ISOMORPH X (UMDAC Datathon 2026).
Strictly preserves ALL audit-verified numbers, charts, KPIs, rules, tables, caveats, and verification badges
while elevating main page titles (~27.5px with Royal Blue/theme accent bar + thematic outline icon),
subtitle readability (~13px), header spacing, and card/table typographic polish.
"""
import os, pandas as pd

ROOT = r'C:\Users\fucha\.gemini\antigravity\scratch\umdac_datathon_2026'
D = r'C:\Users\fucha\.gemini\antigravity\brain\ad2cbf8b-79ca-4667-86b6-68553d856498\scratch\pbix_tables\\'
SYN = 'Synthetic dataset (fictitious payment data; 30 Apr–31 Jul 2023 UTC) — not real SWIFT-network statistics.'

ICONS = {
    'overview': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/></svg>',
    'type':     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 3h5v5"/><path d="M8 3H3v5"/><path d="M12 22v-8.3a4 4 0 0 0-1.172-2.872L3 3"/><path d="m15 9 6-6"/></svg>',
    'routing':  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/></svg>',
    'ccy':      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3.6 9h16.8"/><path d="M3.6 15h16.8"/><path d="M11.5 3a17 17 0 0 0 0 18"/><path d="M12.5 3a17 17 0 0 1 0 18"/></svg>',
    'value':    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="2" x2="12" y2="22"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>',
    'anomaly':  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>',
    'calendar': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
    'network':  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>',
    'check':    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>',
    'clock':    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    'zap':      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    'layers':   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    'trend':    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>',
}

NAV = [
    ('overview', 'Overview'),
    ('type',     'Transaction Type'),
    ('routing',  'Routing & Hops'),
    ('ccy',      'Currencies & FX'),
    ('value',    'Value & Tail'),
    ('anomaly',  'Anomaly Profiles'),
    ('calendar', 'Calendar & Timing'),
    ('network',  'Bank Network'),
]

THEME_ACCENT = {
    '':        ('#1708B5', '#EEF0FF', '#1708B5'),
    'emerald': ('#059669', '#ECFDF5', '#059669'),
    'risk':    ('#DF623A', '#FFF1EB', '#DF623A'),
    'amber':   ('#D97706', '#FFFBEB', '#D97706'),
}

CSS = r'''
@page{size:1600px 900px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#EDF1F8;font-family:'Inter','Segoe UI',sans-serif;color:#0F172A;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-feature-settings:"tnum" 1,"cv02" 1}
.page{width:1600px;height:900px;display:flex;background:#EDF1F8;padding:15px;gap:15px;overflow:hidden;page-break-after:always;position:relative}
.page:last-child{page-break-after:auto}

/* SIDEBAR (preserved existing obsidian shell & Σ identity) */
.sidebar{width:214px;flex-shrink:0;background:linear-gradient(180deg,#0C1533 0%,#080E23 100%);border-radius:20px;padding:22px 14px 18px;display:flex;flex-direction:column;color:#fff;box-shadow:0 16px 36px -8px rgba(8,14,35,.32);position:relative;overflow:hidden}
.sidebar::before{content:'';position:absolute;top:-50px;right:-50px;width:160px;height:160px;background:radial-gradient(circle,rgba(37,99,235,.38) 0%,transparent 70%);pointer-events:none}
.brand{display:flex;align-items:center;gap:10px;padding:0 6px 18px;border-bottom:1px solid rgba(255,255,255,.10)}
.logo{width:38px;height:38px;border-radius:11px;background:linear-gradient(135deg,#2563EB 0%,#F59E0B 100%);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:19px;color:#fff;box-shadow:0 4px 14px rgba(37,99,235,.4)}
.brand-t{font-weight:800;font-size:13.5px;letter-spacing:-.01em;line-height:1.15}
.brand-s{font-size:10px;color:#94A3B8;letter-spacing:.08em;text-transform:uppercase;margin-top:2px}
.nav-sec{font-size:9.5px;font-weight:700;letter-spacing:.14em;color:#64748B;text-transform:uppercase;padding:16px 10px 8px}
.nav-item{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:12px;font-size:12.5px;font-weight:500;color:#94A3B8;margin-bottom:4px;position:relative}
.nav-item svg{width:16px;height:16px;flex-shrink:0;opacity:.8}
.nav-item.on{background:linear-gradient(90deg,#2563EB 0%,#3B82F6 100%);color:#fff;font-weight:700;box-shadow:0 6px 18px rgba(37,99,235,.42)}
.nav-item.on svg{opacity:1}
.nav-item.on::after{content:'';position:absolute;right:10px;width:6px;height:6px;border-radius:50%;background:#FBBF24}
.nav-item.risk.on{background:linear-gradient(90deg,#E11D48 0%,#F43F5E 100%);box-shadow:0 6px 18px rgba(244,63,94,.4)}
.nav-item.amber.on{background:linear-gradient(90deg,#D97706 0%,#F59E0B 100%);box-shadow:0 6px 18px rgba(245,158,11,.38)}
.nav-item.emerald.on{background:linear-gradient(90deg,#059669 0%,#10B981 100%);box-shadow:0 6px 18px rgba(16,185,129,.38)}
.side-foot{margin-top:auto;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);border-radius:14px;padding:12px}
.side-foot .sf-h{font-size:9.5px;font-weight:700;letter-spacing:.12em;color:#FBBF24;text-transform:uppercase}
.side-foot .sf-row{display:flex;justify-content:space-between;font-size:10.8px;color:#CBD5E1;margin-top:6px}
.side-foot .sf-row b{color:#fff}

/* MAIN AREA & ELEVATED PROMINENT TOPBAR (27px bold title + vertical accent + thematic icon + 12.8px subtitle) */
.main{flex:1;display:flex;flex-direction:column;min-width:0;position:relative}
.topbar{display:flex;justify-content:space-between;align-items:center;min-height:58px;padding:2px 4px 2px 2px;gap:14px}
.tb-left{display:flex;align-items:center;gap:12px;min-width:0}
.tb-accent{width:4.5px;height:44px;border-radius:3px;flex-shrink:0}
.tb-ico{width:38px;height:38px;border-radius:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0;border:1px solid rgba(15,23,42,.06)}
.tb-ico svg{width:19px;height:19px}
.tb-text{min-width:0}
.tb-left h1{font-size:27px;font-weight:900;letter-spacing:-.032em;color:#0B132B;line-height:1.08;white-space:nowrap}
.tb-left .sub{font-size:12.4px;font-weight:500;color:#475569;margin-top:3px;line-height:1.25;letter-spacing:-.01em;white-space:nowrap}
.tb-right{display:flex;gap:7px;align-items:center;flex-shrink:0}
.pill{background:#fff;border:1px solid rgba(15,23,42,.09);border-radius:999px;padding:6px 11px;font-size:10.6px;font-weight:600;color:#334155;box-shadow:0 2px 6px rgba(15,23,42,.04);display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.pill .dot{width:7px;height:7px;border-radius:50%;background:#10B981}
.badge{font-size:10px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:6px 11px;border-radius:999px;white-space:nowrap}
.badge.v{background:#DCFCE7;color:#047857}
.badge.p{background:#FEF3C7;color:#B45309}

/* KPI STRIP */
.kpis{display:grid;gap:11px;margin-top:8px}
.kpis.k4{grid-template-columns:repeat(4,1fr)}
.kpis.k5{grid-template-columns:repeat(5,1fr)}
.kpi{background:#fff;border-radius:15px;padding:11px 14px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 6px 20px -6px rgba(11,19,43,.07),0 1px 2px rgba(11,19,43,.04);border:1px solid rgba(15,23,42,.05);position:relative;overflow:hidden;gap:8px}
.kpi .kl{font-size:10.8px;font-weight:600;color:#475569;letter-spacing:.01em}
.kpi .kv{font-size:23px;font-weight:800;letter-spacing:-.03em;color:#0B132B;margin-top:3px;line-height:1.05}
.kpi .ks{font-size:10.1px;color:#64748B;margin-top:3.5px;line-height:1.26}
.kpi .ico{width:37px;height:37px;border-radius:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.kpi .ico svg{width:18px;height:18px}
.ico.blue{background:#EFF6FF;color:#2563EB}
.ico.amber{background:#FFFBEB;color:#D97706}
.ico.coral{background:#FFF1F2;color:#E11D48}
.ico.emerald{background:#ECFDF5;color:#059669}
.ico.navy{background:#F1F5F9;color:#0F172A}

.kpi.hero{color:#fff;border:none;box-shadow:0 10px 24px -6px rgba(37,99,235,.35)}
.kpi.hero.blue{background:linear-gradient(135deg,#1D4ED8 0%,#2563EB 55%,#3B82F6 100%)}
.kpi.hero.coral{background:linear-gradient(135deg,#BE123C 0%,#E11D48 55%,#F43F5E 100%);box-shadow:0 10px 24px -6px rgba(225,29,72,.35)}
.kpi.hero.amber{background:linear-gradient(135deg,#B45309 0%,#D97706 55%,#F59E0B 100%);box-shadow:0 10px 24px -6px rgba(217,119,6,.35)}
.kpi.hero.emerald{background:linear-gradient(135deg,#047857 0%,#059669 55%,#10B981 100%);box-shadow:0 10px 24px -6px rgba(5,150,105,.35)}
.kpi.hero .kl{color:rgba(255,255,255,.86)}
.kpi.hero .kv{color:#fff}
.kpi.hero .ks{color:rgba(255,255,255,.82)}
.kpi.hero .ico{background:rgba(255,255,255,.18);color:#fff}

/* RULE & ECONOMIC LOGIC RIBBON */
.ribbon{margin-top:9px;display:grid;grid-template-columns:1.38fr 1fr;gap:11px}
.rule-bar{background:linear-gradient(90deg,#0B132B 0%,#162452 100%);color:#fff;border-radius:13px;padding:9px 14px;display:flex;align-items:center;gap:11px;box-shadow:0 6px 18px -6px rgba(11,19,43,.28)}
.rb-tag{font-size:9.1px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#FBBF24;background:rgba(245,158,11,.15);border:1px solid rgba(245,158,11,.35);padding:4px 8px;border-radius:8px;white-space:nowrap}
.rb-txt{font-size:11.5px;line-height:1.35;color:#E2E8F0}
.rb-txt b{color:#fff}
.rb-txt code{font-family:Consolas,monospace;background:rgba(255,255,255,.14);color:#93C5FD;padding:1px 5px;border-radius:5px;font-size:10.9px;font-weight:700}
.econ-bar{background:#FFFBEB;border:1px solid #FDE68A;border-radius:13px;padding:9px 14px;display:flex;align-items:center;gap:11px}
.eb-tag{font-size:9.1px;font-weight:800;letter-spacing:.11em;text-transform:uppercase;color:#B45309;background:#FEF3C7;padding:4px 8px;border-radius:8px;white-space:nowrap}
.eb-txt{font-size:11.4px;line-height:1.35;color:#451A03}
.eb-txt b{color:#78350F}

/* CHART & TABLE CANVAS (zero chart height sacrificed!) */
.canvas{flex:1;margin-top:9px;display:grid;gap:11px;min-height:0}
.card{background:#fff;border-radius:15px;padding:12px 15px;box-shadow:0 6px 20px -6px rgba(11,19,43,.07),0 1px 2px rgba(11,19,43,.04);border:1px solid rgba(15,23,42,.05);display:flex;flex-direction:column;min-height:0;overflow:hidden}
.card-h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px;flex-shrink:0;gap:10px;padding-bottom:5px;border-bottom:1px solid #F1F5F9}
.card-t{font-size:14.2px;font-weight:800;color:#0B132B;letter-spacing:-.018em;display:inline-flex;align-items:center;gap:7px}
.card-t::before{content:'';display:inline-block;width:3.5px;height:13px;border-radius:2px;background:#2563EB;flex-shrink:0}
.card-s{font-size:10.3px;color:#475569;text-align:right}
.card img{width:100%;height:100%;object-fit:contain;min-height:0;display:block}

table.bi{width:100%;border-collapse:collapse;font-size:11.5px}
table.bi th{text-align:left;font-size:9.8px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:#475569;padding:5.5px 7px;border-bottom:1.5px solid #E2E8F0}
table.bi td{padding:5.8px 7px;border-bottom:1px solid #F1F5F9;color:#1E293B;vertical-align:middle}
table.bi.compact td{padding:3.8px 7px}
table.bi.compact th{padding:4.0px 7px}
table.bi tr:last-child td{border-bottom:none}
table.bi tr:nth-child(even) td{background:#FAFCFF}
.mbar-wrap{display:flex;align-items:center;gap:7px}
.mbar-bg{width:64px;height:7px;background:#E2E8F0;border-radius:99px;overflow:hidden;flex-shrink:0}
.mbar-fg{height:100%;border-radius:99px;background:#2563EB}
.mbar-fg.coral{background:#F43F5E}
.mbar-fg.amber{background:#F59E0B}
.mbar-fg.emerald{background:#10B981}

.ftr{height:21px;display:flex;justify-content:space-between;align-items:flex-end;font-size:9.6px;color:#475569;padding:0 4px;margin-top:4px;flex-shrink:0;gap:10px}
'''

ta = pd.read_csv(D + 'type_anomaly.csv'); ta['lab'] = ta.a != 'UNLABELED'
gp = pd.read_csv(D + 'gap_profile.csv')
ap = pd.read_csv(D + 'anomaly_profile.csv')
cp = pd.read_csv(D + 'currency_profile.csv')
bc = pd.read_csv(D + 'bic_conc.csv')

def mbar(pct_val, cls='', dec=1, label=None):
    w = min(100, max(2, pct_val))
    txt = label if label is not None else f'{pct_val:.{dec}f}%'
    return f'<div class="mbar-wrap"><div class="mbar-bg"><div class="mbar-fg {cls}" style="width:{w:.1f}%"></div></div><b>{txt}</b></div>'

def fmt_small_pct(p):
    if p >= 1.0: return f'{p:.2f}%'
    if p >= 0.05: return f'{p:.3f}%'
    return f'{p:.4f}%'

def kpi_card(label, val, sub, icon, ic_cls='blue', hero_cls=None):
    cls = f'kpi hero {hero_cls}' if hero_cls else 'kpi'
    ic = 'ico' if hero_cls else f'ico {ic_cls}'
    return f'<div class="{cls}"><div><div class="kl">{label}</div><div class="kv">{val}</div><div class="ks">{sub}</div></div><div class="{ic}">{ICONS[icon]}</div></div>'

def sidebar(active_idx, theme=''):
    items = ''
    for idx, (ic, name) in enumerate(NAV):
        cls = f'nav-item {theme} on' if idx == active_idx else 'nav-item'
        items += f'<div class="{cls}">{ICONS[ic]}<span>{name}</span></div>'
    return f'''<div class="sidebar">
  <div class="brand"><div class="logo">Σ</div><div><div class="brand-t">IsoMorph X</div><div class="brand-s">UMDAC 2026 · BI</div></div></div>
  <div class="nav-sec">Feature Dashboards</div>
  {items}
  <div class="side-foot">
   <div class="sf-h">Audit Scope</div>
   <div class="sf-row"><span>Records</span><b>10,000,000</b></div>
   <div class="sf-row"><span>Window</span><b>93d (2023)</b></div>
   <div class="sf-row"><span>Validation</span><b style="color:#34D399">59 / 62 Pass</b></div>
  </div>
 </div>'''

def make_page(idx, theme, title, sub, badge_txt, badge_cls, kpis_html, kpi_cols, rule_html, econ_html, canvas_style, canvas_html, src, h1_size=None):
    nav_ic = NAV[idx][0]
    bar_col, ico_bg, ico_fg = THEME_ACCENT.get(theme, THEME_ACCENT[''])
    h1_st = f' style="font-size:{h1_size}"' if h1_size else ''
    return f'''<div class="page">
 {sidebar(idx, theme)}
 <div class="main">
  <div class="topbar">
   <div class="tb-left">
    <div class="tb-accent" style="background:{bar_col}"></div>
    <div class="tb-ico" style="background:{ico_bg};color:{ico_fg}">{ICONS[nav_ic]}</div>
    <div class="tb-text"><h1{h1_st}>{title}</h1><div class="sub">{sub}</div></div>
   </div>
   <div class="tb-right">
    <span class="pill"><span class="dot"></span>10M Rows · 30 Apr–31 Jul 2023 (UTC)</span>
    <span class="pill">Synthetic SWIFT Data</span>
    <span class="badge {badge_cls}">{badge_txt}</span>
   </div>
  </div>
  <div class="kpis k{kpi_cols}">{kpis_html}</div>
  <div class="ribbon">
   <div class="rule-bar"><span class="rb-tag">Reconstructed Rule</span><div class="rb-txt">{rule_html}</div></div>
   <div class="econ-bar"><span class="eb-tag">Economic Logic</span><div class="eb-txt">{econ_html}</div></div>
  </div>
  <div class="canvas" style="{canvas_style}">{canvas_html}</div>
  <div class="ftr"><div>Source: {src} · {SYN}</div><div style="white-space:nowrap">Team Σ IsoMorph X · Dashboard {idx+1} of 8</div></div>
 </div>
</div>'''

def chart_card(title, sub, img, extra_style=''):
    return f'<div class="card" style="{extra_style}"><div class="card-h"><span class="card-t">{title}</span><span class="card-s">{sub}</span></div><div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center"><img src="charts_dashboard_final/{img}.svg"></div></div>'

pages = []

# ===== PAGE 1: OVERVIEW & CREDIBILITY =====
k1 = (kpi_card('Total Payment Value', '$972.0B', '10,000,000 records · 21 fields', 'value', hero_cls='blue') +
      kpi_card('Labelled Anomaly Rate', '0.0701%', '7,006 rows · 95% CI 0.068–0.072%', 'anomaly', 'coral') +
      kpi_card('Top-100 Payments Labelled', '88 / 100', 'All fat-finger · CI 80.2–93.0%', 'trend', 'amber') +
      kpi_card('FX & Routing Closure', '0 Errors', '12.05M FX (NR→AUD) + 767k gapped (831k hops)', 'check', 'emerald') +
      kpi_card('Reproducibility Audit', '59 / 62', 'Single-pass v12 · 3 MW rank Δz ≤ 0.028', 'layers', 'navy'))

reg_rows = ''.join(f'<tr><td><b style="color:#2563EB">{p}</b></td><td><b>{f}</b></td><td>{r}</td><td><span class="badge {bc_}" style="padding:3px 7px;font-size:9px">{st}</span></td></tr>' for p, f, r, st, bc_ in [
    ('D2', 'Transaction Type', 'Direct ⇔ 2 banks; negligible overall risk link (V = 0.0032)', 'Partial', 'p'),
    ('D3', 'Routing & Hops', 'hidden_hops = count("...") (0 exc.); dur. 140→505.5 s (1–4 hops)', 'Audit/Part', 'p'),
    ('D4', 'Currencies & FX', 'FX when home_ccy changes (12.05M; NR→AUD 0 exc.)', 'Audit', 'v'),
    ('D5', 'Value & Tail', 'U-shaped rate; ≥ $100M is 54.18% labelled (773×)', 'Verified', 'v'),
    ('D6', 'Anomalies', 'FF 71.05× · CEO 5.63× · Romance 0.03× (mean 4.95/acct)', 'Ver/Part', 'p'),
    ('D7', 'Calendar', 'Volume swings 3.25×; weekend rate ns (p = 0.067)', 'Verified', 'v'),
    ('D8', 'Bank Network', '93.3% rows in repeat pairs (mean 15.0); HHI 0.0020', 'Verified', 'v'),
])

val_bar = '''<div class="card" style="grid-column:1 / span 2;padding:11px 18px">
  <div class="card-h" style="margin-bottom:7px"><span class="card-t">Total Payment Value Concentration ($972.0B Across 10,000,000 Rows)</span><span class="card-s">1,940 Fat-Finger rows (0.019%; 1,118 ≥ $100k carry 99.99% of FF value) move 18.0% ($175.1B)</span></div>
  <div style="display:flex;height:35px;border-radius:10px;overflow:hidden;font-size:12px;font-weight:700;color:#fff">
   <div style="width:81.83%;background:linear-gradient(90deg,#1E293B,#334155);display:flex;align-items:center;padding-left:14px">Unlabelled Payments · $795.4B (81.8%)</div>
   <div style="width:18.02%;background:linear-gradient(90deg,#E11D48,#F43F5E);display:flex;align-items:center;justify-content:center">Fat-Finger · $175.1B (18.0%)</div>
   <div style="width:0.15%;background:#F59E0B"></div>
  </div>
  <div style="display:flex;justify-content:space-between;font-size:10.8px;color:#475569;margin-top:6px">
   <span>Unlabelled ≠ normal (sparse 0.0701% label coverage) · 7d rate = centered weighted Σlabeled/Σrows</span>
   <span>Other 5 labelled categories combined: <b>$1.48B (0.15%)</b></span>
  </div>
 </div>'''

c1 = (chart_card('Daily Transaction Volume & 7-Day Labelled Rate', '93 days (30 Apr–31 Jul 2023 UTC) · 2 partial boundary days (6,161 & 2,311 rows)', 'daily_d') +
      f'<div class="card"><div class="card-h"><span class="card-t">Reconstructed Business-Rule Register</span><span class="card-s">7 feature dashboards (D2–D8; Routing &amp; Duration paired on D3)</span></div><table class="bi compact"><tr><th>Page</th><th>Feature</th><th>Reconstructed Rule</th><th>Status</th></tr>{reg_rows}</table></div>' +
      val_bar)

pages.append(make_page(0, '', 'Executive Overview & Data Credibility',
    'Unified view of 10M synthetic cross-border payments (30 Apr–31 Jul 2023 UTC), audit closure and reconstructed rules',
    'Mixed Status · 59/62 Pass', 'p', k1, 5,
    '<b>Structure closes deterministically</b> under disclosed conventions (routing <code>"..."</code>, FX NR→AUD); <b>anomaly risk concentrates behaviourally</b> in extreme amounts &amp; typology profiles.',
    'Correspondent payment systems separate <b>routing mechanics</b> (intermediation cost) from <b>fraud/error incentives</b> (value-driven); N08–N10 await validation and stay excluded.',
    'grid-template-columns:1.02fr 1.03fr;grid-template-rows:1fr 122px', c1,
    'V_validation_summary.json; D5_wilson_intervals.csv; D2_daily_series.csv; D1_anomaly_amount_profile.csv (PBI: rate_cis, daily_volume, anomaly_profile)'))

# ===== PAGE 2: TRANSACTION TYPE =====
k2 = (kpi_card('Type × Participant Link', 'V = 0.7071', 'Near-deterministic structural mapping', 'type', hero_cls='blue') +
      kpi_card('Type × Anomaly Link', 'V = 0.0032', 'Practically negligible overall association', 'anomaly', 'emerald') +
      kpi_card('Direct Share', '63.2%', '6.32M rows · 0.0695% labelled', 'layers', 'navy') +
      kpi_card('Indirect Share', '32.6%', '3.26M rows · 0.0756% labelled', 'routing', 'amber') +
      kpi_card('Covered Share', '4.2%', '0.42M rows · 0.0353% (147 labels)', 'check', 'coral'))

g_t = ta.groupby(['t', 'lab']).c.sum().unstack().loc[['Direct', 'Indirect', 'Covered']]
t_rows = ''.join(f'<tr><td><b>{t}</b></td><td>{g_t.loc[t].sum():,}</td><td>{mbar(g_t.loc[t].sum()/1e7*100)}</td><td>{g_t.loc[t, True]:,}</td><td><b>{g_t.loc[t, True]/g_t.loc[t].sum()*100:.4f}%</b></td><td>{note}</td></tr>'
                 for t, note in [('Direct', 'Always 2 banks (ordering → beneficiary)'), ('Indirect', '≥ 3 banks (serial correspondent chain)'), ('Covered', '≥ 3 banks (cover payment; only 13 scam rows across 416k)')])

c2 = (chart_card('Labelled Anomaly Rate by Transaction Type', '95% Wilson CI · dashed line = 0.0701% overall', 'type_rate_d') +
      chart_card('Transaction Type Mix Inside Every Anomaly Label', 'Direct/Indirect stay 60–68% / 30–40%; Covered drops to 0.1–0.7% on scams vs 4.5–4.7% on errors', 'type_mix') +
      f'<div class="card" style="grid-column:1 / span 2"><div class="card-h"><span class="card-t">Structural vs Risk Breakdown by Transaction Type</span><span class="card-s">n = 10,000,000 rows · 7,006 labelled · 3×7 χ² = 204.3 (V = 0.0032); 3×6 labelled V = 0.116</span></div><table class="bi"><tr><th>Type</th><th>Total Rows</th><th>Volume Share</th><th>Labelled</th><th>Labelled Rate</th><th>Structural Meaning</th></tr>{t_rows}</table></div>')

pages.append(make_page(1, '', 'Transaction Type: Structure, Not Risk',
    'Feature Group 1 · Isolating routing topology from anomaly generation',
    'Partial · N01 Wording', 'p', k2, 5,
    '<code>Direct</code> ⇔ 2 participants; <code>Indirect / Covered</code> ⇔ ≥ 3 participants. Anomaly labels show <b>no practically meaningful overall association</b> with type (V = 0.0032; χ² rejects exact independence at n = 10M).',
    'Routing type reflects <b>bilateral bank account access</b> (nostro/vostro cost); FATF SRC-10 anchors risk-based monitoring by behaviour rather than payment rail.',
    'grid-template-columns:1fr 1.05fr;grid-template-rows:1fr 182px', c2,
    'V_N01_effect_summary.csv; V_N01_type_anomaly_contingency.csv; D1_type_participants_contingency.csv (PBI: type_anomaly)'))

# ===== PAGE 3: ROUTING & HIDDEN HOPS =====
k3 = (kpi_card('Hidden-Hop Closure', '0 Errors', '767,204 gapped rows (831,251 hops) closed', 'routing', hero_cls='blue') +
      kpi_card('Gapped Routes', '7.67%', '767,204 rows carry "..." markers', 'layers', 'amber') +
      kpi_card('Gapped Duration (1→4)', '140→505.5 s', 'Non-linear (+153, +162.5, +50 s)', 'clock', 'navy') +
      kpi_card('Hop-3 Anomaly Rate', '0.215%', '9 / 4,188 rows (z = 3.53, p = 0.0004)', 'anomaly', 'coral') +
      kpi_card('Endpoint Mismatch (10M)', '4.98% / 4.99%', 'First (498k) / last (499k); 95.17% cross-ctry', 'ccy', 'emerald'))

def fmt_gap_share(s):
    if s >= 0.1: return f'{s:.1f}%'
    if s >= 0.01: return f'{s:.3f}%'
    if s >= 0.001: return f'{s:.3f}%'
    return '<0.001%'

g_rows = ''.join(f'<tr><td><b>{r.extra_hops} hidden hop{"s" if r.extra_hops>1 else ""}</b></td><td>{r.n_rows:,}</td><td>{mbar(r.n_rows/767204*100, "amber" if r.extra_hops==3 else "", label=fmt_gap_share(r.n_rows/767204*100))}</td><td>{r.labeled:,}</td><td><b>{f"{r.rate*100:.3f}%" if r.labeled else "Not estimable"}</b></td><td><b>{r.med_dur:g} s</b></td><td>${r.med_amt:,.0f}</td></tr>' for r in gp.itertuples())

c3 = (chart_card('Gapped Route Volume by Hidden Hop Count (Log Scale)', '92.3% hide 1 intermediary · 0 identity exceptions · y-floor = 0.35 for n = 1', 'hop_vol_d') +
      chart_card('Settlement Duration & Labelled Rate by Hidden Hops', 'Gapped rows only (n = 767,204) · 95% Wilson CIs shown · hops 4–6 not estimable', 'hops_d') +
      f'<div class="card" style="grid-column:1 / span 2"><div class="card-h"><span class="card-t">Complete Hidden-Hop Profile (767,204 Gapped Paths; 831,251 Total Hidden Hops)</span><span class="card-s">Median amount stays flat (~$3.6k); duration rises non-linearly across 1–4 hops and declines on small-n hops 5–6</span></div><table class="bi compact"><tr><th>Hidden Hops</th><th>Rows</th><th>Share of Gapped</th><th>Labelled</th><th>Labelled Rate</th><th>Median Duration</th><th>Median Amount</th></tr>{g_rows}</table></div>')

pages.append(make_page(2, '', 'Routing Behaviour: Hidden Hops & Latency',
    'Feature Group 2 · Recovering invisible intermediaries from ASCII "..." route markers (gapped paths)',
    'Audit F02/F06 · Partial N05', 'p', k3, 5,
    '<code>hidden_hops = count("..." in BIC8_PATH)</code> closes with <b>0 exceptions on 767,204 gapped rows (831,251 hops)</b>. Within gapped paths, median duration rises non-linearly <b>140→505.5 s</b> (1–4 hops; association).',
    'Real-world context (SWIFT gpi / FATF / CPMI): nested correspondent chains reduce visibility and may add AML screening, queueing &amp; cut-off delays.',
    'grid-template-columns:1fr 1.05fr;grid-template-rows:1fr 222px', c3,
    'R4_dots_vs_extra_gapped.csv; R19_endpoint_mismatch_counts.csv; V_N05_gap_hop_profile.csv; V_N05_hop3_vs_rest.csv (PBI: gap_profile)'))

# ===== PAGE 4: CURRENCIES & FX RULE =====
k4 = (kpi_card('FX Rule Closure', '12.05M', '12,045,967 pred = obs (0 exc., NR→AUD)', 'ccy', hero_cls='emerald') +
      kpi_card('Continuous Paths', '9.23M', '92.3% of dataset tested without gaps', 'check', 'blue') +
      kpi_card('Home-Currency Map', '228 Rows', 'Direct-ordering mode · NA→NAD (no-NA read)', 'layers', 'navy') +
      kpi_card('Vehicle Currencies', '49.0%', 'EUR (32.0%) + USD (17.0%) volume share', 'value', 'amber') +
      kpi_card('Disclosed Conventions', 'NR→AUD', 'NR→EUR = 3 exc. · 2 ER rows use "?" sentinel', 'anomaly', 'coral'))

cur_rows = ''.join(f'<tr><td><b>{r.CURRENCY_CODE}</b></td><td>{r.n_rows:,}</td><td>{mbar(r.n_rows/1e7*100, "emerald" if i<2 else "")}</td><td>${r.med_usd:,.0f}</td><td>${r.usd_sum/1e9:,.1f}B</td><td>{mbar(r.usd_sum/972041020382.09*100, "amber")}</td></tr>'
                   for i, r in enumerate(cp.head(6).itertuples()))

c4 = (chart_card('Top 10 Settlement Currencies: Volume Share & Median Amount', 'Settlement CURRENCY_CODE (≠ bank home_currency) · Top 12 = 81.4% of rows', 'ccy_bar_d') +
      chart_card('Volume Share vs USD Value Share (Top 10 Currencies)', 'Volume base = 10M rows · USD value base = $972.0B (USD & CHF punch above weight)', 'ccy_val_d') +
      f'<div class="card" style="grid-column:1 / span 2"><div class="card-h"><span class="card-t">Top 6 Settlement Currencies Profile</span><span class="card-s">FX converts deterministically where consecutive bank home currencies differ (map requires keep_default_na=False for NA→NAD, F05)</span></div><table class="bi"><tr><th>Currency</th><th>Transactions</th><th>Volume Share</th><th>Median USD</th><th>Total USD Value</th><th>Value Share</th></tr>{cur_rows}</table></div>')

pages.append(make_page(3, 'emerald', 'Currencies Used & Deterministic FX Rule',
    'Feature Group 3 · Reconstructing exact currency conversion triggers across 9.23M continuous paths',
    'Audit-Verified · F04/F05', 'v', k4, 5,
    'On continuous paths, FX triggers iff <code>home_ccy(bank<sub>i</sub>) ≠ home_ccy(bank<sub>i+1</sub>)</code> via the 228-row Direct-ordering mode map (<b>0 exc. under NR→AUD</b>; NR→EUR = 3 exc.; 2 ER "?" rows; NA→NAD).',
    'Banks settle via local nostro/vostro accounts; EUR &amp; USD act as <b>vehicle currencies</b>. Deterministic FX checks with disclosed edge-case conventions align with BCBS governance (SRC-07).',
    'grid-template-columns:1.05fr 1fr;grid-template-rows:1fr 222px', c4,
    'R11_fx_rule_exceptions.csv; F2_home_currency_AUD_tiebreak.csv; R11_H13_NR_tiebreak_summary.csv; D4_currency_profile.csv (PBI: currency_profile)'))

# ===== PAGE 5: PAYMENT VALUES & EXTREME TAIL =====
k5 = (kpi_card('≥ $100M Tail Rate', '54.18%', '162 / 299 labelled (773× baseline)', 'anomaly', hero_cls='coral') +
      kpi_card('Top-100 Labelled', '88 / 100', 'All 88 Fat-Finger · CI 80.2–93.0%', 'trend', 'amber') +
      kpi_card('Top-100 Value Share', '16.1%', '$156.8B of $972.0B (ranked by USD_AMOUNT)', 'value', 'blue') +
      kpi_card('≥ $1M Tail Rate', '0.73%', '953 / 130,141 rows (1.30% vol; 10.5× base)', 'zap', 'navy') +
      kpi_card('Unlabelled Median', '$3,663', '$3,662.58 unlabelled ($3,661.90 all 10M)', 'check', 'emerald'))

thr_rows = ''.join(f'<tr><td><b>{t}</b></td><td>{n}</td><td>{l}</td><td>{mbar(r, "coral" if r>5 else "amber", dec=2)}</td><td>{s}</td></tr>' for t, n, l, r, s in [
    ('≥ $10B (Ultra-tail)', '3', '3', 100.00, 'All 3 rows labelled (Fat-finger)'),
    ('≥ $100M (Review Gate)', '299', '162', 54.18, '0.003% volume · 45.82% unlabelled (~3.2 rows/day)'),
    ('≥ $1M (Enhanced Tier)', '130,141', '953', 0.73, '1.30% volume · 13.6% of all labels'),
    ('≥ $100k (Broad Tier)', '968,648', '1,572', 0.16, '9.69% volume · 22.4% of all labels'),
])

c5 = (chart_card('U-Shaped Labelled Rate Across USD Log-Amount Bins', 'Half-open bins [10^b, 10^(b+1)) USD_AMOUNT · unlabelled max $1.395B sits on A4 boundary', 'amount_u_d') +
      chart_card('Top 100 Largest Payments by Rank Quartile', 'Ranked by USD_AMOUNT (all 100 valid > 0) · 88% Fat-finger · 12% Unlabelled', 'top100_d') +
      f'<div class="card" style="grid-column:1 / span 2"><div class="card-h"><span class="card-t">Extreme-Value Escalation Thresholds (Proposed Lane 1 Sizing — Synthetic Calibration)</span><span class="card-s">Reviewing 299 payments ≥ $100M captures 162 anomalies (54.18% labelled; synthetic thresholds require real-traffic recalibration)</span></div><table class="bi"><tr><th>Threshold Tier</th><th>Total Rows</th><th>Labelled Rows</th><th>Labelled Rate</th><th>Operational Note</th></tr>{thr_rows}</table></div>')

pages.append(make_page(4, 'risk', 'Payment Values & Extreme-Tail Concentration',
    'Feature Group 4 · Why extreme value concentrates risk without equating size to guilt',
    'Audit-Verified · F08 / N02', 'v', k5, 5,
    'Prioritise <b>≥ $100M tail</b> (54.18% labelled; 100% ≥ $10B). Crucial boundary: <b>large ≠ anomalous</b> (45.82% unlabelled; only 0.73% labelled at ≥ $1M) and <b>unlabelled ≠ normal</b>.',
    'Keying errors scale exposure rapidly; reviewing <b>299 rows ≥ $100M (~3.2/day)</b> is a compact proposed four-eyes surface aligned with BCBS resilience principles (SRC-07; ROI not calculated).',
    'grid-template-columns:1.25fr 1fr;grid-template-rows:1fr 192px', c5,
    'D4_log_amount_histogram.csv; D4_top100_amounts.csv; V_N02_labeled_share_by_threshold.csv (PBI: amount_hist, top100)'))

# ===== PAGE 6: ANOMALY TYPOLOGIES =====
k6 = (kpi_card('Fat-Finger Median', '71.05×', '$260,241 median · n = 1,940 (z = 36.1)', 'anomaly', hero_cls='coral') +
      kpi_card('CEO Scam (BEC)', '5.625×', '$20,602 median · n = 945 (z = 17.6)', 'value', 'amber') +
      kpi_card('Romance Scam', '0.0299×', '$109 median · n = 2,476 (z = −54.6)', 'trend', 'emerald') +
      kpi_card('Romance Frequency', '4.95 / acct', 'Mean 4.95 vs baseline mean 25.57 (med 3.0)', 'clock', 'blue') +
      kpi_card('Process Anomalies', '≈ 1.0×', 'Duplicate, Recall & Acct-Replace span 1×', 'layers', 'navy'))

nm = {'UNLABELED': 'Unlabelled Baseline', 'ROMANCE_SCAM': 'Romance Scam', 'FAT_FINGER_MISTAKE': 'Fat-Finger Mistake', 'CEO_SCAM': 'CEO Scam (BEC)', 'DUPLICATE_PAYMENT': 'Duplicate Payment', 'ACCOUNT_REPLACEMENT_SCAM': 'Account Replacement', 'CUSTOMER_RECALL': 'Customer Recall'}
an_rows = ''.join(f'<tr><td><b>{nm[r.a]}</b></td><td>{r.n_rows:,}</td><td>{f"{r.n_rows/7006*100:.1f}%" if r.a!="UNLABELED" else "—"}</td><td><b>${r.med:,.2f}</b></td><td>${r.p25:,.0f} – ${r.p75:,.0f}</td><td>{mbar(r.usd_sum/972041020382.09*100, "coral" if r.a=="FAT_FINGER_MISTAKE" else "blue", label=fmt_small_pct(r.usd_sum/972041020382.09*100))}</td></tr>'
                  for r in ap.itertuples())

c6 = (chart_card('Median Amount Ratio vs Unlabelled Baseline (95% Bootstrap CI)', '10k percentile bootstrap (seed 2026) ÷ fixed unlabelled median $3,662.58', 'forest_d') +
      chart_card('USD Amount Interquartile Range (P25–P75) & Median', 'Log scale · white dot = median · all 6 labels sum to 7,006', 'anomaly_iqr_d') +
      f'<div class="card" style="grid-column:1 / span 2;padding:11px 16px"><div class="card-h" style="margin-bottom:4px"><span class="card-t">Complete Anomaly Typology Profile</span><span class="card-s">Exact USD value shares shown (non-zero small shares 0.0005%–0.135% sum to $1.48B)</span></div><table class="bi compact" style="font-size:11.3px"><tr><th>Anomaly Typology</th><th>Rows</th><th>Share of Labels</th><th>Median USD</th><th>IQR (P25 – P75)</th><th>Share of Value</th></tr>{an_rows}</table></div>')

pages.append(make_page(5, 'risk', 'Anomaly Typologies & Amount Signatures',
    'Feature Group 5 · Six distinct anomaly mechanisms demand typology-specific controls',
    'Verified N02/N04 · Partial N03', 'p', k6, 5,
    'Screen <b>Fat-Finger (71.05×)</b> &amp; <b>CEO (5.63×)</b> by high value; <b>Romance (0.03×)</b> is small-amount with below-mean frequency (mean 4.95 vs 25.57/acct; med 3.0); 3 process labels span 1×.',
    '<b>Real-world context:</b> BEC targets corporate wires (FBI IC3); romance scams span $650–$700 app/gift-card to $10,000 wire medians (FTC SRC-05) — synthetic $109 reflects a small-ticket profile.',
    'grid-template-columns:1.05fr 1fr;grid-template-rows:1fr 246px', c6,
    'V_N02N03N04_anomaly_median_mw.csv; D1_anomaly_amount_profile.csv; V_N03_romance_frequency_probe.csv (PBI: anomaly_effect, anomaly_profile)'))

# ===== PAGE 7: CALENDAR & TIMING =====
k7 = (kpi_card('Weekday / Weekend', '3.25×', '134.6k vs 41.4k/day (3.19× on 91 full days)', 'calendar', hero_cls='amber') +
      kpi_card('Intraday Peak / Trough', '2.69×', '15:00 (586k) vs 03:00 UTC (218k; 93d total)', 'clock', 'blue') +
      kpi_card('Weekday Rate', '0.0695%', '6,174 / 8.88M · CI 0.0678–0.0713%', 'check', 'navy') +
      kpi_card('Weekend Rate', '0.0744%', '832 / 1.12M · CI 0.0695–0.0796%', 'anomaly', 'coral') +
      kpi_card('Weekend Uplift Test', 'p = 0.067', 'Two-sided z = 1.84 (ns at α = 0.05)', 'layers', 'emerald'))

c7 = (chart_card('Daily Transaction Volume & 7-Day Moving Anomaly Rate', 'Peak week 19–23 Jun (0.073%) · 2 partial days: 30 Apr (6,161) & 31 Jul 2023 (2,311) · 7d centered rate', 'daily_d') +
      chart_card('Hourly Activity Heatmap by Day of Week (UTC)', 'Mon–Fri business hours hold bulk of 93-day cumulative volume; Saturday is quietest', 'heatmap_d') +
      chart_card('Intraday Volume Profile (UTC)', '15:00 UTC peak aligns contextually with EU–US overlap hours (observational context)', 'hourly_d') +
      chart_card('Weekday vs Weekend Labelled Rate (95% Wilson CI)', 'Overlapping CIs & p = 0.067 show no significant weekend uplift (not proof of identical rates)', 'weekrate_d'))

pages.append(make_page(6, 'amber', 'Calendar & Timing: Capacity Context, Not Proven Risk',
    'Feature Group 6 · Disentangling strong operational seasonality from non-significant weekend rate differences (2023 UTC)',
    'Verified · N06', 'v', k7, 5,
    'Calendar shapes <b>operational volume (3.25× weekday/weekend; 2.69× intraday)</b>; weekend rate difference (+0.0049 pp) is <b>not statistically significant</b> (two-sided z = 1.84, p = 0.067; does not prove equality).',
    'Dataset-derived seasonality aligns contextually with clearing hours &amp; EU–US overlap (operating-hours context: CPMI SRC-08); staff queues by volume, keep thresholds neutral.',
    'grid-template-columns:1fr 1fr;grid-template-rows:1.05fr 1fr', c7,
    'D2_daily_series.csv; V_N06_weekend_vs_weekday.csv; D2_hour_dow_long.csv (PBI: daily_volume, hour_dow, rate_cis)',
    h1_size='26.5px'))

# ===== PAGE 8: BANK NETWORK =====
k8 = (kpi_card('Repeat-Pair Volume', '93.3%', '623,167 repeat pairs carry 9.33M rows', 'network', hero_cls='blue') +
      kpi_card('Distinct Bank Pairs', '1.29M', '1,293,631 pairs (670,464 singletons)', 'routing', 'navy') +
      kpi_card('Ordering HHI', '0.0020', '8,392 BICs · top-10 share 8.95%', 'check', 'emerald') +
      kpi_card('Beneficiary HHI', '0.0027', '8,266 BICs · top-10 share 11.30%', 'layers', 'amber') +
      kpi_card('Rows / Pair (All 1.29M)', '7.7 / 1', 'All mean 7.7, med 1 · repeat mean 15.0 (med n/r)', 'trend', 'coral'))

bic_rows = ''.join(f'<tr><td><b>{r.side.title()} BICs</b></td><td>{int(r.n_bics):,}</td><td><b style="color:#059669">{r.hhi:.4f}</b></td><td>{r.gini:.4f}</td><td>{r.top1_share*100:.2f}%</td><td>{r.top5_share*100:.2f}%</td><td>{mbar(r.top10_share*100, dec=2)}</td><td>{mbar(r.top50_share*100, "amber", dec=2)}</td></tr>'
                   for r in bc.itertuples())

c8 = (chart_card('Top 12 Ordering → Beneficiary Bank Pairs', 'Top pair = 20,005 rows (0.20% of all 10M rows)', 'pairs_d') +
      chart_card('Institutional Concentration: Ordering vs Beneficiary BICs', 'HHI ≪ 0.15 (0–1 count scale, DOJ/FTC) shows no single-BIC volume dominance', 'bic_d') +
      f'<div class="card" style="grid-column:1 / span 2"><div class="card-h"><span class="card-t">BIC Network Concentration Summary (Ordering vs Beneficiary)</span><span class="card-s">High Gini reflects long tail of small banks; ultra-low HHI rules out single-BIC volume monopoly (does not preclude operational importance)</span></div><table class="bi"><tr><th>Network Side</th><th>Distinct BICs</th><th>HHI (0–1)</th><th>Gini</th><th>Top-1 Share</th><th>Top-5 Share</th><th>Top-10 Share</th><th>Top-50 Share</th></tr>{bic_rows}</table></div>')

pages.append(make_page(7, '', 'Bank Network: Reused Pairs, Low Node Concentration',
    'Feature Group 7 · Corridor reuse vs institutional volume concentration across 8,300+ banks',
    'Verified · N07', 'v', k8, 5,
    '<b>Monitor pairs, not nodes:</b> across 1.29M distinct pairs (all-pairs mean 7.7, med 1), <b>623,167 repeat pairs carry 93.3% of rows</b> (repeat mean 15.0; repeat med not reported); HHI 0.0020 / 0.0027.',
    'In correspondent banking, fixed KYC/AML due-diligence &amp; nostro liquidity costs are consistent with corridor reuse; monitor new pairs or shifts rather than wholesale node de-risking (FATF SRC-10, date unverified).',
    'grid-template-columns:1.05fr 1fr;grid-template-rows:1fr 158px', c8,
    'D3_pairs_top20_count.csv; V_N07_pairs_recalc.csv; D3_bic_concentration_summary.csv (PBI: top_pairs, bic_conc)',
    h1_size='26.5px'))

assert len(pages) == 8, len(pages)
html = f'<!doctype html><html><head><meta charset="utf-8"><title>Σ IsoMorph X — UMDAC 2026 Final BI Dashboard Set v3</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(os.path.join(ROOT, 'dashboard_final_v3.html'), 'w', encoding='utf-8').write(html)
print('dashboard_final_v3.html built cleanly! 8 pages, prominent 26.5-27px titles & 14.2px chart titles + thematic icons integrated.')
