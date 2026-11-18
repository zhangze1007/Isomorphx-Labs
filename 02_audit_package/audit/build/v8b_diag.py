# -*- coding: utf-8 -*-
"""V8b diagnostic (read-only):
1) inspect original eda3 F1/F2/F3 exports
2) locate the countries missing from the F2 map, split by QFLAG
3) decompose visible-path map-miss pairs (dots / empty cc / unmapped cc)
4) replicate original F1/F3 semantics EXACTLY (sentinel '?', cc_next IS NOT NULL)
   under both NR tie-breaks (as-exported EUR vs alphabetical AUD)
5) gapped-path residual under the same sentinel semantics
6) NA segment adjacency profile + sample paths
"""
import os
import duckdb
import pandas as pd

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
E3 = os.path.join(BASE, "eda3")

f1 = pd.read_csv(os.path.join(E3, "F1_fx_confusion.csv"))
f3 = pd.read_csv(os.path.join(E3, "F3_fx_mismatch_rows.csv"))
f2 = pd.read_csv(os.path.join(E3, "F2_home_currency_full.csv"))
print("=== original exports ===")
print("F1 confusion rows:", len(f1))
print(f1.to_string())
print("F3 exception rows:", len(f3))
print(f3.to_string() if len(f3) else "(empty)")
print("F2 map rows:", len(f2), "| NR row:", f2.loc[f2["cc"] == "NR"].to_dict("records"))

m_eur = f2[["cc", "home_currency"]].copy()
m_aud = m_eur.copy()
m_aud.loc[m_aud["cc"] == "NR", "home_currency"] = "AUD"

con = duckdb.connect(os.path.join(BASE, "swift.duckdb"), read_only=True)
con.register("m_eur", m_eur)
con.register("m_aud", m_aud)

print("\n=== 1. countries in path segments missing from F2 map, by qflag ===")
q1 = """
WITH e AS (SELECT rowid rid, CONTINUITY_QFLAG q, string_split(BIC8_PATH,';') segs FROM payments),
x AS (SELECT e.rid AS rid, e.q AS q, t.seg AS seg FROM e, unnest(e.segs) WITH ORDINALITY AS t(seg, i))
SELECT substr(seg,5,2) AS cc, q, count(*) AS occ
FROM x WHERE seg <> '...'
GROUP BY 1, 2 ORDER BY 1, 2
"""
d1 = con.execute(q1).df()
known = set(m_eur["cc"])
print("distinct segment countries (excl dots):", d1["cc"].nunique(), "| map countries:", len(known))
miss = d1[~d1["cc"].isin(known)]
print(miss.to_string())
q1b = """
WITH e AS (SELECT rowid rid, CONTINUITY_QFLAG q, string_split(BIC8_PATH,';') segs FROM payments),
x AS (SELECT e.rid AS rid, e.q AS q, t.seg AS seg FROM e, unnest(e.segs) WITH ORDINALITY AS t(seg, i))
SELECT DISTINCT substr(seg,5,2) AS cc, seg FROM x
WHERE seg <> '...' AND substr(seg,5,2) NOT IN (SELECT cc FROM m_eur)
ORDER BY 1, 2
"""
print("sample missing segments:")
print(con.execute(q1b).df().to_string())

print("\n=== 2. visible-path (QFLAG=Y) adjacent-pair decomposition ===")
q2 = """
WITH v AS (SELECT rowid rid, string_split(BIC8_PATH,';') segs FROM payments WHERE CONTINUITY_QFLAG='Y'),
x AS (SELECT rid, segs, unnest(generate_series(1, len(segs)-1)) i FROM v),
p AS (SELECT rid, list_extract(segs,i) a, list_extract(segs,i+1) b FROM x)
SELECT CASE
         WHEN a='...' OR b='...' THEN 'involves_dots'
         WHEN substr(a,5,2)='' OR substr(b,5,2)='' THEN 'empty_cc'
         WHEN substr(a,5,2) NOT IN (SELECT cc FROM m_eur) OR substr(b,5,2) NOT IN (SELECT cc FROM m_eur) THEN 'unmapped_cc'
         ELSE 'fully_mapped' END AS kind,
       count(*) AS n
FROM p GROUP BY 1 ORDER BY 2 DESC
"""
print(con.execute(q2).df().to_string())
q2b = """
WITH v AS (SELECT rowid rid, string_split(BIC8_PATH,';') segs FROM payments WHERE CONTINUITY_QFLAG='Y'),
x AS (SELECT rid, segs, unnest(generate_series(1, len(segs)-1)) i FROM v),
p AS (SELECT rid, list_extract(segs,i) a, list_extract(segs,i+1) b FROM x)
SELECT substr(a,5,2) AS cc_a, substr(b,5,2) AS cc_b, count(*) AS n
FROM p
WHERE (substr(a,5,2) NOT IN (SELECT cc FROM m_eur) OR substr(b,5,2) NOT IN (SELECT cc FROM m_eur))
  AND a <> '...' AND b <> '...'
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 12
"""
print("unmapped visible pairs (cc_a -> cc_b):")
print(con.execute(q2b).df().to_string())

print("\n=== 3. exact replication of original F1/F3 semantics (sentinel '?'), both NR ties ===")
rep = """
WITH v AS (SELECT rowid rid, CURRENCY_CONVERSION_COUNT AS obs, string_split(BIC8_PATH,';') AS segs
           FROM payments WHERE CONTINUITY_QFLAG='Y'),
flat AS (SELECT v.rid AS rid, v.obs AS obs,
                substr(t.x,5,2) AS cc,
                lead(substr(t.x,5,2)) OVER (PARTITION BY v.rid ORDER BY t.i) AS cc_next
         FROM v, unnest(v.segs) WITH ORDINALITY AS t(x, i)),
pr AS (SELECT rid, obs, cc, cc_next FROM flat WHERE cc_next IS NOT NULL),
j AS (SELECT pr.rid AS rid, pr.obs AS obs,
        sum(CASE WHEN coalesce(a.home_currency,'?')  <> coalesce(b.home_currency,'?')  THEN 1 ELSE 0 END) AS pred_eur,
        sum(CASE WHEN coalesce(a2.home_currency,'?') <> coalesce(b2.home_currency,'?') THEN 1 ELSE 0 END) AS pred_aud
      FROM pr
      LEFT JOIN m_eur a  ON a.cc  = pr.cc
      LEFT JOIN m_eur b  ON b.cc  = pr.cc_next
      LEFT JOIN m_aud a2 ON a2.cc = pr.cc
      LEFT JOIN m_aud b2 ON b2.cc = pr.cc_next
      GROUP BY 1, 2)
SELECT count(*) AS rows,
       sum(CASE WHEN pred_eur <> obs THEN 1 ELSE 0 END) AS exc_eur,
       sum(CASE WHEN pred_aud <> obs THEN 1 ELSE 0 END) AS exc_aud,
       sum(pred_eur) AS sum_pred_eur, sum(pred_aud) AS sum_pred_aud, sum(obs) AS sum_obs
FROM j
"""
print(con.execute(rep).df().to_string())

exc = """
WITH v AS (SELECT rowid rid, CURRENCY_CONVERSION_COUNT AS obs, string_split(BIC8_PATH,';') AS segs
           FROM payments WHERE CONTINUITY_QFLAG='Y'),
flat AS (SELECT v.rid AS rid, v.obs AS obs,
                substr(t.x,5,2) AS cc,
                lead(substr(t.x,5,2)) OVER (PARTITION BY v.rid ORDER BY t.i) AS cc_next
         FROM v, unnest(v.segs) WITH ORDINALITY AS t(x, i)),
pr AS (SELECT rid, obs, cc, cc_next FROM flat WHERE cc_next IS NOT NULL),
j AS (SELECT pr.rid AS rid, pr.obs AS obs,
        sum(CASE WHEN coalesce(a.home_currency,'?')  <> coalesce(b.home_currency,'?')  THEN 1 ELSE 0 END) AS pred_eur,
        sum(CASE WHEN coalesce(a2.home_currency,'?') <> coalesce(b2.home_currency,'?') THEN 1 ELSE 0 END) AS pred_aud
      FROM pr
      LEFT JOIN m_eur a  ON a.cc  = pr.cc
      LEFT JOIN m_eur b  ON b.cc  = pr.cc_next
      LEFT JOIN m_aud a2 ON a2.cc = pr.cc
      LEFT JOIN m_aud b2 ON b2.cc = pr.cc_next
      GROUP BY 1, 2)
SELECT p.TRANSACTION_TYPE_CODE, p.CURRENCY_CONVERSION_COUNT AS conv, substr(p.ORDERING_BIC8,5,2) AS o_cc,
       substr(p.BENEFICIARY_BIC8,5,2) AS b_cc, p.CURRENCY_CODE, p.PARTICIPANT_COUNT, j.pred_eur, j.pred_aud
FROM j JOIN payments p ON p.rowid = j.rid
WHERE j.pred_eur <> j.obs OR j.pred_aud <> j.obs
ORDER BY p.EPOCH_SECONDS
"""
excdf = con.execute(exc).df()
print("exception rows under either tie-break:", len(excdf))
print(excdf.to_string())

print("\n=== 4. gapped-path residual under sentinel semantics (AUD map) ===")
gres = """
WITH v AS (SELECT rowid rid, CURRENCY_CONVERSION_COUNT obs, PARTICIPANT_COUNT parts,
                  string_split(BIC8_PATH,';') segs, len(string_split(BIC8_PATH,';')) nseg
           FROM payments WHERE CONTINUITY_QFLAG='N'),
x AS (SELECT rid, obs, parts, nseg, segs, unnest(generate_series(1, nseg-1)) i FROM v),
p AS (SELECT rid, obs, parts, nseg, list_extract(segs,i) a, list_extract(segs,i+1) b FROM x),
rp AS (SELECT rid, obs, parts, nseg, a, b FROM p WHERE a <> '...' AND b <> '...'),
per AS (SELECT rid, count(*) nvp,
               sum(CASE WHEN coalesce(h1.home_currency,'?') <> coalesce(h2.home_currency,'?') THEN 1 ELSE 0 END) pred,
               sum(CASE WHEN h1.home_currency IS NULL OR h2.home_currency IS NULL THEN 1 ELSE 0 END) miss
        FROM rp
        LEFT JOIN m_aud h1 ON h1.cc = substr(rp.a,5,2)
        LEFT JOIN m_aud h2 ON h2.cc = substr(rp.b,5,2)
        GROUP BY rid)
SELECT count(*) AS n,
       sum(CASE WHEN obs - coalesce(pred,0) < 0 THEN 1 ELSE 0 END) AS neg_r,
       sum(CASE WHEN obs - coalesce(pred,0) > nseg - parts THEN 1 ELSE 0 END) AS r_gt_extra,
       sum(CASE WHEN coalesce(nvp,0) = 0 THEN 1 ELSE 0 END) AS nvp0,
       sum(miss) AS map_miss,
       min(obs - coalesce(pred,0)) AS mn, median(obs - coalesce(pred,0)) AS md,
       avg(obs - coalesce(pred,0)) AS avg_r, max(obs - coalesce(pred,0)) AS mx
FROM v LEFT JOIN per USING (rid)
"""
print(con.execute(gres).df().to_string())

print("\n=== 5. NA segment adjacency profile ===")
na_adj = """
WITH e AS (SELECT rowid rid, CONTINUITY_QFLAG q, string_split(BIC8_PATH,';') segs, len(string_split(BIC8_PATH,';')) n FROM payments),
x AS (SELECT rid, q, segs, n, unnest(generate_series(1, n)) i FROM e),
s AS (SELECT rid, q, i, n,
             list_extract(segs,i) seg,
             CASE WHEN i = 1 THEN 'start' WHEN list_extract(segs,i-1) = '...' THEN 'dots' ELSE 'named' END AS left_k,
             CASE WHEN i = n THEN 'end'   WHEN list_extract(segs,i+1) = '...' THEN 'dots' ELSE 'named' END AS right_k
      FROM x WHERE substr(list_extract(segs,i),5,2) = 'NA')
SELECT q, left_k, right_k, count(*) AS n
FROM s GROUP BY 1, 2, 3 ORDER BY 1, 4 DESC
"""
print(con.execute(na_adj).df().to_string())

print("\n=== 6. sample paths ===")
smp1 = """
SELECT CONTINUITY_QFLAG, BIC8_PATH FROM payments
WHERE CONTINUITY_QFLAG='Y' AND (substr(BIC8_PATH,5,2) NOT IN (SELECT cc FROM m_eur)
    OR EXISTS (SELECT 1 FROM unnest(string_split(BIC8_PATH,';')) s(seg)
               WHERE s.seg <> '...' AND substr(s.seg,5,2) NOT IN (SELECT cc FROM m_eur)))
LIMIT 5
"""
print("visible paths with unmapped segment:")
print(con.execute(smp1).df().to_string())
smp2 = """
SELECT BIC8_PATH, PARTICIPANT_COUNT, CURRENCY_CONVERSION_COUNT FROM payments
WHERE CONTINUITY_QFLAG='N' AND regexp_matches(BIC8_PATH, '(^|;)[0-9]{4}NA')
LIMIT 3
"""
print("gapped paths containing NA:")
print(con.execute(smp2).df().to_string())

con.close()
print("V8B DIAG DONE")
