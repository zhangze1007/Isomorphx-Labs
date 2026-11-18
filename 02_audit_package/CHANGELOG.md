# Changelog — Revised Dossier Build

**Scope.** This changelog itemizes every correction applied to produce
`UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx` from the original
`UMDAC_Datathon2026_Rule_Reconstruction_Dossier.docx`. The original file was
**not modified** (SHA-256 `BC14E55025F04BEC7E9D072D43644A103AB3F2B4594FDA882A334C47C23E4D39`,
666,824 bytes, re-verified at packaging time). Every revised number was
re-computed on the full 10,000,000-row DuckDB table; supporting queries live in
`audit/sql/` and their outputs in `audit/evidence/`.

**ID conventions.** `I-n` = correction (position + before/after + basis).
`R11` / `H13` = rule-level closures. `EXTRA-n` = chart-title corrections.
Decisions requested and approved by the user are marked **[user decision]**.

---

## I-series corrections

| ID | Location | Before | After | Basis |
|----|----------|--------|-------|-------|
| I-1 | §1 exec "Covered vs Indirect"; §4.4 R12 Magnitude; §4.4 para; fig04 caption; H08 | "constant 11.31% regardless of participants, conversions, continuity or geography"; "11.31% vs 11.31% by conversion level"; "9.7–17.4% across middle-bank geographies" | flat **across participant counts and QFLAG only**; conversion-level values **15.80 / 10.60 / 11.38 / 11.15%** (conv 0/1/2/≥3); geographic claim **removed, no replacement** **[user decision]** | audit/sql/07 (a); `R12_covered_share_by_conversion_level.csv` |
| I-2 | §4.4 para; H09; §9; fig03 caption | fingerprint "conv 0: 365 vs 134; conv 1: 297 vs 98; conv 2: 279 vs 84 s"; "gap converges to ~0 for participants ≥ 4" | fingerprint **362 vs 134; 298 vs 96; 279 vs 83 s**; **crossover −4 s at parts=5, −118 s at parts=8** (H09 "+201 s at parts=3 (288 vs 87)") | audit/sql/04 (d),(e); `R13_duration_ladder_definitions.csv` |
| I-3 | §4.5 R13 Magnitude; §4.5 para; fig03 caption | "5>591 s"; "12>2,509 s"; "14>2,660 s"; "not by the type label itself once participants are controlled for" | "5>587–591 s (pooled 590)"; "12>2,508.5 s (n=36)"; "14>2,126–3,564 s (pooled 2,660)"; "type label matters only at small participant counts" | audit/sql/04 (a)–(c); `R13_duration_ladder_definitions.csv` |
| I-4 | §4.1 R7 row | "range 4 - 21,649 s" | "range **2 - 21,649 s**" **[user decision: minimum = 2 s, retaining the unexplained original "4 s" as history]** | audit/sql/01 (R7); `R7_duration_min_tail.csv` (2,098 rows at 2 s; max row 21,649 s, Indirect, 21 parts, 15 conv) |
| I-5 | §3 audit table; §4.7 R15 | "92 days; April contributes only its final 2 days (6,161 payments)" | "**93 distinct calendar days**; April contributes only its final **1 day** (2023-04-30; 6,161 payments)" | audit/sql/05 (a),(b); `R15_window_calendar.csv` |
| I-6 | §4.7 R16 | "Mon-Fri 1.70–1.83M/day" | "Mon-Fri **1.70–1.83M window totals** (13–14 occurrences each)" — the numbers are totals, not per-day averages | audit/sql/05 (c),(d); `R16_day_of_week_counts.csv` |
| I-7 | fig09 chart label + caption | "Apr (2 days)" / "final 2 days" | "Apr (1 day)" / "final 1 day (2023-04-30)" | same as I-5 |
| I-8 | §4.2 corollary bullet; H07 | "78.65% of multi-bank payments sit exactly at equality" | "**68.90% of non-Direct payments** sit exactly at equality (2,533,395 of 3,676,720; 78.65% across all 10M rows)" | audit/sql/02 (c); `R11_conv_equality_rate.csv` |
| I-9 | H08 | "CONFIRMED — flat across all tested splits" | "**PARTIAL** — flat across participants/QFLAG; 15.8/10.6/11.4/11.2% by conv level" | same as I-1 |
| I-10 | §4.6 R14 Magnitude | medians only | adds all-row count shares **56.04 / 15.15 / 6.11 / 22.71%** (B>B / B>C / C>B / C>C) | audit/sql/07 (c); `R14_party_combo_counts_and_medians.csv` |
| I-11 | §4.8 R19 | "last-entry mismatch 499,265 (5.01%)" | "499,265 (**4.99%**)" (first 4.98%, both 0.247% unchanged and verified) | audit/sql/06 (a); `R19_endpoint_mismatch_counts.csv` |
| I-12 | §5.1 A1 Magnitude | "per-multiplicity buckets 61–74 pairs each" | "per-multiplicity buckets **61/95/64/71/74/66/69 pairs**" (the 95-pair bucket was outside the stated range) | audit/sql/06 (b); `A1_romance_multiplicity_buckets.csv` |
| I-13 | §5.1 A2 Magnitude; stale claim | "2 unlabeled twin payments dataset-wide" | "**0** unlabeled twin payments under the stated key (pair + currency + amount); **2** rows share a CEO pair once the amount is dropped from the key (loose key: CHF CH→DE $15,385.92; CHF CH→XK $40,634.30)" | audit/sql/06 (c); `A2_unlabeled_twin_keys.csv`, `A2_loose_key_twin_rows.csv` |
| I-14 | §5.1 A3 Magnitude | "duration, type and geography all at baseline" | "duration **571 s vs 56 s baseline is the only elevated stat** (see RH4); type and geography flat" (removes the internal contradiction with RH4) | audit/sql/06; RH4 row (verified correct, kept) |
| I-15 | §5.1 A4 Magnitude; H22 | "57.5% above $100k vs 9.5% baseline"; "<$10: 0.078% vs 0.0051%" | "**57.6% ≥ $100k vs 9.7% of all rows**" (denominators explicit: 1,118/1,940 FF rows; 968,648/10,000,000 rows); tail comparator "**0.0050–0.0051% in the $100–$10k bands**" | audit/build/v8d; `FF_concentration_above_100k.csv`; audit/sql/07 (d),(e) |
| I-16 | §6 RH1 Magnitude | single broad-prefix result | **dual filter**: broad two-letter-prefix (269 rows → 1.0000; unlabeled 5,484,206 → 0.9992) **and strict IBAN-format** `[A-Z]{2}[0-9]{2}[A-Za-z0-9]+` (261 rows → 1.0000; unlabeled 5,401,702 → 1.0000); both filters defined **[user decision: keep both, both defined]** | audit/sql/06 (d); `RH1_broad_vs_strict.csv`; H21 note added |
| I-17 | §4.3 residual paragraph | "predicted conversions over visible segments alone already reproduce the observed counts exactly ... (correlation ...)" | rewritten as a **bounded residual model**: r = observed − predicted is always in [0, hidden hops] (0 violations of either bound, 767,204 rows; mean 0.8741, median 1, max 4); 321,148 rows have no visible adjacent pair; **'...' marker count == hidden-hop count on every gapped row (0 exceptions)** — one marker per hidden hop | audit/sql/03 (a)–(c); `R11_residual_gapped_paths.csv`, `R4_dots_vs_extra_gapped.csv` |
| I-18 | §8 inventory | original filename only | row 1 → revised filename + note; **new row for the audit package** (evidence, SQL, build scripts, changelog, manifest) | packaging |
| I-19 | §9 limitations (2 bullets) | "hidden-hop FX inferred statistically ..."; "+200 s signature converges at participants ≥ 4" | bounded residual model wording; "signature **disappears beyond participants ≥ 5** (crossover −4 s at 5, −118 s at 8)" | same as I-2/I-17 |
| I-20 | Appendix A.3 | map CSV read with default pandas options (the `'NA'` row silently became NaN and dropped out of the top-15 table) | `keep_default_na=False`; derivation note now states: all 228 endpoint countries covered, **only ER unmapped → '?' sentinel**, 'NA' → NAD hazard, NR tie resolved alphabetically, 3-row EUR sensitivity exported | audit/build/v8c; `R11_map_coverage_NA_ER.csv` |

## Rule-level items

| ID | Statement | Audit result | Disposition in revised text |
|----|-----------|--------------|------------------------------|
| R11 | FX rule (visible paths) | Under the adopted alphabetical NR tie-break and '?'-sentinel semantics: **0 exceptions on all 9,232,796 visible rows; Σpred = Σobs = 12,045,967**. Under the as-exported EUR map: exactly **3 rows** (0.0000325%), exported. The original run was internally inconsistent — F2 exported NR→EUR, F1/F3 resolved the tie as AUD, and a verbatim DuckDB 2.0 rerun flips the resolution direction (hash-order-dependent). | Status **EXACT** retained; new "Tie and edge-case disclosure" paragraph in §4.2; exec bullet parenthetical; H05 parenthetical; A.3 note. |
| H13 | Third-currency invoicing (Direct conv=0) | **13,713 rows under BOTH tie conventions** (the interim "13,711" was a pandas `'NA'`-parsing artifact, not a data fact). | §4.2 paragraph value confirmed 13,713; "(both NR tie conventions)" added to H13. |

## Chart-title corrections (EXTRA)

| ID | Chart | Before | After |
|----|-------|--------|-------|
| EXTRA-1 | fig03 | "the count of involved banks, not the label, drives duration" | "hop count dominates; the type label matters only at small participant counts" |
| EXTRA-2 | fig04 | "flat across participants, conversions, QFLAG and geography" | "flat across participants and QFLAG (but not conversion levels: 15.8% conv=0 vs 10.6% conv=1)" |

Also: fig09 label "Apr (2 days)" → "Apr (1 day)" (logged as I-7). Revised charts
are regenerated into the package `charts/` directory; original chart files are
untouched.

## User decisions applied (register)

1. **R12 geographic claim** — removed entirely, no replacement (the conv-level
   evidence replaced the false "flat by conversion level" claim instead).
2. **RH1** — broad-prefix result retained **and** strict IBAN-format result
   added; both filters defined in the text.
3. **NR tie** — one deterministic **alphabetical** tie-break used everywhere,
   with the 1 EUR / 1 AUD tie and the 3-row EUR sensitivity disclosed.
4. **R7 minimum** — 2 s adopted; the unexplained original "4 s" is retained as
   history in the changelog only, not in the dossier.

## Verified-unchanged (audit re-confirmed the original values)

R1–R6, R8–R10 identities; R4 hidden-hop distribution (708,037 / 54,648 /
4,188 / 302 / 28 / 1 — "+6" max confirmed); R5 228 countries / 0 format
failures; R14 medians and volume shares; R17 month effect (119.7k / 165.5k /
118.4k weekday per-day); R18 hour-of-day; R19 absent-in-path 99.6% and
country-diff 95% and flat composition (63.2% Direct / 7.7% QFLAG=N); A1
medians ($109 vs $464; 1,148 s) and closed loop (0 unlabeled between-pair
rows); A5; RH2 (53 s vs 56 s); RH3; RH4 (571 s vs 56 s; $3,977 vs $3,663);
§2.3 parsing notes; §2.4 cross-team aggregates; A4 band lift-off 50.4% / 96%
(consistent with the original D1 banding — see MANIFEST boundary note).
