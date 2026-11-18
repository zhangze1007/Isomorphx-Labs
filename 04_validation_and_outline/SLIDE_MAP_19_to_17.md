# Slide map — deck pages D01–D19 ↔ content library S01–S17

**Purpose.** Two slide documents exist and they must not be confused:

| Code | Document | Role |
|---|---|---|
| **D01–D19** | `UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` | **Current deck structure** (19 pages, within the official 10–20 limit) |
| **S01–S17** | `UMDAC_Datathon2026_Preliminary_Slide_Outline.md` | **Content library** — full evidence notes, caveats, wording, speaker material |

Rule: **build the deck in D-order; take content from S-pages.** Never quote an S-number as a slide number in the final deck.

> The earlier 17-page handover (`05_business_insights/05_SLIDE_CONTENT_HANDOVER.md`) follows the S-numbers. Its content is still valid; its numbering is not the deck order.

---

## 1. Page-by-page mapping

| D# | Deck title | Built from (library) | Evidence to attach | Lead | Review |
|---:|---|---|---|---|---|
| **D01** | From 10 Million Transactions to a Reconstructed Rule System | S01 | MANIFEST hash `86762A76…D8363` | Zhang Ze | Yee Syuen |
| **D02** | The challenge is to reconstruct how payment features depend on one another | S02 | official case study; SRC-08, SRC-11 | Zhang Ze | Cheryl |
| **D03** | A 10-million-row synthetic population was analysed through a reproducible pipeline | S03 | `R15_window_calendar.csv`, `R7_duration_min_tail.csv` | Zhang Ze | Yee Syuen |
| **D04** | The strongest claims are reproducible — and caveats are disclosed | S04 (+ S06 FX, S07 dots) | `V_match_matrix.csv`, `R11_fx_rule_exceptions.csv`, `R4_dots_vs_extra_gapped.csv` | Zhang Ze | **Yee Syuen (evidence)** |
| **D05** | Transaction type describes payment structure — not anomaly risk | S05 | `D1_type_participants_contingency.csv`, `D1_type_anomaly_contingency.csv` | **Yee Syuen** | Zhang Ze; Cheryl chart |
| **D06** | Visible and hidden route segments reveal a measurable payment path | S07 | `R4_dots_vs_extra_gapped.csv`, `R19_endpoint_mismatch_counts.csv` | **Yee Syuen** | Zhang Ze |
| **D07** | Currency conversion follows an explainable rule on continuous paths | S06 | `R11_H13_NR_tiebreak_summary.csv`, `R11_fx_rule_exceptions.csv` | **Yee Syuen** | Zhang Ze |
| **D08** | Payment duration rises with route complexity — an association, not proof of causation | S08 | `D1_gap_extra_profile.csv`, `V_N05_gap_hop_profile.csv` | **Yee Syuen** | Zhang Ze; Cheryl chart |
| **D09** | A tiny extreme-value tail contains a disproportionate share of labelled anomalies and payment value | S11 | `D4_top100_amounts.csv`, `V_N02_labeled_share_by_threshold.csv` | Zhang Ze | Yee Syuen; Cheryl chart |
| **D10** | Anomaly labels have distinct amount profiles — but transaction type is not a useful shortcut | S09 + S10 | `D1_anomaly_amount_profile.csv`, `D1_anomaly_mw_effect.csv` | Zhang Ze | Yee Syuen; Cheryl chart |
| **D11** | Calendar patterns describe operational volume — not elevated weekend risk | S12 | `D2_daily_series.csv`, `V_N06_weekend_vs_weekday.csv` | **Yee Syuen** | Zhang Ze; Cheryl chart |
| **D12** | The payment network is a web of reused pairs — not a dominant-hub structure | S13 | `D3_pairs_top20_count.csv`, `V_N07_pairs_recalc.csv` | **Yee Syuen** | Zhang Ze; Cheryl chart |
| **D13** | Seven insights combine into one coherent monitoring logic | S15 | `01_EXECUTIVE_SUMMARY.md` §2 | Zhang Ze | Yee Syuen |
| **D14** | A two-lane monitoring model balances extreme-value review with behavioural context | S16 (lane model) | `01_EXECUTIVE_SUMMARY.md` §4 | Zhang Ze | Cheryl |
| **D15** | Translate evidence into practical controls — without overstating what the data proves | S16 (controls) | `04_BUSINESS_INSIGHT_MATRIX.xlsx` → `RECOMMENDATIONS` | Zhang Ze | Yee Syuen |
| **D16** | What the dataset can — and cannot — establish | S17 | `VALIDATION_REPORT_N01_N07.md`, §4 of this repo README, N08 note | **Yee Syuen** | Zhang Ze |
| **D17** | References (1/2): fraud, consumer protection and operational risk | — (new) | `03_REAL_WORLD_RESEARCH.md` SRC-01/03/05/07 | Zhang Ze | Yee Syuen |
| **D18** | References (2/2): cross-border payments, correspondent banking and transparency | — (new) | SRC-08/09/10/11 | Zhang Ze | Yee Syuen |
| **D19** | A defensible rule chain creates a more useful risk lens | S17 (closing) | all of the above | Zhang Ze + Yee Syuen | Cheryl |

**Reading the Lead/Review columns:** the lead writes the page; the reviewer checks numbers and wording against the source file before the page is considered done. Joint ownership of the deck does **not** mean every page has two authors — it means every page has one accountable lead and one independent check.

---

## 2. Official compliance check

The Submission Format requires: 10–20 slides, each dataset **feature group at most one slide**, and at least one chart per feature group on the dashboard.

| # | Feature group | Deck page | Dashboard page |
|---:|---|---|---|
| 1 | Transaction classification / participants | D05 | C |
| 2 | Routing paths / intermediaries | D06 | E |
| 3 | Currency usage / FX conversion | D07 | A (closure card) + D (currency table) |
| 4 | Duration / operational complexity | D08 | E |
| 5 | Payment values / distribution | D09 | D |
| 6 | Anomaly types / behavioural profiles | D10 | C |
| 7 | Temporal patterns | D11 | B |
| 8 | Network relationships | D12 | E |

D01–D04 (framing, context, method, validation) and D13–D19 (synthesis, implications, limitations, references, conclusion) are not feature-group slides, so they do not breach the one-slide rule.

---

## 3. What changed from S01–S17 to D01–D19

| Change | Detail |
|---|---|
| Validation split out | S04 becomes D04 with the full caveat block (NR tie-break, 59/62, three z-diffs) |
| Routing and currency split | S07 → D06, S06 → D07 (routing before currency, matching the payment-flow logic) |
| Anomaly pages merged | S09 (overview) + S10 (amount profiles) → D10, one feature-group slide as required |
| Value page moved earlier | S11 → D09, before anomaly profiles, so the deck leads with the strongest evidence |
| Currency distribution folded | S14 has no dedicated page; currency appears on D07 (155 currencies) and D09 (amount quantiles). Do **not** add a second currency slide |
| Synthesis expanded | S15 → D13, plus D14 (operating model) and D15 (controls) |
| References added | D17–D18 (new; S-outline had none) |
| Conclusion | S17 → D16 (limitations) + D19 (closing) |

---

## 4. Cut paths if material is thin

The deck may shrink without breaking the official rules:

| Target | How | Still compliant |
|---|---|---|
| **17 pages** | Merge D14 + D15 into one "monitoring model & controls"; merge D17 + D18 into one references page | Yes (10–20) |
| **15 pages** | The 17-page cut, plus merge D13 into D19 (synthesis becomes the conclusion) | Yes |
| **12 pages** | Drop D02 (fold its one-line context into D01), merge D06 + D07 into one routing/currency page, and use the 15-page cut | Yes, but the currency and routing feature groups then share one slide — check the one-slide rule before submitting |

Do **not** cut D04, D09 or D16. Those carry the credibility, the headline evidence and the honesty that the judging criteria reward.

---

## 5. Evidence warnings specific to the 19-page workbook

These items appear in the workbook but are **not yet backed by a file in this repository**:

| Workbook claim | Status | Action |
|---|---|---|
| `321,148` gapped records with no comparable visible adjacent BIC pair | Not in `02/audit/evidence/` | Verify against `R4` / `R19` before D06 goes final |
| "Endpoint mismatch approximately 5%" | Consistent with 4.99% (F06), but the workbook rounds it | Use **4.99%** and **95.17% cross-country** from `R19_*` |
| N08–N10 follow-up results and the 494 Romance-related pairs | `REPORTED` by Yee Syuen, source artifact not in repo | See root README §6.3; do not put on D04/D16 until the artifact is committed |

---

*Maintainer: Zhang Ze. Update this map whenever a page is added, merged or renumbered.*
