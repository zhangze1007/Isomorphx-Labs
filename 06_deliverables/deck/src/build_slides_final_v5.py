# -*- coding: utf-8 -*-
"""FINAL v4 Bold 50px Headlines, Numeral Punch & Exact #1708B5 Cover — 19-Slide Deck for TEAM Σ ISOMORPH X (UMDAC Datathon 2026).
Strictly preserves ALL audit-verified numbers, denominators, CIs, caveats, APA URLs, verification chips,
and ZERO em-dashes while elevating layout openness, vertical balance, thematic outline iconography,
Slide 10 six-anomaly symbols, and sequential Georgia Italic Figure 1-8 captions.
"""
import os

ROOT = r'C:\Users\fucha\.gemini\antigravity\scratch\umdac_datathon_2026'
TOTAL = 19
SYN = 'Synthetic dataset (fictitious payment data; 30 Apr to 31 Jul 2023 UTC). Not real SWIFT network statistics.'

# ==============================================================================
# COHESIVE OUTLINE ICON LIBRARY (uniform 24x24 viewBox, stroke-width 1.85, round caps/joins)
# ==============================================================================
def svg(paths, sw='1.85'):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'

IC = {
    # Core financial, analytical & governance symbols
    'database':    svg('<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.66 3.58 3 8 3s8-1.34 8-3V5"/><path d="M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3"/>'),
    'search':      svg('<circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>'),
    'puzzle':      svg('<path d="M19.439 7.85c-.049.322.059.648.289.878l1.568 1.568c.47.47.706 1.087.706 1.704s-.235 1.233-.706 1.704l-1.611 1.611a.98.98 0 0 1-.837.276c-.47-.07-.802-.48-.968-.925a2.501 2.501 0 1 0-3.214 3.214c.446.166.855.497.925.968a.979.979 0 0 1-.276.837l-1.61 1.61a2.404 2.404 0 0 1-1.705.707 2.402 2.402 0 0 1-1.704-.706l-1.568-1.568a1.026 1.026 0 0 0-.877-.29c-.493.074-.84.504-1.02.968a2.5 2.5 0 1 1-3.237-3.237c.464-.18.894-.527.967-1.02a1.026 1.026 0 0 0-.289-.877l-1.568-1.568A2.402 2.402 0 0 1 2 12c0-.617.236-1.234.706-1.704L4.317 8.685a.98.98 0 0 1 .837-.276c.47.07.802.48.968.925a2.501 2.501 0 1 0 3.214-3.214c-.446-.166-.855-.497-.925-.968a.979.979 0 0 1 .276-.837l1.61-1.61a2.404 2.404 0 0 1 1.705-.707 2.402 2.402 0 0 1 1.704.706l1.568 1.568c.23.23.556.338.877.29.493-.074.84-.504 1.02-.968a2.5 2.5 0 1 1 3.237 3.237c-.464.18-.894.527-.967 1.02Z"/>'),
    'chart_bar':   svg('<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/><line x1="3" y1="20" x2="21" y2="20"/>'),
    'lightbulb':   svg('<path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>'),
    'sliders':     svg('<line x1="4" y1="6" x2="20" y2="6"/><circle cx="9" cy="6" r="2"/><line x1="4" y1="12" x2="20" y2="12"/><circle cx="15" cy="12" r="2"/><line x1="4" y1="18" x2="20" y2="18"/><circle cx="10" cy="18" r="2"/>'),
    'shield_ok':   svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11.2 14.2 15.5 9.8"/>'),
    'fingerprint': svg('<path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"/><path d="M14 13.12c0 2.38 0 6.38-1 8.88"/><path d="M17.29 21.02c.12-.6.43-2.3.5-3.02"/><path d="M2 12a10 10 0 0 1 18-6"/><path d="M2 16h.01"/><path d="M21.8 16c.2-2 .131-5.354 0-6"/><path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"/><path d="M8.65 22c.21-.66.45-1.32.57-2"/><path d="M9 6.8a6 6 0 0 1 9 5.2v2"/>'),
    'bank':        svg('<polygon points="12 2 2 7 22 7 12 2"/><line x1="4" y1="11" x2="4" y2="18"/><line x1="9.3" y1="11" x2="9.3" y2="18"/><line x1="14.7" y1="11" x2="14.7" y2="18"/><line x1="20" y1="11" x2="20" y2="18"/><line x1="2" y1="21" x2="22" y2="21"/>'),
    'route':       svg('<circle cx="5" cy="18" r="2.8"/><circle cx="19" cy="6" r="2.8"/><path d="M7.8 18h6.2a3.5 3.5 0 0 0 0-7h-4a3.5 3.5 0 0 1 0-7h6.2"/>'),
    'eye_off':     svg('<path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94"/><path d="M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19"/><line x1="1" y1="1" x2="23" y2="23"/>'),
    'globe':       svg('<circle cx="12" cy="12" r="9"/><line x1="3" y1="12" x2="21" y2="12"/><path d="M12 3a14.5 14.5 0 0 0 0 18 14.5 14.5 0 0 0 0-18"/>'),
    'fx_swap':     svg('<polyline points="17 2 21 6 17 10"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><polyline points="7 22 3 18 7 14"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>'),
    'coins':       svg('<circle cx="9" cy="10" r="6"/><path d="M15.4 10.3A6 6 0 1 1 10.3 19.4"/><path d="M9 7v6"/><path d="M7.5 8.5h3"/>'),
    'clock':       svg('<circle cx="12" cy="12" r="9.5"/><polyline points="12 6.5 12 12 16 14"/>'),
    'hourglass':   svg('<path d="M5 2h14"/><path d="M5 22h14"/><path d="M6 2v4a6 6 0 0 0 6 6 6 6 0 0 0 6-6V2"/><path d="M6 22v-4a6 6 0 0 1 6-6 6 6 0 0 1 6 6v4"/>'),
    'dollar':      svg('<circle cx="12" cy="12" r="9.5"/><path d="M15 9.2c0-1.5-1.3-2.5-3-2.5s-3 1-3 2.3c0 1.4 1.1 2 3 2.5s3 1.2 3 2.6c0 1.5-1.3 2.5-3 2.5s-3-1-3-2.4"/><line x1="12" y1="5" x2="12" y2="19"/>'),
    'calendar':    svg('<rect x="3" y="4" width="18" height="17" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>'),
    'network':     svg('<circle cx="18" cy="5" r="2.8"/><circle cx="6" cy="12" r="2.8"/><circle cx="18" cy="19" r="2.8"/><line x1="8.6" y1="13.4" x2="15.4" y2="17.6"/><line x1="15.4" y1="6.4" x2="8.6" y2="10.6"/>'),
    'layers':      svg('<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>'),
    'scales':      svg('<line x1="12" y1="3" x2="12" y2="21"/><line x1="6" y1="21" x2="18" y2="21"/><line x1="4" y1="7" x2="20" y2="7"/><path d="M4 7l-2 6h6l-2-6z"/><path d="M20 7l-2 6h6l-2-6z"/>'),
    'target':      svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'),
    'check_circ':  svg('<circle cx="12" cy="12" r="9.5"/><polyline points="8.5 12.2 10.8 14.5 15.8 9.5"/>'),
    'ban_circ':    svg('<circle cx="12" cy="12" r="9.5"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/>'),
    'alert_tri':   svg('<path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>'),
    'book':        svg('<path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2z"/><path d="M22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>'),
    'arrow_r':     svg('<line x1="4" y1="12" x2="20" y2="12"/><polyline points="14 6 20 12 14 18"/>', '2.1'),
    'arrow_dash':  svg('<line x1="3" y1="12" x2="7" y2="12"/><line x1="10" y1="12" x2="14" y2="12"/><line x1="17" y1="12" x2="20" y2="12"/><polyline points="15 7 20 12 15 17"/>', '2.1'),

    # SPECIAL REQUIREMENT — SLIDE 10 SIX DISTINCT ANOMALY SYMBOLS (symbolic outline only)
    # 1. Fat-Finger: keyboard keys + miskey tap highlight
    'anom_fatfinger': svg('<rect x="2" y="6" width="20" height="12" rx="2.2"/><line x1="6" y1="10" x2="6.01" y2="10"/><line x1="10" y1="10" x2="10.01" y2="10"/><line x1="14" y1="10" x2="14.01" y2="10"/><line x1="18" y1="10" x2="18.01" y2="10"/><line x1="7" y1="14" x2="17" y2="14"/><path d="M12 2v2"/><path d="M8.5 3l1 1.5"/><path d="M15.5 3l-1 1.5"/>'),
    # 2. CEO Scam (BEC): executive suit/tie silhouette + impersonation alert badge
    'anom_ceo':       svg('<circle cx="10" cy="7" r="3.5"/><path d="M3.5 20v-1.5A4.5 4.5 0 0 1 8 14h4a4.5 4.5 0 0 1 4.5 4.5V20"/><polyline points="10 14 9 17.5 10 19 11 17.5 10 14"/><circle cx="19" cy="6.5" r="2.8"/><line x1="19" y1="5.3" x2="19" y2="6.9"/><line x1="19" y1="8.1" x2="19.01" y2="8.1"/>'),
    # 3. Account Replacement: user account card with switch/replace circular arrows
    'anom_account':   svg('<rect x="2.5" y="4.5" width="13" height="10" rx="2"/><circle cx="7" cy="9" r="1.5"/><line x1="10.5" y1="8.5" x2="13.5" y2="8.5"/><line x1="10.5" y1="11.2" x2="13.5" y2="11.2"/><path d="M18 11v6.5a2 2 0 0 1-2 2H8.5"/><polyline points="11 17 8.5 19.5 11 22"/><polyline points="15.8 13.2 18 11 20.2 13.2"/>'),
    # 4. Customer Recall: bold reverse U-turn payment recall arrow
    'anom_recall':    svg('<polyline points="9 14 4 9 9 4"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>'),
    # 5. Duplicate Payment: twin overlapping payment documents
    'anom_duplicate': svg('<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h2"/><line x1="11.5" y1="12.5" x2="16.5" y2="12.5"/><line x1="11.5" y1="16" x2="15" y2="16"/>'),
    # 6. Romance Scam: heart outline with subtle deception fracture line
    'anom_romance':   svg('<path d="M19.5 12.57L12 20l-7.5-7.43A5 5 0 0 1 12 6.01a5 5 0 0 1 7.5 6.56z"/><polyline points="12 7.5 10.6 11 13.4 13 11.8 16.5"/>'),
}

def ibadge(name, cls='ib-blue', sz=36):
    isz = int(sz * 0.54)
    return f'<span class="ib {cls}" style="width:{sz}px;height:{sz}px"><span style="width:{isz}px;height:{isz}px;display:inline-flex">{IC[name]}</span></span>'

def kicker(icon_name, text):
    return f'<div class="kicker"><span class="k-ic">{IC[icon_name]}</span><span>{text}</span></div>'

CSS = r'''
@page{size:1440px 810px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff;font-family:'Inter','Segoe UI',sans-serif;color:#1C1E26;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-feature-settings:"tnum" 1,"cv02" 1}

/* FLEX-COLUMN SLIDE SHELL: guarantees clean vertical balance with ZERO dead bottom gaps */
.slide{width:1440px;height:810px;position:relative;overflow:hidden;background:#FAFBFE;page-break-after:always;padding:28px 62px 38px 62px;display:flex;flex-direction:column}
.slide:last-child{page-break-after:auto}
.slide.royal{background:#1708B5;color:#fff}

/* HEADER SYSTEM (strictly preserves Black ALL CAPS titles + Royal Blue Georgia Bold subtitles) */
.hdr{flex-shrink:0}
.kicker{display:inline-flex;align-items:center;gap:7px;font-size:12.6px;font-weight:800;letter-spacing:.09em;color:#DF623A;text-transform:uppercase}
.k-ic{width:15px;height:15px;display:inline-flex;color:#DF623A;flex-shrink:0}
.k-ic svg{width:100%;height:100%}
.title{font-size:50px;font-weight:900;letter-spacing:-.025em;line-height:1.04;color:#000000;margin-top:4px;max-width:1316px;text-transform:uppercase}
.sub{font-family:Georgia,'Times New Roman',serif;font-size:17px;font-weight:700;color:#1708B5;margin-top:6px;line-height:1.34;max-width:1316px}

/* MAIN STAGE: vertically centers charts, diagrams, cards & tables cleanly */
.stage{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0;padding:8px 0}

/* DATA TYPOGRAPHY */
.df{font-family:Georgia,'Times New Roman',serif;font-weight:700}
.dnum{font-family:Georgia,'Times New Roman',serif;font-weight:700;color:#1708B5}

/* 3D TACTILE CARDS ('立体状卡牌' — tinted gradient body + crisp contour border + solid 3D offset block shadow, no top-line cardboard) */
.ed-card{position:relative;background:linear-gradient(155deg,#FFFFFF 0%,#EEF2FF 100%);border:2px solid #2A1FBF;border-radius:16px;padding:20px 22px;box-shadow:7px 7px 0px rgba(15,29,69,.24),inset 0 2px 0 rgba(255,255,255,.92)}
.ed-card::before{display:none}
.ed-card.navy{background:linear-gradient(155deg,#FFFFFF 0%,#E8EEF8 100%);border-color:#0F1D45;box-shadow:7px 7px 0px rgba(15,29,69,.28),inset 0 2px 0 rgba(255,255,255,.92)}
.ed-card.orange{background:linear-gradient(155deg,#FFFDFB 0%,#FDEEE5 100%);border-color:#DF623A;box-shadow:7px 7px 0px rgba(15,29,69,.24),inset 0 2px 0 rgba(255,255,255,.92)}
.ed-card.teal{background:linear-gradient(155deg,#FAFFFD 0%,#E3F6ED 100%);border-color:#117556;box-shadow:7px 7px 0px rgba(15,29,69,.24),inset 0 2px 0 rgba(255,255,255,.92)}
.ed-card.subtle{background:linear-gradient(155deg,#FFFFFF 0%,#F1F5FB 100%);border-color:#64748B;box-shadow:6px 6px 0px rgba(15,29,69,.20),inset 0 2px 0 rgba(255,255,255,.92)}

.soft-band{background:linear-gradient(155deg,#F6F8FF 0%,#EAEFFF 100%);border:1.8px solid #2A1FBF;border-left:5px solid #1708B5;border-radius:13px;padding:13px 18px;box-shadow:5px 5px 0px rgba(15,29,69,.20),inset 0 1.5px 0 rgba(255,255,255,.9)}
.soft-band.orange{background:linear-gradient(155deg,#FFFDFB 0%,#FDEEE5 100%);border-color:#DF623A;border-left:5px solid #DF623A}
.soft-band.warm{background:linear-gradient(155deg,#FFFEFA 0%,#FEF3C7 100%);border-color:#D97706;border-left:5px solid #D97706}
.soft-band.teal{background:linear-gradient(155deg,#FAFFFD 0%,#E3F6ED 100%);border-color:#117556;border-left:5px solid #117556}

.royal-bar{background:linear-gradient(145deg,#2111D6 0%,#14069F 100%);color:#fff;border:2px solid #0A035C;border-radius:15px;padding:16px 26px;box-shadow:7px 7px 0px rgba(15,29,69,.32),inset 0 1.5px 0 rgba(255,255,255,.28)}
.royal-bar b{color:#fff}
.royal-bar code{font-family:Consolas,monospace;background:rgba(255,255,255,.16);padding:2px 7px;border-radius:5px;font-size:13px}

/* COHESIVE OUTLINE ICON BADGES */
.ib{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;flex-shrink:0}
.ib svg{width:100%;height:100%}
.ib-blue{background:#EEF0FF;color:#1708B5}
.ib-navy{background:#EDF1F7;color:#0F1D45}
.ib-orange{background:#FFF1EB;color:#DF623A}
.ib-teal{background:#E8F7F1;color:#117556}
.ib-amber{background:#FFF5DC;color:#B45309}
.ib-glass{background:rgba(255,255,255,.15);color:#FFFFFF;border:1px solid rgba(255,255,255,.26)}

/* BREATHABLE ENLARGED CHART CONTAINER + ITALIC SERIF FIGURE CAPTION */
.chart-frame{position:relative;background:#FFFFFF;border:2px solid #CBD5E8;border-radius:16px;padding:13px 18px 11px;display:flex;justify-content:center;align-items:center;box-shadow:6px 6px 0px rgba(15,29,69,.18)}
.chart-frame.orange{border-color:#E9A68E}
.chart-frame.teal{border-color:#88C9B3}
.chart-frame img{max-width:100%;max-height:386px;width:auto;height:auto;display:block}
.fig-cap{font-family:'Times New Roman',Georgia,serif;font-style:italic;font-size:13.2px;color:#525B70;text-align:center;margin-top:8px;line-height:1.32}
.fig-cap b{font-style:italic;font-weight:700;color:#2E364A}

/* CLEAN EDITORIAL BOTTOM RULE & ECONOMICS STRIP (in flex flow, balanced spacing) */
.meta-strip{flex-shrink:0;border-top:1.5px solid #E2E7F2;padding-top:9px;margin-top:4px;display:flex;flex-direction:column;gap:4.5px}
.rule-line{font-family:Georgia,'Times New Roman',serif;font-size:13.4px;line-height:1.36;color:#1708B5;font-weight:700}
.rule-line .tag{font-family:'Inter','Segoe UI',sans-serif;display:inline-block;background:#1708B5;color:#fff;font-size:9.6px;font-weight:800;letter-spacing:.1em;padding:2px 8px;border-radius:5px;margin-right:8px;vertical-align:1px}
.rule-line code{font-family:Consolas,monospace;background:#EDF0FF;color:#1708B5;padding:1px 6px;border-radius:4px;font-size:12.2px;font-weight:700}
.econ-line{font-size:12.4px;line-height:1.36;color:#383D4C}
.econ-line .tag{display:inline-block;background:#FFF0CE;color:#9F5308;font-size:9.6px;font-weight:800;letter-spacing:.1em;padding:2px 8px;border-radius:5px;margin-right:8px;vertical-align:1px}
.econ-line b{color:#000000}

/* FOOTER */
.foot{position:absolute;left:62px;right:62px;bottom:10px;display:flex;justify-content:space-between;align-items:center;font-size:9.6px;color:#7C8396;border-top:1px solid #DFE3ED;padding-top:5px;gap:12px}
.slide.royal .foot{color:#B8B4F2;border-color:rgba(255,255,255,.22)}
.foot .r{display:flex;align-items:center;gap:10px;flex-shrink:0}
.foot .pg{font-weight:800;font-size:12px;color:#1708B5;white-space:nowrap}
.slide.royal .foot .pg{color:#fff}

/* STATUS CHIPS (preserved verification hierarchy) */
.chip{display:inline-block;font-size:9.6px;font-weight:800;letter-spacing:.06em;padding:3px 9px;border-radius:999px;text-transform:uppercase;white-space:nowrap}
.chip.v{background:#E3F5EE;color:#117556}
.chip.p{background:#FFF1D6;color:#9F5B05}
.chip.s{background:#EAE8FD;color:#1708B5}

.grid{display:grid;gap:18px}
a.url{color:#1708B5;text-decoration:underline;overflow-wrap:anywhere}
.arr-ic{width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center}
.arr-ic svg{width:100%;height:100%}
'''

def foot(n, src, chip='', chipcls='v'):
    c = f'<span class="chip {chipcls}">{chip}</span>' if chip else ''
    return f'<div class="foot"><div>Source: {src} · {SYN}</div><div class="r">{c}<span class="pg">{n:02d} / {TOTAL}</span></div></div>'

slides = []

# ==============================================================================
# SLIDE 1 — COVER (preserves locked Royal Blue identity & existing team mark)
# ==============================================================================
slides.append(f'''
<div class="slide royal" style="padding:0;display:block">
 <img src="assets/financial_district_royal.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none">
 <div style="position:absolute;left:76px;top:90px;width:960px">
  <div style="width:62px;height:4px;background:#DF623A;border-radius:2px;margin-bottom:24px"></div>
  <div style="font-size:90px;font-weight:900;letter-spacing:-.04em;line-height:.93;text-transform:uppercase;color:#fff">
   RECONSTRUCTING<br>THE RULES
  </div>
  <div style="font-size:86px;font-weight:900;letter-spacing:-.04em;line-height:.94;text-transform:uppercase;color:#fff;margin-top:42px">
   BEHIND 10 MILLION<br>CROSS-BORDER<br>PAYMENTS
  </div>
  <div style="margin-top:48px;font-size:15.5px;font-weight:800;letter-spacing:.06em;color:#fff">
   PRESENTED BY TEAM Σ ISOMORPH X &nbsp;·&nbsp; <span style="color:#C9C5FF;font-weight:600">UMDAC DATATHON 2026</span>
  </div>
 </div>
</div>''')

# ==============================================================================
# SLIDE 2 — PROBLEM STATEMENT (open editorial pillars + Database/Search/Puzzle icons + vertical balance)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('puzzle', 'Problem Statement')}
  <div class="title">THE CHALLENGE: HOW PAYMENT FEATURES INTERACT</div>
  <div class="sub">Uncover the business rules behind 10 million synthetic payments and explain them with real-world banking logic.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:24px">
   <div class="ed-card" style="padding:26px 26px;display:flex;flex-direction:column;min-height:336px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     {ibadge('database', 'ib-blue', 46)}
     <span style="font-size:32px;font-weight:800;color:#DCE2F5;line-height:1">01</span>
    </div>
    <div style="font-size:19.5px;font-weight:800;color:#1708B5;margin-top:18px;text-transform:uppercase">WHAT WE OBSERVE</div>
    <div style="width:36px;height:2.5px;background:#1708B5;margin-top:9px;border-radius:2px"></div>
    <div style="font-size:14.8px;line-height:1.62;color:#22242C;margin-top:14px">
     <span class="df">10 million synthetic payment records across 21 data fields and 93 calendar days (30 Apr to 31 Jul 2023 UTC; 2 partial boundary days).</span><br><br>
     Fields cover transaction type, payment routes, currencies, USD amounts, settlement duration, and sparse anomaly labels.
    </div>
   </div>
   <div class="ed-card navy" style="padding:26px 26px;display:flex;flex-direction:column;min-height:336px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     {ibadge('search', 'ib-navy', 46)}
     <span style="font-size:32px;font-weight:800;color:#DCE2F5;line-height:1">02</span>
    </div>
    <div style="font-size:19.5px;font-weight:800;color:#0F1D45;margin-top:18px;text-transform:uppercase">WHAT WE MUST INFER</div>
    <div style="width:36px;height:2.5px;background:#0F1D45;margin-top:9px;border-radius:2px"></div>
    <div style="font-size:14.8px;line-height:1.62;color:#22242C;margin-top:14px">
     Separate <b>structural rules</b> from <b>risk-relevant patterns</b> and generator artefacts.<br><br>
     Then connect each reconstructed rule back to real-world cross-border payment economics without conflating synthetic data with real SWIFT traffic.
    </div>
   </div>
   <div class="ed-card orange" style="padding:26px 26px;display:flex;flex-direction:column;min-height:336px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     {ibadge('puzzle', 'ib-orange', 46)}
     <span style="font-size:32px;font-weight:800;color:#F8DFD4;line-height:1">03</span>
    </div>
    <div style="font-size:19.5px;font-weight:800;color:#DF623A;margin-top:18px;text-transform:uppercase">WHY IT IS HARD</div>
    <div style="width:36px;height:2.5px;background:#DF623A;margin-top:9px;border-radius:2px"></div>
    <div style="font-size:14.8px;line-height:1.62;color:#22242C;margin-top:14px">
     <span class="df">Only 0.0701% of rows (7,006) carry anomaly labels</span>, and unlabelled does not mean normal.<br><br>
     Transaction type is not a risk shortcut, and <span class="df">767,204 routes</span> hide intermediaries behind <code>"..."</code> markers.
    </div>
   </div>
  </div>
  <div class="royal-bar" style="margin-top:26px;display:flex;align-items:center;justify-content:center;gap:14px;font-size:17.5px;font-weight:700;padding:19px 28px">
   {ibadge('shield_ok', 'ib-glass', 34)}
   <span>The task is reconstruction, not prediction. Every claim must survive an independent re-check.</span>
  </div>
 </div>
 {foot(2, 'Dataset documentation; D2_daily_series.csv; D5_wilson_intervals.csv (PBI: rate_cis)')}
</div>''')

# ==============================================================================
# SLIDE 3 — METHODOLOGY (Connected 7-stage process diagram with audit-backed descriptions & icons)
# ==============================================================================
pipe_steps = [
    ('#1708B5', 'ib-blue',   '1', 'fingerprint', 'Data Integrity Checks',   'SHA-256 / CRC32 hash checks and 10M-row parity across team parsers.'),
    ('#DF623A', 'ib-orange', '2', 'database',    'Feature Profiling',       'Systematic profiling of 21 fields across 93 days (30 Apr to 31 Jul 2023 UTC).'),
    ('#0F1D45', 'ib-navy',   '3', 'chart_bar',   'Relationship Analysis',   'Statistical association testing with χ², Cramér’s V, Wilson CIs, and Mann-Whitney.'),
    ('#1708B5', 'ib-blue',   '4', 'lightbulb',   'Hypothesis Development',  'Formulate testable structural and behavioural hypotheses (N01 to N07).'),
    ('#117556', 'ib-teal',   '5', 'sliders',     'Rule Reconstruction',     'Reconstruct deterministic 0-exception rules on type, hidden hops ("..."), and FX.'),
    ('#0F1D45', 'ib-navy',   '6', 'shield_ok',   'Independent Validation',  'Single-pass v12: 59 of 62 checks passed; 3 formulation-level differences. No checks classified as NOT VERIFIED in N01–N07.'),
    ('#DF623A', 'ib-orange', '7', 'globe',       'Economic Interpretation', 'Connect synthetic findings to real-world correspondent-banking context (7 APA sources).'),
]
pipe_rows = ''
for idx, (col, icls, num, icn, lbl, desc) in enumerate(pipe_steps):
    bdr = 'border-bottom:1px solid #EAEEF7;' if idx < len(pipe_steps) - 1 else ''
    pipe_rows += f'''<div style="display:flex;align-items:center;gap:14px;padding:10px 6px;{bdr}position:relative">
   <span style="width:28px;height:28px;border-radius:50%;background:{col};color:#fff;font-weight:800;font-size:12.5px;display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;z-index:2">{num}</span>
   {ibadge(icn, icls, 34)}
   <div style="min-width:0">
    <div style="font-size:15.5px;font-weight:800;color:#000000;line-height:1.18">{lbl}</div>
    <div style="font-size:12.4px;color:#475569;margin-top:2px;line-height:1.32">{desc}</div>
   </div>
  </div>'''

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('sliders', 'Methodology')}
  <div class="title">FROM RAW DATA TO RECONSTRUCTED RULES</div>
  <div class="sub">7 structured stages turn 10 million raw payment logs into auditable business rules with explicit verification status.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:515px 1fr;gap:40px;align-items:center">
   <div style="display:flex;flex-direction:column;gap:16px">
    <div class="ed-card" style="padding:20px 24px">
     <div style="display:flex;align-items:center;justify-content:space-between;padding-bottom:12px;border-bottom:1px solid #EAEEF7">
      <span style="font-size:14.5px;font-weight:800;color:#DF623A;letter-spacing:.05em">DATASET PROFILE · 30 APR TO 31 JUL 2023 UTC</span>
      {ibadge('database', 'ib-blue', 32)}
     </div>
     <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:16px">
      <div style="padding:8px 10px;background:#F8FAFE;border-radius:10px;border:1px solid #E9EEF8">
       <div class="dnum" style="font-size:40px;line-height:1">10 M</div>
       <div style="font-size:13.5px;font-weight:700;color:#0F1D45;margin-top:5px">Payment records</div>
      </div>
      <div style="padding:8px 10px;background:#F8FAFE;border-radius:10px;border:1px solid #E9EEF8">
       <div class="dnum" style="font-size:40px;line-height:1">93</div>
       <div style="font-size:13.5px;font-weight:700;color:#0F1D45;margin-top:5px">Calendar days (2 partial)</div>
      </div>
      <div style="padding:8px 10px;background:#F8FAFE;border-radius:10px;border:1px solid #E9EEF8">
       <div class="dnum" style="font-size:40px;line-height:1">21</div>
       <div style="font-size:13.5px;font-weight:700;color:#0F1D45;margin-top:5px">Data fields</div>
      </div>
      <div style="padding:8px 10px;background:#FFF7F2;border-radius:10px;border:1px solid #F9E1D6">
       <div class="dnum" style="font-size:40px;line-height:1;color:#DF623A">7,006</div>
       <div style="font-size:13.5px;font-weight:700;color:#0F1D45;margin-top:5px">Labelled rows (<span class="df">0.0701%</span>)</div>
      </div>
     </div>
    </div>
    <div class="soft-band orange" style="padding:16px 20px">
     <div style="display:flex;align-items:center;gap:9px">
      <span style="width:18px;height:18px;display:inline-flex;color:#DF623A">{IC['search']}</span>
      <span style="font-size:13.8px;font-weight:800;color:#1708B5;letter-spacing:.03em">TOOLS &amp; STATISTICAL METHODS BY FINDING</span>
     </div>
     <div style="font-size:12.8px;color:#22242C;margin-top:8px;line-height:1.52">
      <b>Stack:</b> R (<code>data.table</code>), DuckDB SQL, Python (<code>pandas/numpy</code>), Power BI.<br>
      <b>Methods:</b> Exact rules (F01/F02/F04/F06), χ² &amp; Cramér’s V (N01), Wilson 95% CIs &amp; two-proportion z (N02/N05/N06), Mann-Whitney &amp; 10k bootstrap (N02 to N04; Bonferroni in R pairwise tests), HHI/Gini (N07). Never rely on p-values alone.
     </div>
    </div>
   </div>
   <div class="ed-card navy" style="padding:18px 24px 14px;position:relative">
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:6px">
     <span style="font-size:16px;font-weight:800;color:#DF623A;letter-spacing:.04em">ANALYTICAL PIPELINE (7 STAGES)</span>
     <span style="font-size:11.5px;font-weight:700;color:#64748B">Audited end-to-end workflow</span>
    </div>
    <div style="position:relative">
     <div style="position:absolute;left:19.5px;top:24px;bottom:24px;width:2px;background:#DCE3F2;z-index:1"></div>
     {pipe_rows}
    </div>
    <div class="fig-cap" style="margin-top:6px;font-size:12.2px"><b>Analytical Pipeline:</b> seven-stage workflow from raw payment logs to audited rules and real-world context.</div>
   </div>
  </div>
 </div>
 {foot(3, 'column_map.csv; 01_load_and_map.R to 04_statistical_testing.R; v11b_compute.py; v12_validate.py; VALIDATION_REPORT_N01_N07.md')}
</div>''')

# ==============================================================================
# SLIDE 4 — DATA VALIDATION (verification icons + clear Stage-2 vs single-pass v12 distinction)
# ==============================================================================
checks_sq = ''.join(f'<span style="display:inline-block;width:16.2px;height:16.2px;border-radius:3px;margin-right:3.9px;background:{"#16A34A" if i < 59 else "#DC2626"}"></span>' for i in range(62))
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('shield_ok', 'Data Validation')}
  <div class="title">REPRODUCIBLE CLAIMS, TRANSPARENT CAVEATS</div>
  <div class="sub">Stage-2 file checks confirmed a byte-identical 10M-row dataset across team parsers, and a single-validator recomputation passed 59 of 62 checks across N01 to N07 (0 NOT VERIFIED).</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:16px">
   <div class="ed-card" style="padding:16px 18px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <span style="font-size:10px;font-weight:800;letter-spacing:.07em;color:#1708B5;text-transform:uppercase">Single-Validator v12</span>
     {ibadge('shield_ok', 'ib-blue', 34)}
    </div>
    <div class="dnum" style="font-size:34px;line-height:1;margin-top:8px">59 / 62</div>
    <div style="font-size:13.5px;font-weight:700;color:#000000;margin-top:5px">checks pass (single-pass v12)</div>
    <div class="df" style="font-size:11.6px;color:#475569;margin-top:8px;line-height:1.4">0 NOT VERIFIED in N01 to N07 · 3 MW rank differences</div>
   </div>
   <div class="ed-card teal" style="padding:16px 18px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <span style="font-size:10px;font-weight:800;letter-spacing:.07em;color:#117556;text-transform:uppercase">FX Rule Closure</span>
     {ibadge('fx_swap', 'ib-teal', 34)}
    </div>
    <div class="dnum" style="font-size:34px;line-height:1;margin-top:8px">12,045,967</div>
    <div style="font-size:13.5px;font-weight:700;color:#000000;margin-top:5px">FX predicted = observed</div>
    <div class="df" style="font-size:11.6px;color:#475569;margin-top:8px;line-height:1.4">0 exceptions under NR → AUD on 9,232,796 continuous paths</div>
   </div>
   <div class="ed-card orange" style="padding:16px 18px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <span style="font-size:10px;font-weight:800;letter-spacing:.07em;color:#DF623A;text-transform:uppercase">Routing Closure</span>
     {ibadge('route', 'ib-orange', 34)}
    </div>
    <div class="dnum" style="font-size:34px;line-height:1;margin-top:8px">767,204</div>
    <div style="font-size:13.5px;font-weight:700;color:#000000;margin-top:5px">gapped rows closed</div>
    <div class="df" style="font-size:11.6px;color:#475569;margin-top:8px;line-height:1.4">0 exceptions on <code>"..."</code> count (831,251 total hidden hops)</div>
   </div>
   <div class="ed-card navy" style="padding:16px 18px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <span style="font-size:10px;font-weight:800;letter-spacing:.07em;color:#0F1D45;text-transform:uppercase">Stage-2 File Identity</span>
     {ibadge('fingerprint', 'ib-navy', 34)}
    </div>
    <div class="dnum" style="font-size:34px;line-height:1;margin-top:8px">5-check</div>
    <div style="font-size:13.5px;font-weight:700;color:#000000;margin-top:5px">file-identity audit</div>
    <div class="df" style="font-size:11.6px;color:#475569;margin-top:8px;line-height:1.4">SHA-256, CRC32 &amp; 10M count verified across team parsers</div>
   </div>
  </div>

  <div class="ed-card subtle" style="margin-top:14px;padding:13px 22px 11px">
   <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <span style="font-size:14.8px;font-weight:800;color:#000000;letter-spacing:.03em">62 VALIDATION CHECKS (N01 TO N07 MATCH MATRIX · SINGLE-VALIDATOR v12)</span>
    <span style="font-size:11.8px;font-weight:800"><span style="color:#16A34A">■ 59 PASS</span> &nbsp;&nbsp;&nbsp; <span style="color:#DC2626">■ 3 FORMULATION-LEVEL DIFFERENCES (DUPLICATE, ACCOUNT REPLACEMENT, RECALL)</span></span>
   </div>
   <div>{checks_sq}</div>
   <div class="fig-cap" style="margin-top:6px;font-size:12.2px"><b>Validation Match Matrix:</b> 62 single-validator v12 checks across N01 to N07 (59 pass; 3 Mann-Whitney formulation differences).</div>
  </div>

  <div class="royal-bar df" style="margin-top:14px;font-size:14.2px;line-height:1.46;padding:14px 22px">
   The three non-passes occur on near-zero process labels (|Δz| = 0.021 to 0.028; max MW |Δz| = 0.047 across all 6 labels) due to Mann-Whitney ranking and comparator-group differences between v11 and v12 (directional conclusions unchanged). Adopted NR → AUD gives 0 FX exceptions; NR → EUR gives 3 exceptions, and 2 ER rows use a <code>'?'</code> sentinel.
  </div>

  <div class="grid" style="grid-template-columns:1fr 1fr;margin-top:14px;gap:18px">
   <div class="soft-band" style="padding:13px 20px">
    <div style="font-size:13px;font-weight:800;color:#1708B5;letter-spacing:.04em">KEY RULE CLOSURE (DETERMINISTIC)</div>
    <div style="display:flex;gap:32px;margin-top:6px;font-size:13px;color:#22242C">
     <div><b>Visible-path FX (NR → AUD)</b><br><span class="dnum">12,045,967 = 12,045,967</span></div>
     <div><b>Hidden-path structure</b><br><span class="dnum">767,204 gapped rows (831,251 hops)</span></div>
    </div>
   </div>
   <div class="soft-band orange" style="padding:13px 20px">
    <div style="font-size:13px;font-weight:800;color:#DF623A;letter-spacing:.04em">FINDING STATUS &amp; SCOPE CAVEAT</div>
    <div style="font-size:12.8px;margin-top:6px;line-height:1.42;color:#22242C">
     <b>N02, N04, N06, N07</b> verified. <b>N01, N03, N05</b> partially verified with corrected wording. Single-validator v12 pass; <b>N08 to N10</b> await validation and are excluded from headlines.
    </div>
   </div>
  </div>
 </div>
 {foot(4, 'V_validation_summary.json; V_match_matrix.csv; STAGE2_IDENTITY_CHECK.md; VALIDATION_REPORT_N01_N07.md', 'MIXED · 59/62 PASS (v12)', 'p')}
</div>''')

# ==============================================================================
# SLIDE 5 — FINDING 01: TRANSACTION TYPE (Figure 1, centered enlarged chart + bank/shield icons)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('bank', 'Finding 01 · Transaction Type')}
  <div class="title">TRANSACTION TYPE SHOWS STRUCTURE, NOT RISK</div>
  <div class="sub">Cramér’s V is 0.0032 between anomaly labels and transaction type (practically negligible), compared with 0.7071 between type and participant count.</div>
 </div>
 <div class="stage">
  <div class="chart-frame"><img src="charts_slides_final/s5_type.svg"></div>
  <div class="fig-cap"><b>Figure 1.</b> Labelled anomaly rate across transaction types (95% Wilson CI; dashed baseline = 0.0701% overall).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span><code>Direct</code> has 2 participants; <code>Indirect</code> and <code>Covered</code> have 3 or more participants. Anomaly labels show no practically meaningful overall association with transaction type (V = 0.0032; formal χ² rejects exact independence at n = 10M, effect ≈ 0).</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Direct, serial, and cover routing reflect <b>bilateral bank account access (nostro/vostro cost)</b>. Within labelled rows, Covered drops to 0.1% to 0.7% on scams vs 4.5% to 4.7% on errors (explaining its 0.0353% overall rate), yet overall type remains ineffective as a risk filter (<b>FATF SRC-10</b>).</div>
 </div>
 {foot(5, 'V_N01_effect_summary.csv; V_N01_type_anomaly_contingency.csv; D1_type_participants_contingency.csv (PBI: type_anomaly)', 'PARTIALLY VERIFIED (N01 WORDING)', 'p')}
</div>''')

# ==============================================================================
# SLIDE 6 — FINDING 02: PAYMENT ROUTING (Figure 2, Bank/Arrow/Hidden-Hop schematic + vertical center)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('route', 'Finding 02 · Payment Routing (BIC8_PATH)')}
  <div class="title">VISIBLE AND HIDDEN SEGMENTS SHOW A MEASURABLE PATH</div>
  <div class="sub">A recorded payment route may hide intermediary banks, yet all 767,204 gapped rows (831,251 hidden hops) can be recovered exactly from <code>"..."</code> markers.</div>
 </div>
 <div class="stage">
  <div class="ed-card subtle" style="padding:20px 26px">
   <div style="display:flex;align-items:center;gap:8px;font-size:15px;font-weight:800;color:#1708B5;letter-spacing:.03em">
    <span style="width:16px;height:16px;display:inline-flex">{IC['check_circ']}</span>
    <span>VISIBLE PATH RECORDED (<span class="df">9,232,796</span> CONTINUOUS ROWS · 92.33% OF ALL 10M)</span>
   </div>
   <div style="display:grid;grid-template-columns:1fr 48px 1fr 48px 1fr;align-items:center;margin-top:10px">
    <div style="background:#F7F9FE;border:1px solid #DCE3F4;border-left:4px solid #1708B5;border-radius:0 12px 12px 0;padding:14px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('bank', 'ib-blue', 38)}
     <div><div style="font-size:16.5px;font-weight:800;color:#000000">Ordering bank</div><div style="font-size:12.5px;color:#525B70;margin-top:2px">explicit BIC</div></div>
    </div>
    <div style="display:flex;justify-content:center;color:#1708B5"><span class="arr-ic">{IC['arrow_r']}</span></div>
    <div style="background:#F7F9FE;border:1px solid #DCE3F4;border-left:4px solid #0F1D45;border-radius:0 12px 12px 0;padding:14px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('bank', 'ib-navy', 38)}
     <div><div style="font-size:16.5px;font-weight:800;color:#000000">Intermediary</div><div style="font-size:12.5px;color:#525B70;margin-top:2px">explicit BIC</div></div>
    </div>
    <div style="display:flex;justify-content:center;color:#1708B5"><span class="arr-ic">{IC['arrow_r']}</span></div>
    <div style="background:#F7F9FE;border:1px solid #DCE3F4;border-left:4px solid #1708B5;border-radius:0 12px 12px 0;padding:14px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('bank', 'ib-blue', 38)}
     <div><div style="font-size:16.5px;font-weight:800;color:#000000">Beneficiary bank</div><div style="font-size:12.5px;color:#525B70;margin-top:2px">explicit BIC</div></div>
    </div>
   </div>

   <div style="display:flex;align-items:center;gap:8px;margin-top:20px;font-size:15px;font-weight:800;color:#DF623A;letter-spacing:.03em">
    <span style="width:16px;height:16px;display:inline-flex">{IC['eye_off']}</span>
    <span>HIDDEN PATH INFERRED (<span class="df">767,204</span> GAPPED ROWS · 7.67% OF ALL 10M)</span>
   </div>
   <div style="display:grid;grid-template-columns:1fr 48px 1fr 48px 1fr;align-items:center;margin-top:10px">
    <div style="background:#F7F9FE;border:1px solid #DCE3F4;border-left:4px solid #1708B5;border-radius:0 12px 12px 0;padding:14px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('bank', 'ib-blue', 38)}
     <div><div style="font-size:16.5px;font-weight:800;color:#000000">Ordering bank</div><div style="font-size:12.5px;color:#525B70;margin-top:2px">explicit BIC</div></div>
    </div>
    <div style="display:flex;justify-content:center;color:#DF623A"><span class="arr-ic">{IC['arrow_dash']}</span></div>
    <div style="background:#FFF6F2;border:2px dashed #DF623A;border-radius:12px;padding:13px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('eye_off', 'ib-orange', 38)}
     <div><div style="font-size:16px;font-weight:800;color:#DF623A">unrecorded hops (<code style="font-family:Consolas,monospace;font-size:15px">"..."</code>)</div><div style="font-size:12.4px;color:#525B70;margin-top:2px">ASCII <code>"..."</code> tokens in path</div></div>
    </div>
    <div style="display:flex;justify-content:center;color:#DF623A"><span class="arr-ic">{IC['arrow_dash']}</span></div>
    <div style="background:#F7F9FE;border:1px solid #DCE3F4;border-left:4px solid #1708B5;border-radius:0 12px 12px 0;padding:14px 18px;display:flex;align-items:center;gap:14px">
     {ibadge('bank', 'ib-blue', 38)}
     <div><div style="font-size:16.5px;font-weight:800;color:#000000">Beneficiary bank</div><div style="font-size:12.5px;color:#525B70;margin-top:2px">explicit BIC</div></div>
    </div>
   </div>
  </div>
  <div class="fig-cap"><b>Figure 2.</b> Reconstructed visible versus hidden payment routing segments across 10 million records (ASCII <code>"..."</code> recovery).</div>

  <div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:16px;gap:18px">
   <div class="ed-card" style="padding:14px 18px;display:flex;align-items:center;gap:14px">
    {ibadge('route', 'ib-blue', 36)}
    <div class="dnum" style="font-size:30px;line-height:1;flex-shrink:0">767,204</div>
    <div style="font-size:12px;color:#383D4C;line-height:1.38"><span class="df">7.67% of all 10M rows</span> carry hidden hops (<span class="df">831,251</span> total hops; <span class="df">92.3%</span> hide 1 hop)</div>
   </div>
   <div class="ed-card orange" style="padding:14px 18px;display:flex;align-items:center;gap:12px">
    {ibadge('globe', 'ib-orange', 36)}
    <div style="flex-shrink:0"><div class="dnum" style="font-size:21px;line-height:1.08;white-space:nowrap">4.98% / 4.99%</div><div style="font-size:11px;font-weight:700;color:#000000;margin-top:3px;white-space:nowrap">endpoint mismatch (all 10M)</div></div>
    <div style="font-size:11.6px;color:#383D4C;line-height:1.34">first (498k) / last (499k) BIC; <span class="df">95.17%</span> cross-country (flat on gapped)</div>
   </div>
   <div class="ed-card teal" style="padding:14px 18px;display:flex;align-items:center;gap:14px">
    {ibadge('shield_ok', 'ib-teal', 36)}
    <div style="flex-shrink:0"><div class="dnum" style="font-size:30px;line-height:1;color:#117556">0</div><div style="font-size:11.2px;font-weight:700;color:#000000;margin-top:3px">identity exceptions</div></div>
    <div style="font-size:12px;color:#383D4C;line-height:1.38"><code>"..."</code> count matches hidden hops on <span class="df">100%</span> of gapped rows</div>
   </div>
  </div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span><code>hidden_hops = count("..." in BIC8_PATH)</code> closes on all 767,204 gapped rows (831,251 total hidden hops) with 0 exceptions.</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Real-world context (<b>SWIFT gpi SRC-11; FATF SRC-10</b>): correspondent chains obscure nested intermediaries when banks lack direct accounts, making full-path visibility important for AML tracing and recall.</div>
 </div>
 {foot(6, 'R4_dots_vs_extra_gapped.csv; R19_endpoint_mismatch_counts.csv; 01_structural_identities_r1_r10.sql; audit F02/F06', 'AUDIT-VERIFIED (F02, F06)')}
</div>''')

# ==============================================================================
# SLIDE 7 — FINDING 03: CURRENCIES & FX RULE (Figure 3, Globe/FX/Coins workflow + vertical center)
# ==============================================================================
ccy_pills = ''.join(f'<div style="position:relative;background:{"linear-gradient(155deg,#FFFFFF 0%,#EAEFFF 100%)" if c in ("EUR","USD") else "linear-gradient(155deg,#FFFFFF 0%,#F1F5FB 100%)"};border:1.8px solid {"#1708B5" if c in ("EUR","USD") else "#64748B"};border-radius:12px;padding:11px 12px 10px;text-align:center;box-shadow:5px 5px 0px rgba(15,29,69,.20),inset 0 1.5px 0 rgba(255,255,255,.9)"><div style="font-size:14.5px;font-weight:800;color:#1708B5">{c}</div><div class="df" style="font-size:19.5px;color:#000000;margin-top:2px">{sh}</div><div class="df" style="font-size:11.5px;color:#525B70;margin-top:2px">median {med}</div></div>'
                    for c, sh, med in [('EUR', '32.0%', '$4,604'), ('USD', '17.0%', '$6,373'), ('GBP', '8.7%', '$3,586'), ('CHF', '8.0%', '$6,099'), ('SGD', '3.7%', '$6,405'), ('CNY', '3.2%', '$1,347')])

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('fx_swap', 'Finding 03 · Currencies &amp; FX Rule')}
  <div class="title">CURRENCY CONVERSION FOLLOWS AN EXPLAINABLE RULE</div>
  <div class="sub">Under adopted NR → AUD tie-break and '?' sentinel, the reconstructed home-currency rule closes with 0 exceptions across all 9,232,796 continuous paths.</div>
 </div>
 <div class="stage">
  <div style="display:grid;grid-template-columns:1fr 30px 1fr 30px 1fr 30px 1fr;align-items:center">
   <div class="ed-card" style="padding:15px 18px;min-height:142px">
    <div style="display:flex;align-items:center;justify-content:space-between">{ibadge('route', 'ib-blue', 32)}<span style="font-size:13px;font-weight:800;color:#DF623A">01</span></div>
    <div style="font-size:14.8px;font-weight:800;color:#1708B5;margin-top:9px">PAYMENT ROUTE</div>
    <div style="font-size:12.8px;color:#22242C;margin-top:6px;line-height:1.4">Start from a continuous path with no hidden hops (<span class="df">9.23M rows</span>).</div>
   </div>
   <div style="display:flex;justify-content:center;color:#1708B5"><span class="arr-ic" style="width:20px;height:20px">{IC['arrow_r']}</span></div>
   <div class="ed-card navy" style="padding:15px 18px;min-height:142px">
    <div style="display:flex;align-items:center;justify-content:space-between">{ibadge('globe', 'ib-navy', 32)}<span style="font-size:13px;font-weight:800;color:#DF623A">02</span></div>
    <div style="font-size:14.8px;font-weight:800;color:#0F1D45;margin-top:9px">CURRENCY PATH</div>
    <div style="font-size:12.8px;color:#22242C;margin-top:6px;line-height:1.4">Identify each hop where the bank’s country home currency changes.</div>
   </div>
   <div style="display:flex;justify-content:center;color:#1708B5"><span class="arr-ic" style="width:20px;height:20px">{IC['arrow_r']}</span></div>
   <div class="ed-card orange" style="padding:15px 18px;min-height:142px">
    <div style="display:flex;align-items:center;justify-content:space-between">{ibadge('fx_swap', 'ib-orange', 32)}<span style="font-size:13px;font-weight:800;color:#DF623A">03</span></div>
    <div style="font-size:14.8px;font-weight:800;color:#DF623A;margin-top:9px">HOME-CURRENCY RULE</div>
    <div style="font-size:12.8px;color:#22242C;margin-top:6px;line-height:1.4">Apply the <span class="df">228-row</span> Direct-ordering mode map (+ '?' sentinel for ER).</div>
   </div>
   <div style="display:flex;justify-content:center;color:#1708B5"><span class="arr-ic" style="width:20px;height:20px">{IC['arrow_r']}</span></div>
   <div class="ed-card teal" style="padding:15px 18px;min-height:142px">
    <div style="display:flex;align-items:center;justify-content:space-between">{ibadge('shield_ok', 'ib-teal', 32)}<span style="font-size:13px;font-weight:800;color:#DF623A">04</span></div>
    <div style="font-size:14.8px;font-weight:800;color:#117556;margin-top:9px">CLOSURE CHECK</div>
    <div style="font-size:12.8px;color:#22242C;margin-top:6px;line-height:1.4">Compare predicted conversions against observed conversions.</div>
   </div>
  </div>

  <div class="royal-bar" style="margin-top:15px;display:flex;align-items:center;justify-content:space-between;padding:15px 26px">
   <div style="display:flex;align-items:center;gap:14px">
    {ibadge('fx_swap', 'ib-glass', 38)}
    <div class="df" style="font-size:34px;letter-spacing:-.01em">12,045,967 = 12,045,967</div>
   </div>
   <div style="border-left:1px solid rgba(255,255,255,.3);padding-left:24px"><div class="df" style="font-size:21px">0 exceptions (NR → AUD)</div><div class="df" style="font-size:12px;color:#D4D0FF">on 9,232,796 continuous paths (NR → EUR = 3 exc.)</div></div>
   <div style="border-left:1px solid rgba(255,255,255,.3);padding-left:24px"><div class="df" style="font-size:18px">228-row map</div><div style="font-size:12px;color:#D4D0FF">keep_default_na=False (NA → NAD)</div></div>
  </div>

  <div style="margin-top:15px">
   <div style="display:flex;align-items:center;gap:7px;font-size:11.6px;font-weight:800;letter-spacing:.05em;color:#525B70;text-transform:uppercase;margin-bottom:7px">
    <span style="width:15px;height:15px;display:inline-flex;color:#1708B5">{IC['coins']}</span>
    <span>Top 6 Settlement Currencies (<code>CURRENCY_CODE</code> ≠ bank <code>home_currency</code> · <span class="df">EUR + USD = 49.0% of all 10M · Top 12 = 81.4%</span>)</span>
   </div>
   <div class="grid" style="grid-template-columns:repeat(6,1fr);gap:12px">{ccy_pills}</div>
  </div>
  <div style="font-size:12px;font-weight:700;color:#C2512A;margin-top:9px;line-height:1.36">Edge cases disclosed: adopted alphabetical tie-break NR → AUD yields 0 exceptions (NR → EUR yields 3 exceptions, 0.00003%); 2 unmapped ER rows use a '?' sentinel; map requires keep_default_na=False so Namibia 'NA' maps to NAD (F05).</div>
  <div class="fig-cap"><b>Figure 3.</b> Deterministic home-currency FX conversion workflow and top settlement currencies across 9.23M continuous paths.</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>On continuous paths, FX triggers iff <code>home_ccy(bank<sub>i</sub>) ≠ home_ccy(bank<sub>i+1</sub>)</code> using the 228-row Direct-ordering mode map (0 exceptions under NR → AUD).</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Banks settle via local-currency nostro/vostro accounts, while EUR and USD act as <b>vehicle currencies</b> through deep liquidity. A deterministic FX check with disclosed conventions aligns with <b>BCBS operational-resilience governance (SRC-07)</b>.</div>
 </div>
 {foot(7, 'R11_fx_rule_exceptions.csv; R11_H13_NR_tiebreak_summary.csv; F2_home_currency_AUD_tiebreak.csv; D4_currency_profile.csv (PBI: currency_profile)', 'AUDIT-VERIFIED (F04, F05)')}
</div>''')

# ==============================================================================
# SLIDE 8 — FINDING 04: TRANSACTION DURATION (Figure 4, centered enlarged chart + Clock icon)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('hourglass', 'Finding 04 · Transaction Duration (TOTAL_DURATION)')}
  <div class="title">MORE HOPS MEAN LONGER DURATION, NOT PROVEN CAUSATION</div>
  <div class="sub">Within the 767,204 gapped paths, median settlement rises non-linearly from 140.0 s at 1 hidden hop to 505.5 s at 4 hops. Hop 3 shows a small elevation (0.215%) on 9 labelled rows.</div>
 </div>
 <div class="stage">
  <div class="chart-frame orange"><img src="charts_slides_final/s8_hops.svg"></div>
  <div class="fig-cap"><b>Figure 4.</b> Median settlement duration and labelled anomaly rate by hidden-hop count (767,204 gapped paths; 95% Wilson CI).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>Within 767,204 gapped paths, median duration rises non-linearly across 1 to 4 hidden hops (+153 s, +162.5 s, +50.0 s; observational association, declines at hops 5 to 6). Hop 3 rate is 0.215% (z = 3.53, p = 0.0004); hops 4 to 6 (n = 331, 0 labelled) are not estimable.</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Real-world context (<b>CPMI SRC-08; SWIFT gpi SRC-11</b>): added correspondent banks may introduce <b>sanctions screening, batch queueing, and cut-off delays</b>; cross-border speed and transparency remain core G20 priorities.</div>
 </div>
 {foot(8, 'V_N05_gap_hop_profile.csv; V_N05_hop3_vs_rest.csv; D1_gap_extra_profile.csv (PBI: gap_profile)', 'VERIFIED (HOP 1/2) · PARTIALLY VERIFIED (N05)', 'p')}
</div>''')

# ==============================================================================
# SLIDE 9 — FINDING 05: EXTREME TAIL (Figure 5, centered enlarged chart + Coins/Dollar icon)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('coins', 'Finding 05 · Payment Values &amp; Extreme Tail')}
  <div class="title">EXTREME PAYMENTS CONCENTRATE ANOMALIES AND VALUE</div>
  <div class="sub">At ≥ $100M, 54.18% of rows are labelled versus 0.0701% overall, yet 45.82% remain unlabelled. At ≥ $1M (1.30% of all rows), only 0.73% are labelled, so large value alone is not proof of an anomaly.</div>
 </div>
 <div class="stage">
  <div class="chart-frame orange"><img src="charts_slides_final/s9_tail.svg"></div>
  <div class="fig-cap"><b>Figure 5.</b> U-shaped labelled anomaly rate across log USD amount bins (half-open bins [10<sup>b</sup>, 10<sup>b+1</sup>); 10M rows).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>Prioritise the <code>≥ $100M</code> tail (299 rows, 162 labelled; 773× baseline) for review. Large does not mean anomalous, and unlabelled does not mean normal (unlabelled max $1.395B sits on A4 band boundary).</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Keying mistakes scale exposure rapidly with size: <span class="df">1,940 fat-finger rows (0.019%; 1,118 ≥ $100k carry 99.99% of FF value) move 18.0% ($175.1B)</span> of total value. Reviewing 299 rows ≥ $100M (~3.2/day) is a compact proposed four-eyes surface aligned with <b>BCBS resilience principles (SRC-07; ROI not calculated)</b>.</div>
 </div>
 {foot(9, 'D4_log_amount_histogram.csv; D4_top100_amounts.csv; V_N02_labeled_share_by_threshold.csv; V_N02_fatfinger_concentration.csv', 'AUDIT-VERIFIED (F08) · VERIFIED (N02)')}
</div>''')

# ==============================================================================
# SLIDE 10 — FINDING 06: ANOMALY PROFILES (Figure 6 + SPECIAL 6-ANOMALY VISUAL SYMBOL RAIL!)
# ==============================================================================
anom_rail = [
    ('anom_fatfinger', 'ib-orange', '#DF623A', 'Fat-Finger Mistake',  '71.05×',  'Keying scale error · $260k median'),
    ('anom_ceo',       'ib-orange', '#DF623A', 'CEO Scam (BEC)',      '5.625×',  'Executive wire target · $20.6k median'),
    ('anom_account',   'ib-navy',   '#0F1D45', 'Account Replacement', '1.086×',  'Beneficiary switch · $3.98k median'),
    ('anom_recall',    'ib-navy',   '#0F1D45', 'Customer Recall',     '0.8639×', 'Post-send reversal · $3.16k median'),
    ('anom_duplicate', 'ib-navy',   '#0F1D45', 'Duplicate Payment',   '0.7887×', 'Repeated send · $2.89k median'),
    ('anom_romance',   'ib-teal',   '#117556', 'Romance Scam',        '0.0299×', 'Small-ticket profile · $109.45 median'),
]
rail_html = ''
for idx, (icn, icls, col, name, ratio, cue) in enumerate(anom_rail):
    bdr = 'border-bottom:1px solid #EAEEF7;' if idx < len(anom_rail) - 1 else ''
    rail_html += f'''<div style="display:flex;align-items:center;gap:12px;padding:9px 2px;{bdr}">
   {ibadge(icn, icls, 36)}
   <div style="flex:1;min-width:0">
    <div style="display:flex;justify-content:space-between;align-items:baseline;gap:6px">
     <span style="font-size:13.2px;font-weight:800;color:#000000">{name}</span>
     <span class="df" style="font-size:13px;color:{col};white-space:nowrap">{ratio}</span>
    </div>
    <div style="font-size:11.3px;color:#525B70;margin-top:2px">{cue}</div>
   </div>
  </div>'''

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('target', 'Finding 06 · Value &amp; Anomaly Profiles')}
  <div class="title">EACH ANOMALY LABEL HAS A DISTINCT AMOUNT PROFILE</div>
  <div class="sub">Fat-finger (71.05×) and CEO scam (5.63×) are value-screenable, while romance scam sits at 0.03× (small-amount, not high-frequency).</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:1fr 352px;gap:20px;align-items:stretch">
   <div style="display:flex;flex-direction:column;justify-content:center">
    <div class="chart-frame" style="flex:1;padding:10px 14px"><img src="charts_slides_final/s10_forest.svg" style="max-height:368px"></div>
   </div>
   <div class="ed-card orange" style="padding:14px 18px;display:flex;flex-direction:column;justify-content:space-between">
    <div style="font-size:12px;font-weight:800;letter-spacing:.04em;color:#DF623A;text-transform:uppercase;padding-bottom:6px;border-bottom:1px solid #EAEEF7;white-space:nowrap">Six Anomaly Signatures (Aligned Order)</div>
    <div style="display:flex;flex-direction:column;flex:1;justify-content:space-between;margin-top:2px">
     {rail_html}
    </div>
   </div>
  </div>
  <div class="fig-cap"><b>Figure 6.</b> Anomaly amount profiles: median USD ratio vs fixed unlabelled baseline ($3,662.58; 95% 10k percentile bootstrap CI).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>Screen fat-finger and CEO scam by high amount. Romance scam is small-amount with no frequency shortcut (mean 4.95 vs baseline mean 25.57 rows/ordering account; baseline median 3.0, max 75,803). Duplicate, recall, and account replacement span 1×.</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span><b>Real-world context:</b> corporate BEC targets large single wires before recall (<b>FBI IC3 SRC-01</b>), whereas real-world romance scams span smaller payment-app/gift-card transfers ($650 to $700 medians) and larger bank wires ($10,000 median, <b>FTC SRC-05</b>). Synthetic $109.45 reflects a small-ticket generator profile.</div>
 </div>
 {foot(10, 'V_N02N03N04_anomaly_median_mw.csv (10k percentile bootstrap, seed 2026, ÷ fixed $3,662.58); D1_anomaly_amount_profile.csv; V_N03_romance_frequency_probe.csv', 'VERIFIED (N02/N04) · PARTIALLY VERIFIED (N03)', 'p')}
</div>''')

# ==============================================================================
# SLIDE 11 — FINDING 07: CALENDAR & TIMING (Figure 7, centered enlarged chart + Calendar icon)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('calendar', 'Finding 07 · Calendar &amp; Timing')}
  <div class="title">CALENDAR SHAPES VOLUME WITHOUT PROVEN WEEKEND RISK UPLIFT</div>
  <div class="sub">Across 30 Apr to 31 Jul 2023 UTC, weekend volume drops 3.25× (41,425 vs 134,569 rows/day), while the labelled rate difference is not statistically significant (two-sided z = 1.84, p = 0.067).</div>
 </div>
 <div class="stage">
  <div class="chart-frame"><img src="charts_slides_final/s11_daily.svg"></div>
  <div class="fig-cap"><b>Figure 7.</b> Daily transaction volume and centered 7-day weighted labelled rate (30 Apr to 31 Jul 2023 UTC; 2 partial boundary days).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>Treat calendar patterns as capacity context: weekday rate is 0.0695% vs weekend 0.0744% (two-sided p = 0.067, not significant at α = 0.05; does not prove identical rates). Peak week (19 to 23 Jun 2023) stays at 0.073%.</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>Dataset-derived seasonality aligns contextually with clearing schedules and the <b>15:00 UTC EU/US overlap</b> (operating-hours context: <b>CPMI SRC-08</b>). Both boundary days are partial (<span class="df">30 Apr: 6,161; 31 Jul 2023: 2,311</span>; 91 full-day ratio = 3.19×, p = 0.059), so normalise monthly views and staff queues by volume.</div>
 </div>
 {foot(11, 'D2_daily_series.csv (7d centered weighted rate); V_N06_weekend_vs_weekday.csv; D2_hour_dow_long.csv (PBI: hour_dow, rate_cis)', 'VERIFIED (N06)')}
</div>''')

# ==============================================================================
# SLIDE 12 — FINDING 08: BANK NETWORK (Figure 8, centered enlarged chart + Network icon)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('network', 'Finding 08 · Bank Network')}
  <div class="title">THE NETWORK RUNS ON REUSED BANK PAIRS</div>
  <div class="sub">Across 1,293,631 distinct bank pairs, 93.3% of payments travel through repeated corridors. Institutional volume concentration stays low (HHI 0.0020 / 0.0027, 0 to 1 scale).</div>
 </div>
 <div class="stage">
  <div class="chart-frame"><img src="charts_slides_final/s12_pairs.svg"></div>
  <div class="fig-cap"><b>Figure 8.</b> Top 20 ordering-to-beneficiary bank pairs by transaction volume (623,167 repeat pairs carry 93.3% of all 10M rows).</div>
 </div>
 <div class="meta-strip">
  <div class="rule-line"><span class="tag">RULE</span>Monitor bank pairs instead of single nodes: across 1,293,631 distinct pairs (all-pairs mean 7.7, median 1; 670,464 singletons), 623,167 repeat pairs (count ≥ 2) carry 93.3% of rows (repeat-pair mean 15.0; repeat-pair median not reported; max 20,005). Top-10 BIC share is 8.95% / 11.30%.</div>
  <div class="econ-line"><span class="tag">ECONOMICS</span>In correspondent banking, <b>fixed KYC/AML due-diligence and nostro liquidity costs</b> are consistent with corridor reuse. Monitor new pairs and corridor shifts rather than wholesale node de-risking (<b>FATF SRC-10, Wayback verified, date unverified</b>).</div>
 </div>
 {foot(12, 'D3_pairs_top20_count.csv; V_N07_pairs_recalc.csv; D3_bic_concentration_summary.csv (PBI: bic_conc)', 'VERIFIED (N07)')}
</div>''')

# ==============================================================================
# SLIDE 13 — SYNTHESIS (open white top-accented cards + thematic icons + vertical centering)
# ==============================================================================
syn_cards = [
    ('1', 'orange', 'dollar',       'ib-orange', 'The extreme tail holds most anomalies', '88 / 100 top amounts labelled; 54.18% at ≥ $100M; 18.0% ($175.1B) sits in 1,940 fat-finger rows.'),
    ('2', 'orange', 'anom_ceo',     'ib-orange', 'CEO scam is the large-amount fraud', '5.625× unlabelled median ($3,662.58); bootstrap CI $14,529 to $29,018; targets corporate wires.'),
    ('3', 'teal',   'anom_romance', 'ib-teal',   'Romance scam is small-amount', '0.0299× baseline ($109.45); mean 4.95 vs 25.57 rows/account, so no high-frequency claim.'),
    ('4', '',       'network',      'ib-blue',   'Reused relationships, not a single hub', '93.3% of rows sit in 623,167 repeat pairs (repeat mean 15.0; all mean 7.7, med 1); HHI 0.0020 / 0.0027.'),
    ('5', 'navy',   'bank',         'ib-navy',   'No transaction-type shortcut', 'Cramér’s V is 0.0032 (label × type, negligible) versus 0.7071 (type × participants).'),
    ('6', '',       'clock',        'ib-blue',   'Route complexity links to latency', '140.0 s to 505.5 s across 1 to 4 hidden hops (gapped); hop-3 rate 0.215%; 767,204 gapped rows closed.'),
    ('7', 'teal',   'shield_ok',    'ib-teal',   'Verified audit and FX closure frame', '59 / 62 single-pass v12 checks; FX 12,045,967 = 12,045,967 under NR → AUD (0 exc.).'),
]
sc_html = ''.join(f'''<div class="ed-card {cls}" style="padding:17px 19px;display:flex;flex-direction:column;min-height:202px">
  <div style="display:flex;justify-content:space-between;align-items:center">
   <span style="width:30px;height:30px;border-radius:9px;background:#DF623A;color:#FFFFFF;font-size:15.5px;font-weight:900;display:inline-flex;align-items:center;justify-content:center;box-shadow:2.5px 2.5px 0px rgba(15,29,69,.28)">{code}</span>
   {ibadge(icn, icls, 32)}
  </div>
  <div style="font-size:16px;font-weight:800;color:#1708B5;margin-top:8px;line-height:1.25">{hdr}</div>
  <div class="df" style="font-size:12.6px;color:#2E3342;margin-top:auto;padding-top:10px;border-top:1px solid #EEF2F9;line-height:1.42">{body}</div>
 </div>''' for code, cls, icn, icls, hdr, body in syn_cards)
sc_html += f'''<div class="royal-bar" style="padding:17px 19px;display:flex;flex-direction:column;min-height:202px">
  <div style="display:flex;justify-content:space-between;align-items:center">
   <span style="font-size:11px;font-weight:800;color:#FFD08A;letter-spacing:.07em">8 · COMBINED (+ FINDING 07)</span>
   {ibadge('layers', 'ib-glass', 32)}
  </div>
  <div style="font-size:18px;font-weight:800;color:#fff;margin-top:8px;line-height:1.25">One coherent monitoring logic</div>
  <div style="font-size:12.8px;color:#DCD8FF;margin-top:auto;padding-top:10px;border-top:1px solid rgba(255,255,255,.22);line-height:1.42">All 8 feature-group findings map across our 8-page Dashboard Set (Overview D1 + 7 feature pages D2 to D8; Routing &amp; Duration paired on D3).</div>
 </div>'''

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('layers', 'Synthesis')}
  <div class="title">8 FINDINGS FORM ONE MONITORING LOGIC</div>
  <div class="sub">7 core insights (1 to 7) plus calendar capacity baseline (Finding 07) combine deterministic structural rules with behavioural amount signals.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:16px">{sc_html}</div>
  <div class="fig-cap" style="margin-top:8px"><b>Finding Synthesis Matrix:</b> 7 core insights (1 to 7) plus calendar capacity baseline (Finding 07) mapped across Dashboard pages D1 to D8.</div>
  <div class="soft-band" style="margin-top:14px;display:flex;align-items:center;gap:12px;padding:11px 20px">
   <span style="width:18px;height:18px;display:inline-flex;color:#1708B5">{IC['shield_ok']}</span>
   <span style="font-size:14.5px;font-weight:700;color:#0F1D45">Combine validated signals across features and keep the verification status attached to every metric.</span>
  </div>
 </div>
 {foot(13, '01_EXECUTIVE_SUMMARY.md §2; page-level chips for Findings 01 to 08', 'MIXED · SEE PAGE CHIPS', 's')}
</div>''')

# ==============================================================================
# SLIDE 14 — ECONOMIC INTERPRETATION (NO nested beige-in-beige boxes; open editorial columns + icons)
# ==============================================================================
econ_pillars = [
    ('01', '',       'globe',    'ib-blue',   'COST OF INTERMEDIATION',      'Findings 01 · 02 · 03 · 04 · 08',
     'In real correspondent banking, added intermediaries and currency jumps may introduce nostro/vostro liquidity needs, FX spreads, AML screening, and cut-off delays; fixed due-diligence costs are consistent with corridor reuse.',
     ['Within gapped paths, median duration rises non-linearly from 140.0 s (1 hop) to 505.5 s (4 hops)', 'FX triggers where home currency changes (0 exc. under NR → AUD; 3 under NR → EUR)', '93.3% of flow sits in repeat pairs (repeat mean 15.0; all mean 7.7, med 1)'],
     'Benchmark SLAs by hop count and corridor; flag rule-breaking FX conversions.'),
    ('02', 'orange', 'scales',   'ib-orange', 'INCENTIVES BEHIND ANOMALIES', 'Findings 05 · 06',
     'Corporate BEC targets larger single wires before recall (FBI IC3), while real-world romance scams span $650 to $700 app/gift-card to $10,000 wire medians (FTC SRC-05); this synthetic dataset encodes romance as small-ticket ($109.45).',
     ['Fat-finger 71.05× median · 18.0% ($175.1B) in 1,940 rows', 'CEO/BEC 5.63× · Romance 0.03× (mean 4.95 vs 25.57/acct)', '54.18% of payments ≥ $100M are labelled (773× baseline)'],
     'Run a proposed extreme-value gate (≥ $100M) alongside typology-specific rules.'),
    ('03', 'navy',   'calendar', 'ib-navy',   'OPERATING RHYTHM',            'Findings 01 · 07',
     'Payment volumes follow clearing calendars and align contextually with EU/US market overlap hours, while routing type reflects bank infrastructure. Neither shows a practically meaningful risk difference in this dataset.',
     ['Weekday volume 3.25× weekend (3.19× on 91 full days); 15:00 UTC peak 2.69×', 'Weekend rate uplift not significant (two-sided p = 0.067; not proof of equality)', 'Transaction type × anomaly Cramér’s V = 0.0032 (practically negligible)'],
     'Staff review queues by calendar volume, but keep risk thresholds calendar-neutral.'),
]
ep_html = ''.join(f'''<div class="ed-card {cls}" style="padding:22px 24px;display:flex;flex-direction:column;gap:12px">
  <div style="display:flex;justify-content:space-between;align-items:center">
   <div style="display:flex;align-items:center;gap:11px">
    {ibadge(icn, icls, 40)}
    <span style="font-size:22px;font-weight:800;color:#DF623A">{n}</span>
   </div>
   <span class="chip s">{fs}</span>
  </div>
  <div style="font-size:18px;font-weight:800;color:#1708B5">{ttl}</div>
  <div style="font-size:13.2px;color:#22242C;line-height:1.48"><b>Real-world context:</b> {mech}</div>
  <div style="border-left:3px solid #1708B5;background:#F6F8FD;padding:10px 14px;border-radius:0 9px 9px 0">
   <div style="font-size:9.8px;font-weight:800;letter-spacing:.1em;color:#64748B;margin-bottom:5px">EVIDENCE IN SYNTHETIC DATA</div>
   {''.join(f'<div class="df" style="font-size:12.3px;color:#1708B5;line-height:1.5">• {x}</div>' for x in ev)}
  </div>
  <div style="margin-top:auto;font-size:12.6px;color:#000000;font-weight:700;border-top:1px solid #E5EAF4;padding-top:10px">Proposed control: {ctrl}</div>
 </div>''' for n, cls, icn, icls, ttl, fs, mech, ev, ctrl in econ_pillars)

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('lightbulb', 'Economic Interpretation')}
  <div class="title">3 ECONOMIC FORCES EXPLAIN ALL 8 RULES</div>
  <div class="sub">Observed synthetic patterns are consistent with 3 correspondent-banking mechanisms: intermediation friction, anomaly payoff structures, and clearing calendars.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:22px">{ep_html}</div>
  <div class="fig-cap" style="margin-top:11px"><b>Economic Mechanism Framework:</b> three correspondent-banking dynamics consistent with Findings 01 to 08.</div>
 </div>
 {foot(14, 'Synthesis of Findings 01 to 08; real-world sources SRC-01/03/05/07/08/10/11 (Slide 18)', 'ECONOMIC REASONING · SYNTHESIS', 's')}
</div>''')

# ==============================================================================
# SLIDE 15 — TWO-LANE MONITORING MODEL (open crisp lanes + Dollar/Network icons + vertical centering)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('sliders', 'Monitoring Model')}
  <div class="title">2-LANE MONITORING: EXTREME VALUES AND CONTEXT</div>
  <div class="sub">One lane prioritises analyst attention where financial exposure is extreme. The second lane interprets every signal using route and relationship context.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:24px">
   <div class="ed-card orange" style="padding:26px 28px;display:flex;flex-direction:column;min-height:330px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <div>
      <div style="font-size:12px;font-weight:800;color:#DF623A;letter-spacing:.08em">LANE 01 · AMOUNT-FOCUSED</div>
      <div style="font-size:24px;font-weight:800;color:#1708B5;margin-top:4px">EXTREME-VALUE REVIEW</div>
     </div>
     {ibadge('dollar', 'ib-orange', 46)}
    </div>
    <ul style="margin:20px 0 0 20px;font-size:15.2px;line-height:1.85;color:#1F2435">
     <li>Identify unusually large payments (<span class="dnum">≥ $100M</span> proposed four-eyes gate)</li>
     <li>Review label concentration across the upper tail (<span class="dnum">≥ $1M</span> enhanced tier)</li>
     <li>Prioritise high-exposure fat-finger and corporate BEC wires</li>
    </ul>
    <div class="df" style="margin-top:auto;padding-top:14px;border-top:1px solid #EAEEF7;font-size:12.6px;color:#1708B5">
     88 / 100 top amounts labelled · 54.18% ≥ $100M · 18.0% ($175.1B) in 1,940 FF rows (1,118 ≥ $100k)
    </div>
   </div>
   <div class="ed-card teal" style="padding:26px 28px;display:flex;flex-direction:column;min-height:330px">
    <div style="display:flex;align-items:center;justify-content:space-between">
     <div>
      <div style="font-size:12px;font-weight:800;color:#117556;letter-spacing:.08em">LANE 02 · PATTERN-FOCUSED</div>
      <div style="font-size:24px;font-weight:800;color:#1708B5;margin-top:4px">BEHAVIOURAL CONTEXT</div>
     </div>
     {ibadge('network', 'ib-teal', 46)}
    </div>
    <ul style="margin:20px 0 0 20px;font-size:15.2px;line-height:1.85;color:#1F2435">
     <li>Examine payment route segments and reconstructed hidden hops (<code>"..."</code>)</li>
     <li>Check deterministic FX compliance, hop-adjusted duration, and typology amount ratios</li>
     <li>Monitor new bank pairs and corridor shifts rather than node repetition</li>
    </ul>
    <div class="df" style="margin-top:auto;padding-top:14px;border-top:1px solid #EAEEF7;font-size:12.6px;color:#1708B5">
     0.215% hop-3 rate · 0.03× romance median · 93.3% of rows in repeat pairs (repeat mean 15.0)
    </div>
   </div>
  </div>
  <div class="royal-bar" style="margin-top:18px;display:flex;justify-content:space-between;align-items:center;padding:16px 26px">
   <div style="display:flex;align-items:center;gap:14px">
    {ibadge('layers', 'ib-glass', 34)}
    <span style="font-size:17px;font-weight:800">INTEGRATED MONITORING: prioritise review using multiple validated signals.</span>
   </div>
   <span style="font-size:13.5px;color:#DCD8FF">Neither lane is an automated fraud detector.</span>
  </div>
  <div class="fig-cap" style="margin-top:8px"><b>Two-Lane Monitoring Framework:</b> proposed pairing of synthetic extreme-value screening (Lane 01) and behavioural context (Lane 02).</div>
  <div class="df" style="font-size:12.6px;color:#525B70;margin-top:7px;padding-left:4px;text-align:center">Boundary: ≥ $100M and ≥ $1M thresholds are calibrated to this synthetic dataset only and require recalibration to real institutional traffic before production use; human review decides every alert.</div>
 </div>
 {foot(15, '01_EXECUTIVE_SUMMARY.md §4; synthesis of N02/N03/N05/N07', 'SYNTHESIS · PROPOSED MODEL', 's')}
</div>''')

# ==============================================================================
# SLIDE 16 — PRACTICAL CONTROLS (connected 3-step control sequence + Target/Search/Shield icons)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('shield_ok', 'Practical Controls')}
  <div class="title">TURNING EVIDENCE INTO PRACTICAL CONTROLS</div>
  <div class="sub">3 operational steps translate our findings into proposed payment controls without overstating what synthetic data proves.</div>
 </div>
 <div class="stage">
  <div style="display:grid;grid-template-columns:332px 98px 332px 98px 332px;justify-content:center;align-items:stretch">
   <div class="ed-card orange" style="padding:18px 20px;min-height:362px;display:flex;flex-direction:column;align-items:center;text-align:center">
    <div style="width:100%;display:flex;align-items:center;justify-content:space-between">
     <span style="background:#DF623A;color:#fff;font-size:12px;font-weight:900;letter-spacing:.07em;padding:4px 11px;border-radius:8px;box-shadow:2.5px 2.5px 0px rgba(15,29,69,.26)">STEP 01</span>
     {ibadge('target', 'ib-orange', 42)}
    </div>
    <div style="font-size:22px;font-weight:900;color:#1708B5;margin-top:10px;letter-spacing:.01em">PRIORITISE</div>
    <div style="width:38px;height:3px;background:#DF623A;border-radius:2px;margin-top:5px"></div>
    <div style="width:100%;display:flex;flex-direction:column;gap:8px;margin-top:13px">
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #F3C5B4;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Extreme-value review (<span class="dnum">≥ $100M</span>)</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #F3C5B4;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Label concentration tracking</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #F3C5B4;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Top-tail four-eyes controls</div>
    </div>
    <div style="width:100%;margin-top:auto;padding:10px 12px;background:#FFFFFF;border-radius:10px;border:1.5px solid #F3C5B4;border-top:3px solid #DF623A;font-size:11.6px;color:#475569;line-height:1.42;text-align:center">
     <b>User:</b> Payments Ops &amp; Fraud<br><b>Limit:</b> Synthetic thresholds; ROI uncalculated<br><b>Status:</b> Proposed (untested in production)
    </div>
   </div>
   <div style="display:flex;align-items:center;justify-content:center"><svg width="74" height="48" viewBox="0 0 74 48" fill="none"><defs><linearGradient id="ag1" x1="4" y1="20" x2="64" y2="20" gradientUnits="userSpaceOnUse"><stop offset="0%" stop-color="#DF623A"/><stop offset="100%" stop-color="#1708B5"/></linearGradient></defs><path d="M9 18 H41 V8 L69 25 L41 42 V32 H9 Z" fill="rgba(15,29,69,0.28)" stroke="rgba(15,29,69,0.28)" stroke-width="2" stroke-linejoin="round"/><path d="M4 13 H36 V3 L64 20 L36 37 V27 H4 Z" fill="url(#ag1)" stroke="#0F1D45" stroke-width="2.2" stroke-linejoin="round"/><path d="M7 15.5 H38.2 V7.8 L59 20" stroke="rgba(255,255,255,0.62)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
   <div class="ed-card" style="padding:18px 20px;min-height:362px;display:flex;flex-direction:column;align-items:center;text-align:center">
    <div style="width:100%;display:flex;align-items:center;justify-content:space-between">
     <span style="background:#1708B5;color:#fff;font-size:12px;font-weight:900;letter-spacing:.07em;padding:4px 11px;border-radius:8px;box-shadow:2.5px 2.5px 0px rgba(15,29,69,.26)">STEP 02</span>
     {ibadge('search', 'ib-blue', 42)}
    </div>
    <div style="font-size:22px;font-weight:900;color:#1708B5;margin-top:10px;letter-spacing:.01em">INTERPRET</div>
    <div style="width:38px;height:3px;background:#1708B5;border-radius:2px;margin-top:5px"></div>
    <div style="width:100%;display:flex;flex-direction:column;gap:8px;margin-top:13px">
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #C5CFF0;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Routing and hidden-hop count</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #C5CFF0;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">FX closure and hop-adjusted SLA</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #C5CFF0;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Amount, timing, and pair baselines</div>
    </div>
    <div style="width:100%;margin-top:auto;padding:10px 12px;background:#FFFFFF;border-radius:10px;border:1.5px solid #C5CFF0;border-top:3px solid #1708B5;font-size:11.6px;color:#475569;line-height:1.42;text-align:center">
     <b>User:</b> AML &amp; Operations Analysts<br><b>Limit:</b> Associational rules on synthetic logs<br><b>Status:</b> Proposed (untested in production)
    </div>
   </div>
   <div style="display:flex;align-items:center;justify-content:center"><svg width="74" height="48" viewBox="0 0 74 48" fill="none"><defs><linearGradient id="ag2" x1="4" y1="20" x2="64" y2="20" gradientUnits="userSpaceOnUse"><stop offset="0%" stop-color="#1708B5"/><stop offset="100%" stop-color="#117556"/></linearGradient></defs><path d="M9 18 H41 V8 L69 25 L41 42 V32 H9 Z" fill="rgba(15,29,69,0.28)" stroke="rgba(15,29,69,0.28)" stroke-width="2" stroke-linejoin="round"/><path d="M4 13 H36 V3 L64 20 L36 37 V27 H4 Z" fill="url(#ag2)" stroke="#0F1D45" stroke-width="2.2" stroke-linejoin="round"/><path d="M7 15.5 H38.2 V7.8 L59 20" stroke="rgba(255,255,255,0.62)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
   <div class="ed-card teal" style="padding:18px 20px;min-height:362px;display:flex;flex-direction:column;align-items:center;text-align:center">
    <div style="width:100%;display:flex;align-items:center;justify-content:space-between">
     <span style="background:#117556;color:#fff;font-size:12px;font-weight:900;letter-spacing:.07em;padding:4px 11px;border-radius:8px;box-shadow:2.5px 2.5px 0px rgba(15,29,69,.26)">STEP 03</span>
     {ibadge('shield_ok', 'ib-teal', 42)}
    </div>
    <div style="font-size:22px;font-weight:900;color:#1708B5;margin-top:10px;letter-spacing:.01em">VALIDATE</div>
    <div style="width:38px;height:3px;background:#117556;border-radius:2px;margin-top:5px"></div>
    <div style="width:100%;display:flex;flex-direction:column;gap:8px;margin-top:13px">
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #AEDEC8;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Human analyst review</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #AEDEC8;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Audit status chip on every metric</div>
     <div style="background:rgba(255,255,255,.92);border:1.5px solid #AEDEC8;border-radius:10px;padding:8px 10px;font-size:14.6px;font-weight:700;color:#1F2435;box-shadow:0 2px 5px rgba(15,29,69,.05)">Alerts as signals, never proof</div>
    </div>
    <div style="width:100%;margin-top:auto;padding:10px 8px;background:#FFFFFF;border-radius:10px;border:1.5px solid #AEDEC8;border-top:3px solid #117556;font-size:11.1px;color:#475569;line-height:1.45;text-align:center;white-space:nowrap">
     <b>User:</b> Risk Governance &amp; Analysts<br><b>Limit:</b> 99.93% unlabelled; human decision mandatory<br><b>Status:</b> Proposed (untested in production)
    </div>
   </div>
  </div>
  <div class="fig-cap" style="margin-top:10px"><b>Proposed Control Workflow:</b> three-step analyst sequence translating synthetic dataset evidence into governance-bounded actions.</div>
  <div class="royal-bar" style="margin-top:14px;display:flex;align-items:center;gap:14px;font-size:17px;font-weight:700;padding:17px 26px">
   {ibadge('scales', 'ib-glass', 34)}
   <span>Data-driven monitoring should guide attention and investigation, not replace human judgement.</span>
  </div>
 </div>
 {foot(16, '04_BUSINESS_INSIGHT_MATRIX.xlsx → RECOMMENDATIONS; 01_EXECUTIVE_SUMMARY.md §4', 'RECOMMENDATIONS · PROPOSED', 's')}
</div>''')

# ==============================================================================
# SLIDE 17 — LIMITATIONS (VERTICALLY CENTERED open editorial split + Check/Ban/Warning icons)
# ==============================================================================
slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('scales', 'Limitations')}
  <div class="title">WHAT THIS DATASET CAN AND CANNOT PROVE</div>
  <div class="sub">Strong conclusions require clear boundaries on what 10 million synthetic payment records (30 Apr to 31 Jul 2023 UTC) can support.</div>
 </div>
 <div class="stage">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
   <div class="ed-card teal" style="padding:26px 30px">
    <div style="display:flex;align-items:center;gap:14px;padding-bottom:16px;border-bottom:1px solid #E5EAF4">
     {ibadge('check_circ', 'ib-teal', 44)}
     <div>
      <div style="font-size:21px;font-weight:800;color:#117556;letter-spacing:.01em">CAN ESTABLISH</div>
      <div style="font-size:13px;font-weight:700;color:#525B70;margin-top:2px">What our analysis shows</div>
     </div>
    </div>
    <ul style="margin:18px 0 0 20px;font-size:15.5px;line-height:1.92;color:#1C1E26">
     <li>Exact structural rules within the synthetic dataset (<span class="dnum">0 exceptions</span> under disclosed conventions)</li>
     <li>Reproducible statistical associations with <span class="dnum">95% CIs</span> and effect sizes</li>
     <li>Which features are <b>not</b> useful shortcuts (type, weekend calendar)</li>
     <li>Deterministic rule closure and single-validator recomputation (<code>v12</code>) on a hash-verified 10M-row file</li>
    </ul>
   </div>
   <div class="ed-card orange" style="padding:26px 30px">
    <div style="display:flex;align-items:center;gap:14px;padding-bottom:16px;border-bottom:1px solid #E5EAF4">
     {ibadge('ban_circ', 'ib-orange', 44)}
     <div>
      <div style="font-size:21px;font-weight:800;color:#DF623A;letter-spacing:.01em">CANNOT ESTABLISH</div>
      <div style="font-size:13px;font-weight:700;color:#525B70;margin-top:2px">What remains unproven</div>
     </div>
    </div>
    <ul style="margin:18px 0 0 20px;font-size:15.5px;line-height:1.92;color:#1C1E26">
     <li>Actual empirical behaviour of the real SWIFT network</li>
     <li>Causation between payment features (such as hops causing risk)</li>
     <li>Real-world fraud detection precision, recall, or control ROI in production</li>
     <li>That <b>unlabelled = normal</b> (only <span class="dnum">0.0701%</span> of rows are labelled)</li>
    </ul>
   </div>
  </div>
  <div class="fig-cap" style="margin-top:10px"><b>Evidentiary Boundary Matrix:</b> confirmed analytical scope versus unproven inferences for 10 million synthetic payment records.</div>
  <div class="soft-band orange" style="margin-top:16px;display:flex;align-items:flex-start;gap:14px;padding:15px 22px">
   {ibadge('alert_tri', 'ib-orange', 34)}
   <div>
    <div style="font-size:12.5px;font-weight:900;color:#000000;letter-spacing:.06em;text-transform:uppercase">IMPORTANT CAVEATS</div>
    <div class="df" style="font-size:13.3px;color:#C42424;line-height:1.48;margin-top:4px">Synthetic dataset (30 Apr to 31 Jul 2023 UTC; 2 partial boundary days: 6,161 &amp; 2,311 rows). N01, N03, and N05 carry corrected wording; N08 to N10 await validation. Hops 4 to 6 are not estimable (n = 331, 0 labelled). Single-validator v12 pass; 1 exact duplicate row (DUPLICATE_PAYMENT); NR → EUR yields 3 FX exceptions &amp; 2 ER rows use '?' sentinel. Repeat-pair median is not reported.</div>
   </div>
  </div>
 </div>
 {foot(17, 'VALIDATION_REPORT_N01_N07.md; validation_duplicate_rows.csv; R11_H13_NR_tiebreak_summary.csv; V_N05_gap_hop_profile.csv', 'DISCLOSED CAVEATS', 'p')}
</div>''')

# ==============================================================================
# SLIDE 18 — REFERENCES (open white left-accented APA cards + clickable full URLs + vertical centering)
# ==============================================================================
refs = [
    ('SRC-01', 'VERIFIED (DIRECT)', 'v', '#1708B5',
     'Federal Bureau of Investigation, Internet Crime Complaint Center. (n.d.). <i>Business Email Compromise (BEC)</i>.',
     'https://www.ic3.gov/CrimeInfo/BEC',
     'Mechanism for CEO scam, high-value corporate wires, and recall/Hold Harmless response.'),
    ('SRC-03', 'VERIFIED (DIRECT)', 'v', '#1708B5',
     'Federal Bureau of Investigation, Internet Crime Complaint Center. (2019, September 19). <i>Perpetrators use various methods to deceive and defraud elderly victims for financial gain</i> (PSA I-091919-PSA).',
     'https://www.ic3.gov/PSA/2019/PSA190919',
     'Elder financial exploitation and romance-scam trust-building mechanism.'),
    ('SRC-05', 'VERIFIED (DIRECT)', 'v', '#1708B5',
     'Fletcher, E. (2023, February 9). <i>Romance scammers’ favorite lies exposed</i>. Federal Trade Commission.',
     'https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2023/02/romance-scammers-favorite-lies-exposed',
     'Real-world medians (<span class="df">$4,400 overall; $650 to $700 apps/gift cards; $10,000 bank wires</span>); contrasts with synthetic $109.45.'),
    ('SRC-07', 'VERIFIED (DIRECT)', 'v', '#1708B5',
     'Basel Committee on Banking Supervision. (2021, March 31). <i>Principles for operational resilience</i>. Bank for International Settlements.',
     'https://www.bis.org/bcbs/publ/d516.htm',
     'Operational-risk governance frame for extreme-tail errors and deterministic FX controls (no ROI quantified).'),
    ('SRC-08', 'VERIFIED (DIRECT)', 'v', '#1708B5',
     'Lammer, T., Leppanen, F., &amp; Semorile, F. (2026, May 27). <i>Enhancing cross-border payments step by step: Insights from the 2025 monitoring survey</i> (CPMI Briefs No. 13). Bank for International Settlements.',
     'https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey',
     'G20 speed, transparency, and extended operating-hours context for duration and calendar findings.'),
    ('SRC-10', 'WAYBACK · DATE UNVERIFIED', 'p', '#D97706',
     'Financial Action Task Force. (n.d.; commonly cited 2016, date unverified). <i>Guidance on correspondent banking services</i>.',
     'https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Correspondent-banking-services.html',
     'Risk-based approach to correspondent relationships and de-risking warning (Wayback captures 2023-01-18 &amp; 2025-01-22).'),
    ('SRC-11', 'VERIFIED (WAYBACK)', 'v', '#117556',
     'SWIFT. (n.d.; captured 2024, November 4). <i>Swift gpi: The new norm in cross-border payments</i>.',
     'https://www.swift.com/our-solutions/swift-gpi',
     'Full payment-chain transparency and Stop-and-Recall operational mechanism (Wayback capture 2024-11-04).'),
]
ref_cards = ''.join(f'''<div style="background:linear-gradient(155deg,#FFFFFF 0%,#EEF2FC 100%);border:1.8px solid {bcol};border-left:5px solid {bcol};border-radius:13px;padding:10px 16px;box-shadow:5px 5px 0px rgba(15,29,69,.22),inset 0 1.5px 0 rgba(255,255,255,.92);display:flex;flex-direction:column;justify-content:space-between">
  <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:5px;border-bottom:1px solid #F0F3FA">
   <span style="display:inline-flex;align-items:center;gap:8px"><span style="background:{bcol};color:#FFFFFF;font-size:10.6px;font-weight:800;letter-spacing:.06em;padding:2.5px 8px;border-radius:5px">{cid}</span><span style="font-size:10.6px;font-weight:700;color:#64748B">Source {idx:02d}</span></span>
   <span class="chip {cc}">{st}</span>
  </div>
  <div style="font-size:12px;color:#000000;margin-top:5px;line-height:1.38">{apa}<br><a class="url" style="font-size:11.2px" href="{url}">{url}</a></div>
  <div style="font-size:11.3px;color:#334155;margin-top:4.5px;line-height:1.34"><b>Use:</b> {note}</div>
 </div>''' for idx, (cid, st, cc, bcol, apa, url, note) in enumerate(refs, 1))

ref_cards += f'''<div style="background:linear-gradient(155deg,#FFFDF9 0%,#FDEEE5 100%);border:2px solid #DF623A;border-radius:13px;padding:10px 16px;box-shadow:5px 5px 0px rgba(15,29,69,.22),inset 0 1.5px 0 rgba(255,255,255,.92);display:flex;flex-direction:column;justify-content:center">
  <div style="display:flex;justify-content:space-between;align-items:center">
   <span style="display:inline-flex;align-items:center;gap:6px;font-size:11.5px;font-weight:800;color:#1708B5"><span style="width:14px;height:14px;display:inline-flex">{IC['shield_ok']}</span>GOVERNANCE NOTE</span>
   <span class="chip s">AUDIT DISCLOSURE</span>
  </div>
  <div style="font-size:11.9px;color:#22242C;margin-top:6px;line-height:1.46">
   • <b>APA 7th edition</b> with full embedded URLs per UMDAC Datathon 2026 Rules §2.5.<br>
   • <b>SRC-09 (CPMI Brief 12) removed:</b> URL returned HTTP 200 but content was never opened; excluded per audit policy.<br>
   • <b>SRC-10 &amp; SRC-11:</b> verified via Wayback Machine (live sites block automated access); SRC-10 publication date remains unverified.
  </div>
 </div>'''

slides.append(f'''
<div class="slide">
 <div class="hdr">
  {kicker('book', 'References')}
  <div class="title">REAL-WORLD REFERENCES &amp; VERIFICATION STATUS</div>
  <div class="sub">External sources anchor real-world mechanisms in APA format and are never blended with synthetic dataset statistics.</div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:13px">{ref_cards}</div>
 </div>
 {foot(18, '05_business_insights/03_REAL_WORLD_RESEARCH.md (SRC-01/03/05/07/08/10/11; unopened SRC-09 excluded)', 'REFERENCES · MIXED VERIFICATION', 'p')}
</div>''')

# ==============================================================================
# SLIDE 19 — CLOSING SLIDE (refined glass takeaway cards with thematic outline icons)
# ==============================================================================
slides.append(f'''
<div class="slide royal">
 <div class="hdr">
  <div style="font-size:13px;font-weight:800;letter-spacing:.1em;color:#C9C5FF;text-transform:uppercase">Conclusion</div>
  <div style="font-size:72px;font-weight:900;letter-spacing:-.03em;line-height:1.01;max-width:1120px;margin-top:14px;color:#fff;text-transform:uppercase">
   A CLEAR RULE CHAIN BUILDS A BETTER RISK LENS
  </div>
  <div class="df" style="font-size:21.5px;color:#DCD8FF;margin-top:16px;max-width:1120px;line-height:1.40">
   We can prove how we know each rule, and we are precise about what the dataset cannot claim.
  </div>
 </div>
 <div class="stage">
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:22px">
   <div style="position:relative;background:linear-gradient(155deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.08) 100%);border:2px solid rgba(255,255,255,.45);border-radius:16px;padding:26px 26px 24px;box-shadow:7px 7px 0px rgba(5,2,58,.55),inset 0 1.5px 0 rgba(255,255,255,.35)">
    <div style="display:flex;justify-content:space-between;align-items:center">
     <span style="font-size:14px;font-weight:700;color:#C9C5FF">01</span>
     {ibadge('network', 'ib-glass', 38)}
    </div>
    <div style="font-size:20px;font-weight:800;color:#fff;margin-top:12px">Monitor pairs, not nodes.</div>
    <div style="font-size:14.5px;color:#E2DFFF;margin-top:12px;line-height:1.5">Reuse is the norm (<span class="df">93.3%</span> in repeat pairs); no single institution dominates volume (<span class="df">HHI 0.0020</span>).</div>
   </div>
   <div style="position:relative;background:linear-gradient(155deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.08) 100%);border:2px solid rgba(255,255,255,.45);border-radius:16px;padding:26px 26px 24px;box-shadow:7px 7px 0px rgba(5,2,58,.55),inset 0 1.5px 0 rgba(255,255,255,.35)">
    <div style="display:flex;justify-content:space-between;align-items:center">
     <span style="font-size:14px;font-weight:700;color:#C9C5FF">02</span>
     {ibadge('layers', 'ib-glass', 38)}
    </div>
    <div style="font-size:20px;font-weight:800;color:#fff;margin-top:12px">Separate the lanes.</div>
    <div style="font-size:14.5px;color:#E2DFFF;margin-top:12px;line-height:1.5">Extreme-value review prioritises (<span class="df">54.18% ≥ $100M</span>); behavioural context interprets.</div>
   </div>
   <div style="position:relative;background:linear-gradient(155deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.08) 100%);border:2px solid rgba(255,255,255,.45);border-radius:16px;padding:26px 26px 24px;box-shadow:7px 7px 0px rgba(5,2,58,.55),inset 0 1.5px 0 rgba(255,255,255,.35)">
    <div style="display:flex;justify-content:space-between;align-items:center">
     <span style="font-size:14px;font-weight:700;color:#C9C5FF">03</span>
     {ibadge('shield_ok', 'ib-glass', 38)}
    </div>
    <div style="font-size:20px;font-weight:800;color:#fff;margin-top:12px">Keep the chip.</div>
    <div style="font-size:14.5px;color:#E2DFFF;margin-top:12px;line-height:1.5">Every number carries its evidence status, denominator, and disclosed caveats.</div>
   </div>
  </div>
 </div>
 <div style="flex-shrink:0;display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:10px">
  <div style="font-size:16px;font-weight:800;letter-spacing:.06em;color:#fff">TEAM Σ ISOMORPH X &nbsp;·&nbsp; UMDAC DATATHON 2026</div>
  <div style="font-size:26px;font-weight:800;color:#fff">Questions?</div>
 </div>
 {foot(19, 'all of the above · page-level sources and audit chips', 'CLOSING · EVIDENCE-LINKED', 's')}
</div>''')

assert len(slides) == TOTAL, len(slides)
body = "".join(slides)
assert '—' not in body, 'Em-dash found in slide content!'
assert '#131C55' not in body and '#131C55' not in CSS, 'Old dark navy still present!'
assert 'SRC-09' not in body.replace('SRC-09 (CPMI Brief 12) removed', '').replace('unopened SRC-09 excluded', ''), 'Unexpected SRC-09 citation!'
html = f'<!doctype html><html><head><meta charset="utf-8"><title>Σ IsoMorph X · UMDAC Datathon 2026 · Final Slides v5</title><style>{CSS}</style></head><body>{body}</body></html>'
open(os.path.join(ROOT, 'slides_final_v5.html'), 'w', encoding='utf-8').write(html)
print('slides_final_v5.html built cleanly! 19 pages, zero em-dashes, v3 typography, unbranded cover & Figure 1-8 captions integrated.')
