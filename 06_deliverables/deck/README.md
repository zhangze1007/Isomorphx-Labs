# Presentation Deck — TEAM Σ ISOMORPH X (`19 Slides`)

- **Final PDF:** [`Sigma_IsoMorph_X_Slides_FINAL.pdf`](./Sigma_IsoMorph_X_Slides_FINAL.pdf) (`2.02 MB`, 19 pages, `1440×810` 16:9 widescreen)
- **Page-by-Page Previews:** [`preview/slide_p01.png`](./preview/slide_p01.png) through [`preview/slide_p19.png`](./preview/slide_p19.png)
- **Reproducible Source & Build Scripts:** [`src/build_slides_final_v5.py`](./src/build_slides_final_v5.py) · [`src/build_charts_slides_v3.py`](./src/build_charts_slides_v3.py) · [`src/slides_final_v5.html`](./src/slides_final_v5.html)

---

## Slide-by-Slide Map & Analytical Figures

| Slide | Section / Kicker | Headline | Analytical Visual / Figure Caption | Verification Chip |
| :---: | :--- | :--- | :--- | :--- |
| **01** | Cover | `RECONSTRUCTING THE RULES BEHIND 10 MILLION CROSS-BORDER PAYMENTS` | Title slide (`TEAM Σ ISOMORPH X · UMDAC DATATHON 2026`) | — |
| **02** | Problem Statement | `THE CHALLENGE: HOW PAYMENT FEATURES INTERACT` | 3 Pillars: *What We Observe* · *What We Must Infer* · *Why It Is Hard* | — |
| **03** | Methodology | `FROM RAW DATA TO RECONSTRUCTED RULES` | **Analytical Pipeline:** 7-stage workflow from raw payment logs to audited rules | — |
| **04** | Data Validation | `REPRODUCIBLE CLAIMS, TRANSPARENT CAVEATS` | **Validation Match Matrix:** 62 single-validator `v12` checks across `N01`–`N07` (`59/62` pass) | `MIXED · 59/62 PASS (v12)` |
| **05** | Finding 01 · Transaction Type | `TRANSACTION TYPE SHOWS STRUCTURE, NOT RISK` | **Figure 1.** Labelled anomaly rate across transaction types (95% Wilson CI; `V = 0.0032`) | `PARTIALLY VERIFIED (N01 WORDING)` |
| **06** | Finding 02 · Payment Routing | `VISIBLE AND HIDDEN SEGMENTS SHOW A MEASURABLE PATH` | **Figure 2.** Reconstructed visible vs. hidden payment routing segments (`767,204` gapped rows, `831,251` hidden hops) | `AUDIT-VERIFIED (F02, F06)` |
| **07** | Finding 03 · Currencies & FX | `CURRENCY CONVERSION FOLLOWS AN EXPLAINABLE RULE` | **Figure 3.** Deterministic home-currency FX conversion workflow (`12,045,967 = 12,045,967`, `0` exceptions under `NR → AUD`) | `AUDIT-VERIFIED (F04, F05)` |
| **08** | Finding 04 · Duration | `MORE HOPS MEAN LONGER DURATION, NOT PROVEN CAUSATION` | **Figure 4.** Median settlement duration and labelled anomaly rate by hidden-hop count (`140.0 s` to `505.5 s`) | `VERIFIED (HOP 1/2) · PARTIALLY VERIFIED (N05)` |
| **09** | Finding 05 · Extreme Tail | `EXTREME PAYMENTS CONCENTRATE ANOMALIES AND VALUE` | **Figure 5.** U-shaped labelled anomaly rate across log USD amount bins (`54.18%` labelled at `≥ $100M`) | `AUDIT-VERIFIED (F08) · VERIFIED (N02)` |
| **10** | Finding 06 · Anomaly Profiles | `EACH ANOMALY LABEL HAS A DISTINCT AMOUNT PROFILE` | **Figure 6.** Anomaly amount profiles: median USD ratio vs. fixed unlabelled baseline (`$3,662.58`; 10k bootstrap CI) | `VERIFIED (N02/N04) · PARTIALLY VERIFIED (N03)` |
| **11** | Finding 07 · Calendar & Timing | `CALENDAR SHAPES VOLUME WITHOUT PROVEN WEEKEND RISK UPLIFT` | **Figure 7.** Daily transaction volume and centered 7-day weighted labelled rate (`3.25×` weekday/weekend volume; `p = 0.067`) | `VERIFIED (N06)` |
| **12** | Finding 08 · Bank Network | `THE NETWORK RUNS ON REUSED BANK PAIRS` | **Figure 8.** Top 20 ordering-to-beneficiary bank pairs by volume (`93.3%` of flow in `623,167` repeat pairs; `HHI 0.0020`) | `VERIFIED (N07)` |
| **13** | Synthesis | `8 FINDINGS FORM ONE MONITORING LOGIC` | **Finding Synthesis Matrix:** 7 core insights (`1` to `7`) + calendar baseline mapped to Dashboard `D1–D8` | `MIXED · SEE PAGE CHIPS` |
| **14** | Economic Interpretation | `3 ECONOMIC FORCES EXPLAIN ALL 8 RULES` | **Economic Mechanism Framework:** Intermediation Cost · Anomaly Incentives · Operating Rhythm | `ECONOMIC REASONING · SYNTHESIS` |
| **15** | Monitoring Model | `2-LANE MONITORING: EXTREME VALUES AND CONTEXT` | **Two-Lane Monitoring Framework:** Lane 01 Extreme-Value Review + Lane 02 Behavioural Context | `SYNTHESIS · PROPOSED MODEL` |
| **16** | Practical Controls | `TURNING EVIDENCE INTO PRACTICAL CONTROLS` | **Proposed Control Workflow:** 3-step analyst sequence (*Prioritise → Interpret → Validate*) | `RECOMMENDATIONS · PROPOSED` |
| **17** | Limitations | `WHAT THIS DATASET CAN AND CANNOT PROVE` | **Evidentiary Boundary Matrix:** Confirmed analytical scope vs. unproven inferences & disclosed caveats | `DISCLOSED CAVEATS` |
| **18** | References | `REAL-WORLD REFERENCES & VERIFICATION STATUS` | 7 verified external sources (`SRC-01/03/05/07/08/10/11`) in APA 7th format + Governance Note | `REFERENCES · MIXED VERIFICATION` |
| **19** | Conclusion | `A CLEAR RULE CHAIN BUILDS A BETTER RISK LENS` | 3 Closing Pillars: *Monitor pairs, not nodes* · *Separate the lanes* · *Keep the chip* | `CLOSING · EVIDENCE-LINKED` |
