# Incoming Canva PDF — audit and rebuild plan

**Source:** `C:\Users\fucha\Downloads\Blue and White Bold Pitch Deck Presentation.pdf`
**Export:** Canva, 28 pages, 1440 × 810 px (16:9), Inter Bold/Regular, primary blue `#1800AD`, white, pale blue `#F5F8FF`.
**Date:** 2026-11-18

## 1. Page-by-page audit

| PDF page | Current content | Target | Action |
|---:|---|---|---|
| 1 | Title: "Reconstructing the rules behind 10 million cross-border payment" | D01 | Keep, tighten title, add subtitle + team + date |
| 2 | "A dataset of 10 million synthetic payments (problem)" + **lorem ipsum** + "creating daily content" template text | D02 | Rewrite completely: the reconstruction challenge |
| 3 | 10M rows / 21 fields / 93 days + 7-step pipeline | D03 | Keep, add reproducible-pipeline proof (hash, no Excel cap) |
| 4 | Reproducibility, FX closure, 59/62, 767,204 gapped rows | D04 | Keep, add source lines and status chips |
| 5 | Type vs anomaly; "do not confuse" | D05 | Keep, add C1/C2 chart + V = 0.0032 wording |
| 6 | Visible vs hidden route; 767,204 gapped rows | D06 | Keep diagram, add endpoint-mismatch KPI if verified |
| 7 | Currency conversion rule; duplicated "The route provides…" blocks | D07 | Rebuild diagram, add FX 12,045,967 = 12,045,967, 0 exceptions |
| 8 | Duration vs route complexity; hops 4–6 not estimable | D08 | Keep, add E3 chart |
| 9 | Extreme-value tail; no numbers | D09 | Keep, add D1/D2 chart + 88/100, 54.18%, 0.73% |
| 10 | Amount profiles by anomaly label; no chart | D10 | Keep, add C3 chart + median ratios |
| 11 | Calendar / weekend; title contains "weekend risk" | D11 | Retitle ("capacity, not risk"), add B1/B3 chart + z = 1.84 |
| 12 | Network = reused pairs; "dominant-hub" title | D12 | Retitle ("reuse is the norm"), add E1/E2 + mean 7.7 / median 1 |
| 13 | Seven insights I1–I7; mapping is inconsistent | D13 | Rebuild I1–I7 to match repo |
| 14 | Two-lane monitoring model | D14 | Keep, tighten |
| 15 | Practical controls | D15 | Keep, tighten |
| 16 | Can/cannot establish | D16 | Keep, add N08–N10 pending line |
| 17 | **Duplicate of page 10** with leftover route/FX blocks | — | Delete |
| 18 | **Duplicate of page 8** with leftover route blocks | — | Delete |
| 19 | "What are we trying to understand" + **lorem ipsum** + "daily content" | — | Delete (D02 covers it) |
| 20 | **Rimberio** methodology + lorem ipsum | — | Delete — template residue |
| 21 | **TAM/SAM/SOM** $9B/$1.2B/$60M | — | Delete — template residue |
| 22 | **Pricing** $159/$289/$479 + "Avery Davis" | — | Delete — template residue |
| 23 | "Conclusion" (empty) | — | Delete |
| 24 | **Funding ask** + 8 key findings | — | Delete — template residue |
| 25 | **Business implication** for a content agency | — | Delete — template residue |
| 26 | "Thank you" + **Rimberio / Avery Davis** | — | Delete or replace with D19 close |
| 27 | Blank pale-blue page | — | Delete |
| 28 | Blank pale-blue page | — | Delete |

## 2. Blocking issues

1. **28 pages exceeds the official 10–20 page limit.** The deck must be 19 pages.
2. **Pages 19–28 are another company's template** (Rimberio, Avery Davis, TAM/SAM/SOM, $159/$289/$479 pricing, funding ask). They cannot be submitted.
3. **Duplicate pages** 17 = 10 and 18 = 8, with leftover blocks from pages 7/6.
4. **Lorem ipsum** on pages 2, 19, 20; "creating daily content" / "hiring full agencies" is template copy, not this project.
5. **No charts anywhere** — all 28 pages are text/shape layouts. The 15 committed charts are unused.
6. **No source lines / status chips / synthetic-data footer** on the content pages.
7. **Banned wording present:** "weekend risk" on page 11, "dominant hub" on page 12, "driver" not present but must stay out.
8. **D17/D18 references and D19 close are missing.**
9. **Numbers are sparse and unverified on-slide:** 59/62, 12,045,967, 767,204 appear, but no denominators/CIs; pages 9–12 have no numbers at all.
10. **Page 5 has three numbered labels but only two topics** (01 Data, 02 Anomaly classification, 02/03 repeated Anomaly classification).

## 3. Recommended 19-page structure

| D# | Page | Visual |
|---:|---|---|
| D01 | From 10 million transactions to a reconstructed rule system | Cover, deep blue, white Inter Bold |
| D02 | The challenge: reconstruct how payment features depend on one another | 3-step problem diagram |
| D03 | A 10-million-row synthetic population, reproducible pipeline | 10M / 21 / 93 + 7-step pipeline |
| D04 | Strongest claims are reproducible; caveats disclosed | A2 scorecard or 4 KPI cards |
| D05 | Transaction type describes structure — not anomaly risk | C1 bar + C2 matrix |
| D06 | Visible and hidden route segments reveal a measurable path | Route diagram + 767,204 |
| D07 | Currency conversion follows an explainable rule | Rule diagram + 12,045,967 closure |
| D08 | Duration rises with route complexity — association, not causation | E3 combo |
| D09 | A tiny extreme-value tail carries disproportionate anomalies and value | D1 histogram + D2 enrichment |
| D10 | Amount profiles separate labels — type is not a shortcut | C3 median-ratio CI |
| D11 | Calendar shapes volume — not risk | B1 daily + B3 weekend |
| D12 | The network is a web of reused pairs — reuse is the norm | E1 top pairs + E2 concentration |
| D13 | Seven insights combine into one monitoring logic | I1–I7 map |
| D14 | Two-lane monitoring: extreme value + behavioural context | Two-lane diagram |
| D15 | Practical controls without overstating the evidence | 3 control cards |
| D16 | What the dataset can — and cannot — establish | Two-column can/cannot |
| D17 | References 1/2: fraud, consumer protection, operational risk | Citation cards |
| D18 | References 2/2: cross-border payments, correspondent banking, transparency | Citation cards |
| D19 | A defensible rule chain creates a more useful risk lens | Close + 3 actions |

## 4. Build options

- **Option A (recommended):** rebuild 19 pages as PPTX in the same deep-blue/white/Inter style, with the committed charts and exact numbers. Import the PPTX into Canva for final edits.
- **Option B:** if Canva exports PPTX, edit that file: delete pages 17–28, fix pages 2/7/17/18, add charts, rebuild D17–D19. Preserves the original Canva elements but the text-heavy layouts leave little room for charts.
- **Option C:** only clean the 28-page PDF (not recommended): still over the page limit, still 10 template pages, no charts.

**PDF is flattened:** it cannot be edited back into a Canva design. A PPTX (Option B) or a rebuild (Option A) is required.
