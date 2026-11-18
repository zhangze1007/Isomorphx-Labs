# README — UMDAC Datathon 2026 Business Insight Assessment

**Built:** 2026-11-17 · **Stage:** Business Insight Assessment (follows Audit Package → Analysis Extension → Validation Package)
**Upstream packages (read-only, untouched):** `UMDAC_Datathon2026_Audit_Package` · `UMDAC_Datathon2026_Analysis_Extension` · `UMDAC_Datathon2026_Validation_and_Slide_Outline`

---

## 1. What this package is

It converts the team's validated finding set into **business insight material**: per-finding business assessments, a verified real-world source register, a prioritisation matrix, and handover documents for the slide developer and the Power BI developer. It adds **no new statistics** — every number is copied from the Audit Package, the Analysis Extension (`FINDINGS_SUMMARY.xlsx` v11) or the Validation Report (v12) — and it reran **no queries** against the 10,000,000-row source.

## 2. Contents

| File | Purpose |
|---|---|
| `01_EXECUTIVE_SUMMARY.md` | Overall assessment; the locked **7 insights (I1–I7)**; portfolio implications; limitations; presentation direction; handover map |
| `02_FINDING_BY_FINDING_ASSESSMENT.md` | N01–N07 in the **4.x.1–4.x.7 framework** (summary, statistics, business behaviour, real-world research, implications, recommendations, visualisation); F01–F09 business review; N08–N10 AWAITING VALIDATION |
| `03_REAL_WORLD_RESEARCH.md` | Verified source register **SRC-01…SRC-11** (APA details, exact quotes, verification method, finding mapping) + 5 unverified candidates (never cited) |
| `04_BUSINESS_INSIGHT_MATRIX.xlsx` | 7 sheets: EXECUTIVE_SUMMARY · FINDING_ASSESSMENT · BUSINESS_IMPLICATIONS · RECOMMENDATIONS · VISUALISATION_PLAN · SOURCE_REGISTER · PRIORITISATION (6-criterion scores) |
| `05_SLIDE_CONTENT_HANDOVER.md` | Slide **content library** for Yee Syuen — S01–S17 + B1–B5 notes, wording and evidence. **Not the deck order:** build pages D01–D19 from the 19-page workbook; mapping in `04_validation_and_outline/SLIDE_MAP_19_to_17.md` |
| `06_POWER_BI_INSIGHT_HANDOVER.md` | 5 dashboard sections for Cheryl — aligned to the 12 PBI_FEED CSVs (file → table → visual fixed) |
| `README.md` | This file |

## 3. Evidence hierarchy (when sources conflict, top wins)

1. Dataset-derived statistics (audit + extension evidence CSVs)
2. Independent validation outputs (`validation_evidence/V_*.csv`, 59/62 PASS)
3. Analysis-Extension narratives (superseded by validation where wording was corrected)
4. External research (`03`) — mechanism anchoring only, never dataset validation
5. Prior narrative framings — lowest

## 4. Status model

- **AUDIT-VERIFIED** — F-series (inside Audit Package QC)
- **VERIFIED** — N02, N04, N06, N07 (v12)
- **PARTIALLY VERIFIED** — N01, N03, N05 (metrics exact; corrected wording mandatory)
- **AWAITING VALIDATION** — N08–N10 as recorded in v12. The 2026-11-18 R rerun is **reported but not yet committed** (`REPORTED — artifact pending`); see root README §6.3. This package still treats them as not citable.

## 5. Standing rules honoured in this package

- The dataset is **synthetic**; no statistic is presented as a real SWIFT-network figure. External sources anchor mechanisms only.
- Corrected wordings used throughout: "practically negligible association" (N01) · "small-amount", never "high-frequency" (N03) · "association", never "driver"; hops 4–6 not estimable (N05) · weekend difference **not significant** (N06) · "reuse is the norm", no hub (N07).
- Baseline median quoted as **$3,661.90** everywhere (bootstrap point 3661.815 not quoted).
- Unverified candidates (FinCEN FIN-2016-A003, CPMI correspondent-services statistics, network-topology papers, named fat-finger events, two FTC items) are listed in `03` §3 and **never cited as support**.
- No Excel round-trips; the 4.6 GB source CSV was never opened outside the read-only DuckDB chain.

## 6. Priority tiers (locked)

Tier 1: N02 (29) · N03 (28) · N04 (27) · N07 (24) — Tier 2: F01/F02/F04/F06/F08 (23) · N01 (22) · N05 (21) — Tier 3: N06 (18) · F03/F05/F07/F09 — Tier 4: N08–N10.
Final presentation set = **7 insights (I1–I7)**; the 8th candidate (N06) was kept as context — its risk reading is not significant.

## 7. Suggested next steps

1. **Yee Syuen:** build deck pages **D01–D19** from the 19-page workbook, taking content from `05` via `04_validation_and_outline/SLIDE_MAP_19_to_17.md` (pre-flight checklist at the end of that file); then the v13 validation pass for N08–N10 (same protocol) and the pair-level romance frequency probe (N03 hypothesis).
2. **Cheryl:** build the 5 dashboard sections from `06` (QA checklist at the end of that file).
4. Second validator re-runs `build/v12_validate.py` on a fresh environment (scripts deterministic given seeds).
