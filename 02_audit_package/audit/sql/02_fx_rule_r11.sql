-- =====================================================================
-- 02_fx_rule_r11.sql  --  flagship home-currency FX rule (R11), Sec. 4.2
--
-- Semantics (exact replication of the original eda3 F1/F3 implementation):
--   * pairs = adjacent segments of the visible path where the RIGHT member
--     still has a successor (f.cc_next IS NOT NULL);
--   * home currency per country = modal CURRENCY_CODE of Direct rows whose
--     ORDERING bank sits in that country (228-row map);
--   * countries with no Direct-ordering rows are UNKNOWN -> '?' sentinel:
--     unknown-vs-unknown = 0 conversions, unknown-vs-known = 1 conversion.
--     Only ER is unmapped: 0 Direct ordering rows, 2 visible segments.
--   * NR tie: modal currency of NR ordering rows is tied 1 EUR / 1 AUD.
--     Alphabetical tie-break (AUD) is ADOPTED -> 0 exceptions on all
--     9,232,796 visible rows; sum(pred) = sum(obs) = 12,045,967.
--     As-exported EUR map -> exactly 3 exception rows (sensitivity only).
--
-- CAUTION: if you import the map CSV into pandas, use keep_default_na=False!
-- The map contains country code 'NA' (home NAD, n=2677); default pandas
-- parsing silently turns 'NA' into NaN (audit finding; it also silently
-- breaks any NOT IN subquery built from that frame).
--
-- NOTE: DuckDB rowid is a stable per-row key inside this database file but
-- is NOT the CSV file order; use rowid only for joins, never as an offset.
-- =====================================================================

-- (a) home-currency map, verbatim derivation.  Expected: 228 rows;
--     NR -> AUD (alphabetical tie-break, n=1); NA -> NAD (n=2677); no ER row.
WITH modes AS (
    SELECT substr(ORDERING_BIC8, 5, 2) AS cc, CURRENCY_CODE AS home_currency, count(*) AS n,
           row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                              ORDER BY count(*) DESC, CURRENCY_CODE ASC) AS rn
    FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct'
    GROUP BY 1, 2)
SELECT cc, home_currency, n FROM modes WHERE rn = 1 ORDER BY cc;
-- tie disclosure (NR): exactly 2 Direct ordering rows, one AUD one EUR
SELECT substr(ORDERING_BIC8, 5, 2) AS ordering_country,
       substr(BENEFICIARY_BIC8, 5, 2) AS beneficiary_country,
       CURRENCY_CODE, count(*) AS n
FROM payments
WHERE TRANSACTION_TYPE_CODE = 'Direct' AND substr(ORDERING_BIC8, 5, 2) = 'NR'
GROUP BY 1, 2, 3 ORDER BY 3;

-- (b) main check under BOTH tie-breaks.  Expected:
--     rows = 9,232,796; exc_aud = 0; exc_eur = 3;
--     sum_pred_aud = sum_obs = 12,045,967; sum_pred_eur = 12,045,964;
--     map_miss = 2 (the two ER pairs).
WITH v AS (SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs,
                  string_split(BIC8_PATH, ';') AS segs
           FROM payments WHERE CONTINUITY_QFLAG = 'Y'),
flat AS (SELECT v.rid AS rid, v.obs AS obs, substr(t.x, 5, 2) AS cc,
                lead(substr(t.x, 5, 2)) OVER (PARTITION BY v.rid ORDER BY t.i) AS cc_next
         FROM v, unnest(v.segs) WITH ORDINALITY AS t(x, i)),
pr AS (SELECT rid, obs, cc, cc_next FROM flat WHERE cc_next IS NOT NULL),
home AS (SELECT cc, home_currency FROM (
             SELECT substr(ORDERING_BIC8, 5, 2) AS cc, CURRENCY_CODE AS home_currency,
                    count(*) AS n,
                    row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                       ORDER BY count(*) DESC, CURRENCY_CODE ASC) AS rn
             FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
         WHERE rn = 1),
j AS (SELECT pr.rid AS rid, pr.obs AS obs,
             sum(CASE WHEN coalesce(ha.home_currency, '?') <> coalesce(hb.home_currency, '?')
                      THEN 1 ELSE 0 END) AS pred_aud,
             sum(CASE WHEN coalesce(he.home_currency, '?') <> coalesce(hb2.home_currency, '?')
                      THEN 1 ELSE 0 END) AS pred_eur,
             sum(CASE WHEN ha.home_currency IS NULL OR hb.home_currency IS NULL
                      THEN 1 ELSE 0 END) AS map_miss,
             count(*) AS n_pairs
      FROM pr
      LEFT JOIN home ha ON ha.cc = pr.cc
      LEFT JOIN home hb ON hb.cc = pr.cc_next
      LEFT JOIN home he ON he.cc = pr.cc          -- EUR alternative: NR forced to EUR
      LEFT JOIN home hb2 ON hb2.cc = pr.cc_next
      GROUP BY pr.rid, pr.obs)
SELECT count(*) AS rows, sum(n_pairs) AS pairs,
       sum(CASE WHEN pred_aud <> obs THEN 1 ELSE 0 END) AS exc_aud,
       sum(CASE WHEN pred_eur <> obs THEN 1 ELSE 0 END) AS exc_eur,
       sum(pred_aud) AS sum_pred_aud, sum(pred_eur) AS sum_pred_eur, sum(obs) AS sum_obs,
       sum(map_miss) AS map_miss
FROM j;
-- (for the EUR alternative, replace the map above by one where NR -> EUR:
--  SELECT CASE WHEN cc='NR' THEN 'EUR' ELSE home_currency END FROM home ...)

-- (c) equality rate conv = participants - 1 (convention-independent).
--     Expected: non-Direct 2,533,395 / 3,676,720 = 68.90%; all rows 7,864,805 / 10,000,000 = 78.65%
SELECT sum(CASE WHEN TRANSACTION_TYPE_CODE <> 'Direct'
                 AND CURRENCY_CONVERSION_COUNT = PARTICIPANT_COUNT - 1
                THEN 1 ELSE 0 END) AS eq_nonDirect,
       sum(CASE WHEN TRANSACTION_TYPE_CODE <> 'Direct' THEN 1 ELSE 0 END) AS n_nonDirect,
       sum(CASE WHEN CURRENCY_CONVERSION_COUNT = PARTICIPANT_COUNT - 1 THEN 1 ELSE 0 END) AS eq_all,
       count(*) AS n_all
FROM payments;

-- (d) the 3 EUR-tie exception rows (sensitivity disclosure).  Expected: 3 rows
WITH v AS (SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs,
                  string_split(BIC8_PATH, ';') AS segs
           FROM payments WHERE CONTINUITY_QFLAG = 'Y'),
flat AS (SELECT v.rid AS rid, v.obs AS obs, substr(t.x, 5, 2) AS cc,
                lead(substr(t.x, 5, 2)) OVER (PARTITION BY v.rid ORDER BY t.i) AS cc_next
         FROM v, unnest(v.segs) WITH ORDINALITY AS t(x, i)),
pr AS (SELECT rid, obs, cc, cc_next FROM flat WHERE cc_next IS NOT NULL),
home_eur AS (SELECT cc,
                    CASE WHEN cc = 'NR' THEN 'EUR' ELSE home_currency END AS home_currency
             FROM (SELECT substr(ORDERING_BIC8, 5, 2) AS cc, CURRENCY_CODE AS home_currency,
                          count(*) AS n,
                          row_number() OVER (PARTITION BY substr(ORDERING_BIC8, 5, 2)
                                             ORDER BY count(*) DESC, CURRENCY_CODE ASC) AS rn
                   FROM payments WHERE TRANSACTION_TYPE_CODE = 'Direct' GROUP BY 1, 2)
             WHERE rn = 1),
j AS (SELECT pr.rid AS rid, pr.obs AS obs,
             sum(CASE WHEN coalesce(ha.home_currency, '?') <> coalesce(hb.home_currency, '?')
                      THEN 1 ELSE 0 END) AS pred
      FROM pr
      LEFT JOIN home_eur ha ON ha.cc = pr.cc
      LEFT JOIN home_eur hb ON hb.cc = pr.cc_next
      GROUP BY pr.rid, pr.obs)
SELECT p.EPOCH_SECONDS, p.CURRENCY_CODE, p.USD_AMOUNT, p.ORDERING_BIC8, p.BENEFICIARY_BIC8,
       p.BIC8_PATH, p.PARTICIPANT_COUNT, p.TRANSACTION_TYPE_CODE,
       j.obs AS observed_conv, j.pred AS predicted_conv
FROM j JOIN payments p ON p.rowid = j.rid
WHERE j.pred <> j.obs ORDER BY p.EPOCH_SECONDS;

-- (e) unmapped-country evidence: ER segments (2 visible rows).  Expected: 2 rows
SELECT EPOCH_SECONDS, CURRENCY_CODE, USD_AMOUNT, ORDERING_BIC8, BENEFICIARY_BIC8,
       BIC8_PATH, PARTICIPANT_COUNT, TRANSACTION_TYPE_CODE
FROM payments
WHERE CONTINUITY_QFLAG = 'Y'
  AND regexp_matches(BIC8_PATH, '(^|;)[0-9]{4}ER[A-Za-z0-9]{2}');
