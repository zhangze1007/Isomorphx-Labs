# 06 — Final Competition Deliverables & Independent Audit Package

This directory contains the final, audit-verified submission deliverables for **TEAM Σ ISOMORPH X** (UMDAC Datathon 2026), together with full page-by-page PNG previews, reproducible build scripts, and the independent evidence audit reports.

---

## Deliverable Index

| Subfolder | Primary Artifacts | Pages / Size | Description |
| :--- | :--- | :--- | :--- |
| **[`deck/`](./deck/)** | [`Sigma_IsoMorph_X_Slides_FINAL.pdf`](./deck/Sigma_IsoMorph_X_Slides_FINAL.pdf) | 19 slides (`2.02 MB`) | Executive presentation reconstructing deterministic & statistical rules across 10M cross-border payment records, with real-world correspondent-banking economics (`SRC-01` to `SRC-11`) and 3D tactile card architecture. |
| **[`dashboard/`](./dashboard/)** | [`Sigma_IsoMorph_X_Dashboard_FINAL.pdf`](./dashboard/Sigma_IsoMorph_X_Dashboard_FINAL.pdf)<br>[`Sigma_IsoMorph_X_Dashboard.pbix`](./dashboard/Sigma_IsoMorph_X_Dashboard.pbix) | 8 pages (`2.90 MB`)<br>Power BI (`480 KB`) | Multi-page analytical dashboard (`D1` Overview + `D2–D8` Feature Groups) built directly from the 12 validated evidence CSV feeds in [`../03_analysis_extension/evidence/`](../03_analysis_extension/evidence/). |
| **[`audit/`](./audit/)** | [`MASTER_AUDIT_REPORT.md`](./audit/MASTER_AUDIT_REPORT.md)<br>[`POST_CORRECTION_REPORT.md`](./audit/POST_CORRECTION_REPORT.md) | 22-point audit (`CP-01`–`CP-22`) | Independent formula, denominator, statistical CI, and cross-document consistency audit report + automated verification script (`verify_v5_final.py`). |

---

## Quick Preview

| 19-Slide Presentation Deck (Cover) | 8-Page Analytical Dashboard (`D1` Overview) |
| :---: | :---: |
| [![Slides Cover](./deck/preview/slide_p01.png)](./deck/Sigma_IsoMorph_X_Slides_FINAL.pdf) | [![Dashboard Overview](./dashboard/preview/dash_p01.png)](./dashboard/Sigma_IsoMorph_X_Dashboard_FINAL.pdf) |

> **Synthetic Dataset Disclaimer:** All statistics describe the UMDAC Datathon 2026 synthetic dataset (10,000,000 fictitious payment records; 30 Apr to 31 Jul 2023 UTC; 2 partial boundary days) and do not represent empirical SWIFT network traffic.
