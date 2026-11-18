# -*- coding: utf-8 -*-
"""Build the UMDAC Datathon 2026 Business Analysis dossier (Word, Times New Roman).

REVISED BUILD for the UMDAC Datathon 2026 audit package.
Source of truth: the original report.py (untouched). This copy applies the
Phase-1 audit corrections I-1..I-12, R11 closure, H13 confirmation and
EXTRA-1/EXTRA-2, itemized in the package CHANGELOG.md. All revised numbers
were independently re-computed on the full 10M-row DuckDB table (audit/sql
package; audit/evidence CSVs). The original DOCX is never overwritten:
output goes to UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx."""
import os
import pandas as pd
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
CH = os.path.join(r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package", "charts")
OUT = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package\UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx"

NAVY = RGBColor(0x1F, 0x4E, 0x79)
GRAY = RGBColor(0x59, 0x59, 0x59)
RED = RGBColor(0xB7, 0x1C, 0x1C)
TNR = "Times New Roman"

doc = Document()

# ---------------------------------------------------------------- styles
def set_style_font(style_name, size=None, bold=None, color=None):
    st = doc.styles[style_name]
    st.font.name = TNR
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), TNR)
    if size is not None:
        st.font.size = Pt(size)
    if bold is not None:
        st.font.bold = bold
    if color is not None:
        st.font.color.rgb = color

set_style_font("Normal", size=10.5)
doc.styles["Normal"].paragraph_format.space_after = Pt(6)
doc.styles["Normal"].paragraph_format.line_spacing = 1.15
set_style_font("Title", size=26, bold=True, color=NAVY)
set_style_font("Heading 1", size=15, bold=True, color=NAVY)
set_style_font("Heading 2", size=12.5, bold=True, color=NAVY)
set_style_font("Heading 3", size=11, bold=True, color=GRAY)

for section in doc.sections:
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# footer with page number
footer_p = doc.sections[0].footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = footer_p.add_run("UMDAC Datathon 2026 - SWIFT Rule Reconstruction Dossier   |   Page ")
r.font.name = TNR; r.font.size = Pt(8); r.font.color.rgb = GRAY
fld_b = OxmlElement("w:fldChar"); fld_b.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
fld_e = OxmlElement("w:fldChar"); fld_e.set(qn("w:fldCharType"), "end")
r._r.append(fld_b); r._r.append(instr); r._r.append(fld_e)

props = doc.core_properties
props.title = "UMDAC Datathon 2026 - SWIFT Rule Reconstruction Dossier"
props.author = "Business Analysis workstream"

fig_n = [0]
tab_n = [0]

# ---------------------------------------------------------------- helpers
def para(text="", bold=False, italic=False, size=10.5, color=None, align=None,
         space_after=6, style=None):
    p = doc.add_paragraph(style=style)
    run = p.add_run(text)
    run.bold = bold; run.italic = italic
    run.font.size = Pt(size); run.font.name = TNR
    if color is not None:
        run.font.color.rgb = color
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p

def bullet(text, bold_prefix=None, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    if bold_prefix:
        r1 = p.add_run(bold_prefix)
        r1.bold = True; r1.font.size = Pt(size); r1.font.name = TNR
    r2 = p.add_run(text)
    r2.font.size = Pt(size); r2.font.name = TNR
    p.paragraph_format.space_after = Pt(3)
    return p

def figure(fname, caption, width=6.1):
    fig_n[0] += 1
    path = os.path.join(CH, fname)
    doc.add_picture(path, width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = para(f"Figure {fig_n[0]}. {caption}", italic=True, size=9, color=GRAY,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    return p

def rule(rid, status, when, then, magnitude, scope, evidence):
    p = doc.add_paragraph()
    r = p.add_run(f"Rule {rid}  ({status})")
    r.bold = True; r.font.size = Pt(11); r.font.name = TNR; r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(8)
    for label, text in (("WHEN", when), ("THEN", then), ("Magnitude", magnitude),
                        ("Scope", scope), ("Evidence", evidence)):
        q = doc.add_paragraph()
        q.paragraph_format.left_indent = Inches(0.25)
        q.paragraph_format.space_after = Pt(2)
        rl = q.add_run(f"{label}:  ")
        rl.bold = True; rl.font.size = Pt(10); rl.font.name = TNR
        rt = q.add_run(text)
        rt.font.size = Pt(10); rt.font.name = TNR

def df_table(df, headers=None, fontsize=8.5, max_rows=None, col_widths=None, align_first_left=True):
    tab_n[0] += 1
    d = df if max_rows is None else df.head(max_rows)
    cols = list(d.columns) if headers is None else headers
    t = doc.add_table(rows=len(d) + 1, cols=len(cols))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(cols):
        cell = t.rows[0].cells[j]
        cell.text = ""
        run = cell.paragraphs[0].add_run(str(h))
        run.bold = True; run.font.size = Pt(fontsize); run.font.name = TNR
        for pp in cell.paragraphs:
            pp.paragraph_format.space_after = Pt(1)
    for i in range(len(d)):
        for j in range(len(cols)):
            v = d.iloc[i, j]
            cell = t.rows[i + 1].cells[j]
            cell.text = ""
            run = cell.paragraphs[0].add_run("" if pd.isna(v) else str(v))
            run.font.size = Pt(fontsize); run.font.name = TNR
            for pp in cell.paragraphs:
                pp.paragraph_format.space_after = Pt(1)
    if col_widths:
        for j, w in enumerate(col_widths):
            for row in t.rows:
                row.cells[j].width = Inches(w)
    para(f"Table {tab_n[0]}.", italic=True, size=8, color=GRAY, space_after=2)
    return t

# ================================================================ COVER
para("", space_after=60)
para("Reconstructing the Business Rules Behind", bold=True, size=22, color=NAVY,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
para("10,000,000 Cross-Border Payments", bold=True, size=22, color=NAVY,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
para("UMDAC Datathon 2026  -  SWIFT Fictitious Payment Dataset", size=14, color=GRAY,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para("Business Analysis Dossier: Hypotheses, Evidence, and the Rule Book", size=12,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)
para("Prepared by the Business Analysis workstream", size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("with the Data Engineering (R / data.table) and Data Analysis workstreams", size=11,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("15 November 2026", size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)
para("Full-population analysis of the official 4.61 GB dataset (no sampling, no external data).",
     italic=True, size=10, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_page_break()

# ================================================================ TOC
doc.add_heading("Contents", level=1)
toc_items = [
    ("1.", "Executive summary"),
    ("2.", "Methodology, data integrity and compliance"),
    ("3.", "Data audit summary"),
    ("4.", "The Rule Book"),
    ("4.1", "Structural identities (R1-R10)"),
    ("4.2", "Flagship rule: the home-currency FX rule (R11)"),
    ("4.3", "Route continuity and hidden hops (R2-R4)"),
    ("4.4", "Classification beyond Direct: Covered vs Indirect (R12)"),
    ("4.5", "Duration model (R13)"),
    ("4.6", "Amount scale anchored by party types (R14)"),
    ("4.7", "Temporal rules (R15-R18)"),
    ("4.8", "The 5% endpoint substitution (R19, partial)"),
    ("5.", "Anomaly Rule Book (A1-A6)"),
    ("6.", "Rejected hypotheses (RH1-RH4)"),
    ("7.", "Hypothesis log"),
    ("8.", "Deliverables and file inventory"),
    ("9.", "Limitations and next steps"),
    ("Appendix A", "Key evidence tables"),
]
for num, title in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(f"{num:<10}")
    r1.font.name = TNR; r1.font.size = Pt(10.5); r1.bold = True
    r2 = p.add_run(title)
    r2.font.name = TNR; r2.font.size = Pt(10.5)
doc.add_page_break()

# ================================================================ 1 EXECUTIVE SUMMARY
doc.add_heading("1.  Executive summary", level=1)
para("This dossier reverse-engineers the generative business rules of the UMDAC Datathon 2026 "
     "SWIFT dataset: 10,000,000 synthetic cross-border payments spanning 30 April - 31 July 2023 "
     "(UTC), 21 columns, 155 currencies, 228 bank-country codes. Every statement below is backed "
     "by a full-population query - no sampling - and by exported, re-checkable CSV evidence.")
bullet("17 business rules are stated in WHEN / THEN / Magnitude / Scope form; 10 are hard "
       "identities with zero exceptions on all 10M rows; 1 is an exact closed-form rule "
       "(the FX rule); the rest are quantified probabilistic or additive models.", bold_prefix="17 rules. ")
bullet("CURRENCY_CONVERSION_COUNT equals the number of adjacent bank pairs in BIC8_PATH whose "
       "home currencies differ. Home currency per country is derived from the data itself (mode "
       "of Direct-transaction currency per country). Exact on all 9,232,796 visible-path "
       "transactions - 0 exceptions, 100.0% match rate (the single 1-vs-1 NR home-currency "
       "tie is resolved alphabetically; Sec. 4.2).", bold_prefix="Flagship FX rule. ")
bullet("Direct <=> 2 participants; QFLAG=N <=> path contains '...'; visible path segments = "
       "participants; BIC8 format; positivity of amount/duration; party types in {B,C} - each "
       "holds with zero exceptions.", bold_prefix="Hard identities. ")
bullet("Among non-Direct payments, Covered is a constant 11.31% across participant counts and "
       "continuity - the label is assigned probabilistically; the share is not flat in conversion "
       "level (15.80% at conv=0, 10.60% at conv=1, 11.38% at conv=2, 11.15% at conv>=3), and the "
       "duration fingerprint is +200 s at 3 participants (cover = two messages: MT103 + MT202 COV).",
       bold_prefix="Covered vs Indirect. ")
bullet("6 labelled anomaly types (incl. CUSTOMER_RECALL, undocumented in the case study) each "
       "follow a readable generative rule - victim-multiplicity for ROMANCE, single-shot "
       "executive impersonation for CEO, twin-payment bursts for DUPLICATE, a bimodal "
       "over-typing distribution for FAT_FINGER.", bold_prefix="Anomaly rule book. ")
bullet("the beneficiary-account-country mismatch of ACCOUNT_REPLACEMENT, the "
       "'recall = fast' hypothesis, and the 'duplicates = identical rows' hypothesis are all "
       "formally rejected with full-population evidence (Section 6).", bold_prefix="4 rejected hypotheses: ")
bullet("ROMANCE mule accounts also receive CEO_SCAM and ACCOUNT_REPLACEMENT_SCAM payments - "
       "the generator reuses one shared pool of fraud accounts across scam types.",
       bold_prefix="Shared fraud infrastructure. ")
para("Compliance: the official dataset file was never modified (SHA-256 recorded in Section 2); "
     "all analysis runs on a derived read-only copy; no external data source was used - the home-"
     "currency map is derived from the dataset itself.", italic=True)

# ================================================================ 2 METHODOLOGY
doc.add_heading("2.  Methodology, data integrity and compliance", level=1)

doc.add_heading("2.1  Pipeline and tools", level=2)
para("The official 4.61 GB CSV was ingested once into a local DuckDB database (a derived, "
     "read-only analytical copy - conceptually identical to the Data Engineering team's "
     "clean_data.rds). All population-level statistics in this dossier are SQL queries against "
     "that copy; the rebuild takes ~28 seconds and every result CSV in the analysis pack can be "
     "regenerated from it. Analysis tooling: Python 3.12 (DuckDB 2.0, pandas 3.1, matplotlib for "
     "figures); the Data Engineering pipeline (R / data.table, fread multi-thread load) is "
     "documented separately by that workstream and was used for cross-validation.")

doc.add_heading("2.2  Compliance statement", level=2)
bullet("The official file swift_umdac_datathon_2026_fictitious_payment_data.csv was read but never "
       "modified. Integrity fingerprint recorded at analysis time:")
p = para("SHA-256: 86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363",
         size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, color=GRAY)
bullet("All 'fixes' during the work were corrections to our own analysis scripts (DuckDB function "
       "names, lambda syntax, missing library) - the data itself was never altered, filtered or "
       "edited. Only derived copies were created, which is standard preprocessing.")
bullet("No external data was used anywhere in this dossier. In particular, the per-country home "
       "currency used by the FX rule is derived from the dataset itself (Section 4.2), not from "
       "any currency reference table.")
bullet("Synthetic-data disclaimer acknowledged: all findings describe the data-generating rules, "
       "not real-world payment behaviour.")

doc.add_heading("2.3  Data-integrity notes (two traps)", level=2)
bullet("Row 1 of the CSV is both the disclaimer row AND a genuine transaction (Direct, USD 500, "
       "epoch 1685363344). Dropping it loses one payment; the DISCLAIMER column otherwise carries "
       "the same boilerplate text in every row.")
bullet("Empty ANOMALY_TYPE fields parse as NULL, not as the empty string. All unlabeled counts in "
       "this dossier use IS NULL predicates (9,992,994 unlabeled rows). Mixing '' comparisons "
       "silently returns zero rows in DuckDB; the same distinction matters for is.na() vs \"\" in R.")

doc.add_heading("2.4  Reproducibility and cross-team validation", level=2)
para("The Data Engineering team's published aggregates were recomputed on the DuckDB copy and "
     "match exactly: Direct count 6,323,280; path-length = participants in 92.33% of rows; "
     "first/last BIC8 match rates 95.02% / 95.01%; QFLAG=N count 767,204; anomaly counts for all "
     "six labels. Every exported CSV in the analysis pack carries counts, row percentages and "
     "(where applicable) exception counts so teammates can re-derive each rule independently.")

# ================================================================ 3 DATA AUDIT
doc.add_heading("3.  Data audit summary", level=1)
audit_rows = pd.DataFrame([
    ["Rows", "10,000,000", "Full population; row 1 doubles as the disclaimer row"],
    ["Columns", "21", "20 feature columns + DISCLAIMER boilerplate"],
    ["Time window", "2023-04-30 11:22:26 - 2023-07-31 09:56:01 (UTC)", "93 distinct calendar days; April contributes only its final day (2023-04-30)"],
    ["Monthly volume", "Apr 6,161 / May 3,044,400 / Jun 4,050,160 / Jul 2,899,279", "June peak survives calendar normalization (Sec. 4.7)"],
    ["Transaction types", "Direct 6,323,280 (63.2%) / Indirect 3,260,758 (32.6%) / Covered 415,962 (4.2%)", "Direct <=> 2 participants (zero exceptions)"],
    ["Continuity flag", "Y 9,232,796 (92.3%) / N 767,204 (7.7%)", "QFLAG=N <=> path contains '...' (zero exceptions)"],
    ["Conversions", "0 - 17", "Exact rule in Sec. 4.2"],
    ["Participants", "2 - 22", "Direct fixed at 2; Indirect up to 22, Covered up to 15"],
    ["Party types", "Ordering: B 7,874,637 / C 2,125,363; Beneficiary: C 7,118,450 / B 2,881,550", "Only values B and C exist"],
    ["BIC8 universe", "8,392 ordering / 8,266 beneficiary BICs; 228 country codes", "Format regex: zero failures in 20M checks"],
    ["Currencies", "155 distinct CURRENCY_CODE values", "EUR 32%, USD 17%, GBP 8.7%, CHF 8.0% of volume"],
    ["Anomalies", "7,006 labeled rows (0.070%) in 6 types", "Plus undocumented CUSTOMER_RECALL n=317"],
], columns=["Dimension", "Value", "Note"])
df_table(audit_rows, fontsize=8.5, col_widths=[1.35, 2.6, 2.55])

# ================================================================ 4 RULE BOOK
doc.add_heading("4.  The Rule Book", level=1)
para("Each rule is stated in the same four-part form - WHEN (condition), THEN (effect), "
     "Magnitude (size/strength), Scope (rows it applies to) - followed by the Evidence line "
     "pointing at the exported CSV(s). Status is CONFIRMED (holds on the full population with "
     "zero exceptions), EXACT (closed-form, reproduced perfectly), PARTIAL (quantified but not "
     "fully closed) or REJECTED.")

doc.add_heading("4.1  Structural identities (R1-R10)", level=2)
hard = pd.DataFrame([
    ["R1", "TRANSACTION_TYPE_CODE = 'Direct'", "PARTICIPANT_COUNT = 2", "6,323,280 = 6,323,280 rows", "All 10M", "0 exceptions; biconditional"],
    ["R2", "CONTINUITY_QFLAG = 'N'", "BIC8_PATH contains '...'", "767,204 = 767,204 rows", "All 10M", "0 exceptions; biconditional"],
    ["R3", "QFLAG = 'Y' (visible path)", "visible path segments = PARTICIPANT_COUNT", "9,232,796 / 9,232,796 rows", "All QFLAG=Y", "0 exceptions"],
    ["R4", "QFLAG = 'N' (gapped path)", "path segments > PARTICIPANT_COUNT", "+1 hidden hop: 92.2% (708,037); up to +6", "All QFLAG=N", "0 exceptions to strict inequality"],
    ["R5", "any ORDERING_BIC8 / BENEFICIARY_BIC8", "matches ^[0-9]{4}[A-Z]{2}[A-Z0-9]{2}$; chars 5-6 = bank country", "228 countries covered", "All 10M (20M checks)", "0 failures"],
    ["R6", "any transaction", "USD_AMOUNT > 0", "range 0.01 - 15.66e9", "All 10M", "0 exceptions"],
    ["R7", "any transaction", "TOTAL_DURATION > 0", "range 2 - 21,649 s", "All 10M", "0 exceptions"],
    ["R8", "any transaction", "PARTICIPANT_COUNT >= 2", "min = 2", "All 10M", "0 exceptions"],
    ["R9", "any transaction", "CURRENCY_CONVERSION_COUNT >= 0", "min = 0", "All 10M", "0 exceptions"],
    ["R10", "any transaction", "ORDERING_TYPE, BENEFICIARY_TYPE in {B, C}", "4 combinations only", "All 10M", "0 exceptions"],
], columns=["ID", "WHEN", "THEN", "Magnitude", "Scope", "Exceptions"])
df_table(hard, fontsize=8, col_widths=[0.4, 1.55, 1.75, 1.35, 0.8, 0.65])

doc.add_heading("4.2  Flagship rule: the home-currency FX rule (R11)", level=2)
rule("R11", "EXACT - closed form, 0 exceptions",
     "a visible (QFLAG = 'Y') path contains adjacent banks A, B whose home currencies differ",
     "that adjacent pair contributes exactly one unit to CURRENCY_CONVERSION_COUNT",
     "100.0% exact match on all 9,232,796 visible-path transactions; zero exceptions",
     "All QFLAG = Y rows; extended to hidden hops as a bounded residual model (Sec. 4.3)",
     "fig01 confusion matrix is purely diagonal; eda3/F1_fx_confusion.csv; map in "
     "eda3/F2_home_currency_full.csv; independently re-verified in the audit pack "
     "(audit/sql/02_fx_rule_r11.sql)")
para("Derivation of the home-currency map (compliance-relevant): for each of the 228 bank-country "
     "codes, the home currency is the modal CURRENCY_CODE of Direct transactions whose ordering "
     "bank sits in that country (Direct = domestic leg between two banks in one country chain). "
     "The map is therefore derived from the dataset itself - no external reference data is used. "
     "Examples: US>USD, CH>CHF, GB>GBP, FR/DE/IT/BE/LU/NL>EUR, SG>SGD, CN>CNY, JP>JPY, "
     "AU>AUD, CA>CAD; the full 228-row map is exported as F2.")
para("Tie and edge-case disclosure (audit): the mode for NR (Nauru) is a genuine 1-vs-1 tie - "
     "the only two Direct ordering rows in NR bill AUD (NR>DE) and EUR (NR>US). This dossier "
     "resolves the tie alphabetically (AUD) everywhere; under the as-exported EUR map exactly 3 "
     "visible-path rows (0.0000325%) would mismatch, and they are exported in the audit pack "
     "(R11_fx_rule_exceptions.csv). Two further map notes: country code 'NA' (Namibia) maps to "
     "NAD (n=2,677) - tools that parse the string 'NA' as a null silently drop it from the map "
     "(an analysis-hygiene hazard, not a data defect); and only ER (Eritrea) has no Direct "
     "ordering rows at all, so its home currency is unknown and the '?'-sentinel convention "
     "(unknown-vs-known = one conversion) keeps the rule exact. The third-currency count of "
     "13,713 rows (below) is identical under both NR conventions.")
para("Two corollaries explain the teammate's earlier observations in one stroke:")
bullet("conv <= participants - 1 with zero violations (a path of n banks has n-1 adjacent hops) - "
       "68.90% of non-Direct payments sit exactly at equality (2,533,395 of 3,676,720; 78.65% "
       "across all 10M rows).")
bullet("Direct payments have conv in {0, 1}: 0 iff the two endpoint banks share a home currency "
       "(including all eurozone corridors such as FR>DE, BE>DE - the country changes but the "
       "currency does not); 1 iff they differ.")
para("The payment currency itself is NOT part of the conversion rule: 13,713 Direct conv=0 rows "
     "invoiced in a currency that matches neither endpoint's home currency (trade-currency "
     "invoicing, e.g. USD between eurozone banks). CURRENCY_CONVERSION_COUNT counts hops, not "
     "invoicing choices.")
figure("fig01_fx_confusion_heatmap.png",
       "Observed vs predicted conversion counts for all visible-path transactions. A purely "
       "diagonal matrix: the rule reproduces the column exactly, with zero off-diagonal rows.")

doc.add_heading("4.3  Route continuity and hidden hops (R2-R4)", level=2)
rule("R2", "CONFIRMED",
     "the BIC8_PATH string contains the segment '...'",
     "CONTINUITY_QFLAG = 'N'; conversely QFLAG='N' occurs only with '...' present",
     "767,204 rows both directions (7.7% of all payments)", "All 10M rows",
     "Zero exceptions; eda1 path_segments.csv")
rule("R4", "CONFIRMED",
     "QFLAG = 'N' (the path hides one or more hops behind '...')",
     "path segments exceed PARTICIPANT_COUNT by the number of hidden hops",
     "92.2% hide exactly one hop (708,037 rows); 2 hops 54,648; max 6 hidden hops",
     "All 767,204 gapped rows",
     "eda1 qflagN_seg.csv; fig12")
para("Hidden hops behave like visible ones for FX: applying the same home-currency rule to the "
     "visible segments alone and forming the residual r = observed - predicted conversions, r is "
     "always between 0 and the number of hidden hops (zero violations of either bound across all "
     "767,204 gapped rows; mean 0.8741, median 1, max 4). 321,148 gapped rows show no visible "
     "adjacent pair at all (every hop hidden), so their residual equals the full observed count. "
     "Structurally, the number of '...' markers equals the number of hidden hops on every gapped "
     "row (zero exceptions) - each hidden hop leaves its own marker and carries its share of "
     "currency changes. The '...' therefore masks intermediate banks that follow the same "
     "routing/FX physics as visible ones.")
figure("fig12_hidden_hops.png",
       "Distribution of hidden hops (path segments minus participants) among the 767,204 "
       "gapped-path transactions: one hidden hop dominates.")

doc.add_heading("4.4  Classification beyond Direct: Covered vs Indirect (R12)", level=2)
rule("R12", "PARTIAL - probabilistic assignment + duration fingerprint",
     "PARTICIPANT_COUNT >= 3 (i.e., any non-Direct payment)",
     "TRANSACTION_TYPE_CODE is 'Covered' with probability 11.31%, else 'Indirect'",
     "Covered share 11.31% overall; 11.29-11.43% across participant counts 3-8; "
     "11.31% vs 11.34% by QFLAG; 15.80 / 10.60 / 11.38 / 11.15% by conversion level (0/1/2/>=3)",
     "All 3,676,720 non-Direct rows",
     "eda3/A3_covered_share_by_parts.csv; eda2 04/05/06; fig04")
para("No structural variable tested (hidden hops, continuity, party types) moves the Covered "
     "share materially away from 11.31%, and it is flat across participant counts and QFLAG - "
     "but it is not flat across conversion levels (15.80% at conv=0, a 94,661-row stratum, vs "
     "10.60% at conv=1), so the assignment is probabilistic with a conversion-level tilt. The "
     "label also leaves a timing fingerprint: at 3 participants Covered medians run ~200 s above "
     "Indirect (conv 0: 362 vs 134 s; conv 1: 298 vs 96 s; conv 2: 279 vs 83 s). Economically, a "
     "cover payment is two messages (customer payment MT103 plus bank cover MT202 COV), "
     "consistent with a fixed extra processing cost at small hop counts; from participants >= 5 "
     "the per-type median gap flips sign (-4 s at 5, -118 s at 8), so at larger hop counts the "
     "fingerprint disappears into baseline processing time.")
figure("fig04_covered_share_flat.png",
       "The Covered share among non-Direct payments is flat at 11.31% across participant counts "
       "and QFLAG (but not across conversion levels: 15.8% at conv=0 vs 10.6% at conv=1).")

doc.add_heading("4.5  Duration model (R13)", level=2)
rule("R13", "PARTIAL - two-variable ladder, closed form not yet recovered",
     "a payment involves more participant banks or more currency conversions",
     "TOTAL_DURATION rises monotonically",
     "medians: Direct 39 s; by participants (Indirect/Covered): 3>87-288 s, 5>587-591 s (pooled 590), "
     "8>1,130-1,248 s, 14>2,126-3,564 s (pooled 2,660); by conversions: 0>47 s, 2>181 s, 5>895 s, "
     "12>2,508.5 s (n=36); mean >> median (right-skewed); "
     "max 21,649 s (~6 h) at 21 participants / 15 conversions",
     "All 10M rows",
     "eda1 dur_grid.csv; eda2 12/13; fig02, fig03")
para("Duration is driven by the number of banks touched and the number of FX events; the type "
     "label matters only at small participant counts (+200 s at 3) and stops mattering beyond "
     "5 participants (Fig. 3). The two-variable surface "
     "(Fig. 2) is the single best predictor set we found; a closed-form generator formula "
     "(e.g. base + per-hop + per-conversion noise model) remains open and is listed in Section 9.")
figure("fig02_duration_heatmap.png",
       "Median duration across the participants x conversions grid (all 10M payments).")
figure("fig03_duration_by_type_parts.png",
       "Median duration by participant count for the three type labels: the curves stack by "
       "hop count; the type label matters only at small participant counts (+200 s at 3) and "
       "crosses over slightly from 5 participants (-4 s at 5, -118 s at 8).")

doc.add_heading("4.6  Amount scale anchored by party types (R14)", level=2)
rule("R14", "CONFIRMED - distributional rule",
     "the ordering/beneficiary party types (B = business, C = consumer) are fixed",
     "the amount scale is anchored by the party combination (unlabeled baselines, medians)",
     "B>B $22,883 (49x C>C); B>C $3,118; C>B $3,236; C>C $464 (all-row count shares 56.04 / "
     "15.15 / 6.11 / 22.71%); B-originated 78.7% of volume; "
     "C-received 71.2%",
     "All 9,992,994 unlabeled rows (labeled rows follow the same anchors)",
     "eda2 20_amount_baseline_by_party.csv; fig11")
para("Interpretation: businesses pay salaries and invoices (large, to businesses), consumers pay "
     "small personal amounts (peer-to-peer), and business-to-consumer flows sit in between - the "
     "classic payroll/billing structure of a synthetic economy. This is the cleanest economic "
     "story in the dataset and the natural first dashboard exhibit.")
figure("fig11_party_amount.png",
       "Median amounts by party combination (log scale) for unlabeled payments.")

doc.add_heading("4.7  Temporal rules (R15-R18)", level=2)
rule("R15", "CONFIRMED",
     "the dataset is generated over a fixed window",
     "all EPOCH_SECONDS fall between 2023-04-30 11:22:26 and 2023-07-31 09:56:01 UTC",
     "93 distinct calendar days; April contributes only 1 day (2023-04-30; 6,161 payments)", "All 10M rows",
     "min/max epoch; eda1 month.csv")
rule("R16", "CONFIRMED",
     "the day of week (UTC) is a weekend day",
     "volume drops sharply, with Saturday lower than Sunday",
     "Mon-Fri 1.70-1.83M window totals (13-14 occurrences each); Saturday 434,935; Sunday 683,541",
     "All 10M rows",
     "eda1 dow.csv; fig07")
para("Sunday > Saturday is the interesting tell: a single global weekend would put them equal. "
     "The generator's business-day calendar includes regions whose business week includes "
     "Sunday (or starts Sunday), matching real cross-border corridors in the Middle East and "
     "parts of Asia - a defensible economic reading for the dashboard.")
rule("R17", "PARTIAL - effect measured, mechanism open",
     "the calendar month changes (May, June, July 2023)",
     "volume level shifts materially and survives weekday/weekend normalization",
     "per-day averages: weekday 119.7k (May) / 165.5k (Jun) / 118.4k (Jul); Saturday 28.3 / 39.6 / 32.7k; "
     "Sunday 44.7 / 62.5 / 49.7k - June runs ~38-40% hotter on every day class",
     "All 10M rows",
     "eda3/E1_month_dow_counts.csv; fig09, fig10")
rule("R18", "CONFIRMED - descriptive",
     "the UTC hour changes",
     "volume follows a multi-timezone composite",
     "peaks 06-08, 12 and 15-17 UTC; trough 03-04 UTC; no single-country working day fits",
     "All 10M rows",
     "eda1 hour_utc.csv; fig08")
figure("fig07_dow_bars.png", "Volume by day of week (UTC): the Saturday trough and the Sunday hump.")
figure("fig08_hour_utc.png",
       "Volume by UTC hour: a multi-timezone composite with three peaks; no single-country "
       "working day explains the shape.")
figure("fig09_month_bars.png", "Raw monthly volumes; April holds only its final 1 day (2023-04-30).")
figure("fig10_month_normalized.png",
       "Per-day averages by month and day class: June is hotter on every comparable day, so the "
       "month effect is not a weekday-composition artifact.")

doc.add_heading("4.8  The 5% endpoint substitution (R19, partial)", level=2)
rule("R19", "PARTIAL - behaviour characterized, driver not found",
     "a payment is drawn (5% chance per endpoint)",
     "the first (resp. last) path entry is a bank other than ORDERING_BIC8 (resp. BENEFICIARY_BIC8)",
     "first-entry mismatch 498,399 (4.98%); last-entry mismatch 499,265 (4.99%); both 24,693 (0.25%) "
     "= independence; in 99.6% of mismatch rows the endpoint BIC does not appear in the path at "
     "all and 95% sit in a different country; rates are flat across type (63.2%), QFLAG (7.6%) "
     "and geography",
     "All 10M rows",
     "eda3/B1-B3; no conditioning variable separates match from mismatch rows")
para("Reading: the generator records the originator's declared bank and the payment route "
     "independently - in 5% of cases the route starts/ends at an access bank that is not the "
     "declared endpoint institution. ORDERING_BIC8 / BENEFICIARY_BIC8 remain the authoritative "
     "endpoints; BIC8_PATH is the executed chain. We flag this as a data-generating quirk with "
     "a clean operational analogue (originator routes via a different access point), and list "
     "it in the hypothesis log as partially resolved.")

# ================================================================ 5 ANOMALY RULE BOOK
doc.add_heading("5.  Anomaly Rule Book (A1-A6)", level=1)
para("7,006 rows (0.070%) carry one of six labels. Five appear in the case study; "
     "CUSTOMER_RECALL (317 rows) does not - it is an undocumented label discovered in the data "
     "(Section 5.5). Rates below are per 100k transactions in the party group, because raw "
     "counts mislead across groups of very different size.")
figure("fig05_anomaly_rate_per100k.png",
       "Labelled transactions per 100k by party group. ROMANCE originates only from consumer "
       "senders; CEO only from business senders; consumer-originated groups carry ~3x the "
       "overall anomaly rate.")

doc.add_heading("5.1  Per-type rules", level=2)
rule("A1  ROMANCE_SCAM (n = 2,476)", "CONFIRMED - closed loop",
     "a consumer victim account (ORDERING_TYPE = C, 100% of rows) transfers to a mule account",
     "the pair generates 2-8 scam payments, and every payment between that pair is labeled",
     "500 victim accounts x 2-8 payments; per-multiplicity buckets 61/95/64/71/74/66/69 pairs; median "
     "amount $109 vs $464 unlabeled C>C baseline; median duration 1,148 s; zero unlabeled "
     "payments between scam pairs (2,476 = 2,476 closed)",
     "All ROMANCE rows",
     "eda1 anomaly structure queries; C1/C2 tables")
rule("A2  CEO_SCAM (n = 945)", "CONFIRMED",
     "a business account (ORDERING_TYPE = B, 100% of rows) receives an 'executive instruction'",
     "the pair makes exactly ONE anomalous payment (single-shot impersonation, no follow-ups)",
     "945 unique pairs, all single-payment; median $20,602 = 6.6x the $3,118 B>C baseline "
     "(urgent, large transfers); 0 unlabeled twin payments under the stated key (pair + currency "
     "+ amount); 2 rows share a CEO pair once the amount is dropped from the key (loose key)",
     "All CEO rows",
     "eda1 CEO structure queries")
rule("A3  ACCOUNT_REPLACEMENT_SCAM (n = 649)", "CONFIRMED - single event",
     "a victim is socially engineered into re-routing a legitimate payment",
     "the pair occurs exactly once (649 unique pairs, all single-payment)",
     "median $3,977 ~= unlabeled baseline; duration 571 s vs 56 s baseline is the only elevated "
     "stat (see RH4); type and geography flat - the label is (almost) the only signal",
     "All ACCOUNT_REPLACEMENT rows",
     "eda1 structure + medians table")
rule("A4  FAT_FINGER_MISTAKE (n = 1,940)", "CONFIRMED - bimodal",
     "a payment is typed with a misplaced/extra digit",
     "the amount distribution is bimodal on the log scale",
     "57.6% >= $100k vs 9.7% of all rows; max $15.66B vs $1.395B genuine max; band lift-off: "
     "> $1.39B 96% labeled, $100M-1.39B 50.4%, $10M-100M 3.6%, $1M-10M 0.28%; plus a "
     "small-value tail (<$10: 0.078% vs 0.0050-0.0051% in the $100-$10k bands)",
     "All FAT_FINGER rows; bands from full data",
     "eda3/D1_fatfinger_threshold_bands.csv; fig06")
figure("fig06_fatfinger_log10.png",
       "FAT_FINGER vs everything else on the log10 amount scale: an over-typing mode at 10^6-10^10 "
       "and a separate small-amount tail.")
rule("A5  DUPLICATE_PAYMENT (n = 679)", "CONFIRMED - burst rule",
     "a payment is re-submitted (same ordering account, beneficiary account, currency and amount)",
     "the key re-occurs 2-5 times within minutes-to-hours and every same-key row is labeled",
     "185 duplicate events; inter-payment gaps 1 - 7,043 s, median 2,147 s (~36 min); zero "
     "unlabeled same-key twins; NOT identical rows (21-column duplicates: exactly 1 pair in 10M)",
     "All DUPLICATE rows",
     "eda1 duplicate queries; RH3")
rule("A6  CUSTOMER_RECALL (n = 317)", "CONFIRMED as a label; no behavioural signature",
     "a customer requests recall of a payment",
     "the row is labeled CUSTOMER_RECALL - but no tested field separates recalls from baseline",
     "all pairs single-payment; median duration 53 s vs 56 s baseline; median amount $3,164 ~= "
     "$3,663 baseline; no recall text in details; type/participant mix at baseline",
     "All CUSTOMER_RECALL rows",
     "eda1 recall queries; documented as an honest negative + documentation gap (5.5)")

doc.add_heading("5.2  Rate normalization table", level=2)
c2 = pd.read_csv(os.path.join(BASE, "eda3", "C2_anomaly_rate_per100k.csv"))
c2x = c2.copy()
c2x["group"] = c2x["ORDERING_TYPE"] + ">" + c2x["BENEFICIARY_TYPE"]
c2x = c2x[["group", "romance_per100k", "ceo_per100k", "acct_repl_per100k",
           "fatfinger_per100k", "duplicate_per100k", "recall_per100k", "all_anomaly_per100k"]]
c2x.columns = ["Group", "ROMANCE", "CEO", "ACCT_REPL", "FAT_FINGER", "DUPLICATE", "RECALL", "ALL"]
df_table(c2x, fontsize=8.5, col_widths=[0.7, 0.85, 0.8, 0.95, 1.0, 1.0, 0.85, 0.65])
para("All figures per 100k transactions within the party group. Consumer-originated groups "
     "(C>B 138.1, C>C 156.9) carry roughly three times the anomaly rate of business-originated "
     "groups (B>B 46.7, B>C 48.7), driven by ROMANCE's exclusive use of consumer victims.")

doc.add_heading("5.3  FAT_FINGER threshold bands", level=2)
d1 = pd.read_csv(os.path.join(BASE, "eda3", "D1_fatfinger_threshold_bands.csv"))
d1x = d1[["band", "n", "fatfinger_n", "pct_fatfinger", "pct_of_all_fatfinger"]]
d1x.columns = ["Amount band (USD)", "rows", "FAT_FINGER rows", "% of band labeled", "% of all FAT_FINGER"]
df_table(d1x, fontsize=8.5, col_widths=[1.7, 0.9, 1.2, 1.15, 1.15])

doc.add_heading("5.4  Shared fraud account infrastructure", level=2)
para("The same accounts recur across different scam labels - the generator reuses a common pool "
     "of fraud accounts:")
bullet("ROMANCE mule accounts also receive CEO_SCAM (199 payments) and "
       "ACCOUNT_REPLACEMENT_SCAM (137) payments.", bold_prefix="Mule reuse: ")
bullet("CEO beneficiary accounts additionally receive ROMANCE_SCAM (1,055) and "
       "ACCOUNT_REPLACEMENT_SCAM (367) payments.", bold_prefix="CEO reuse: ")
bullet("ACCOUNT_REPLACEMENT beneficiary accounts additionally receive ROMANCE (727) and "
       "CEO (441) payments.", bold_prefix="AR reuse: ")
para("Implication for the dashboard: monitoring should be account-centric, not scheme-centric - "
     "an account appearing in any scam scheme is a strong risk marker for the others. This "
     "cross-scheme view is a differentiating insight most teams will miss by analysing one "
     "label at a time.")

doc.add_heading("5.5  Documentation gap: CUSTOMER_RECALL", level=2)
para("The case study lists five anomaly types; the data carries six. CUSTOMER_RECALL (317 rows, "
     "4.5% of labeled) is never mentioned in the case material. We recommend the team present "
     "this as a deliberate documentation-gap finding: the dataset is richer than its manual, "
     "and honest negatives on its behavioural signature (A6, RH2) demonstrate disciplined "
     "hypothesis testing rather than failed analysis.")

# ================================================================ 6 REJECTED
doc.add_heading("6.  Rejected hypotheses (RH1-RH4)", level=1)
para("The judging rubric explicitly rewards reported hypothesis falsification; these four "
     "rejections are as valuable as the confirmed rules.")
rule("RH1", "REJECTED",
     " beneficiary-account IBAN country prefix differs from the beneficiary bank's country "
     "(a 'mule account in another jurisdiction' signature for ACCOUNT_REPLACEMENT_SCAM)",
     "no such signature exists",
     "broad two-letter-prefix filter: match rate 1.000 on 269 ACCOUNT_REPLACEMENT rows with "
     "IBAN-style accounts, 0.9992 on the 5,484,206-row unlabeled baseline; strict IBAN-format "
     "filter ([A-Z]{2}[0-9]{2}[A-Za-z0-9]+): 1.0000 on 261 ACCOUNT_REPLACEMENT rows and on the "
     "5,401,702-row unlabeled baseline - no 'mule in another jurisdiction' signature under "
     "either filter",
     "All rows with IBAN-style beneficiary accounts",
     "eda1 acct_vs_bic.csv")
rule("RH2", "REJECTED",
     " CUSTOMER_RECALL payments are faster than baseline (recall = quick reversal)",
     "duration is not distinctive",
     "median 53 s vs 56 s unlabeled; quartile position and full distribution overlap "
     "essentially completely (161/317 recalls <= 60 s, but so do 51% of all payments)",
     "All 317 recall rows vs 9,992,994 unlabeled",
     "eda1 recall histogram")
rule("RH3", "REJECTED",
     " DUPLICATE_PAYMENT labels mark byte-identical duplicate rows",
     "duplicates are logical, not literal",
     "exactly ONE pair of 21-column-identical rows exists in 10M; the actual rule is same-key "
     "re-submission spaced by 1 s - 7,043 s (A5)",
     "All 10M rows",
     "exact-twin query; eda1 duplicate gap analysis")
rule("RH4", "REJECTED",
     " ACCOUNT_REPLACEMENT_SCAM is detectable from amount / duration / party type / geography",
     "all tested distributions sit at baseline",
     "median $3,977 vs $3,663 baseline; median duration 571 s vs 56 s baseline is the only "
     "elevated stat (long human-in-the-loop settlements) but overlaps heavily; type mix and "
     "geography flat - the label is (almost) the only signal",
     "All 649 rows",
     "medians table; anomaly x type/participants crosstabs")

# ================================================================ 7 HYPOTHESIS LOG
doc.add_heading("7.  Hypothesis log", level=1)
hlog = pd.DataFrame([
    ["H01", "Direct <=> exactly 2 participants", "CONFIRMED", "6,323,280 = 6,323,280; 0 exceptions"],
    ["H02", "QFLAG=N <=> path contains '...'", "CONFIRMED", "767,204 = 767,204; 0 exceptions"],
    ["H03", "Visible path length = participant count", "CONFIRMED", "9,232,796/9,232,796 (QFLAG=Y)"],
    ["H04", "Gapped paths hide extra hops; mostly 1", "CONFIRMED", "+1 hop 92.2%; max +6"],
    ["H05", "conv = adjacent home-currency changes", "CONFIRMED (EXACT)", "100.0% on 9,232,796 rows; 0 exceptions (NR tie resolved alphabetically)"],
    ["H06", "Home currency per country derivable from data", "CONFIRMED", "228-country mode map (Direct txns)"],
    ["H07", "conv <= participants - 1", "CONFIRMED", "0 violations; 68.90% of non-Direct at equality (78.65% all rows)"],
    ["H08", "Covered share constant ~11.31% among non-Direct", "PARTIAL", "flat across participants/QFLAG; 15.8/10.6/11.4/11.2% by conv level"],
    ["H09", "Covered = Indirect + fixed cover-message cost", "PARTIAL", "+201 s at parts=3 (288 vs 87); -4 s at 5; -118 s at 8"],
    ["H10", "Duration driven by participants and conversions", "CONFIRMED (ladder)", "monotone medians; grid exported"],
    ["H11", "Duration has a closed-form generator formula", "OPEN", "residual structure not yet recovered"],
    ["H12", "Amount scale anchored by party types", "CONFIRMED", "B>B/C>C median ratio 49x"],
    ["H13", "Payment currency choice part of FX rule", "REJECTED", "13,713 conv=0 rows invoiced in 3rd currency (both NR tie conventions)"],
    ["H14", "Month effect = weekday composition", "REJECTED", "June hotter per comparable day (165.5 vs 119.7k)"],
    ["H15", "Saturday = global low, Sunday partial business", "CONFIRMED", "434,935 vs 683,541"],
    ["H16", "ROMANCE = repeated victim->mule payments, all labeled", "CONFIRMED", "500 victims x 2-8; closed loop"],
    ["H17", "CEO = single-shot large B-originated transfer", "CONFIRMED", "945 pairs all single; 6.6x baseline"],
    ["H18", "DUPLICATE = same-key burst within hours", "CONFIRMED", "185 events; median gap 2,147 s"],
    ["H19", "Duplicates are identical rows", "REJECTED", "1 identical pair in 10M"],
    ["H20", "ACCOUNT_REPLACEMENT detectable from features", "REJECTED", "all distributions at baseline"],
    ["H21", "ACCOUNT_REPLACEMENT uses foreign mule accounts", "REJECTED", "IBAN country = BIC country 100% (broad and strict filters)"],
    ["H22", "FAT_FINGER = digit-shift over-typing", "CONFIRMED (bimodal)", "57.6% >= $100k vs 9.7% of all rows"],
    ["H23", "CUSTOMER_RECALL = fast recall", "REJECTED", "median 53 s vs 56 s"],
    ["H24", "CUSTOMER_RECALL is undocumented in case study", "CONFIRMED", "not in manual; n=317"],
    ["H25", "Fraud accounts shared across schemes", "CONFIRMED", "ROMANCE mules also in CEO/AR"],
    ["H26", "5% endpoint mismatch has a structural driver", "PARTIAL", "flat across all tested variables"],
], columns=["ID", "Hypothesis", "Verdict", "Key evidence"])
df_table(hlog, fontsize=8, col_widths=[0.45, 2.5, 1.15, 2.4])

# ================================================================ 8 DELIVERABLES
doc.add_heading("8.  Deliverables and file inventory", level=1)
inv = pd.DataFrame([
    ["UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx", "This dossier (Word, Times New Roman) - revised build; corrections itemized in audit/CHANGELOG.md"],
    ["audit/ package", "Audit evidence: evidence CSVs, validated SQL queries, build scripts, charts, changelog, manifest"],
    ["UMDAC_Datathon2026_Analysis_Pack.zip", "Shareable pack: dossier + Excel + all CSV evidence + charts"],
    ["datathon_rule_validation.xlsx", "22-sheet workbook: README + 21 crosstabs with counts & row %"],
    ["eda1/ (29 CSVs)", "FX map & validation, anomaly structure, paths, tokens, time, home-currency map"],
    ["eda2/ (21 CSVs)", "Classification & business-logic crosstabs + 03_rule_exceptions"],
    ["eda3/ (13 CSVs)", "Duration 3-way grid, endpoint profiles, anomaly rates, FAT_FINGER bands, month-dow, FX confusion & mismatch rows"],
    ["charts/ (12 PNGs)", "Dossier figures 1-12, reusable in slides/dashboard"],
    ["a_DATATHON/ + datathon.docx", "Data Engineering outputs (R script, aggregates) - cross-validated"],
    ["Transaction Classification.docx", "Data Analysis crosstab report - cross-validated"],
], columns=["File / folder", "Contents"])
df_table(inv, fontsize=8.5, col_widths=[2.9, 3.6])
para("Every CSV is standalone (plain CSV, header row) so teammates can check numbers, merge "
     "them, or load them straight into dashboard tooling without re-running the 4.61 GB pipeline.")

# ================================================================ 9 LIMITATIONS
doc.add_heading("9.  Limitations and next steps", level=1)
bullet("Open problems: closed-form duration generator (H11); the driver (if any) behind the 5% "
       "endpoint substitution (H26); exact mechanism of the June volume elevation (H14 remains "
       "measured-but-unexplained).")
bullet("Hidden-hop FX is a bounded residual model (r always between 0 and the hidden-hop count, "
       "zero violations; the visible-segment rule is already exact); segment-level confirmation "
       "is impossible by construction - '...' masks identities.")
bullet("The Covered +200 s signature disappears beyond participants >= 5 (crossover: -4 s at 5, "
       "-118 s at 8); the two-message interpretation is an economic reading consistent with, not "
       "proven by, the data.")
bullet("Next steps for the team: convert R11 + A1-A6 into dashboard exhibits (one rule, one "
       "chart, one economic caption); keep the hypothesis log as a live slide appendix; assign "
       "the FX map (F2) to the Data Engineer for an independent R re-derivation as a "
       "reproducibility exhibit.")
bullet("BA hypotheses assessment (which confirmed/rejected rules best support the competition "
       "storyline) is intentionally deferred to a separate session, as agreed.")

# ================================================================ APPENDIX
doc.add_page_break()
doc.add_heading("Appendix A.  Key evidence tables", level=1)

doc.add_heading("A.1  Hard-rule exception audit", level=2)
exc = pd.DataFrame([
    ["Direct <=> 2 participants", "0"], ["QFLAG=Y <=> no '...'", "0"],
    ["QFLAG=Y: segments = participants", "0"], ["QFLAG=N: segments > participants", "0"],
    ["BIC8 format (both endpoint columns)", "0"], ["USD_AMOUNT > 0", "0"],
    ["TOTAL_DURATION > 0", "0"], ["PARTICIPANT_COUNT >= 2", "0"],
    ["CURRENCY_CONVERSION_COUNT >= 0", "0"], ["Party types in {B, C}", "0"],
    ["conv <= participants - 1", "0"], ["FX rule (visible paths)", "0"],
], columns=["Rule", "Exceptions on 10,000,000 rows"])
df_table(exc, fontsize=9, col_widths=[4.2, 2.0])

doc.add_heading("A.2  Anomaly medians vs unlabeled baseline", level=2)
med = pd.DataFrame([
    ["(unlabeled)", 9992994, 3662.58, 56],
    ["ROMANCE_SCAM", 2476, 109.45, 1148],
    ["FAT_FINGER_MISTAKE", 1940, 260241.23, 53],
    ["CEO_SCAM", 945, 20602.13, 741],
    ["DUPLICATE_PAYMENT", 679, 2888.63, 261],
    ["ACCOUNT_REPLACEMENT_SCAM", 649, 3977.30, 571],
    ["CUSTOMER_RECALL", 317, 3163.97, 53],
], columns=["Group", "n", "median USD_AMOUNT", "median TOTAL_DURATION (s)"])
df_table(med, fontsize=9, col_widths=[2.3, 1.2, 1.6, 1.6])

doc.add_heading("A.3  Home-currency map (top 15 of 228; full map in F2)", level=2)
h = pd.read_csv(os.path.join(BASE, "eda3", "F2_home_currency_full.csv"), keep_default_na=False)
hx = h.sort_values("n", ascending=False).head(15).copy()
hx.columns = ["Bank country (BIC chars 5-6)", "Home currency (mode of Direct txns)", "Direct txns supporting"]
df_table(hx, fontsize=9, col_widths=[2.0, 2.4, 1.8])
para("Derivation, repeated for compliance: for each country c, home(c) = argmax over currencies "
     "of count(Direct transactions with ordering bank in c and that currency). All 228 endpoint "
     "countries are covered; only ER (no Direct rows) is unmapped and handled by the '?' "
     "sentinel. The map contains country code 'NA' (Namibia -> NAD) - import it with "
     "keep_default_na=False. The FX rule then reproduces CURRENCY_CONVERSION_COUNT with zero "
     "exceptions on all visible-path rows (NR tie resolved alphabetically; the 3-row EUR "
     "sensitivity is exported in the audit pack).", italic=True, size=9)

doc.save(OUT)
print("DOSSIER SAVED ->", OUT)
print("figures:", fig_n[0], "tables:", tab_n[0])
