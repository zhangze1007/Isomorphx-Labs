# Dashboard output — Cheryl

Build specification: `05_business_insights/06_POWER_BI_INSIGHT_HANDOVER.md`
Page-by-page build sheet: root `README.md` §7.3
Data: `03_analysis_extension/evidence/` (12 feed CSVs)

## Pre-built chart set (for deck placement and Power BI reference)

15 16:9 charts plus a contact sheet live in `charts/`. They are generated from committed feed/validation CSVs — not hand-drawn and never from the raw 4.6 GB file:

```powershell
python 06_deliverables/dashboard/build_charts.py
```

See `charts/CHARTS_INDEX.md` for the chart → dashboard page → deck page → source CSV → status chip map, the wording guardrails, and the correction log. Use these PNGs directly in the deck; in Power BI, rebuild the same visuals from the feed tables rather than embedding a screenshot.

## What to commit here

```
UMDAC_Dashboard_v1.pbix      (only if <= 25 MB)
UMDAC_Dashboard_v1.pdf       (always)
screenshots/A_overview.png   (one per page, always)
```

If the PBIX is larger than 25 MB: do not commit it. Put it on the shared drive, and add a `LINK.md` here with the URL plus the exported PDF and screenshots.

## Before you commit

- [ ] Five pages A–E built, each with a status chip and a one-sentence claim.
- [ ] 12 feeds loaded with the exact table names (`daily_volume`, `hour_dow`, `type_anomaly`,
      `anomaly_profile`, `anomaly_effect`, `gap_profile`, `top_pairs`, `bic_conc`, `top100`,
      `amount_hist`, `currency_profile`, `rate_cis`).
- [ ] Every rate shows `n` and its denominator; every amount axis is log.
- [ ] Zero banned phrases (`high-frequency`, `independent of transaction type`, `driver`,
      `weekend risk`, `dominant hub`).
- [ ] Synthetic-data footer + MANIFEST hash on every page.
- [ ] Pages A / D / E match deck pages D04 / D09 / D08 + D12.

Then open a PR with the screenshots attached and ask Zhang Ze to check the numbers.
