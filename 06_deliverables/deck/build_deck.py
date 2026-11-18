"""
Build the 19-page UMDAC Datathon deck (D01-D19) in the blue/white Inter style
of the incoming Canva export.

Run:
    python 06_deliverables/deck/build_deck.py

Reads only committed material:
    06_deliverables/deck/charts_crop/*.png
    01_EXECUTIVE_SUMMARY.md / 03_REAL_WORLD_RESEARCH.md (content transcribed)

Writes:
    06_deliverables/deck/UMDAC_Deck_v1.pptx
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[2]
CH = ROOT / "06_deliverables" / "deck" / "charts_crop"
OUT = ROOT / "06_deliverables" / "deck" / "UMDAC_Deck_v1.pptx"

# ---------- palette ----------
BLUE = RGBColor(0x18, 0x00, 0xAD)
BLUE_DARK = RGBColor(0x0A, 0x00, 0x52)
BLUE_MID = RGBColor(0x3B, 0x2B, 0xD6)
PALE = RGBColor(0xF4, 0xF6, 0xFF)
PALE2 = RGBColor(0xE8, 0xEB, 0xFF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x11, 0x12, 0x1A)
MUTED = RGBColor(0x5A, 0x5F, 0x73)
FAINT = RGBColor(0x9A, 0xA0, 0xB5)
LINE = RGBColor(0xD8, 0xDC, 0xE8)
CORAL = RGBColor(0xE7, 0x6F, 0x51)
TEAL = RGBColor(0x2A, 0x9D, 0x8F)
AMBER = RGBColor(0xE9, 0xC4, 0x6A)

FONT = "Inter"
SYNTH = "Synthetic dataset (fictitious payment data) — not real SWIFT-network statistics."

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


# ---------- primitives ----------
def add_text(slide, text, x, y, w, h, size=14, bold=False, color=INK,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
             space_after=0, margins=(0, 0, 0, 0), italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(margins[0])
    tf.margin_right = Inches(margins[1])
    tf.margin_top = Inches(margins[2])
    tf.margin_bottom = Inches(margins[3])
    tf.vertical_anchor = anchor
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = line
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_rect(slide, x, y, w, h, fill=PALE, line=None, radius=None,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE, line_width=0.75):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_width)
    shp.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    return shp


def add_line(slide, x1, y1, x2, y2, color=LINE, width=0.75, dash=None):
    ln = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    ln.line.color.rgb = color
    ln.line.width = Pt(width)
    if dash:
        ln.line.dash_style = dash
    return ln


def add_picture_fit(slide, path, x, y, w, h):
    iw, ih = Image.open(path).size
    scale = min(w / iw, h / ih)
    nw, nh = iw * scale, ih * scale
    left = x + (w - nw) / 2
    top = y + (h - nh) / 2
    return slide.shapes.add_picture(str(path), Inches(left), Inches(top),
                                    Inches(nw), Inches(nh))


def add_badge(slide, text, x, y, w, h=0.32, color=BLUE, fill=PALE2, size=8.5):
    shp = add_rect(slide, x, y, w, h, fill=fill, line=None, radius=0.5)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = color
    return shp


def header(slide, label, title, subtitle=None, title_size=30, width=11.8,
           dark=False, subtitle_size=12.5, compact=False):
    """compact=True frees ~0.45 in at the bottom for RULE / REAL-WORLD lines."""
    ty, th = (0.66, 1.00) if compact else (0.70, 1.15)
    sy, sh = (1.72, 0.46) if compact else (1.94, 0.55)
    add_text(slide, label, 0.75, 0.40, 9.0, 0.26, 9.0, bold=True,
             color=PALE if dark else BLUE)
    add_text(slide, title, 0.75, ty, width, th, title_size, bold=True,
             color=WHITE if dark else BLUE, line_spacing=0.94)
    if subtitle:
        add_text(slide, subtitle, 0.75, sy, width, sh, subtitle_size,
                 color=PALE if dark else MUTED, line_spacing=1.08)


def rule_and_reality(slide, rule, reality, y=6.27):
    """Restate the reconstructed rule and anchor it in real-world behaviour."""
    add_text(slide, "RULE · " + rule, 0.75, y, 11.83, 0.24, 8.8,
             bold=True, color=BLUE)
    add_text(slide, "REAL-WORLD · " + reality, 0.75, y + 0.26, 11.83, 0.24, 8.0,
             color=MUTED)


def footer(slide, page, source, chip, dark=False):
    c_line = RGBColor(0x3E, 0x32, 0x9E) if dark else LINE
    add_line(slide, 0.75, 6.90, 12.58, 6.90, color=c_line, width=0.75)
    add_text(slide, f"Source: {source}", 0.75, 6.96, 8.4, 0.22, 7.1,
             color=PALE if dark else MUTED)
    chip_color = AMBER if dark else (CORAL if ("PARTIAL" in chip or "MIXED" in chip or "LIMITS" in chip) else BLUE)
    add_text(slide, chip, 8.7, 6.96, 3.85, 0.22, 7.1, bold=True,
             color=chip_color, align=PP_ALIGN.RIGHT)
    add_text(slide, SYNTH, 0.75, 7.18, 10.2, 0.18, 6.3,
             color=RGBColor(0x88, 0x90, 0xA8) if not dark else RGBColor(0x9E, 0x97, 0xD6))
    add_text(slide, f"{int(page[1:]) if page.startswith('D') else page:02d} / 19",
             11.75, 7.18, 0.83, 0.18, 6.8, color=PALE if dark else FAINT,
             align=PP_ALIGN.RIGHT)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def new_slide(bg=WHITE):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = bg
    return s


def card(slide, x, y, w, h, fill=PALE, line=None, radius=0.06):
    return add_rect(slide, x, y, w, h, fill=fill, line=line, radius=radius)


# =====================================================================
# D01 — COVER
# =====================================================================
s = new_slide(BLUE)
# sparse payment-route motif (no external image)
for (x1, y1, x2, y2) in [
    (9.1, 1.2, 10.7, 2.5), (10.7, 2.5, 12.1, 1.5), (10.7, 2.5, 12.2, 4.1),
    (9.1, 1.2, 8.2, 3.0), (8.2, 3.0, 10.7, 2.5), (8.2, 3.0, 9.2, 4.6),
    (9.2, 4.6, 12.2, 4.1), (12.1, 1.5, 12.2, 4.1),
]:
    add_line(s, x1, y1, x2, y2, color=BLUE_MID, width=1.0)
for (x, y, r) in [(9.1, 1.2, 0.10), (10.7, 2.5, 0.20), (12.1, 1.5, 0.10),
                  (8.2, 3.0, 0.10), (9.2, 4.6, 0.10), (12.2, 4.1, 0.16)]:
    add_rect(s, x - r, y - r, 2 * r, 2 * r, fill=PALE2, line=None,
             shape=MSO_SHAPE.OVAL)

add_text(s, "D01 · COVER", 0.75, 0.42, 4.0, 0.25, 9.0, bold=True, color=PALE)
add_text(s, "RECONSTRUCTING\nTHE RULES BEHIND\n10 MILLION\nCROSS-BORDER PAYMENTS",
         0.78, 1.10, 8.6, 3.1, 43, bold=True, color=WHITE, line_spacing=0.92)
add_text(s, "A reproducible, independently validated analysis of a synthetic\nSWIFT-style payment dataset.",
         0.78, 4.28, 8.4, 0.8, 15.5, color=PALE, line_spacing=1.15)
add_line(s, 0.78, 5.45, 5.6, 5.45, color=BLUE_MID, width=1.2)
add_text(s, "TEAM Σ ISOMORPHX", 0.78, 5.62, 6.0, 0.32, 12.5, bold=True, color=WHITE)
add_text(s, "UMDAC Datathon 2026 · 18 November 2026", 0.78, 5.98, 6.0, 0.28, 10.0, color=PALE)
add_text(s, "19 pages · 7 insights · 1 defensible rule chain", 0.78, 6.42, 7.0, 0.25, 9.0, color=PALE)
footer(s, "D01", "team repository · UMDAC_Datathon2026_19_Slide_Content_Workbook.docx", "SYNTHETIC DATA · DATATHON 2026", dark=True)
notes(s, "Open with scope, not a finding: 10 million synthetic cross-border payment records, 21 fields, 93 days. "
         "The deck reconstructs how the payment features depend on one another; it is not a real-world fraud-detection claim. "
         "Every number on the following pages carries a status chip and a source line.")

# =====================================================================
# D02 — CHALLENGE
# =====================================================================
s = new_slide()
header(s, "D02 · THE CHALLENGE",
       "The challenge: reconstruct how payment features depend on one another",
       "We observe the records, not the rulebook that generated them.")
cols = [
    ("01", "WHAT WE OBSERVE",
     "10M rows · 21 fields · 93 days. Transaction type, route, currency, amount, duration and a sparse anomaly label."),
    ("02", "WHAT WE MUST INFER",
     "Which feature differences are structural, which are risk-relevant, and which are only artefacts of the generator."),
    ("03", "WHY IT IS HARD",
     "0.070% of rows are labelled. Transaction type is not a shortcut. Routes can hide intermediaries."),
]
for i, (num, title, body) in enumerate(cols):
    x = 0.75 + i * 4.02
    card(s, x, 2.55, 3.75, 2.95, fill=PALE)
    add_text(s, num, x + 0.28, 2.78, 0.7, 0.45, 24, bold=True, color=BLUE)
    add_text(s, title, x + 0.28, 3.30, 3.2, 0.3, 10.0, bold=True, color=BLUE)
    add_text(s, body, x + 0.28, 3.70, 3.2, 1.55, 11.5, color=INK, line_spacing=1.15)
add_rect(s, 0.75, 5.75, 11.83, 0.82, fill=BLUE, line=None, radius=0.18)
add_text(s, "The task is reconstruction, not prediction.  Every claim must survive an independent re-check.",
         1.02, 5.96, 11.2, 0.4, 13.5, bold=True, color=WHITE)
footer(s, "D02", "official case study; README §1; SRC-08, SRC-11", "OFFICIAL CASE STUDY")
notes(s, "Frame the problem as reconstruction. We are not predicting a label; we are recovering dependencies among type, route, currency, amount and duration. "
         "The 0.070% labelled rate and the lack of a type shortcut are why a single feature filter cannot work. "
         "This page sets up the pipeline and validation that follow.")

# =====================================================================
# D03 — PIPELINE
# =====================================================================
s = new_slide()
header(s, "D03 · METHOD",
       "A 10-million-row synthetic population, analysed through a reproducible pipeline",
       "One deterministic path from raw records to a defensible rule chain.", title_size=29)
kpis = [("10,000,000", "rows"), ("21", "fields"), ("93", "calendar days"),
        ("5", "independent readers"), ("12", "feed tables")]
for i, (big, small) in enumerate(kpis):
    x = 0.75 + i * 2.40
    card(s, x, 2.38, 2.22, 0.92, fill=PALE)
    add_text(s, big, x + 0.16, 2.48, 1.9, 0.38, 18, bold=True, color=BLUE)
    add_text(s, small, x + 0.16, 2.90, 1.9, 0.22, 8.8, color=MUTED)

steps = [
    ("01", "Data integrity checks"), ("02", "Feature profiling"),
    ("03", "Relationship analysis"), ("04", "Hypothesis development"),
    ("05", "Rule reconstruction"), ("06", "Independent validation"),
    ("07", "Economic interpretation"),
]
for i, (num, label) in enumerate(steps):
    row, col = divmod(i, 4)
    x = 0.75 + col * 2.98
    y = 3.62 + row * 1.12
    card(s, x, y, 2.72, 0.86, fill=WHITE, line=LINE, radius=0.10)
    add_text(s, num, x + 0.16, y + 0.12, 0.45, 0.26, 9.0, bold=True, color=CORAL)
    add_text(s, label, x + 0.16, y + 0.36, 2.40, 0.40, 10.6, bold=True, color=INK, line_spacing=0.95)
add_text(s, "No Excel round-trips: the 1,048,576-row cap is a tool limit, not a data property.\nEvery output traces to a committed feed CSV. MANIFEST hash 86762A76…D8363.",
         0.75, 6.10, 11.83, 0.55, 9.2, color=MUTED, line_spacing=1.15)
footer(s, "D03", "R15_window_calendar.csv; R7_duration_min_tail.csv; MANIFEST; audit F05/F07", "AUDIT-VERIFIED (F05, F07)")
notes(s, "The population is 10 million rows, 21 fields, 93 days. Five independent readers verified byte-identical files. "
         "The pipeline is deliberately linear and reproducible: integrity checks, profiling, relationships, hypotheses, rule reconstruction, validation, interpretation. "
         "The Excel-cap line matters: the row limit is a tool property, not a data property, so no Excel round-trips were used.")

# =====================================================================
# D04 — CREDIBILITY
# =====================================================================
s = new_slide()
header(s, "D04 · CREDIBILITY",
       "The strongest claims are reproducible — and caveats are disclosed",
       "Five independent readers, a closed FX rule, and 59 of 62 validation checks passing with zero NOT VERIFIED.",
       title_size=28)
cards = [
    ("59/62", "checks pass", "0 NOT VERIFIED · 3 method-level z differences"),
    ("12,045,967", "FX predicted = observed", "0 exceptions on 9,232,796 continuous-path records"),
    ("767,204", "gapped rows", "hidden-hop identity, 0 exceptions"),
    ("5", "independent readers", "byte-identical 10M-row files"),
]
for i, (big, label, sub) in enumerate(cards):
    x = 0.75 + i * 2.98
    card(s, x, 2.35, 2.78, 1.95, fill=PALE)
    add_text(s, big, x + 0.20, 2.52, 2.40, 0.50, 26, bold=True, color=BLUE)
    add_text(s, label, x + 0.20, 3.08, 2.40, 0.24, 9.2, bold=True, color=INK)
    add_text(s, sub, x + 0.20, 3.40, 2.40, 0.72, 8.4, color=MUTED, line_spacing=1.12)

add_text(s, "62 VALIDATION CHECKS", 0.75, 4.70, 3.0, 0.23, 8.6, bold=True, color=MUTED)
for i in range(62):
    x = 0.75 + i * 0.165
    colour = TEAL if i < 59 else AMBER
    add_rect(s, x, 5.02, 0.125, 0.125, fill=colour, line=None, shape=MSO_SHAPE.RECTANGLE)
add_text(s, "59 PASS", 0.75, 5.25, 1.2, 0.22, 8.5, bold=True, color=TEAL)
add_text(s, "3 METHOD-LEVEL DIFFERENCES", 1.80, 5.25, 3.4, 0.22, 8.5, bold=True, color=AMBER)
add_rect(s, 0.75, 5.70, 11.83, 0.92, fill=PALE, line=None, radius=0.08)
add_text(s, "The three non-passes are tie-handling z differences (|Δz| ≤ 0.03), disclosed rather than hidden. "
            "The NR home-currency tie AUD vs EUR changes the exception count — also disclosed.",
         0.98, 5.86, 11.35, 0.62, 9.6, color=INK, line_spacing=1.12)
footer(s, "D04", "V_validation_summary.json; VALIDATION_REPORT_N01_N07.md; audit F02/F04/F05", "VERIFIED (v12) · AUDIT-VERIFIED")
notes(s, "This is the trust page. 59 of 62 checks pass; the three non-passes are method-level z differences of at most 0.03, not data errors. "
         "The FX rule closes exactly: predicted equals observed, 12,045,967, with zero exceptions on 9,232,796 continuous-path records. "
         "The hidden-hop identity also closes with zero exceptions on 767,204 gapped rows. The NR tie between AUD and EUR is a disclosed caveat, not a hidden adjustment.")

# =====================================================================
# D05 — TYPE VS ANOMALY
# =====================================================================
s = new_slide()
header(s, "D05 · FEATURE GROUP 1",
       "Transaction type describes structure — not anomaly risk",
       "Cramér's V = 0.0032 for labels × type: a practically negligible association. Type × participant count gives V = 0.7071.",
       title_size=28, compact=True)
add_picture_fit(s, CH / "C1_type_labelled_rate.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Do not filter or enrich on transaction type — labelled yield is ~0.07% in every type.",
                 "Type is an operational correspondent-structure descriptor, not a risk propensity (FATF SRC-10).")
footer(s, "D05", "D1_type_anomaly_contingency.csv; D1_type_participants_contingency.csv; V_N01_effect_summary.csv",
       "PARTIALLY VERIFIED — corrected wording (N01)")
notes(s, "The labelled rate is 0.0695% for Direct, 0.0756% for Indirect and 0.0353% for Covered; the overall rate is 0.070%. "
         "Cramér's V is 0.0032, which we call a practically negligible association, never independence. "
         "Type is strongly related to participant count — V = 0.7071 — so it describes structure, not risk. A type filter is not a risk filter.")

# =====================================================================
# D06 — ROUTING
# =====================================================================
s = new_slide()
header(s, "D06 · FEATURE GROUP 2",
       "Visible and hidden route segments reveal a measurable path",
       "A recorded route may not show every intermediary bank involved in a payment.", title_size=28, compact=True)
add_text(s, "VISIBLE PATH — recorded", 0.75, 2.30, 5.0, 0.25, 9.0, bold=True, color=BLUE)
boxes = [
    ("Ordering bank", "explicit BIC"),
    ("Intermediary", "explicit BIC"),
    ("Beneficiary bank", "explicit BIC"),
]
for i, (t, sub) in enumerate(boxes):
    x = 0.75 + i * 4.02
    card(s, x, 2.58, 3.35, 0.86, fill=PALE, line=None, radius=0.10)
    add_text(s, t, x + 0.18, 2.70, 3.0, 0.28, 11.0, bold=True, color=INK)
    add_text(s, sub, x + 0.18, 2.96, 3.0, 0.22, 8.2, color=MUTED)
    if i < 2:
        add_rect(s, x + 3.45, 2.86, 0.45, 0.28, fill=BLUE, line=None, shape=MSO_SHAPE.RIGHT_ARROW)

add_text(s, "HIDDEN PATH — inferred", 0.75, 3.66, 5.0, 0.25, 9.0, bold=True, color=CORAL)
for i, (t, sub) in enumerate(boxes):
    x = 0.75 + i * 4.02
    if i == 1:
        card(s, x, 3.98, 3.35, 0.86, fill=WHITE, line=CORAL, radius=0.10)
        add_text(s, "…", x + 0.18, 4.06, 0.8, 0.38, 18, bold=True, color=CORAL)
        add_text(s, "unrecorded hops", x + 0.65, 4.14, 2.5, 0.24, 9.0, color=CORAL)
        add_text(s, "implied by ellipsis markers", x + 0.65, 4.38, 2.5, 0.22, 7.6, color=MUTED)
    else:
        card(s, x, 3.98, 3.35, 0.86, fill=PALE, line=None, radius=0.10)
        add_text(s, t, x + 0.18, 4.10, 3.0, 0.28, 11.0, bold=True, color=INK)
        add_text(s, sub, x + 0.18, 4.38, 3.0, 0.22, 8.2, color=MUTED)
    if i < 2:
        arrow = add_rect(s, x + 3.45, 4.26, 0.45, 0.28, fill=PALE2, line=CORAL,
                         shape=MSO_SHAPE.RIGHT_ARROW)
        arrow.line.dash_style = MSO_LINE_DASH_STYLE.DASH

stats = [("767,204", "gapped rows", "7.7% of all rows carry hidden-path structure"),
         ("4.99%", "endpoint mismatch", "of gapped rows; 95.17% country-different"),
         ("0", "hidden-hop identity exceptions", "the rule closes on the gapped population")]
for i, (big, label, sub) in enumerate(stats):
    x = 0.75 + i * 4.02
    card(s, x, 5.10, 3.75, 0.98, fill=WHITE, line=LINE, radius=0.08)
    add_text(s, big, x + 0.18, 5.20, 1.35, 0.34, 18, bold=True, color=BLUE)
    add_text(s, label, x + 0.18, 5.54, 3.2, 0.22, 8.8, bold=True, color=INK)
    add_text(s, sub, x + 1.55, 5.24, 2.05, 0.72, 7.4, color=MUTED, line_spacing=1.10)
rule_and_reality(s,
                 "Count hidden hops from ellipsis markers; the identity closes on 767,204 gapped rows.",
                 "Correspondent chains hide intermediaries — full-path transparency and recall depend on knowing them (SWIFT GPI SRC-11; FATF SRC-10).")
footer(s, "D06", "R4_dots_vs_extra_gapped.csv; R19_endpoint_mismatch_counts.csv; audit F02/F06", "AUDIT-VERIFIED (F02, F06)")
notes(s, "Visible segments are explicit BIC records. Hidden segments are implied by ellipsis markers: 767,204 rows, 7.7% of the data. "
         "The hidden-hop identity closes with zero exceptions. Endpoint mismatch is 4.99%, and 95.17% of those mismatches are country-different. "
         "A workbook-only claim of 321,148 gapped rows with no comparable visible adjacent pair is not used until R4/R19 verification.")

# =====================================================================
# D07 — CURRENCY
# =====================================================================
s = new_slide()
header(s, "D07 · FEATURE GROUP 3",
       "Currency conversion follows an explainable rule on continuous paths",
       "The reconstructed rule closes with zero exceptions; the tie-break convention is disclosed.",
       title_size=28, compact=True)
steps = [
    ("01", "PAYMENT ROUTE", "Start from a continuous path — no hidden hops."),
    ("02", "CURRENCY PATH", "Identify where the currency changes along the route."),
    ("03", "HOME-CURRENCY RULE", "Apply the 228-row home-currency map."),
    ("04", "CLOSURE CHECK", "Compare predicted and observed conversions."),
]
for i, (num, title, body) in enumerate(steps):
    x = 0.75 + i * 3.05
    card(s, x, 2.28, 2.78, 1.65, fill=PALE, line=None, radius=0.08)
    add_text(s, num, x + 0.18, 2.40, 0.5, 0.25, 9.0, bold=True, color=CORAL)
    add_text(s, title, x + 0.18, 2.68, 2.45, 0.28, 9.4, bold=True, color=BLUE)
    add_text(s, body, x + 0.18, 3.02, 2.40, 0.82, 9.4, color=INK, line_spacing=1.12)
    if i < 3:
        add_rect(s, x + 2.84, 2.94, 0.18, 0.24, fill=BLUE, line=None, shape=MSO_SHAPE.RIGHT_ARROW)

add_rect(s, 0.75, 4.05, 11.83, 1.10, fill=BLUE, line=None, radius=0.10)
add_text(s, "12,045,967  =  12,045,967", 1.02, 4.18, 5.2, 0.45, 24, bold=True, color=WHITE)
add_text(s, "predicted conversions   =   observed conversions", 1.02, 4.58, 4.6, 0.25, 9.0, color=PALE)
add_line(s, 6.15, 4.18, 6.15, 4.92, color=BLUE_MID, width=1.0)
add_text(s, "0 exceptions", 6.45, 4.18, 3.2, 0.34, 18, bold=True, color=WHITE)
add_text(s, "on 9,232,796 continuous-path records", 6.45, 4.54, 4.0, 0.24, 9.0, color=PALE)
add_text(s, "228-row\nhome-currency map", 10.05, 4.18, 2.3, 0.60, 10.0, bold=True, color=WHITE, line_spacing=1.05)

add_text(s, "Caveat: the NR home-currency tie is AUD vs EUR. The tie-break convention changes the exception count — disclosed, not hidden.",
         0.75, 5.35, 11.83, 0.28, 9.4, color=CORAL, bold=True)
rule_and_reality(s,
                 "Apply the 228-row home-currency map on continuous paths; predicted = observed, 0 exceptions.",
                 "FX handling is an operational control: a deterministic rule plus a disclosed tie-break reduces silent errors (BCBS SRC-07).",
                 y=5.85)
footer(s, "D07", "R11_fx_rule_exceptions.csv; R11_H13_NR_tiebreak_summary.csv; R11_home_currency_map.csv", "AUDIT-VERIFIED (F04)")
notes(s, "The rule is tested only on continuous paths, where the route is fully recorded. Predicted conversions equal observed conversions: 12,045,967, with zero exceptions on 9,232,796 records. "
         "The home-currency map has 228 rows. The NR tie between AUD and EUR changes the exception count, so we disclose the tie-break convention rather than claim a unique answer. "
         "This is a rule reconstruction result, not a claim that real-world FX works this way.")

# =====================================================================
# D08 — DURATION
# =====================================================================
s = new_slide()
header(s, "D08 · FEATURE GROUP 4",
       "Duration rises with route complexity — an association, not causation",
       "Median settlement climbs from 140 s at 1 hop to 505.5 s at 4 hops. Hop 3 carries a small but statistically real elevation.",
       title_size=27, compact=True)
add_picture_fit(s, CH / "E3_gap_hop.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Report duration by hop count, not one network median; hop 3 = 0.215% (z = 3.53), hops 4–6 n = 331, 0 labelled — not estimable.",
                 "Cross-border speed and transparency are G20 priorities; extra hops add operational latency (CPMI SRC-08).")
footer(s, "D08", "V_N05_gap_hop_profile.csv; V_N05_hop3_vs_rest.csv; D1_gap_extra_profile.csv",
       "VERIFIED (hop 1/2) · PARTIALLY VERIFIED (N05 wording)")
notes(s, "The ladder is 140, 293, 455.5 and 505.5 seconds for 1 to 4 hops. The 3-hop labelled rate is 0.215% with a 95% interval of 0.113 to 0.408, against 0.071% at 1 hop; z = 3.53, p = 0.0004. "
         "This is an association: hidden hops and duration move together, but the data does not establish causation. "
         "Hops 4 to 6 have 331 rows and zero labelled rows, so the rate is not estimable — never call it 0%.")

# =====================================================================
# D09 — EXTREME TAIL
# =====================================================================
s = new_slide()
header(s, "D09 · VALUE & TAIL",
       "A tiny extreme-value tail carries a disproportionate share of labels and value",
       "At ≥ $100M, 54.18% of rows are labelled vs 0.070% overall — but 45.82% of that tail is unlabelled. Only 0.73% ≥ $1M: tail only. Large is not a synonym for anomalous.",
       title_size=26, compact=True)
add_picture_fit(s, CH / "D1_amount_histogram.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Prioritise the ≥ $100M tail for review; large is not anomalous and unlabelled ≠ normal.",
                 "Fat-finger exposure concentrates in large payments (BCBS SRC-07): 1,118 FF rows ≥ $100k carry 18.0% of total value.")
footer(s, "D09", "D4_log_amount_histogram.csv; V_N02_labeled_share_by_threshold.csv; V_N02_fatfinger_concentration.csv",
       "AUDIT-VERIFIED (F08) · VERIFIED (N02)")
notes(s, "The top 100 amounts are 88% labelled, with a Wilson interval of 80.2 to 93.0. At 100 million dollars and above, 54.18% of rows are labelled, but 45.82% are not: large is not the same as anomalous. "
         "At 1 million dollars and above, only 0.73% of rows are labelled. The extreme tail matters because 1,118 fat-finger rows at 100k or more carry 18.0% of total payment value. "
         "The maximum amount is 15.66 billion dollars; the 1.395 billion boundary row is disclosed in the validation report.")

# =====================================================================
# D10 — AMOUNT PROFILES
# =====================================================================
s = new_slide()
header(s, "D10 · VALUE & ANOMALY",
       "Amount profiles separate the labels — type is not a shortcut",
       "Fat-finger 71× and CEO 5.6× are value-screenable; romance is 0.03× — small-amount, not high-frequency.",
       title_size=28, compact=True)
add_picture_fit(s, CH / "C3_median_ratio_ci.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Screen fat-finger and CEO by amount; romance is small-amount — no amount or frequency filter (4.95 vs 25.57 rows/account).",
                 "BEC is high-value with rapid recall needs (FBI IC3 SRC-01); romance is small-amount by payment method (FTC SRC-05). Unlabelled ≠ normal.")
footer(s, "D10", "V_N02N03N04_anomaly_median_mw.csv; D1_anomaly_amount_profile.csv; V_N03_romance_frequency_probe.csv",
       "VERIFIED (N02/N04) · PARTIALLY VERIFIED (N03)")
notes(s, "Fat-finger has a median of 260,241 dollars, 71.05 times baseline, with a bootstrap interval of 180,848 to 350,882. CEO scam is 5.625 times baseline at 20,602 dollars, interval 14,529 to 29,018. "
         "Romance is 0.0299 times baseline at 109.45 dollars, interval 97.02 to 127.01. Duplicate, recall and account replacement sit near baseline. "
         "The frequency probe shows 4.95 rows per ordering account versus 25.57 baseline, so we do not call romance high-frequency. The label is small-amount. "
         "The label set is not a risk census: unlabelled ≠ normal.")

# =====================================================================
# D11 — CALENDAR
# =====================================================================
s = new_slide()
header(s, "D11 · CALENDAR",
       "Calendar shapes volume — not risk",
       "Weekend volume is lower, but the labelled-rate difference is not significant (z = 1.84, p = 0.067).",
       title_size=30, compact=True)
add_picture_fit(s, CH / "B1_daily_volume_rate.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Calendar is capacity context, not risk: weekend 41,425 vs weekday 134,565 rows/day; rate difference not significant (z = 1.84, p = 0.067).",
                 "Volume seasonality is industry-normal (CPMI SRC-09, context only); April = 1 day (6,161 rows), so normalise monthly views.")
footer(s, "D11", "D2_daily_series.csv; V_N06_weekend_vs_weekday.csv", "VERIFIED (N06)")
notes(s, "Daily volume varies strongly, and the weekend is lower: about 41,425 rows per day versus 134,565 on weekdays. But the labelled rate is 0.0744% on weekends and 0.0695% on weekdays; the difference is not significant, z = 1.84, p = 0.067. "
         "The window is 93 days, and April is a single day with 6,161 rows, so monthly views must normalise. Calendar is a capacity signal, not a risk signal.")

# =====================================================================
# D12 — NETWORK
# =====================================================================
s = new_slide()
header(s, "D12 · NETWORK",
       "The network is a web of reused pairs — reuse is the norm",
       "1,293,631 distinct pairs; 93.3% of rows sit in repeat pairs. HHI 0.0020/0.0027 — no single institution dominates.",
       title_size=28, compact=True)
add_picture_fit(s, CH / "E1_top_pairs.png", 0.75, 2.22, 11.83, 4.02)
rule_and_reality(s,
                 "Monitor pairs, not nodes: 623,167 repeat pairs carry 93.3% of rows; mean 7.7, median 1; top-10 share 8.95% / 11.30%.",
                 "Correspondent banking is relationship-based; watch pairs rather than de-risk by cutting nodes (FATF SRC-10).")
footer(s, "D12", "D3_pairs_top20_count.csv; V_N07_pairs_recalc.csv; D3_bic_concentration_summary.csv", "VERIFIED (N07)")
notes(s, "There are 1,293,631 distinct ordering-beneficiary pairs. 623,167 repeat, and those repeat pairs carry 93.3% of rows. The mean is 7.7 rows per pair; the median is 1, because most distinct pairs occur once. "
         "Concentration is low: HHI is 0.0020 on the ordering side and 0.0027 on the beneficiary side; top-10 shares are 8.95% and 11.30%. "
         "Reuse is the norm and partly structural. Repetition alone is not a suspicion signal, and there is no single dominant institution.")

# =====================================================================
# D13 — SEVEN INSIGHTS
# =====================================================================
s = new_slide()
header(s, "D13 · SYNTHESIS",
       "Seven insights combine into one coherent monitoring logic",
       "No single feature tells the whole story. Stronger monitoring comes from combining validated signals.",
       title_size=29)
insights = [
    ("I1", "The extreme tail is the anomaly population", "88/100 top amounts labelled; 54.18% ≥ $100M."),
    ("I2", "CEO scam is the large-amount fraud", "5.625× baseline; CI $14,529–$29,018."),
    ("I3", "Romance scam is small-amount", "0.0299× baseline; 4.95 rows/account — no frequency claim."),
    ("I4", "Reused relationships, not a hub", "93.3% of rows in repeat pairs; HHI 0.0020."),
    ("I5", "No type shortcut", "Cramér's V = 0.0032."),
    ("I6", "Complexity has a price", "140 → 505.5 s; hop-3 rate 0.215%."),
    ("I7", "The credibility frame", "59/62 checks; FX 0 exceptions."),
]
for i, (tag, title, sub) in enumerate(insights):
    row, col = divmod(i, 4)
    x = 0.75 + col * 2.98
    y = 2.40 + row * 1.62
    card(s, x, y, 2.78, 1.42, fill=PALE, line=None, radius=0.07)
    add_text(s, tag, x + 0.18, y + 0.14, 0.5, 0.24, 8.6, bold=True, color=CORAL)
    add_text(s, title, x + 0.18, y + 0.42, 2.42, 0.52, 10.4, bold=True, color=BLUE, line_spacing=0.98)
    add_text(s, sub, x + 0.18, y + 0.98, 2.42, 0.36, 7.6, color=MUTED, line_spacing=1.05)

x = 0.75 + 3 * 2.98
card(s, x, 4.02, 2.78, 1.42, fill=BLUE, line=None, radius=0.07)
add_text(s, "COMBINED", x + 0.18, 4.16, 2.3, 0.24, 8.6, bold=True, color=PALE)
add_text(s, "One monitoring logic", x + 0.18, 4.44, 2.4, 0.28, 11.0, bold=True, color=WHITE)
add_text(s, "Routing + amount + timing + relationships", x + 0.18, 4.82, 2.4, 0.50, 7.8, color=PALE, line_spacing=1.08)
add_text(s, "No single feature tells the whole story — combine validated signals, and show the chip on every number.",
         0.75, 5.75, 11.83, 0.50, 10.0, color=INK, bold=True, line_spacing=1.12)
footer(s, "D13", "01_EXECUTIVE_SUMMARY.md §2; page-level chips for each insight", "MIXED — see page chips")
notes(s, "These are the seven locked insights, not a new analysis. I1 is the tail, I2 CEO scam, I3 romance small-amount, I4 reused relationships, I5 no type shortcut, I6 duration ladder and I7 the credibility frame. "
         "The point of the page is combination: amount prioritises, routing and duration interpret, relationships provide context, and the credibility frame tells the audience how much weight to put on each. "
         "Every number here is a repeat of a number validated on its own page.")

# =====================================================================
# D14 — TWO-LANE MODEL
# =====================================================================
s = new_slide()
header(s, "D14 · MODEL",
       "A two-lane monitoring model balances extreme-value review with behavioural context",
       "One lane prioritises attention; the other interprets what the signal means.",
       title_size=26)
# lane 1
card(s, 0.75, 2.40, 5.45, 2.95, fill=PALE, line=None, radius=0.06)
add_text(s, "LANE 01", 1.00, 2.58, 1.4, 0.24, 8.8, bold=True, color=CORAL)
add_text(s, "EXTREME-VALUE REVIEW", 1.00, 2.86, 4.8, 0.30, 13.0, bold=True, color=BLUE)
for j, t in enumerate(["Identify unusually large payments", "Review label concentration in the tail", "Prioritise extreme-value transactions"]):
    add_text(s, "—  " + t, 1.00, 3.30 + j * 0.38, 4.9, 0.30, 9.8, color=INK)
add_text(s, "88/100 top amounts labelled  ·  54.18% ≥ $100M  ·  18.0% of value in 1,118 FF rows ≥ $100k",
         1.00, 4.78, 4.9, 0.42, 8.0, color=MUTED, line_spacing=1.10)
# lane 2
card(s, 6.38, 2.40, 6.20, 2.95, fill=PALE, line=None, radius=0.06)
add_text(s, "LANE 02", 6.63, 2.58, 1.4, 0.24, 8.8, bold=True, color=TEAL)
add_text(s, "BEHAVIOURAL CONTEXT", 6.63, 2.86, 5.6, 0.30, 13.0, bold=True, color=BLUE)
for j, t in enumerate(["Examine route segments and hidden hops", "Assess currency, duration and amount together", "Consider timing and bank relationships"]):
    add_text(s, "—  " + t, 6.63, 3.30 + j * 0.38, 5.7, 0.30, 9.8, color=INK)
add_text(s, "0.215% hop-3 rate  ·  0.03× romance median  ·  93.3% of rows in repeat pairs",
         6.63, 4.78, 5.7, 0.42, 8.0, color=MUTED, line_spacing=1.10)
# integrated band
add_rect(s, 0.75, 5.62, 11.83, 0.78, fill=BLUE, line=None, radius=0.10)
add_text(s, "INTEGRATED MONITORING — prioritise review using multiple signals.",
         1.00, 5.80, 8.8, 0.30, 12.5, bold=True, color=WHITE)
add_text(s, "Neither lane is a fraud detector.", 9.70, 5.82, 2.75, 0.26, 9.0, color=PALE, align=PP_ALIGN.RIGHT)
add_text(s, "The lanes allocate attention; human review decides what an alert means.",
         0.75, 6.52, 11.83, 0.26, 9.0, color=MUTED)
footer(s, "D14", "01_EXECUTIVE_SUMMARY.md §4; synthesis of N02/N03/N05/N07", "SYNTHESIS — no new numbers")
notes(s, "The model has two lanes. Lane 1 prioritises the extreme tail: 88 of the top 100 amounts are labelled and 54.18% of rows at 100 million or more are labelled. "
         "Lane 2 interprets behaviour: the hop-3 rate, the romance median and the 93.3% repeat-pair share. The lanes are not fraud detectors; they allocate review attention, and human judgement decides what a signal means. "
         "This is a synthesis page: every number is repeated from a validated page.")

# =====================================================================
# D15 — CONTROLS
# =====================================================================
s = new_slide()
header(s, "D15 · CONTROLS",
       "Translate evidence into practical controls — without overstating what the data proves",
       "Three moves: prioritise, interpret, validate.", title_size=26)
controls = [
    ("01", "PRIORITISE", ["Extreme-value review", "Label concentration", "Top-tail monitoring"]),
    ("02", "INTERPRET", ["Routing and hidden hops", "Currency and duration", "Amount, timing, relationships"]),
    ("03", "VALIDATE", ["Human review", "Status chip on every number", "Signals, not proof"]),
]
for i, (num, title, bullets) in enumerate(controls):
    x = 0.75 + i * 4.02
    card(s, x, 2.45, 3.75, 3.15, fill=PALE, line=None, radius=0.06)
    add_text(s, num, x + 0.25, 2.65, 0.7, 0.40, 22, bold=True, color=CORAL)
    add_text(s, title, x + 0.25, 3.15, 3.2, 0.30, 13.0, bold=True, color=BLUE)
    for j, b in enumerate(bullets):
        add_text(s, "—  " + b, x + 0.25, 3.62 + j * 0.46, 3.2, 0.32, 9.8, color=INK)
add_rect(s, 0.75, 5.95, 11.83, 0.70, fill=BLUE, line=None, radius=0.10)
add_text(s, "Data-driven monitoring should guide attention and investigation, not replace human judgement.",
         1.00, 6.12, 11.3, 0.30, 12.0, bold=True, color=WHITE)
footer(s, "D15", "04_BUSINESS_INSIGHT_MATRIX.xlsx → RECOMMENDATIONS; 01_EXECUTIVE_SUMMARY.md §4", "RECOMMENDATIONS — evidence-linked")
notes(s, "The controls are deliberately modest. Prioritise the extreme tail; interpret with routing, currency, duration and relationships; validate with human review and status chips. "
         "The data supports attention allocation, not automated fraud detection. The final line is the governance guardrail: the model guides investigation, it does not replace judgement.")

# =====================================================================
# D16 — LIMITS
# =====================================================================
s = new_slide()
header(s, "D16 · LIMITS",
       "What the dataset can — and cannot — establish",
       "Strong conclusions require clear boundaries on what the evidence supports.",
       title_size=30)
# can
card(s, 0.75, 2.38, 5.80, 3.05, fill=PALE, line=None, radius=0.06)
add_text(s, "✓", 1.00, 2.52, 0.5, 0.50, 22, bold=True, color=TEAL)
add_text(s, "CAN ESTABLISH", 1.45, 2.60, 4.6, 0.28, 11.0, bold=True, color=TEAL)
can_items = ["Patterns within the synthetic dataset", "Associations between payment features",
             "Reproducible statistical relationships", "Evidence-based rule reconstruction"]
for j, t in enumerate(can_items):
    add_text(s, "—  " + t, 1.00, 3.10 + j * 0.48, 5.2, 0.32, 10.2, color=INK)
# cannot
card(s, 6.78, 2.38, 5.80, 3.05, fill=RGBColor(0xFF, 0xF2, 0xEE), line=None, radius=0.06)
add_text(s, "×", 7.03, 2.52, 0.5, 0.50, 22, bold=True, color=CORAL)
add_text(s, "CANNOT ESTABLISH", 7.48, 2.60, 4.6, 0.28, 11.0, bold=True, color=CORAL)
cannot_items = ["Actual behaviour of the real SWIFT network", "Causation between payment features",
                "Real-world fraud-detection performance", "Whether reconstructed rules generalise"]
for j, t in enumerate(cannot_items):
    add_text(s, "—  " + t, 7.03, 3.10 + j * 0.48, 5.2, 0.32, 10.2, color=INK)
# pending strip
add_rect(s, 0.75, 5.65, 11.83, 0.95, fill=RGBColor(0xFF, 0xF6, 0xE0), line=None, radius=0.08)
add_text(s, "PENDING — do not promote", 0.98, 5.78, 3.0, 0.24, 8.8, bold=True, color=CORAL)
add_text(s, "N08–N10 and the 494-pair Romance definition remain REPORTED — artifact pending. The 321,148 gapped-record claim is workbook-only until R4/R19 verification.",
         0.98, 6.04, 11.3, 0.40, 9.2, color=INK, line_spacing=1.10)
footer(s, "D16", "VALIDATION_REPORT_N01_N07.md; README §4/§6; followup_2026-11-18/README.md", "LIMITS — N08–N10 pending")
notes(s, "The deck is explicit about boundaries. We can establish patterns, associations and reproducible relationships within the synthetic data, and we can reconstruct rules that close. "
         "We cannot establish real SWIFT behaviour, causation, real-world fraud-detection performance or generalisation. N08 to N10 and the 494-pair Romance definition remain reported but pending. "
         "The 321,148 gapped-record claim is workbook-only until R4/R19 verification.")

# =====================================================================
# D17 — REFERENCES 1/2
# =====================================================================
s = new_slide()
header(s, "D17 · REFERENCES 1/2",
       "Fraud, consumer protection and operational risk",
       "Real-world sources anchor mechanisms; they are never blended with synthetic dataset numbers.",
       title_size=28)
refs = [
    ("SRC-01", "FBI IC3 — Business Email Compromise (BEC)",
     "Internet Crime Complaint Center · n.d.",
     "ic3.gov/CrimeInfo/BEC",
     "Mechanism for CEO scam; recall/reversal response.", "VERIFIED"),
    ("SRC-03", "FBI IC3 PSA I-091919-PSA",
     "Perpetrators Use Various Methods… · 19 Sep 2019",
     "ic3.gov/PSA/2019/PSA190919",
     "Elder financial exploitation; romance-scam mechanism.", "VERIFIED"),
    ("SRC-05", "FTC Data Spotlight — romance scam payment patterns",
     "Emma Fletcher · 9 Feb 2023",
     "ftc.gov/…/romance-scammers-favorite-lies-exposed",
     "Real-world medians: $4,400 overall; $700 gift cards.", "VERIFIED"),
    ("SRC-07", "BCBS — Principles for operational resilience",
     "Basel Committee · 31 Mar 2021",
     "bis.org/bcbs/publ/d516.htm",
     "Operational-risk frame for fat-finger exposure.", "VERIFIED"),
]
for i, (tag, title, meta, url, rel, chip) in enumerate(refs):
    row, col = divmod(i, 2)
    x = 0.75 + col * 6.02
    y = 2.30 + row * 2.05
    card(s, x, y, 5.80, 1.88, fill=PALE, line=None, radius=0.06)
    add_text(s, tag, x + 0.20, y + 0.16, 0.9, 0.24, 8.8, bold=True, color=CORAL)
    add_text(s, title, x + 0.20, y + 0.44, 4.65, 0.50, 10.6, bold=True, color=BLUE, line_spacing=1.02)
    add_badge(s, chip, x + 4.95, y + 0.16, 0.68, 0.24, size=6.4)
    add_text(s, meta, x + 0.20, y + 0.98, 5.2, 0.22, 7.6, color=MUTED)
    add_text(s, url, x + 0.20, y + 1.20, 5.2, 0.22, 7.2, color=FAINT)
    add_text(s, rel, x + 0.20, y + 1.45, 5.3, 0.28, 8.0, color=INK, italic=True)
add_text(s, "No unverified candidates are cited. Source register: 05_business_insights/03_REAL_WORLD_RESEARCH.md.",
         0.75, 6.48, 11.83, 0.24, 8.4, color=MUTED)
footer(s, "D17", "05_business_insights/03_REAL_WORLD_RESEARCH.md (SRC-01/03/05/07)", "REFERENCES — VERIFIED")
notes(s, "These four sources anchor the real-world mechanisms: BEC for CEO scam, the IC3 elder-fraud PSA for romance, the FTC payment-method medians for romance amounts, and BCBS operational resilience for fat-finger exposure. "
         "All four were verified directly in the source register. They are used only to anchor mechanisms, never to supply dataset numbers. "
         "The FTC $109 versus $700 comparison is a real-world contrast, not a dataset statistic.")

# =====================================================================
# D18 — REFERENCES 2/2
# =====================================================================
s = new_slide()
header(s, "D18 · REFERENCES 2/2",
       "Cross-border payments, correspondent banking and transparency",
       "Every cited item is verified; unverified candidates are excluded.",
       title_size=28)
refs = [
    ("SRC-08", "CPMI Brief 13 — Enhancing cross-border payments step by step",
     "Lammer, Leppanen, Semorile · 27 May 2026",
     "bis.org/…/cpmi-brief-13-enhancing-cross-border-payments…",
     "Speed and transparency as G20 priorities.", "VERIFIED"),
    ("SRC-09", "CPMI Brief 12 — Tap a card, pay by phone…",
     "Aksonthung, Kosse, Mustafi · 27 Apr 2026",
     "bis.org/publications/202604-commentary-red-book",
     "Calendar patterns are industry-normal — context only.", "URL VERIFIED"),
    ("SRC-10", "FATF — Guidance on Correspondent Banking Services",
     "FATF · 2016 (date unverified)",
     "fatf-gafi.org/…/Correspondent-banking-services.html",
     "Relationships are the unit of risk management; de-risking warning.", "VERIFIED (Wayback)"),
    ("SRC-11", "SWIFT — Swift GPI",
     "SWIFT · captured 4 Nov 2024",
     "swift.com/our-solutions/swift-gpi",
     "Full payment transparency; stop-and-recall.", "VERIFIED (Wayback)"),
]
for i, (tag, title, meta, url, rel, chip) in enumerate(refs):
    row, col = divmod(i, 2)
    x = 0.75 + col * 6.02
    y = 2.30 + row * 2.05
    card(s, x, y, 5.80, 1.88, fill=PALE, line=None, radius=0.06)
    add_text(s, tag, x + 0.20, y + 0.16, 0.9, 0.24, 8.8, bold=True, color=CORAL)
    add_text(s, title, x + 0.20, y + 0.44, 4.55, 0.50, 10.4, bold=True, color=BLUE, line_spacing=1.02)
    add_badge(s, chip, x + 4.55, y + 0.16, 1.10, 0.24, size=6.2)
    add_text(s, meta, x + 0.20, y + 0.98, 5.2, 0.22, 7.6, color=MUTED)
    add_text(s, url, x + 0.20, y + 1.20, 5.2, 0.22, 7.2, color=FAINT)
    add_text(s, rel, x + 0.20, y + 1.45, 5.3, 0.28, 8.0, color=INK, italic=True)
add_text(s, "SRC-09 is context only: the item was not opened, so no figures are quoted. SRC-10 and SRC-11 were verified via Wayback captures.",
         0.75, 6.48, 11.83, 0.24, 8.2, color=MUTED)
footer(s, "D18", "05_business_insights/03_REAL_WORLD_RESEARCH.md (SRC-08/09/10/11)", "REFERENCES — VERIFIED")
notes(s, "These sources anchor the cross-border and transparency context. CPMI Brief 13 makes speed and transparency a G20 priority. "
         "FATF is the key source for correspondent relationships as the unit of risk management, and its de-risking warning supports a relationship-level view rather than cutting nodes. "
         "SWIFT GPI shows full payment transparency and stop-and-recall as the industry direction. SRC-09 is context only and is labelled as such.")

# =====================================================================
# D19 — CLOSE
# =====================================================================
s = new_slide(BLUE)
add_text(s, "D19 · CLOSE", 0.75, 0.42, 4.0, 0.25, 9.0, bold=True, color=PALE)
add_text(s, "A defensible rule chain\ncreates a more useful\nrisk lens",
         0.78, 1.18, 9.2, 2.4, 40, bold=True, color=WHITE, line_spacing=0.94)
add_text(s, "We can prove how we know — and we are precise about what we cannot claim.",
         0.78, 3.55, 9.0, 0.45, 15.0, color=PALE)
actions = [
    ("01", "Monitor pairs, not nodes.", "Reuse is the norm; no single institution dominates."),
    ("02", "Separate the lanes.", "Extreme-value review prioritises; behavioural context interprets."),
    ("03", "Keep the chip.", "Every number carries its evidence status."),
]
for i, (num, title, body) in enumerate(actions):
    x = 0.78 + i * 4.02
    card(s, x, 4.55, 3.75, 1.30, fill=BLUE_MID, line=None, radius=0.08)
    add_text(s, num, x + 0.18, 4.68, 0.5, 0.24, 8.8, bold=True, color=AMBER)
    add_text(s, title, x + 0.18, 4.94, 3.2, 0.26, 11.0, bold=True, color=WHITE)
    add_text(s, body, x + 0.18, 5.26, 3.2, 0.42, 8.4, color=PALE, line_spacing=1.10)
add_line(s, 0.78, 6.30, 6.0, 6.30, color=BLUE_MID, width=1.2)
add_text(s, "TEAM Σ ISOMORPHX · UMDAC DATATHON 2026", 0.78, 6.45, 7.0, 0.26, 9.8, bold=True, color=WHITE)
add_text(s, "Questions?", 10.6, 6.42, 1.9, 0.30, 12.0, bold=True, color=PALE, align=PP_ALIGN.RIGHT)
footer(s, "D19", "all of the above · page-level sources and chips", "CLOSING — EVIDENCE-LINKED", dark=True)
notes(s, "Close on the rule chain, not on a new finding. The three actions are: monitor relationships rather than nodes, separate extreme-value review from behavioural interpretation, and keep the evidence status on every number. "
         "The final line is the thesis: we can prove how we know, and we are precise about what we cannot claim. Invite questions on method, numbers or caveats.")

prs.core_properties.title = "UMDAC Datathon 2026 — Team Σ IsoMorphX"
prs.core_properties.author = "Team Σ IsoMorphX"
prs.core_properties.subject = "Reconstructing the rules behind 10 million cross-border payments"
prs.core_properties.comments = "19-page deck D01-D19. Synthetic dataset; see page-level source lines and status chips."
OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(f"wrote {OUT} ({len(prs.slides)} slides)")
