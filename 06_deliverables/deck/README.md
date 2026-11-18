# Deck output — joint build (Zhang Ze + Yee Syuen)

**Structure:** `04_validation_and_outline/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` — pages **D01–D19**
**Which library page feeds which deck page:** `04_validation_and_outline/SLIDE_MAP_19_to_17.md`
**Content and wording:** `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md` (S01–S17 content library — *not* deck order)
**Numbers:** `04_validation_and_outline/VALIDATION_REPORT_N01_N07.md`
**Build steps:** root `README.md` §8.3

> Do **not** build 17 slides from S01–S17. The 17-page outline is a content library; the deck is 19 pages in D-order. Never print an S-number on a slide.

> The 19-page deck here replaces the 28-page Canva export, which exceeded the official 10–20 page limit and contained another company's template residue. See `INCOMING_CANVA_AUDIT.md`.

## Files

| File | Role |
|---|---|
| `build_deck.py` | Builds all 19 slides from committed evidence. Edit this, not the PPTX. |
| `qa_deck.py` | Automated content QA: wording, numbers, fonts, footers, chips, notes. |
| `UMDAC_Deck_v1.pptx` | Submission deck — import into Canva here for final edits. |
| `isomorphx_slides.pdf` | Submission PDF — 19 pages, named to the official `teamname_slides` convention. |
| `charts_crop/` | Charts cropped from `../dashboard/charts/` (committed chart set). |
| `preview/` | Per-page PNGs + `00_contact_sheet.png` for visual QA. |
| `INCOMING_CANVA_AUDIT.md` | Page-by-page audit of the original 28-page export. |
| `INCOMING_CANVA_TEXT.txt` / `incoming_pages/00_contact_sheet.png` | Extracted text and contact sheet of the original export (audit evidence). |

## Rebuild

```bash
python 06_deliverables/deck/build_deck.py
python 06_deliverables/deck/qa_deck.py
```

Then re-export the PDF (PowerPoint → Save As PDF) and re-render `preview/`.
Requires `python-pptx`, `Pillow` and Inter installed per-user.

## What to commit here

```
UMDAC_Deck_v1.pptx
isomorphx_slides.pdf
build_deck.py
qa_deck.py
charts_crop/
charts/D09_tail.png   (only charts you built yourself; reference figures stay in 03_analysis_extension/charts)
```

## Before you commit

- [x] 19 pages, titles exactly D01–D19.
- [ ] Every page has one lead and one reviewer; reviewer has signed off (`04_validation_and_outline/SLIDE_MAP_19_to_17.md` §1).
- [x] Every number has a status chip and a source line in the footer (enforced by `qa_deck.py`).
- [x] D05–D12 each restate a `RULE` and anchor it in `REAL-WORLD` economic behaviour with an SRC ID.
- [x] Speaker notes written for all pages.
- [x] Submission PDF named `isomorphx_slides.pdf` (`teamname_slides` convention).
- [x] Grep for banned phrases: `high-frequency` (as a positive claim), `independent of transaction type`, `driver`, `weekend risk`, `dominant hub` — zero hits.
- [x] Real-world figures (SRC-IDs) visually separated from dataset figures; no `UNV-` citations.
- [x] N08–N10, if used, carry `REPORTED — artifact pending` (not `VERIFIED`).
- [ ] 12-minute run-through timed; the 17-page cut path is documented in root `README.md` §8.6.
- [x] Dashboard exports (pages A/D/E) match D04 / D09 / D08+D12.

## Design contract

- 13.333 × 7.5 in (16:9), Inter Regular/Bold, deep blue `#1800AD` on white.
- Every page carries a source line, a status chip, the synthetic-data footer and a page counter.
- Charts are cropped from the committed dashboard charts — never regenerated from the raw CSV, and the raw CSV is never committed.
- Log axes are kept on amount charts; CIs and denominators are shown or spoken on every quantitative page.

## Wording guards enforced by `qa_deck.py`

- N01: "practically negligible association" — never "independence".
- N03: "small-amount" — never "high-frequency" as a positive claim.
- N05: hops 4–6 are "not estimable", never "0%"; use "association, not causation".
- N06: weekend labelled-rate difference is "not significant" (z = 1.84).
- N07: "reuse is the norm", never "dominant hub".
- Unlabelled ≠ normal; large is not a synonym for anomalous.
- N08–N10 and the 494-pair definition stay `REPORTED — artifact pending`.

## Handoff

Import `UMDAC_Deck_v1.pptx` into Canva for any final brand edits, then export as `isomorphx_slides.pdf` (the required `teamname_slides` naming). Do **not** re-add pages 17–28 of the old export. Then open a PR with the PDF attached and ask Cheryl for the consistency read.
