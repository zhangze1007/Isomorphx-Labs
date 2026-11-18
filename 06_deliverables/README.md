# 06 — Deliverables (working area)

This is where the two build artifacts live. Nothing here is source material — it is **output**.

| Folder | Owner | Put here |
|---|---|---|
| `dashboard/` | Cheryl | `UMDAC_Dashboard_v1.pbix` (or a link + PDF if over 25 MB), exported PDF, screenshots |
| `deck/` | Zhang Ze + Yee Syuen (joint; per-page leads) | `UMDAC_Deck_v1.pptx`, exported PDF, chart exports used on slides |

## Rules

1. **Version numbers, not adjectives.** `v1`, `v2`, `v3` — never `final`, `final2`, `latest`.
2. **Do not commit files over 25 MB.** GitHub warns above 50 MB and blocks above 100 MB. Put large files on the shared drive and commit a short `README.md` in the subfolder with the link, plus a PDF export.
3. **Never commit the raw 4.6 GB CSV, RDS, or DuckDB files** — `.gitignore` already blocks them.
4. **Every deliverable must pass the gates** in the root `README.md` §10 before it is merged.
5. When you publish a new version, keep the previous one. The history is the audit trail; do not overwrite `v1` with `v2` in the same commit.

## Naming

```
dashboard/UMDAC_Dashboard_v1.pbix
dashboard/UMDAC_Dashboard_v1.pdf
dashboard/screenshots/A_overview.png
deck/UMDAC_Deck_v1.pptx
deck/isomorphx_slides.pdf
deck/charts/D09_tail.png
```
