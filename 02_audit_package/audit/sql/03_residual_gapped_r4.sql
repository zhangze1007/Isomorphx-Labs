-- =====================================================================
-- 03_residual_gapped_r4.sql  --  hidden-hop residual model, Sec. 4.3
--
-- For every gapped (QFLAG='N') row: r = observed conversions - predicted
-- conversions from the VISIBLE segments alone.  Prediction per visible row
-- counts adjacent visible pairs whose home currencies differ, with the
-- '?' sentinel for unmapped countries (only ER; unknown-vs-known = 1).
-- Adopted map: alphabetical NR tie-break (AUD); NA mapped to NAD.
--
-- Expected headline numbers:
--   n = 767,204; neg_r = 0; r > extra = 0; nvp0 = 321,148;
--   min = 0, median = 1, mean = 0.8741, max = 4
-- Sensitivity: treating NA as unmapped ('?' sentinel) leaves every per-row
-- residual identical (0 differing rows) - evidence CSV
-- R11_residual_NA_handling_sensitivity.csv.
-- Also: dots == extra on ALL 767,204 gapped rows (each hidden hop leaves
-- its own '...' marker).
-- =====================================================================

-- (a) residual per gapped row (summary).  Expected: see header above.
WITH v AS (SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs, PARTICIPANT_COUNT AS parts,
                  string_split(BIC8_PATH, ';') AS segs,
                  len(string_split(BIC8_PATH, ';')) AS nseg
           FROM payments WHERE CONTINUITY_QFLAG = 'N'),
x AS (SELECT rid, obs, parts, nseg, segs, unnest(generate_series(1, nseg - 1)) AS i FROM v),
pr AS (SELECT rid, obs, parts, nseg, list_extract(segs, i) AS a,
              list_extract(segs, i + 1) AS b FROM x),
rp AS (SELECT rid, obs, parts, nseg, a, b FROM pr WHERE a <> '...' AND b <> '...'),
per AS (SELECT rp.rid AS rid, count(*) AS nvp,
               sum(CASE WHEN coalesce(h1.home_currency, '?') <> coalesce(h2.home_currency, '?')
                        THEN 1 ELSE 0 END) AS pred
        FROM rp
        LEFT JOIN (SELECT cc, CASE WHEN cc = 'NR' THEN 'AUD' ELSE home_currency END
                          AS home_currency
                   FROM (SELECT substr(ORDERING_BIC8, 5, 2) AS cc,
                                CURRENCY_CODE AS home_currency, count(*) AS n,
                                row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                                   ORDER BY count(*) DESC,
                                                            CURRENCY_CODE ASC) AS rn
                         FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
                   WHERE rn = 1) h1 ON h1.cc = substr(rp.a, 5, 2)
        LEFT JOIN (SELECT cc, CASE WHEN cc = 'NR' THEN 'AUD' ELSE home_currency END
                          AS home_currency
                   FROM (SELECT substr(ORDERING_BIC8, 5, 2) AS cc,
                                CURRENCY_CODE AS home_currency, count(*) AS n,
                                row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                                   ORDER BY count(*) DESC,
                                                            CURRENCY_CODE ASC) AS rn
                         FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
                   WHERE rn = 1) h2 ON h2.cc = substr(rp.b, 5, 2)
        GROUP BY rp.rid)
SELECT count(*) AS n,
       sum(CASE WHEN obs - coalesce(pred, 0) < 0 THEN 1 ELSE 0 END) AS neg_r,
       sum(CASE WHEN obs - coalesce(pred, 0) > nseg - parts THEN 1 ELSE 0 END) AS r_gt_extra,
       sum(CASE WHEN coalesce(nvp, 0) = 0 THEN 1 ELSE 0 END) AS nvp0,
       min(obs - coalesce(pred, 0)) AS mn,
       median(obs - coalesce(pred, 0)) AS md,
       round(avg(obs - coalesce(pred, 0)), 4) AS mean_r,
       max(obs - coalesce(pred, 0)) AS mx
FROM v LEFT JOIN per ON per.rid = v.rid;

-- (b) distribution of hidden hops (extra) among gapped rows.
--     Expected: extra = 1..6 with rows 708,037 / 54,648 / 4,188 / 302 / 28 / 1
--     (92.24% hide exactly one hop); r4's "+6" is the single extra=6 row.
WITH v AS (SELECT len(string_split(BIC8_PATH, ';')) AS nseg, PARTICIPANT_COUNT AS parts
           FROM payments WHERE CONTINUITY_QFLAG = 'N')
SELECT nseg - parts AS extra_hops, count(*) AS rows
FROM v GROUP BY 1 ORDER BY 1;

-- (c) '...' marker count vs extra: expected dots_mismatch = 0 on all rows.
WITH v AS (SELECT PARTICIPANT_COUNT AS parts,
                  len(string_split(BIC8_PATH, ';')) AS nseg,
                  (len(BIC8_PATH) - length(replace(BIC8_PATH, '...', ''))) / 3 AS dots
           FROM payments WHERE CONTINUITY_QFLAG = 'N')
SELECT count(*) AS n,
       sum(CASE WHEN dots <> (nseg - parts) THEN 1 ELSE 0 END) AS dots_mismatch
FROM v;

-- (d) residual by (extra, r) cell - full joint distribution.
--     Key cells: r = 0..extra always populated; nvp = 0 rows (321,148) have no
--     visible adjacent pair, so their residual is the whole observed count.
WITH v AS (SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs, PARTICIPANT_COUNT AS parts,
                  string_split(BIC8_PATH, ';') AS segs,
                  len(string_split(BIC8_PATH, ';')) AS nseg
           FROM payments WHERE CONTINUITY_QFLAG = 'N'),
x AS (SELECT rid, obs, parts, nseg, segs, unnest(generate_series(1, nseg - 1)) AS i FROM v),
pr AS (SELECT rid, obs, parts, nseg, list_extract(segs, i) AS a,
              list_extract(segs, i + 1) AS b FROM x),
rp AS (SELECT rid, obs, parts, nseg, a, b FROM pr WHERE a <> '...' AND b <> '...'),
per AS (SELECT rp.rid AS rid, count(*) AS nvp,
               sum(CASE WHEN coalesce(h1.home_currency, '?') <> coalesce(h2.home_currency, '?')
                        THEN 1 ELSE 0 END) AS pred
        FROM rp
        LEFT JOIN (SELECT cc, CASE WHEN cc = 'NR' THEN 'AUD' ELSE home_currency END
                          AS home_currency
                   FROM (SELECT substr(ORDERING_BIC8, 5, 2) AS cc,
                                CURRENCY_CODE AS home_currency, count(*) AS n,
                                row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                                   ORDER BY count(*) DESC,
                                                            CURRENCY_CODE ASC) AS rn
                         FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
                   WHERE rn = 1) h1 ON h1.cc = substr(rp.a, 5, 2)
        LEFT JOIN (SELECT cc, CASE WHEN cc = 'NR' THEN 'AUD' ELSE home_currency END
                          AS home_currency
                   FROM (SELECT substr(ORDERING_BIC8, 5, 2) AS cc,
                                CURRENCY_CODE AS home_currency, count(*) AS n,
                                row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                                   ORDER BY count(*) DESC,
                                                            CURRENCY_CODE ASC) AS rn
                         FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
                   WHERE rn = 1) h2 ON h2.cc = substr(rp.b, 5, 2)
        GROUP BY rp.rid)
SELECT obs - coalesce(pred, 0) AS r, nseg - parts AS extra, coalesce(nvp, 0) AS nvp,
       count(*) AS rows
FROM v LEFT JOIN per ON per.rid = v.rid
GROUP BY 1, 2, 3 ORDER BY 1, 2, 3;

-- (e) NA-handling sensitivity: residuals are identical whether NA is mapped to
--     NAD (primary) or treated as unmapped ('?' sentinel).
--     Expected: rows_with_different_r = 0.  Run (a) once with the map as-is and
--     once with 'NA' removed from the map subquery (add WHERE cc <> 'NA'), then:
--     SELECT count(*) FROM (
--         SELECT rid, r, extra FROM gres_a EXCEPT SELECT rid, r, extra FROM gres_s);
--     (This comparison is exported as R11_residual_NA_handling_sensitivity.csv.)
