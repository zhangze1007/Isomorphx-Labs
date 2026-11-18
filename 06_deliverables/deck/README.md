# Deck output — joint build (Zhang Ze + Yee Syuen)

**Structure:** `04_validation_and_outline/UMDAC_Datathon2026_19_Slide_Content_Workbook.docx` — pages **D01–D19**
**Which library page feeds which deck page:** `04_validation_and_outline/SLIDE_MAP_19_to_17.md`
**Content and wording:** `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md` (S01–S17 content library — *not* deck order)
**Numbers:** `04_validation_and_outline/VALIDATION_REPORT_N01_N07.md`
**Build steps:** root `README.md` §8.3

> Do **not** build 17 slides from S01–S17. The 17-page outline is a content library; the deck is 19 pages in D-order. Never print an S-number on a slide.

## What to commit here

```
UMDAC_Deck_v1.pptx
UMDAC_Deck_v1.pdf
charts/D09_tail.png        (only charts you built yourself; reference figures stay in 03_analysis_extension/charts)
```

## Before you commit

- [ ] 19 pages (or the approved cut), titles exactly D01–D19.
- [ ] Every page has one lead and one reviewer; reviewer has signed off (`04_validation_and_outline/SLIDE_MAP_19_to_17.md` §1).
- [ ] Every number has a status chip and a source line in the footer.
- [ ] Speaker notes written for all pages.
- [ ] Grep for banned phrases: `high-frequency`, `independent of transaction type`, `driver`,
      `weekend risk`, `dominant hub` — zero hits.
- [ ] Real-world figures (SRC-IDs) visually separated from dataset figures; no `UNV-` citations.
- [ ] N08–N10, if used, carry `REPORTED — artifact pending` (not `VERIFIED`).
- [ ] 12-minute run-through timed; the 17-page cut path is documented in root `README.md` §8.6.
- [ ] Dashboard exports (pages A/D/E) match D04 / D09 / D08+D12.

Then open a PR with the PDF attached and ask Cheryl for the consistency read.
