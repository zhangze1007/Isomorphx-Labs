-- =====================================================================
-- 07_geo_share_r12_r14_a3_a4.sql  --  Covered-share stability (R12, Sec. 4.4
-- and exec summary), party-amount anchors (R14, Sec. 4.6), Covered share by
-- participants (A3), FAT_FINGER threshold bands (A4, Sec. 5.3)
-- Expected values are annotated above each query (all verified).
-- =====================================================================

-- (a) R12: Covered share within non-Direct rows by conversion level.
--     Expected: conv=0 15.80% | conv=1 10.60% | conv=2 11.38% | conv>=3 11.15%
--     (the original dossier's "11.31% vs 11.31% by conversion level" was
--     wrong - the share is NOT flat in conversion level; revised text quotes
--     these four values and keeps "flat across participant counts and QFLAG")
SELECT CASE WHEN CURRENCY_CONVERSION_COUNT = 0 THEN 'conv=0'
            WHEN CURRENCY_CONVERSION_COUNT = 1 THEN 'conv=1'
            WHEN CURRENCY_CONVERSION_COUNT = 2 THEN 'conv=2'
            ELSE 'conv>=3' END AS conv_bucket,
       count(*) AS n_nonDirect,
       sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN 1 ELSE 0 END) AS covered_n,
       round(100.0 * sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN 1 ELSE 0 END)
             / count(*), 2) AS pct_covered
FROM payments
WHERE TRANSACTION_TYPE_CODE <> 'Direct'
GROUP BY 1 ORDER BY 1;

-- (b) R12/A3: Covered share within non-Direct rows by PARTICIPANT_COUNT.
--     Expected (parts 3-8): 11.318 / 11.29 / 11.334 / 11.305 / 11.32 / 11.433
SELECT PARTICIPANT_COUNT AS parts, count(*) AS n_nonDirect,
       sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN 1 ELSE 0 END) AS n_covered,
       round(100.0 * sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN 1 ELSE 0 END)
             / count(*), 3) AS pct_covered
FROM payments
WHERE TRANSACTION_TYPE_CODE <> 'Direct'
GROUP BY 1 ORDER BY 1;

-- (c) R14: party-combination anchors (medians on unlabeled rows) + all-row
--     count shares.  Expected medians (USD): B>B 22,883 | B>C 3,118 |
--     C>B 3,236 | C>C 464; all-row count shares (of 10M, labeled + unlabeled):
--     B>B 56.04% | B>C 15.15% | C>B 6.11% | C>C 22.71%
SELECT ORDERING_TYPE || '>' || BENEFICIARY_TYPE AS combo,
       count(*) FILTER (WHERE ANOMALY_TYPE IS NULL) AS unlabeled_n,
       median(CASE WHEN ANOMALY_TYPE IS NULL THEN USD_AMOUNT END) AS unlabeled_median_usd,
       count(*) AS all_rows_n,
       round(100.0 * count(*) / 10000000, 2) AS all_rows_count_share_pct
FROM payments GROUP BY 1 ORDER BY 1;

-- (d) A4: FAT_FINGER threshold bands (original eda3 D1 boundary convention:
--     upper edge EXCLUSIVE, i_100M-1.39B ends strictly below the genuine max
--     1,395,062,089.32).  Expected:
--     a_<10 134,601/105 0.078% | b 715,250/162 0.0226% | c 2,223,897/114 0.0051%
--     | d 3,442,986/171 0.0050% (the true floor of band labeled-rate; the
--     revised text quotes 0.0050-0.0051% for the $100-$10k bands)
--     | e 2,514,618/270 0.0107% | f 838,507/349 0.0416% | g 122,555/346 0.2823%
--     | h 7,287/261 3.5817% | i 274/138 50.365% | j 25/24 96.0%
--     NOTE: the audit's A4_fatfinger_bands_cutoffs.csv uses a <= boundary on
--     band i (275 rows, 50.18%; j 24/24 = 100%).  Both are internally
--     consistent; the boundary row is the unlabeled genuine max.
SELECT CASE WHEN USD_AMOUNT < 10 THEN 'a_<10'
            WHEN USD_AMOUNT < 100 THEN 'b_10-100'
            WHEN USD_AMOUNT < 1000 THEN 'c_100-1k'
            WHEN USD_AMOUNT < 10000 THEN 'd_1k-10k'
            WHEN USD_AMOUNT < 100000 THEN 'e_10k-100k'
            WHEN USD_AMOUNT < 1000000 THEN 'f_100k-1M'
            WHEN USD_AMOUNT < 10000000 THEN 'g_1M-10M'
            WHEN USD_AMOUNT < 100000000 THEN 'h_10M-100M'
            WHEN USD_AMOUNT < 1395062089.32 THEN 'i_100M-1.39B(rest_max)'
            ELSE 'j_>1.39B' END AS band,
       count(*) AS n,
       sum(CASE WHEN ANOMALY_TYPE = 'FAT_FINGER_MISTAKE' THEN 1 ELSE 0 END) AS fatfinger_n,
       round(100.0 * sum(CASE WHEN ANOMALY_TYPE = 'FAT_FINGER_MISTAKE' THEN 1 ELSE 0 END)
             / count(*), 4) AS pct_of_band_labeled,
       round(100.0 * sum(CASE WHEN ANOMALY_TYPE = 'FAT_FINGER_MISTAKE' THEN 1 ELSE 0 END)
             / 1940, 2) AS pct_of_all_fatfinger
FROM payments GROUP BY 1 ORDER BY 1;

-- (e) FAT_FINGER concentration above $100k (A4 evidence line).  Expected:
--     1,118 / 1,940 FF rows = 57.6% at >= $100k, vs 9.7% of ALL rows at
--     >= $100k (968,648 / 10,000,000); the original "57.5% vs 9.5%" is
--     corrected to "57.6% vs 9.7%" with these explicit denominators.
SELECT (SELECT count(*) FROM payments WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE') AS ff_rows,
       (SELECT count(*) FROM payments WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE'
          AND USD_AMOUNT >= 100000) AS ff_ge_100k,
       round(100.0 * (SELECT count(*) FROM payments
                        WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE' AND USD_AMOUNT >= 100000)
             / (SELECT count(*) FROM payments WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE'), 2)
             AS ff_ge_100k_pct,
       (SELECT count(*) FROM payments WHERE USD_AMOUNT >= 100000) AS all_ge_100k,
       round(100.0 * (SELECT count(*) FROM payments WHERE USD_AMOUNT >= 100000) / 10000000, 2)
             AS all_ge_100k_pct;
