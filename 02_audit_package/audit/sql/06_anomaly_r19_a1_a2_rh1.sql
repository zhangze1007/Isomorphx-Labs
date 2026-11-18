-- =====================================================================
-- 06_anomaly_r19_a1_a2_rh1.sql  --  endpoint substitution (R19, Sec. 4.8),
-- anomaly-rule checks (A1, A2, Sec. 5.1), rejected RH1 (Sec. 6)
-- Expected values are annotated above each query (all verified).
-- =====================================================================

-- (a) R19 endpoint substitution counts.  Expected:
--     rows_total = 10,000,000; first_mismatch = 498,399 (4.98%);
--     last_mismatch = 499,265 (4.99% -- the original dossier printed 5.01%);
--     both = 24,693 (0.247%); of first mismatches: endpoint absent from the
--     path entirely 99.59%, country differs 95.17%; composition Direct 63.2%,
--     QFLAG=N 7.7% (flat mismatch rates across type and continuity)
WITH t AS (SELECT ORDERING_BIC8 AS ob, BENEFICIARY_BIC8 AS bb, BIC8_PATH AS p,
                  len(string_split(p, ';')) AS nseg, string_split(p, ';') AS segs,
                  TRANSACTION_TYPE_CODE AS tt, CONTINUITY_QFLAG AS q FROM payments),
s AS (SELECT *, split_part(p, ';', 1) AS fseg, split_part(p, ';', nseg) AS lseg,
             CASE WHEN split_part(p, ';', 1) <> ob AND split_part(p, ';', nseg) <> bb
                  THEN 1 ELSE 0 END AS both_mm,
             CASE WHEN split_part(p, ';', 1) <> ob THEN 1 ELSE 0 END AS fmm FROM t)
SELECT count(*) AS rows_total, sum(fmm) AS first_mismatch,
       sum(CASE WHEN lseg <> bb THEN 1 ELSE 0 END) AS last_mismatch,
       sum(both_mm) AS both_mismatch,
       round(100.0 * sum(fmm) / count(*), 2) AS first_pct,
       round(100.0 * sum(CASE WHEN lseg <> bb THEN 1 ELSE 0 END) / count(*), 2) AS last_pct,
       round(100.0 * sum(both_mm) / count(*), 3) AS both_pct,
       round(100.0 * sum(CASE WHEN fmm = 1 AND list_position(segs, ob) IS NULL THEN 1 ELSE 0 END)
             / sum(fmm), 2) AS first_mm_absent_pct,
       round(100.0 * sum(CASE WHEN fmm = 1 AND substr(fseg, 5, 2) <> substr(ob, 5, 2) THEN 1 ELSE 0 END)
             / sum(fmm), 2) AS first_mm_country_diff_pct,
       round(100.0 * sum(CASE WHEN fmm = 1 AND tt = 'Direct' THEN 1 ELSE 0 END)
             / sum(fmm), 1) AS first_mm_direct_pct,
       round(100.0 * sum(CASE WHEN fmm = 1 AND q = 'N' THEN 1 ELSE 0 END)
             / sum(fmm), 1) AS first_mm_qflagN_pct
FROM s;

-- (b) A1 ROMANCE multiplicity buckets.  Expected per multiplicity 2..8:
--     victim_accounts = victim_mule_pairs = 61 / 95 / 64 / 71 / 74 / 66 / 69
--     (500 pairs total; 2,476 payments total - the original dossier's
--     "buckets 61-74 pairs each" missed the 95-pair bucket)
SELECT c AS multiplicity, count(DISTINCT ORDERING_ACCOUNT) AS victim_accounts,
       count(*) AS victim_mule_pairs
FROM (SELECT ORDERING_ACCOUNT, BENEFICIARY_ACCOUNT, count(*) AS c
      FROM payments WHERE ANOMALY_TYPE = 'ROMANCE_SCAM' GROUP BY 1, 2)
GROUP BY 1 ORDER BY 1;

-- A1 closed-loop check: unlabeled payments between scam pairs.  Expected: 0
WITH scam AS (SELECT DISTINCT ORDERING_ACCOUNT AS o, BENEFICIARY_ACCOUNT AS b
              FROM payments WHERE ANOMALY_TYPE = 'ROMANCE_SCAM')
SELECT count(*) AS unlabeled_rows_between_scam_pairs
FROM payments p JOIN scam s ON p.ORDERING_ACCOUNT = s.o AND p.BENEFICIARY_ACCOUNT = s.b
WHERE p.ANOMALY_TYPE IS NULL;

-- (c) A2 CEO twin payments under two key definitions.  Expected:
--     strict (pair + currency + amount, as the dossier states the check): 0 rows
--     loose (pair + currency): 2 rows - CHF CH->DE $15,385.92 (Covered) and
--     CHF CH->XK $40,634.30 (Indirect); see A2_loose_key_twin_rows.csv
WITH ks AS (SELECT DISTINCT ORDERING_ACCOUNT AS o, BENEFICIARY_ACCOUNT AS b,
                   CURRENCY_CODE AS c, USD_AMOUNT AS a
            FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM'),
kl AS (SELECT DISTINCT ORDERING_ACCOUNT AS o, BENEFICIARY_ACCOUNT AS b, CURRENCY_CODE AS c
       FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM')
SELECT 'pair+currency+amount (strict, as stated)' AS key_definition,
       count(*) AS unlabeled_twin_rows
FROM payments p JOIN ks k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                AND p.CURRENCY_CODE = k.c AND p.USD_AMOUNT = k.a
WHERE p.ANOMALY_TYPE IS NULL
UNION ALL
SELECT 'pair+currency (loose; ignores amount)', count(*)
FROM payments p JOIN kl k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                AND p.CURRENCY_CODE = k.c
WHERE p.ANOMALY_TYPE IS NULL;

-- A2 loose-key rows detail.  Expected: 2 rows, different amounts (so not
-- duplicates in any byte-identical sense)
WITH kl AS (SELECT DISTINCT ORDERING_ACCOUNT AS o, BENEFICIARY_ACCOUNT AS b, CURRENCY_CODE AS c
            FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM')
SELECT p.EPOCH_SECONDS, p.CURRENCY_CODE, p.USD_AMOUNT, p.ORDERING_ACCOUNT, p.BENEFICIARY_ACCOUNT,
       p.TRANSACTION_TYPE_CODE
FROM payments p JOIN kl k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                AND p.CURRENCY_CODE = k.c
WHERE p.ANOMALY_TYPE IS NULL ORDER BY p.EPOCH_SECONDS;

-- (d) RH1 beneficiary account-country prefix vs BIC country, two filters.
--     BENEFICIARY_ACCOUNT values start with '_FAKE_'; chars 7-8 are the
--     claimed account-country prefix.  broad = any two letters after the
--     prefix; strict = true IBAN shape [A-Z]{2}[0-9]{2}[A-Za-z0-9]+.
--     Expected match rate (prefix = BIC chars 5-6, uppercased):
--     ACCOUNT_REPLACEMENT_SCAM: broad 269/269 = 1.0000, strict 261/261 = 1.0000
--     (unlabeled): broad 5,484,206 rows -> 0.9992, strict 5,401,702 rows -> 1.0000
--     Either filter: no 'mule in another jurisdiction' signature -> REJECTED.
SELECT coalesce(ANOMALY_TYPE, '(unlabeled)') AS grp,
       count(*) FILTER (WHERE regexp_matches(substr(BENEFICIARY_ACCOUNT, 7), '^[A-Za-z]{2}')) AS broad_n,
       count(*) FILTER (WHERE regexp_matches(substr(BENEFICIARY_ACCOUNT, 7), '^[A-Za-z]{2}')
           AND upper(substr(BENEFICIARY_ACCOUNT, 7, 2)) = substr(BENEFICIARY_BIC8, 5, 2)) AS broad_match,
       count(*) FILTER (WHERE regexp_full_match(substr(BENEFICIARY_ACCOUNT, 7),
                        '[A-Z]{2}[0-9]{2}[A-Za-z0-9]+')) AS strict_n,
       count(*) FILTER (WHERE regexp_full_match(substr(BENEFICIARY_ACCOUNT, 7),
                        '[A-Z]{2}[0-9]{2}[A-Za-z0-9]+')
           AND upper(substr(BENEFICIARY_ACCOUNT, 7, 2)) = substr(BENEFICIARY_BIC8, 5, 2)) AS strict_match
FROM payments GROUP BY 1 ORDER BY 1;
