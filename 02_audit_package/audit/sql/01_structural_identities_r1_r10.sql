-- =====================================================================
-- 01_structural_identities_r1_r10.sql  --  dossier Sec. 4.1, rules R1-R10
-- All queries hold on the FULL 10M-row table `payments` (no sampling).
-- Expected results are given as a comment above each query.
-- See README.md for how to run and for semantics notes.
-- =====================================================================

-- R1: Direct <=> PARTICIPANT_COUNT = 2.  Expected: direct_n = parts2_n = 6,323,280; violations = 0
SELECT sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Direct' THEN 1 ELSE 0 END) AS direct_n,
       sum(CASE WHEN PARTICIPANT_COUNT = 2 THEN 1 ELSE 0 END) AS parts2_n,
       sum(CASE WHEN (TRANSACTION_TYPE_CODE = 'Direct') <> (PARTICIPANT_COUNT = 2)
                THEN 1 ELSE 0 END) AS violations
FROM payments;

-- R2: QFLAG='N' <=> path contains '...'.  Expected: qflag_n = has_dots = 767,204; violations = 0
SELECT sum(CASE WHEN CONTINUITY_QFLAG = 'N' THEN 1 ELSE 0 END) AS qflag_n,
       sum(CASE WHEN strpos(BIC8_PATH, '...') > 0 THEN 1 ELSE 0 END) AS has_dots,
       sum(CASE WHEN (CONTINUITY_QFLAG = 'N') <> (strpos(BIC8_PATH, '...') > 0)
                THEN 1 ELSE 0 END) AS violations
FROM payments;

-- R3: QFLAG='Y' <=> visible segments = PARTICIPANT_COUNT.
-- Expected: n = 9,232,796; violations = 0
WITH v AS (SELECT PARTICIPANT_COUNT AS parts, len(string_split(BIC8_PATH, ';')) AS nseg
           FROM payments WHERE CONTINUITY_QFLAG = 'Y')
SELECT count(*) AS n, sum(CASE WHEN nseg <> parts THEN 1 ELSE 0 END) AS violations FROM v;

-- R4: QFLAG='N' <=> segments > PARTICIPANT_COUNT, and the number of '...' markers
--     equals the number of hidden hops (extra = nseg - parts).
-- Expected: 6 rows (extra = 1..6; 708,037 / 54,648 / 4,188 / 302 / 28 / 1), dots_mismatch = 0
WITH v AS (SELECT PARTICIPANT_COUNT AS parts,
                  len(string_split(BIC8_PATH, ';')) AS nseg,
                  (len(BIC8_PATH) - length(replace(BIC8_PATH, '...', ''))) / 3 AS dots
           FROM payments WHERE CONTINUITY_QFLAG = 'N')
SELECT nseg - parts AS extra_hops, count(*) AS rows,
       sum(CASE WHEN dots <> (nseg - parts) THEN 1 ELSE 0 END) AS dots_mismatch
FROM v GROUP BY 1 ORDER BY 1;

-- R5: every ORDERING_BIC8 / BENEFICIARY_BIC8 matches ^[0-9]{4}[A-Z]{2}[A-Z0-9]{2}$
--     and chars 5-6 form a bank country; 228 distinct countries over both endpoints.
-- Expected: ord_bad = ben_bad = 0; countries = 228
SELECT sum(CASE WHEN NOT regexp_matches(ORDERING_BIC8, '^[0-9]{4}[A-Z]{2}[A-Z0-9]{2}$')
                THEN 1 ELSE 0 END) AS ord_bad,
       sum(CASE WHEN NOT regexp_matches(BENEFICIARY_BIC8, '^[0-9]{4}[A-Z]{2}[A-Z0-9]{2}$')
                THEN 1 ELSE 0 END) AS ben_bad
FROM payments;
SELECT count(*) AS countries FROM (
    SELECT DISTINCT substr(ORDERING_BIC8, 5, 2) AS cc FROM payments
    UNION SELECT DISTINCT substr(BENEFICIARY_BIC8, 5, 2) AS cc FROM payments);

-- R6: USD_AMOUNT > 0 on all rows.  Expected: violations = 0; range 0.01 .. 15.66e9
SELECT min(USD_AMOUNT) AS mn, max(USD_AMOUNT) AS mx,
       sum(CASE WHEN USD_AMOUNT <= 0 THEN 1 ELSE 0 END) AS violations
FROM payments;

-- R7: TOTAL_DURATION > 0 on all rows.  Expected: violations = 0; range 2 .. 21,649 s
-- (revised dossier: minimum observed duration is 2 s, 2,098 rows at 2 s;
--  the original "4 s" lower bound could not be reproduced - see CHANGELOG I-4)
SELECT min(TOTAL_DURATION) AS mn, max(TOTAL_DURATION) AS mx,
       sum(CASE WHEN TOTAL_DURATION <= 0 THEN 1 ELSE 0 END) AS violations,
       sum(CASE WHEN TOTAL_DURATION = 2 THEN 1 ELSE 0 END) AS rows_at_2s
FROM payments;

-- R8: PARTICIPANT_COUNT >= 2.  Expected: violations = 0; min = 2
SELECT min(PARTICIPANT_COUNT) AS mn,
       sum(CASE WHEN PARTICIPANT_COUNT < 2 THEN 1 ELSE 0 END) AS violations
FROM payments;

-- R9: CURRENCY_CONVERSION_COUNT >= 0.  Expected: violations = 0; min = 0; max = 17
SELECT min(CURRENCY_CONVERSION_COUNT) AS mn, max(CURRENCY_CONVERSION_COUNT) AS mx,
       sum(CASE WHEN CURRENCY_CONVERSION_COUNT < 0 THEN 1 ELSE 0 END) AS violations
FROM payments;

-- R10: ORDERING_TYPE / BENEFICIARY_TYPE in {B, C}.  Expected: exactly 4 rows
SELECT DISTINCT ORDERING_TYPE, BENEFICIARY_TYPE FROM payments ORDER BY 1, 2;
