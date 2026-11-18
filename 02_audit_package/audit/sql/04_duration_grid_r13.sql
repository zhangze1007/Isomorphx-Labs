-- =====================================================================
-- 04_duration_grid_r13.sql  --  duration ladder, Sec. 4.5 (R13)
-- Expected values are annotated above each query (all verified on the
-- full 10M-row table).  medians are DuckDB interpolated medians.
-- =====================================================================

-- (a) pooled median TOTAL_DURATION by PARTICIPANT_COUNT (all types).
--     Expected (n / median s): 2: 6,323,280/39 | 3: 2,324,319/126 | 4: 855,386/418
--     | 5: 314,014/590 | 6: 115,701/796 | 7: 42,622/1,033 | 8: 15,481/1,236
--     | ... | 14: 43/2,660
SELECT PARTICIPANT_COUNT AS parts, count(*) AS n, median(TOTAL_DURATION) AS med_dur
FROM payments GROUP BY 1 ORDER BY 1;

-- (b) pooled median by CURRENCY_CONVERSION_COUNT.
--     Expected: 0: 1,086,531/47 | 1: 5,895,841/41 | 2: 2,017,992/181
--     | 5: 73,963/895 | 12: 36/2,508.5 (even-n cell; the original dossier
--     rounded this to 2,509 - revised text quotes 2,508.5 with n)
SELECT CURRENCY_CONVERSION_COUNT AS conv, count(*) AS n, median(TOTAL_DURATION) AS med_dur
FROM payments GROUP BY 1 ORDER BY 1;

-- (c) median by type x participants (the cells quoted in R13).
--     Expected medians: Direct parts=2: 39 | Indirect parts 3-8:
--     87/412/591/802/1,043/1,248 | Covered parts 3-8: 288/445/587/752/941/1,130
--     | parts=14: Indirect 2,126 (n=35), Covered 3,564 (n=8)
SELECT TRANSACTION_TYPE_CODE AS typ, PARTICIPANT_COUNT AS parts, count(*) AS n,
       median(TOTAL_DURATION) AS med_dur
FROM payments GROUP BY 1, 2 ORDER BY 1, 2;

-- (d) parts=3 fingerprint cells (Covered vs Indirect by conversion level).
--     Expected medians: Indirect conv 0/1/2 = 134/96/83;
--     Covered conv 0/1/2 = 362/298/279 -> Covered ~+200 s at 3 participants;
--     the per-type gap crosses over (-4 s at parts=5, -118 s at parts=8).
SELECT TRANSACTION_TYPE_CODE AS typ, CURRENCY_CONVERSION_COUNT AS conv,
       count(*) AS n, median(TOTAL_DURATION) AS med_dur
FROM payments WHERE PARTICIPANT_COUNT = 3 GROUP BY 1, 2 ORDER BY 1, 2;

-- (e) crossover cells: Covered - Indirect median by parts (conv pooled).
--     Expected: parts=5: -4 s (587 vs 591); parts=8: -118 s (1,130 vs 1,248)
SELECT PARTicipant_COUNT AS parts,
       median(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN TOTAL_DURATION END) AS cov_med,
       median(CASE WHEN TRANSACTION_TYPE_CODE = 'Indirect' THEN TOTAL_DURATION END) AS ind_med
FROM payments WHERE TRANSACTION_TYPE_CODE <> 'Direct'
GROUP BY 1 ORDER BY 1;
-- (note: this pooled version differs from the per-type-cell query (c); the
-- dossier quotes the per-type cells at 3 participants and the crossover at 5/8)

-- (f) the maximum-duration row.  Expected: 21,649 s at 21 participants /
--     15 conversions, Indirect (the R7 upper bound; revised R7 lower bound 2 s)
SELECT TOTAL_DURATION, PARTICIPANT_COUNT, CURRENCY_CONVERSION_COUNT, TRANSACTION_TYPE_CODE,
       ORDERING_BIC8, BENEFICIARY_BIC8
FROM payments ORDER BY TOTAL_DURATION DESC LIMIT 5;
