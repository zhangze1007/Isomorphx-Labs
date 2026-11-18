# Real-World Research Register — UMDAC Datathon 2026 Business Insight Assessment

**Built:** 2026-11-17 · **Companion to:** `02_FINDING_BY_FINDING_ASSESSMENT.md`
**Dataset reminder:** the dataset under analysis is **synthetic** ("fictitious payment data", disclaimer field in the CSV header). Every statistic quoted from it describes behaviour the synthetic generator encodes — never real SWIFT-network statistics. External sources below are used only to (a) show that a real-world equivalent of each observed behaviour exists, and (b) anchor business interpretation in recognised industry mechanisms.

---

## 1. Research methodology (what was actually done)

1. General web search was **unavailable in this session** (search API returned HTTP 402; public search engines returned bot-challenges). All verification therefore used **direct fetches of institutional pages** (bis.org, ic3.gov, ftc.gov) and **Wayback Machine captures** for bot-blocked sites (fatf-gafi.org, swift.com).
2. For every source we recorded: exact title, author/institution, publication date where shown, URL, the relevant section/quote, the finding it supports, and how it was verified.
3. **Verification statuses used:**
   - `VERIFIED (direct)` — page fetched live in this session; quote taken from the fetched text.
   - `VERIFIED (Wayback)` — live site blocks automated access; the exact URL (or its capture) fetched via web.archive.org on 2026-11-17; quote taken from the capture.
   - `URL VERIFIED (existence)` — the URL returns HTTP 200 but its content is a PDF the session tooling cannot read; existence confirmed, **content not machine-read**.
   - `UNVERIFIED` — could not be located or fetched in this session; listed only as a candidate for the team to check. **Not relied upon anywhere in this assessment.**
4. No quotation, date, or page number has been invented. Where a date is not displayed on the source page, it is marked `(date not displayed on page — confirm from document cover)`.

---

## 2. Verified source register

### SRC-01 · FBI IC3 — Business Email Compromise (BEC) topic page
- **Institution:** Internet Crime Complaint Center (IC3), Federal Bureau of Investigation
- **Title:** Business Email Compromise (BEC)
- **Date:** no date on page (living topic page) → APA "n.d."
- **URL:** https://www.ic3.gov/CrimeInfo/BEC
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant section (quoted):** "Business Email Compromise (BEC) is a sophisticated scam targeting both businesses and individuals performing a transfer of funds. The scam is frequently carried out when a subject compromises legitimate business e-mail accounts through social engineering or computer intrusion techniques resulting in an unauthorized transfer of funds."
- **Also quoted (incident response):** "Contact the originating Financial Institution as soon as fraud is recognized to request a recall or reversal as well as a Hold Harmless Letter or Letter of Indemnity. Requesting a recall and obtaining a Hold Harmless Letter/Indemnification documents as quickly as possible may reduce or eliminate your financial losses."
- **Maps to:** **N04** (CEO scam = real-world BEC mechanism; wire recall window ↔ our CUSTOMER_RECALL type), 4.6 recommendations for N04.

### SRC-02 · FBI IC3 — Elder Fraud topic page
- **Institution:** IC3, FBI
- **Title:** Elder Fraud
- **Date:** no date on page → APA "n.d."
- **URL:** https://www.ic3.gov/CrimeInfo/ElderFraud
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant section (quoted):** "Elder Fraud is considered fraudulent activity targeting individuals aged 60 or older." … "If wire transfers were sent, request a recall and a hold harmless letter from your financial institutions."
- **Maps to:** N03 (romance-scam victim demographics context), N04 recommendation (early recall request).

### SRC-03 · FBI IC3 PSA I-091919-PSA — elder financial exploitation
- **Institution:** IC3, FBI
- **Title:** Perpetrators Use Various Methods to Deceive and Defraud Elderly Victims For Financial Gain
- **Date:** September 19, 2019 (shown on page)
- **URL:** https://www.ic3.gov/PSA/2019/PSA190919
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant quotes:** "millions of elderly Americans fall victim to some type of financial fraud, racking up more than $3 billion in losses annually"; "**Romance Scam:** Perpetrators pose as interested romantic partners through dating websites to capitalize on their elderly victims' desire to find companions."; "If a perpetrator gains access to a device or an account … immediately contact your financial institutions to place protections on your accounts."
- **Maps to:** N03 (real-world equivalent of romance-scam behaviour; trust-building mechanism; recall/contact-bank behaviour).

### SRC-04 · FBI IC3 — Annual Reports index (2023/2024/2025 reports)
- **Institution:** IC3, FBI
- **Title:** Annual Reports (index page); item: 2023 IC3 Annual Report (and 2024, 2025 editions listed)
- **Date:** reports published annually (specific publication date not verified from the index page)
- **URL:** https://www.ic3.gov/AnnualReport/Reports (2023 report file: https://www.ic3.gov/AnnualReport/Reports/2023_IC3Report.pdf)
- **Verification:** URL VERIFIED (existence) — index fetched live; report PDFs return 200 but are not machine-readable in this session. **Do not quote numbers from the reports without opening the PDF.**
- **Maps to:** N03/N04 (annual BEC and confidence-fraud/romance loss statistics — the canonical numbers the team should pull manually before quoting them on a slide).

### SRC-05 · FTC Data Spotlight — romance scam payment patterns (KEY SOURCE for N03)
- **Author:** Emma Fletcher (FTC Division of Consumer and Business Education)
- **Title:** Romance scammers' favorite lies exposed
- **Date:** February 9, 2023 (shown on page)
- **URL:** https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2023/02/romance-scammers-favorite-lies-exposed
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant quotes:**
  - "In 2022, nearly 70,000 people reported a romance scam, and reported losses hit a staggering $1.3 billion. The median reported loss: $4,400."
  - Footnote 10: "the median individual reported loss was $700 when gift cards were identified as the payment method on romance scams. For comparison, the median individual reported losses on other top payment methods were as follows: $10,079 (cryptocurrency), $10,000 (bank transfer or payment), and $650 (payment app or service)."
  - "gift cards were the most frequently reported [method] – 24% of people who reported losing money to a romance scam in 2022 said it was taken using gift cards."
  - "cryptocurrency and bank wires … together … accounted for more than 60% of reported losses to romance scams in 2022."
- **Maps to:** **N03**. Interpretation discipline: real-world romance scams mix **repeated smaller transfers** (gift-card/payment-app medians $650–$700) with **large wires** ($10,000 median). Our synthetic romance median $109.45 sits far below even the gift-card median — consistent with a generator that encodes "many small transfers per victim" rather than one-off large wires. This *supports* "small-amount profile" but **does not support** "high-frequency" (frequency probe: 4.95 rows/account vs 25.57 baseline — see N03 §4.2).

### SRC-06 · FTC Data Spotlight — romance scam record year (context)
- **Author:** FTC (Division staff byline on index; author not shown on item fetched)
- **Title:** Reports of romance scams hit record highs in 2021
- **Date:** February 10, 2022 (shown on index page)
- **URL:** https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2022/02/reports-romance-scams-hit-record-highs-2021
- **Verification:** URL VERIFIED via FTC Data Spotlight index fetched live (item itself not opened in this session — open before quoting figures)
- **Maps to:** N03 (trend context only).

### SRC-07 · BCBS — Principles for operational resilience (KEY SOURCE for N02)
- **Institution:** Basel Committee on Banking Supervision (BCBS), Bank for International Settlements
- **Title:** Principles for operational resilience
- **Date:** 31 March 2021 (shown on page)
- **URL:** https://www.bis.org/bcbs/publ/d516.htm (PDF: https://www.bis.org/publications/202103-guidelines-principles-operational-resilience.pdf)
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant quote (landing page):** "The principles aim to strengthen banks' ability to withstand operational risk-related events that could cause significant operational failures or wide-scale disruptions in financial markets, such as pandemics, cyber incidents, technology failures or natural disasters."
- **Related (linked from same page, existence verified):** BCBS, *Principles for the sound management of operational risk* (revised), https://www.bis.org/bcbs/publ/d515.htm
- **Maps to:** **N02** (fat-finger mistakes are operational-risk events; extreme-tail exposure justifies resilience-style controls: critical-transaction limits, four-eyes checks, kill switches). Also supports the general "operational risk + resilience" frame used for F-series governance recommendations.

### SRC-08 · CPMI — G20 cross-border payments roadmap monitoring (KEY SOURCE for N05 context)
- **Institution:** Committee on Payments and Market Infrastructures (CPMI), Bank for International Settlements
- **Authors:** Thomas Lammer, Fanni Leppanen, Federico Semorile
- **Title:** Enhancing cross-border payments step by step: insights from the 2025 monitoring survey (CPMI Briefs No 13)
- **Date:** 27 May 2026 (shown on page)
- **URL:** https://www.bis.org/publications/cpmi-brief-13-enhancing-cross-border-payments-step-step-insights-2025-monitoring-survey
- **Verification:** VERIFIED (direct), 2026-11-17
- **Relevant quotes:** "The G20 Roadmap for enhancing cross-border payments aims to make cross-border payments cheaper, faster, more inclusive and more transparent."; Highlights: "Expanded access to payment systems, extended operating hours and interoperability by design form the foundation for enhanced cross-border payment services."; "While it is unlikely that the G20 targets will be fully met by 2027…"
- **Maps to:** **N05** (speed/duration is a global policy priority → duration gradients matter operationally), N06 (operating-hours extension as industry direction — weak, context only), S03/S16 framing.

### SRC-09 · CPMI — retail payment trends brief (weak/context only)
- **Institution:** CPMI, BIS
- **Authors:** Chakree Aksonthung, Anneke Kosse, Ismail Mustafi
- **Title:** Tap a card, pay by phone, but cash still holds its own (CPMI Briefs No 12; 2024 Red Book statistics)
- **Date:** 27 April 2026 (shown on publications list)
- **URL:** https://www.bis.org/publications/202604-commentary-red-book
- **Verification:** URL VERIFIED via CPMI publications list fetched live (item not opened — open before quoting)
- **Maps to:** N06 (industry statistics show systematic calendar patterns in payment activity; **not** a weekend-risk benchmark — used only as "calendar patterns are an industry-normal phenomenon" context).

### SRC-10 · FATF — Guidance on Correspondent Banking Services (KEY SOURCE for N07/N01)
- **Institution:** Financial Action Task Force (FATF)
- **Title:** Guidance on Correspondent Banking Services (page title: "Guidance on Correspondent Banking"; document file: `Guidance-Correspondent-Banking-Services.pdf`)
- **Date:** page shows no date; commonly cited as October 2016 — **date UNVERIFIED in this session (confirm from PDF cover)**
- **URL (page):** https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Correspondent-banking-services.html
- **URL (PDF):** https://www.fatf-gafi.org/content/dam/fatf-gafi/guidance/Guidance-Correspondent-Banking-Services.pdf.coredownload.pdf
- **Verification:** VERIFIED (Wayback) — live site blocks automated access; page content captured 2023-01-18 and 2025-01-22, fetched 2026-11-17 via web.archive.org
- **Relevant quotes (from capture):** "Correspondent Banking relationships are essential in the global payment system and vital to international trade and the global economy as a whole…"; "financial institutions have increasingly decided to avoid, rather than to manage, possible money laundering or terrorist financing risks… This so-called 'de-risking' practice has negatively impacted correspondent banking… De-risking can result in financial exclusion, less transparency and greater exposure to money laundering and terrorist financing risks."; "Since June 2015, the FATF has clarified the application of the risk-based approach to correspondent banking relationships."
- **Maps to:** **N07** (correspondent relationships are the unit of the system → pair/relationship-level view is industry-aligned; wholesale exit risks transparency), **N01** (risk-based approach implies managing risk across relationships, not relying on payment-type segmentation).

### SRC-11 · SWIFT — Swift GPI service page (KEY SOURCE for N05/N04 recall)
- **Institution:** SWIFT (Society for Worldwide Interbank Financial Telecommunication)
- **Title:** Swift GPI — The new norm in cross-border payments
- **Date:** page is living; content captured 4 November 2024
- **URL:** https://www.swift.com/our-solutions/swift-gpi
- **Verification:** VERIFIED (Wayback) — live site returns HTTP 403 to automated fetch; capture of 2024-11-04 fetched 2026-11-17 via web.archive.org
- **Relevant quotes (from capture):** "financial institutions are now sending and receiving funds quickly and securely to anyone, anywhere in the world, with **full transparency over where a payment is at any given moment**."; KPI tiles: "$300+ bn Sent every day on gpi", "4,000+ Financial institutions signed up", "150+ currencies Used to send gpi payments"; service lists include **"Stop and recall"** under pre/post-transaction services and "Universal credit confirmations" under transactional services; news item: "J.P. Morgan: Stop and recall service boosts efficiency and reduces risk" (21 September 2021); "New Swift Go service transforms low-value cross-border payments" (27 July 2021).
- **Maps to:** **N05** (industry treats per-payment transparency/tracking as the standard — hidden hops are exactly the visibility gap this infrastructure addresses), **N04** (stop-and-recall is a real operational counterpart to our CUSTOMER_RECALL label), general "gpi transparency" framing in S02.

---

## 3. Candidate sources NOT verified (not relied upon — listed for completeness)

| Candidate | Why it matters (potential) | Status & reason |
|---|---|---|
| FinCEN Advisory FIN-2016-A003, *Advisory to Financial Institutions on Business Email Compromise* | Canonical BEC advisory for banks (detect/recall/report steps) | **UNVERIFIED** — FinCEN site redesigned; every known URL path (direct + archive attempts on `/sites/default/files/advisory(ies)/…`) returned 404 on 2026-11-17. Team should locate the current FinCEN advisory page manually. Do not quote it in slides until verified. |
| BIS/CPMI, *Correspondent services data* (descriptive statistics on the correspondent banking system, ~2020) | Chain length / cost / duration benchmark for N05; network concentration benchmark for N07 | **UNVERIFIED** — BIS search UI is a JS application (no server-rendered results); the publication page could not be located from the CPMI list in-session. Candidate worth a manual lookup. |
| Bech, M. & Atalay, E. (2010), *The topology of the federal funds network*, Physica A 389(22) | Peer-reviewed network-topology analogue for N07 (no dominant hub, skewed degrees) | **UNVERIFIED** — publisher paywall; not fetched. Also Soramäki et al. (2007), *The topology of interbank payment flows*, Physica A 365(2). |
| Widely reported operational-error events (e.g., the 2005 Mizuho Securities–J-Com fat-finger trade; several bank payment-ordering errors) | Colour/examples for N02 | **UNVERIFIED** — none fetched in-session; presentations should either verify a specific report first or keep examples generic ("industry documents fat-finger events", citing SRC-07's operational-risk frame instead). |
| FTC, *Who's who in scams: a spring roundup* (May 24, 2024) and *Scammers prefer gift cards* (Dec 8, 2021) | Additional small-transfer payment-method context for N03 | **URL VERIFIED (existence)** from the FTC Data Spotlight index fetched live; items not opened. Open before quoting. |

---

## 4. Finding ↔ source mapping (summary)

| Finding | Verified sources | Strength of external support |
|---|---|---|
| N01 | SRC-10 (FATF risk-based approach) | Medium — supports "manage risk across relationships, not by payment type"; the negative result itself is dataset-derived |
| N02 | SRC-07 (BCBS operational resilience), SRC-08 (operational context) | Medium-strong — operational-risk frame verified; specific fat-finger events unverified |
| N03 | SRC-05 (FTC, verified full text), SRC-03 (IC3 PSA), SRC-02, SRC-04, SRC-06 | **Strong** — mechanism, victim channel, payment-method mix and medians all verified |
| N04 | SRC-01 (IC3 BEC, verified full text), SRC-11 (stop & recall), SRC-04 | **Strong** — BEC mechanism + recall process verified; FinCEN advisory unverified |
| N05 | SRC-08 (CPMI Brief 13), SRC-11 (Swift GPI transparency) | Medium — speed/transparency priority verified; chain-length statistics unverified |
| N06 | none direct (SRC-09 context only) | Weak — honest "no direct benchmark found" ; conclusion stays dataset-derived |
| N07 | SRC-10 (FATF correspondent guidance), SRC-08 (weak) | Medium — relationship-essence and de-risking verified; topology literature unverified |
| F-series | SRC-07 (operational risk for F05 hazard/governance), SRC-08 (methodology context) | Light — mostly self-contained audit results |
| N08–N10 | — | Not researched in depth (AWAITING VALIDATION — see 02 §C) |

## 5. Use rules applied in this assessment

1. Verified sources anchor the **real-world mechanism** behind each observed pattern (e.g., "CEO scam ↔ BEC", "hidden hops ↔ payment-transparency gap").
2. No dataset statistic is ever blended into a source's numbers: synthetic medians ($109.45, $20,602, $260,241) are always presented **alongside** real-world figures (SRC-05), never *as* real-world figures.
3. Unverified candidates appear only in this register with an explicit status, and are **never cited** inside `02_FINDING_BY_FINDING_ASSESSMENT.md` or the slide handover as support.
4. Where external data *contradicts* a tempting narrative (e.g., romance scams being "high-frequency"), the conflict is documented (N03 §4.4) rather than smoothed over — consistent with the evidence-hierarchy rule (dataset/validation outputs first, narratives last).
