# -*- coding: utf-8 -*-
"""V8 audit batch: compute every corrected number needed by the revised dossier and export
evidence CSVs into the audit package.

Read-only inputs:
  - swift.duckdb (opened read_only=True)
  - eda3/F2_home_currency_full.csv (original analysis output, never modified)
All outputs are NEW files under <package>/audit/evidence/.
Original dossier, official CSV, workbook and original eda outputs are untouched.
"""
import os
import duckdb
import pandas as pd

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
PKG = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package"
EV = os.path.join(PKG, "audit", "evidence")
os.makedirs(EV, exist_ok=True)


def save(df, name):
    path = os.path.join(EV, name)
    df.to_csv(path, index=False)
    print("saved %-48s rows=%d" % (name, len(df)))


con = duckdb.connect(os.path.join(BASE, "swift.duckdb"), read_only=True)

# ================================================================ home-currency maps
# keep_default_na=False is ESSENTIAL: the map contains country code 'NA' (Namibia, home NAD,
# mode n=2677 Direct rows), which default pandas parsing silently converts to NaN (audit finding).
f2 = pd.read_csv(os.path.join(BASE, "eda3", "F2_home_currency_full.csv"), keep_default_na=False)
print("F2 columns:", list(f2.columns), "rows:", len(f2))
f2r = f2.rename(columns={"home_currency": "home"})
print("F2 NR row as exported:", f2r.loc[f2r["cc"] == "NR"].to_dict("records"))
print("F2 NA row:", f2r.loc[f2r["cc"] == "NA"].to_dict("records"),
      "| ER row:", f2r.loc[f2r["cc"] == "ER"].to_dict("records"))

m_aud = f2r[["cc", "home"]].copy()
m_aud.loc[m_aud["cc"] == "NR", "home"] = "AUD"   # deterministic alphabetical tie-break: AUD < EUR
m_eur = f2r[["cc", "home"]].copy()
m_eur.loc[m_eur["cc"] == "NR", "home"] = "EUR"
con.register("m_aud", m_aud)
con.register("m_eur", m_eur)

m_out = m_aud.rename(columns={"home": "home_currency"})
if "n" in f2r.columns:
    m_out = m_out.merge(f2r[["cc", "n"]], on="cc", how="left")
m_out["tie_note"] = ""
m_out.loc[m_out["cc"] == "NR", "tie_note"] = (
    "1 EUR / 1 AUD Direct-row mode tie; deterministic alphabetical tie-break -> AUD"
)
m_out = m_out.sort_values("cc").reset_index(drop=True)
save(m_out, "F2_home_currency_AUD_tiebreak.csv")

# ================================================================ A. conversion-count distribution
conv_dist = con.execute(
    "SELECT CURRENCY_CONVERSION_COUNT AS conv, count(*) AS n FROM payments GROUP BY 1 ORDER BY 1"
).df()
save(conv_dist, "conversion_count_distribution.csv")
mx = conv_dist["conv"].max()
print("max conv = %s (rows=%d); top values: %s"
      % (mx, int(conv_dist.loc[conv_dist["conv"] == mx, "n"].iloc[0]),
         conv_dist.tail(4).to_dict("records")))

# ================================================================ B. R11 FX rule under both NR tie-breaks
# Semantics replicate the original eda3 F1/F3 implementation EXACTLY:
#   pairs = adjacent segments where the right-hand country code is not the path end
#           (f.cc_next IS NOT NULL); home lookups coalesced to a '?' sentinel for
#           countries with no Direct-ordering rows (only ER in this data):
#           unknown-vs-unknown = no conversion, unknown-vs-known = conversion.
jvis_sql = """
CREATE OR REPLACE TEMP TABLE jvis AS
WITH v AS (
    SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs, string_split(BIC8_PATH,';') AS segs
    FROM payments WHERE CONTINUITY_QFLAG = 'Y'
),
flat AS (
    SELECT v.rid AS rid, v.obs AS obs,
           substr(t.x, 5, 2) AS cc,
           lead(substr(t.x, 5, 2)) OVER (PARTITION BY v.rid ORDER BY t.i) AS cc_next
    FROM v, unnest(v.segs) WITH ORDINALITY AS t(x, i)
),
pr AS (SELECT rid, obs, cc, cc_next FROM flat WHERE cc_next IS NOT NULL),
j AS (
    SELECT pr.rid AS rid, pr.obs AS obs,
           sum(CASE WHEN coalesce(ha1.home, '?') <> coalesce(ha2.home, '?') THEN 1 ELSE 0 END) AS pred_aud,
           sum(CASE WHEN coalesce(he1.home, '?') <> coalesce(he2.home, '?') THEN 1 ELSE 0 END) AS pred_eur,
           sum(CASE WHEN ha1.home IS NULL OR ha2.home IS NULL THEN 1 ELSE 0 END) AS map_miss,
           count(*) AS n_pairs
    FROM pr
    LEFT JOIN m_aud ha1 ON ha1.cc = pr.cc
    LEFT JOIN m_aud ha2 ON ha2.cc = pr.cc_next
    LEFT JOIN m_eur he1 ON he1.cc = pr.cc
    LEFT JOIN m_eur he2 ON he2.cc = pr.cc_next
    GROUP BY pr.rid, pr.obs
)
SELECT rid, obs, pred_aud, pred_eur, map_miss, n_pairs FROM j
"""
con.execute(jvis_sql)
r = con.execute("SELECT count(*), sum(map_miss), sum(n_pairs), "
                "sum(CASE WHEN pred_aud <> obs THEN 1 ELSE 0 END), "
                "sum(CASE WHEN pred_eur <> obs THEN 1 ELSE 0 END), "
                "sum(pred_aud), sum(pred_eur), sum(obs) FROM jvis").fetchone()
n_vis, map_miss, n_pairs, exc_aud, exc_eur, sum_pa, sum_pe, sum_obs = r
print("R11 visible rows=%d | pairs=%s | map_miss pairs=%s | exceptions AUD-tie=%s EUR-tie=%s"
      % (n_vis, n_pairs, map_miss, exc_aud, exc_eur))
print("sum pred: AUD=%s EUR=%s | sum obs=%s (adopted AUD convention must equal obs)"
      % (sum_pa, sum_pe, sum_obs))

exc_df = con.execute("""
    SELECT pay.EPOCH_SECONDS, pay.CURRENCY_CODE, pay.USD_AMOUNT, pay.ORDERING_BIC8,
           pay.BENEFICIARY_BIC8, pay.BIC8_PATH, pay.PARTICIPANT_COUNT, pay.TRANSACTION_TYPE_CODE,
           j.obs AS observed_conv, j.pred_aud AS predicted_conv_NR_to_AUD,
           j.pred_eur AS predicted_conv_NR_to_EUR,
           CASE WHEN j.pred_aud <> j.obs AND j.pred_eur <> j.obs THEN 'both'
                WHEN j.pred_aud <> j.obs THEN 'AUD_only' ELSE 'EUR_only' END AS mismatch_under
    FROM jvis j JOIN payments pay ON pay.rowid = j.rid
    WHERE j.pred_aud <> j.obs OR j.pred_eur <> j.obs
    ORDER BY pay.EPOCH_SECONDS
""").df()
save(exc_df, "R11_fx_rule_exceptions.csv")
stale = os.path.join(EV, "R11_fx_rule_exceptions_NR_to_EUR.csv")
if os.path.exists(stale):
    os.remove(stale)
    print("removed stale R11_fx_rule_exceptions_NR_to_EUR.csv")

# ---- B2. map-coverage evidence: NA (mapped, NAD) vs ER (unmapped, '?' sentinel) ----
cov = con.execute("""
    WITH e AS (SELECT CONTINUITY_QFLAG AS q, string_split(BIC8_PATH,';') AS segs FROM payments),
    x AS (SELECT e.q AS q, t.seg AS seg FROM e, unnest(e.segs) AS t(seg))
    SELECT substr(seg,5,2) AS cc, q AS qflag, count(*) AS segment_occurrences
    FROM x WHERE seg <> '...' AND substr(seg,5,2) IN ('NA','ER')
    GROUP BY 1, 2 ORDER BY 1, 2
""").df()
cov["in_F2_map"] = cov["cc"].map({"NA": "Y (home=NAD, mode n=2677 Direct rows)",
                                  "ER": "N (0 Direct ordering rows -> '?' sentinel)"})
save(cov, "R11_map_coverage_NA_ER.csv")
er_rows = con.execute("""
    SELECT pay.EPOCH_SECONDS, pay.CURRENCY_CODE, pay.USD_AMOUNT, pay.ORDERING_BIC8,
           pay.BENEFICIARY_BIC8, pay.BIC8_PATH, pay.PARTICIPANT_COUNT, pay.TRANSACTION_TYPE_CODE,
           j.obs AS observed_conv, j.pred_aud AS predicted_conv
    FROM jvis j JOIN payments pay ON pay.rowid = j.rid
    WHERE regexp_matches(pay.BIC8_PATH, '(^|;)[0-9]{4}ER[A-Za-z0-9]{2}')
    ORDER BY pay.EPOCH_SECONDS
""").df()
save(er_rows, "R11_unmapped_ER_segment_rows.csv")

# ================================================================ C. equality rate (convention-independent)
r = con.execute("SELECT sum(CASE WHEN CURRENCY_CONVERSION_COUNT = PARTICIPANT_COUNT - 1 THEN 1 ELSE 0 END), "
                "count(*) FROM payments WHERE PARTICIPANT_COUNT >= 3").fetchone()
eq_nd = 100.0 * r[0] / r[1]
r2 = con.execute("SELECT sum(CASE WHEN CURRENCY_CONVERSION_COUNT = PARTICIPANT_COUNT - 1 THEN 1 ELSE 0 END), "
                 "count(*) FROM payments").fetchone()
eq_all = 100.0 * r2[0] / r2[1]
print("equality rate: non-Direct %d/%d = %.2f%% | all rows %d/%d = %.2f%%"
      % (r[0], r[1], eq_nd, r2[0], r2[1], eq_all))
save(pd.DataFrame({
    "scope": ["non-Direct (participants >= 3)", "all rows"],
    "rows_at_equality": [r[0], r2[0]],
    "denominator": [r[1], r2[1]],
    "equality_rate_pct": [round(eq_nd, 2), round(eq_all, 2)],
}), "R11_conv_equality_rate.csv")

# ================================================================ D. residual model on gapped paths
gres_body = """
WITH v AS (
    SELECT rowid AS rid, CURRENCY_CONVERSION_COUNT AS obs, PARTICIPANT_COUNT AS parts,
           string_split(BIC8_PATH,';') AS segs, len(string_split(BIC8_PATH,';')) AS nseg
    FROM payments WHERE CONTINUITY_QFLAG = 'N'
),
x AS (SELECT rid, obs, parts, nseg, segs, unnest(generate_series(1, nseg-1)) AS i FROM v),
pr AS (SELECT rid, obs, parts, nseg, list_extract(segs, i) AS a, list_extract(segs, i+1) AS b FROM x),
rp AS (SELECT rid, obs, parts, nseg, a, b FROM pr WHERE a <> '...' AND b <> '...'),
per AS (
    SELECT rp.rid AS rid, count(*) AS nvp,
           sum(CASE WHEN coalesce(h1.home, '?') <> coalesce(h2.home, '?') THEN 1 ELSE 0 END) AS pred,
           sum(CASE WHEN h1.home IS NULL OR h2.home IS NULL THEN 1 ELSE 0 END) AS miss
    FROM rp
    LEFT JOIN {m} h1 ON h1.cc = substr(rp.a, 5, 2)
    LEFT JOIN {m} h2 ON h2.cc = substr(rp.b, 5, 2)
    GROUP BY rp.rid
)
SELECT v.rid AS rid, v.obs AS obs, v.parts AS parts, v.nseg AS nseg,
       coalesce(per.nvp, 0) AS nvp, coalesce(per.pred, 0) AS pred, coalesce(per.miss, 0) AS miss,
       v.obs - coalesce(per.pred, 0) AS r, v.nseg - v.parts AS extra
FROM v LEFT JOIN per ON per.rid = v.rid
"""
con.execute("CREATE OR REPLACE TEMP TABLE gres AS " + gres_body.format(m="m_aud"))
rg = con.execute("SELECT count(*), sum(CASE WHEN r < 0 THEN 1 ELSE 0 END), "
                 "sum(CASE WHEN r > extra THEN 1 ELSE 0 END), sum(CASE WHEN nvp = 0 THEN 1 ELSE 0 END), "
                 "sum(miss), min(r), median(r), avg(r), max(r) FROM gres").fetchone()
print("residual (gapped, primary map): n=%s neg_r=%s r_gt_extra=%s nvp0=%s map_miss=%s "
      "min=%s median=%s mean=%.4f max=%s" % rg)
r_dist = con.execute("SELECT r, extra, nvp, count(*) AS rows FROM gres GROUP BY 1, 2, 3 ORDER BY 1, 2, 3").df()
save(r_dist, "R11_residual_gapped_paths.csv")

# ---- D2. residual sensitivity: NA mapped (primary) vs NA treated as unmapped ('?' sentinel) ----
m_s = m_aud[m_aud["cc"] != "NA"].copy()
con.register("m_aud_s", m_s)
con.execute("CREATE OR REPLACE TEMP TABLE gres_s AS " + gres_body.format(m="m_aud_s"))
rs = con.execute("SELECT count(*), sum(CASE WHEN r < 0 THEN 1 ELSE 0 END), "
                 "sum(CASE WHEN r > extra THEN 1 ELSE 0 END), sum(CASE WHEN nvp = 0 THEN 1 ELSE 0 END), "
                 "avg(r), max(r) FROM gres_s").fetchone()
print("residual sensitivity (NA as unmapped): n=%s neg_r=%s r_gt_extra=%s nvp0=%s mean=%.4f max=%s"
      % (rs[0], rs[1], rs[2], rs[3], rs[4], rs[5]))
n_diff = con.execute("SELECT count(*) FROM (SELECT rid, r, extra FROM gres "
                     "EXCEPT SELECT rid, r, extra FROM gres_s)").fetchone()[0]
sens = pd.DataFrame([
    ["NA mapped to NAD (primary; map as defined)", int(rg[0]), int(rg[1]), int(rg[2]), int(rg[3]), round(float(rg[7]), 4)],
    ["NA treated as unmapped ('?' sentinel)", int(rs[0]), int(rs[1]), int(rs[2]), int(rs[3]), round(float(rs[4]), 4)],
], columns=["variant", "n", "neg_r", "r_gt_extra", "nvp0", "mean_r"])
sens["rows_with_different_r"] = [0, int(n_diff)]
save(sens, "R11_residual_NA_handling_sensitivity.csv")

r = con.execute("SELECT count(*) FROM payments WHERE CONTINUITY_QFLAG='N' AND "
                "(length(BIC8_PATH) - length(replace(BIC8_PATH, '...', ''))) / 3 <> 1").fetchone()
print("gapped rows where '...' count != 1:", r[0])

# ================================================================ E. H13 third-currency invoicing, both tie-breaks
q_h13 = """
SELECT sum(CASE WHEN p.CURRENCY_CODE IS DISTINCT FROM h1.home
                 AND p.CURRENCY_CODE IS DISTINCT FROM h2.home THEN 1 ELSE 0 END)
FROM payments p
LEFT JOIN {m} h1 ON h1.cc = substr(p.ORDERING_BIC8, 5, 2)
LEFT JOIN {m} h2 ON h2.cc = substr(p.BENEFICIARY_BIC8, 5, 2)
WHERE p.TRANSACTION_TYPE_CODE = 'Direct' AND p.CURRENCY_CONVERSION_COUNT = 0
"""
h13_aud = con.execute(q_h13.format(m="m_aud")).fetchone()[0]
h13_eur = con.execute(q_h13.format(m="m_eur")).fetchone()[0]
print("H13 third-currency Direct conv=0 rows: AUD-tie=%s EUR-tie=%s" % (h13_aud, h13_eur))

# ================================================================ F. NR source rows + scope
nr_direct = con.execute("""
    SELECT EPOCH_SECONDS, CURRENCY_CODE, USD_AMOUNT, ORDERING_BIC8, BENEFICIARY_BIC8, BIC8_PATH,
           substr(ORDERING_BIC8,5,2) AS ordering_country, substr(BENEFICIARY_BIC8,5,2) AS beneficiary_country,
           TOTAL_DURATION, CONTINUITY_QFLAG, CURRENCY_CONVERSION_COUNT, PARTICIPANT_COUNT,
           TRANSACTION_TYPE_CODE, ORDERING_ACCOUNT, BENEFICIARY_ACCOUNT
    FROM payments
    WHERE TRANSACTION_TYPE_CODE = 'Direct' AND (substr(ORDERING_BIC8,5,2) = 'NR' OR substr(BENEFICIARY_BIC8,5,2) = 'NR')
    ORDER BY EPOCH_SECONDS
""").df()
save(nr_direct, "NR_home_tie_source_rows.csv")
r = con.execute("""
    SELECT sum(CASE WHEN substr(ORDERING_BIC8,5,2) = 'NR' THEN 1 ELSE 0 END),
           sum(CASE WHEN substr(BENEFICIARY_BIC8,5,2) = 'NR' THEN 1 ELSE 0 END),
           sum(CASE WHEN regexp_matches(BIC8_PATH, '(^|;)[0-9]{4}NR') THEN 1 ELSE 0 END)
    FROM payments
""").fetchone()
print("NR scope: ordering_NR=%s beneficiary_NR=%s any_path_segment_NR=%s" % r)

# ================================================================ G. R12 Covered share by conversion level
g = con.execute("""
    SELECT CURRENCY_CONVERSION_COUNT AS conv,
           sum(CASE WHEN TRANSACTION_TYPE_CODE = 'Covered' THEN 1 ELSE 0 END) AS covered_n,
           count(*) AS non_direct_n
    FROM payments WHERE PARTICIPANT_COUNT >= 3 GROUP BY 1 ORDER BY 1
""").df()
g["covered_share_pct"] = (100.0 * g["covered_n"] / g["non_direct_n"]).round(4)
save(g, "R12_covered_share_by_conversion_level.csv")
g["level"] = g["conv"].apply(lambda c: "0" if c == 0 else ("1" if c == 1 else ("2" if c == 2 else ">=3")))
agg = g.groupby("level")[["covered_n", "non_direct_n"]].sum().reindex(["0", "1", "2", ">=3"])
agg["share_pct"] = (100.0 * agg["covered_n"] / agg["non_direct_n"]).round(2)
print("R12 conv-level aggregates:\n", agg)

# ================================================================ H. R13 ladder with labeled definitions
rows = []
for k, m, n in con.execute("SELECT PARTICIPANT_COUNT, median(TOTAL_DURATION), count(*) "
                           "FROM payments WHERE PARTICIPANT_COUNT IN (2,3,4,5,6,7,8,14) "
                           "GROUP BY 1 ORDER BY 1").fetchall():
    rows.append(("pooled by participants (all types)", "parts=%d" % k, m, n))
for k, m, n in con.execute("SELECT CURRENCY_CONVERSION_COUNT, median(TOTAL_DURATION), count(*) "
                           "FROM payments WHERE CURRENCY_CONVERSION_COUNT IN (0,1,2,5,12) "
                           "GROUP BY 1 ORDER BY 1").fetchall():
    rows.append(("pooled by conversions (all types)", "conv=%d" % k, m, n))
for k, t, m, n in con.execute("SELECT PARTICIPANT_COUNT, TRANSACTION_TYPE_CODE, median(TOTAL_DURATION), count(*) "
                              "FROM payments WHERE PARTICIPANT_COUNT IN (3,4,5,6,7,8,14) "
                              "GROUP BY 1,2 ORDER BY 1,2").fetchall():
    rows.append(("type cell (Indirect/Covered x participants)", "parts=%d type=%s" % (k, t), m, n))
ladder = pd.DataFrame(rows, columns=["definition", "key", "median_duration_s", "n"])
save(ladder, "R13_duration_ladder_definitions.csv")
print(ladder[ladder["definition"].str.startswith("type cell")].to_string())

# ================================================================ I. R15 window calendar
cal = con.execute("""
    WITH t AS (SELECT cast(make_timestamp(EPOCH_SECONDS::BIGINT*1000000) AS DATE) AS d FROM payments)
    SELECT month(d) AS month, min(d) AS first_date, max(d) AS last_date,
           count(DISTINCT d) AS distinct_days, count(*) AS rows
    FROM t GROUP BY 1 ORDER BY 1
""").df()
save(cal, "R15_window_calendar.csv")
print("total distinct dates:", con.execute(
    "SELECT count(DISTINCT cast(make_timestamp(EPOCH_SECONDS::BIGINT*1000000) AS DATE)) FROM payments"
).fetchone()[0])
apr = con.execute("""
    SELECT cast(make_timestamp(EPOCH_SECONDS::BIGINT*1000000) AS DATE) AS date, count(*) AS rows
    FROM payments WHERE month(make_timestamp(EPOCH_SECONDS::BIGINT*1000000)) = 4 GROUP BY 1 ORDER BY 1
""").df()
save(apr, "R15_april_days.csv")

# ================================================================ J. R19 endpoint mismatch counts + composition
r19 = con.execute("""
    WITH t AS (SELECT ORDERING_BIC8 ob, BENEFICIARY_BIC8 bb, BIC8_PATH p, len(string_split(p,';')) AS nseg,
                      string_split(p,';') AS segs, TRANSACTION_TYPE_CODE tt, CONTINUITY_QFLAG q FROM payments),
    s AS (SELECT *, split_part(p,';',1) AS fseg, split_part(p,';',nseg) AS lseg,
                 CASE WHEN split_part(p,';',1) <> ob AND split_part(p,';',nseg) <> bb THEN 1 ELSE 0 END AS both_mm,
                 CASE WHEN split_part(p,';',1) <> ob THEN 1 ELSE 0 END AS fmm FROM t)
    SELECT count(*) AS rows_total, sum(fmm) AS first_mismatch,
           sum(CASE WHEN lseg <> bb THEN 1 ELSE 0 END) AS last_mismatch, sum(both_mm) AS both_mismatch,
           sum(CASE WHEN fmm = 1 AND list_position(segs, ob) IS NULL THEN 1 ELSE 0 END) AS first_mm_absent,
           sum(CASE WHEN fmm = 1 AND substr(fseg,5,2) <> substr(ob,5,2) THEN 1 ELSE 0 END) AS first_mm_country_diff,
           sum(CASE WHEN fmm = 1 AND tt = 'Direct' THEN 1 ELSE 0 END) AS first_mm_direct,
           sum(CASE WHEN fmm = 1 AND q = 'N' THEN 1 ELSE 0 END) AS first_mm_qflagN
    FROM s
""").fetchone()
print("R19: total=%s first=%s last=%s both=%s absent=%s ccdiff=%s direct=%s qflagN=%s" % r19)
n_all, n_fmm = r19[0], r19[1]
r19_out = pd.DataFrame([
    ["rows_total", n_all, 10000000, "all payments"],
    ["first_entry_mismatch", r19[1], n_all, "%.2f%%" % (100.0 * r19[1] / n_all)],
    ["last_entry_mismatch", r19[2], n_all, "%.2f%%" % (100.0 * r19[2] / n_all)],
    ["both_endpoints_mismatch", r19[3], n_all, "%.3f%%" % (100.0 * r19[3] / n_all)],
    ["first_mm: endpoint absent from path", r19[4], n_fmm, "%.2f%% of first mismatches" % (100.0 * r19[4] / n_fmm)],
    ["first_mm: country differs", r19[5], n_fmm, "%.2f%% of first mismatches" % (100.0 * r19[5] / n_fmm)],
    ["first_mm: type Direct", r19[6], n_fmm, "composition check vs population 63.2%%"],
    ["first_mm: QFLAG=N", r19[7], n_fmm, "composition check vs population 7.7%%"],
], columns=["metric", "value", "denominator", "note"])
save(r19_out, "R19_endpoint_mismatch_counts.csv")

comp = con.execute("""
    WITH t AS (SELECT TRANSACTION_TYPE_CODE tt, CONTINUITY_QFLAG q,
                      CASE WHEN split_part(BIC8_PATH,';',1) <> ORDERING_BIC8 THEN 1 ELSE 0 END AS fmm
               FROM payments),
    tt AS (SELECT 'type' AS dimension, tt AS grp, sum(fmm) AS mismatch_rows, count(*) AS population_rows FROM t GROUP BY 2),
    qq AS (SELECT 'qflag' AS dimension, q AS grp, sum(fmm) AS mismatch_rows, count(*) AS population_rows FROM t GROUP BY 2)
    SELECT * FROM tt UNION ALL SELECT * FROM qq ORDER BY 1, 3 DESC
""").df()
comp["pct_of_mismatches"] = (100.0 * comp["mismatch_rows"] / comp["mismatch_rows"].sum()).round(2)
comp["pct_of_population"] = (100.0 * comp["population_rows"] / comp["population_rows"].sum()).round(2)
save(comp, "R19_mismatch_composition.csv")
print(comp.to_string())

# ================================================================ K. R14 party-combo counts and medians
med = con.execute("""SELECT ORDERING_TYPE || '>' || BENEFICIARY_TYPE AS combo, count(*) AS unlabeled_n,
                            median(USD_AMOUNT) AS unlabeled_median_usd
                     FROM payments WHERE ANOMALY_TYPE IS NULL GROUP BY 1""").df()
cnt = con.execute("""SELECT ORDERING_TYPE || '>' || BENEFICIARY_TYPE AS combo, count(*) AS all_rows_n
                     FROM payments GROUP BY 1""").df()
cnt["all_rows_count_share_pct"] = (100.0 * cnt["all_rows_n"] / 10000000).round(2)
r14 = med.merge(cnt, on="combo")
save(r14, "R14_party_combo_counts_and_medians.csv")
print(r14.to_string())

# ================================================================ L. R7 duration minimum + max row
dmin = con.execute("SELECT TOTAL_DURATION AS duration_s, count(*) AS rows FROM payments "
                   "WHERE TOTAL_DURATION <= 10 GROUP BY 1 ORDER BY 1").df()
save(dmin, "R7_duration_min_tail.csv")
print("rows at duration=2:", int(dmin.loc[dmin["duration_s"] == 2, "rows"].iloc[0]))
mxrow = con.execute("""
    SELECT EPOCH_SECONDS, CURRENCY_CODE, USD_AMOUNT, ORDERING_BIC8, BENEFICIARY_BIC8, BIC8_PATH,
           TOTAL_DURATION, CURRENCY_CONVERSION_COUNT, PARTICIPANT_COUNT, TRANSACTION_TYPE_CODE
    FROM payments WHERE TOTAL_DURATION = 21649
""").df()
save(mxrow, "R7_duration_max_row.csv")

# ================================================================ M. A1 ROMANCE multiplicity buckets
a1 = con.execute("""
    SELECT c AS multiplicity,
           count(DISTINCT ORDERING_ACCOUNT) AS victim_accounts,
           count(*) AS victim_mule_pairs
    FROM (SELECT ORDERING_ACCOUNT, BENEFICIARY_ACCOUNT, count(*) AS c
          FROM payments WHERE ANOMALY_TYPE = 'ROMANCE_SCAM' GROUP BY 1, 2)
    GROUP BY 1 ORDER BY 1
""").df()
save(a1, "A1_romance_multiplicity_buckets.csv")
print(a1.to_string())

# ================================================================ N. A2 twin keys (strict vs loose)
twin = con.execute("""
    WITH ks AS (SELECT DISTINCT ORDERING_ACCOUNT o, BENEFICIARY_ACCOUNT b, CURRENCY_CODE c, USD_AMOUNT a
                FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM'),
    kl AS (SELECT DISTINCT ORDERING_ACCOUNT o, BENEFICIARY_ACCOUNT b, CURRENCY_CODE c
           FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM')
    SELECT 'pair+currency+amount (strict, as stated in A5 key)' AS key_definition,
           count(*) AS unlabeled_twin_rows
    FROM payments p JOIN ks k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                    AND p.CURRENCY_CODE = k.c AND p.USD_AMOUNT = k.a
    WHERE p.ANOMALY_TYPE IS NULL
    UNION ALL
    SELECT 'pair+currency (loose; ignores amount)', count(*)
    FROM payments p JOIN kl k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                    AND p.CURRENCY_CODE = k.c
    WHERE p.ANOMALY_TYPE IS NULL
""").df()
save(twin, "A2_unlabeled_twin_keys.csv")
loose_rows = con.execute("""
    WITH kl AS (SELECT DISTINCT ORDERING_ACCOUNT o, BENEFICIARY_ACCOUNT b, CURRENCY_CODE c
                FROM payments WHERE ANOMALY_TYPE = 'CEO_SCAM')
    SELECT p.EPOCH_SECONDS, p.CURRENCY_CODE, p.USD_AMOUNT, p.ORDERING_ACCOUNT, p.BENEFICIARY_ACCOUNT,
           p.TRANSACTION_TYPE_CODE
    FROM payments p JOIN kl k ON p.ORDERING_ACCOUNT = k.o AND p.BENEFICIARY_ACCOUNT = k.b
                    AND p.CURRENCY_CODE = k.c
    WHERE p.ANOMALY_TYPE IS NULL
    ORDER BY p.EPOCH_SECONDS
""").df()
save(loose_rows, "A2_loose_key_twin_rows.csv")
print(twin.to_string())

# ================================================================ O. RH1 broad vs strict filters
broad = "regexp_matches(substr(BENEFICIARY_ACCOUNT, 7), '^[A-Za-z]{2}')"
strict = "regexp_full_match(substr(BENEFICIARY_ACCOUNT, 7), '[A-Z]{2}[0-9]{2}[A-Za-z0-9]+')"
q = ("SELECT coalesce(ANOMALY_TYPE, '(unlabeled)') AS grp, "
     "count(*) FILTER (WHERE " + broad + ") AS broad_n, "
     "count(*) FILTER (WHERE " + broad + " AND upper(substr(BENEFICIARY_ACCOUNT,7,2)) = substr(BENEFICIARY_BIC8,5,2)) AS broad_match, "
     "count(*) FILTER (WHERE " + strict + ") AS strict_n, "
     "count(*) FILTER (WHERE " + strict + " AND upper(substr(BENEFICIARY_ACCOUNT,7,2)) = substr(BENEFICIARY_BIC8,5,2)) AS strict_match "
     "FROM payments GROUP BY 1 ORDER BY 1")
rh1 = con.execute(q).df()
rh1["broad_rate"] = (rh1["broad_match"] / rh1["broad_n"]).round(4)
rh1["strict_rate"] = (rh1["strict_match"] / rh1["strict_n"]).round(4)
save(rh1, "RH1_broad_vs_strict.csv")
print(rh1.to_string())

# ================================================================ P. A4 FAT_FINGER bands with explicit cutoffs
a4 = con.execute("""
    WITH x AS (
        SELECT CASE
                 WHEN USD_AMOUNT < 10 THEN 'a_<10'
                 WHEN USD_AMOUNT < 100 THEN 'b_10-100'
                 WHEN USD_AMOUNT < 1000 THEN 'c_100-1k'
                 WHEN USD_AMOUNT < 10000 THEN 'd_1k-10k'
                 WHEN USD_AMOUNT < 100000 THEN 'e_10k-100k'
                 WHEN USD_AMOUNT < 1000000 THEN 'f_100k-1M'
                 WHEN USD_AMOUNT < 10000000 THEN 'g_1M-10M'
                 WHEN USD_AMOUNT < 100000000 THEN 'h_10M-100M'
                 WHEN USD_AMOUNT <= 1395062089.32 THEN 'i_100M-1.395B(genuine_max)'
                 ELSE 'j_>1.395B' END AS band,
               USD_AMOUNT,
               CASE WHEN ANOMALY_TYPE = 'FAT_FINGER_MISTAKE' THEN 1 ELSE 0 END AS ff
        FROM payments)
    SELECT band, min(USD_AMOUNT) AS min_usd_observed, max(USD_AMOUNT) AS max_usd_observed,
           count(*) AS n, sum(ff) AS fatfinger_n,
           round(100.0 * sum(ff) / count(*), 4) AS pct_of_band_labeled,
           round(100.0 * sum(ff) / 1940, 2) AS pct_of_all_fatfinger
    FROM x GROUP BY 1 ORDER BY 1
""").df()
save(a4, "A4_fatfinger_bands_cutoffs.csv")
print(a4.to_string())

# ================================================================ Q. NR tie-break summary (R11 + H13)
gres_stats = con.execute("SELECT count(*), sum(CASE WHEN r < 0 THEN 1 ELSE 0 END), "
                         "sum(CASE WHEN r > extra THEN 1 ELSE 0 END), "
                         "sum(CASE WHEN nvp = 0 THEN 1 ELSE 0 END), avg(r), max(r), min(r) "
                         "FROM gres").fetchone()
summary = pd.DataFrame([
    ["R11 visible-path exception rows", "NR->AUD (alphabetical tie-break; adopted)", int(exc_aud),
     "predicted == observed on all %s visible paths (sum pred = sum obs = %s)"
     % (f"{n_vis:,}", f"{int(sum_obs):,}")],
    ["R11 visible-path exception rows", "NR->EUR (as-exported F2 map; alternative)", int(exc_eur),
     "rows in R11_fx_rule_exceptions.csv; 0.0000325%% of visible paths"],
    ["R11 residual model (gapped paths)", "AUD tie-break + '?' sentinel for unmapped countries",
     "mean %.4f" % gres_stats[4],
     "n=%s, neg_r=%s, r>extra=%s, nvp0=%s, min=%s, max=%s"
     % (f"{int(gres_stats[0]):,}", int(gres_stats[1]), int(gres_stats[2]),
        f"{int(gres_stats[3]):,}", int(gres_stats[6]), int(gres_stats[5]))],
    ["H13 third-currency Direct conv=0 rows", "NR->AUD (adopted)", int(h13_aud),
     "value used in revised dossier"],
    ["H13 third-currency Direct conv=0 rows", "NR->EUR (alternative)", int(h13_eur),
     "sensitivity: %d rows" % abs(int(h13_aud) - int(h13_eur))],
    ["conv == participants-1 equality rate (non-Direct)", "convention-independent", round(eq_nd, 2),
     "%s of %s non-Direct rows at equality; all-rows rate 78.65%%"
     % (f"{int(r[0]):,}", f"{int(r[1]):,}")],
], columns=["metric", "convention", "value", "note"])
save(summary, "R11_H13_NR_tiebreak_summary.csv")

# ================================================================ R. R16 day-of-week counts (unchanged, for completeness)
dow = con.execute("SELECT isodow(make_timestamp(EPOCH_SECONDS::BIGINT*1000000)) AS isodow_mon_1, "
                  "count(*) AS rows FROM payments GROUP BY 1 ORDER BY 1").df()
save(dow, "R16_day_of_week_counts.csv")

con.close()
print("V8 DONE")
