# -*- coding: utf-8 -*-
"""v12 (READ-ONLY source): independent validation of Analysis-Extension findings N01-N07.
Deliberately independent of v11: fresh DuckDB connection, different query shapes,
numpy midrank Mann-Whitney (with tie correction), fresh Wilson / two-proportion-z,
bootstrap with a different seed (2026). Source: swift.duckdb (read-only).
Outputs -> validation_evidence/ . No existing package is modified."""
import json
import math
import os

import duckdb
import numpy as np
import pandas as pd

DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"
OUT = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Validation_and_Slide_Outline\validation_evidence"
os.makedirs(OUT, exist_ok=True)

con = duckdb.connect(DB, read_only=True)
con.execute("SET TimeZone='UTC'")

def save(df, name):
    df.to_csv(os.path.join(OUT, name), index=False)
    print("[saved]", name, "rows:", len(df))

def wilson(k, n, z=1.959963985):
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h

def two_prop(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2
    p = (k1 + k2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se
    pval = math.erfc(abs(z) / math.sqrt(2))
    return z, pval

checks = []   # match-matrix rows: metric, v11, v12, match
def reg(metric, v11, v12, tol=0.0):
    ok = (v11 == v12) if tol == 0 else (abs(float(v11) - float(v12)) <= tol * max(1.0, abs(float(v12))))
    checks.append(dict(metric=metric, v11=v11, v12=v12, match=bool(ok)))
    print(("PASS " if ok else "FAIL ") + metric + f": v11={v11} v12={v12}")
    return ok

n_all = con.execute("SELECT count(*) FROM payments").fetchone()[0]
print("n_all:", n_all)

# ================= N01: anomaly x type, fresh contingency =================
sql_n01 = """
SELECT TRANSACTION_TYPE_CODE t,
       count(*) FILTER (WHERE ANOMALY_TYPE IS NULL) unlabeled,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'ROMANCE_SCAM') romance,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'CEO_SCAM') ceo,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE') fatfinger,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'DUPLICATE_PAYMENT') duplicate,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'ACCOUNT_REPLACEMENT_SCAM') acct_replace,
       count(*) FILTER (WHERE ANOMALY_TYPE = 'CUSTOMER_RECALL') recall
FROM payments GROUP BY t ORDER BY t
"""
ct = con.execute(sql_n01).fetchdf()
save(ct, "V_N01_type_anomaly_contingency.csv")
cols = ["unlabeled", "romance", "ceo", "fatfinger", "duplicate", "acct_replace", "recall"]
obs = ct[cols].values.astype(float)
n = obs.sum(); rs = obs.sum(1, keepdims=True); cs = obs.sum(0, keepdims=True)
exp = rs @ cs / n
min_exp = float(exp.min())
chi2 = float(((obs - exp) ** 2 / exp).sum())
V = math.sqrt(chi2 / (n * (min(obs.shape) - 1)))
print(f"N01 chi2={chi2:.1f} V={V:.6f} min_expected={min_exp:.1f}")
reg("N01_cramers_v", 0.0032, round(V, 4), tol=0.0005)
reg("N01_chi2", 204.3, round(chi2, 1), tol=0.01)
pd.DataFrame([dict(chi2=chi2, cramers_v=V, min_expected=min_exp,
                   note="expected>=5 satisfied" if min_exp >= 5 else "expected<5 in some cells")]).to_csv(
    os.path.join(OUT, "V_N01_effect_summary.csv"), index=False)

# ================= fetch amount + group for N02/N03/N04 (numpy path) =================
grp_sql = """
SELECT CAST(CASE ANOMALY_TYPE
        WHEN 'ROMANCE_SCAM' THEN 1
        WHEN 'CEO_SCAM' THEN 2
        WHEN 'FAT_FINGER_MISTAKE' THEN 3
        WHEN 'DUPLICATE_PAYMENT' THEN 4
        WHEN 'ACCOUNT_REPLACEMENT_SCAM' THEN 5
        WHEN 'CUSTOMER_RECALL' THEN 6
        ELSE 0 END AS TINYINT) grp,
       USD_AMOUNT amt
FROM payments
"""
arr = con.execute(grp_sql).fetchnumpy()
grp = arr["grp"]; amt = arr["amt"]
del arr
print("fetched amounts:", amt.shape, "| labeled:", int((grp != 0).sum()))

# ---- independent Mann-Whitney via one global midrank pass + tie correction ----
order = np.argsort(amt, kind="stable")
sa = amt[order]; sg = grp[order]
bnd = np.r_[True, sa[1:] != sa[:-1]]
run_start = np.flatnonzero(bnd)
run_len = np.diff(np.r_[run_start, len(sa)])
mid = run_start + (run_len + 1) / 2.0 + 1.0            # 1-based midranks
ranks_sorted = np.repeat(mid, run_len)
ranks = np.empty(len(amt)); ranks[order] = ranks_sorted
tie_term = float((run_len.astype(np.float64) ** 3 - run_len).sum())        # sigma t^3 - t (float64: avoid int64 overflow)
N = len(amt)

rows_eff = []
for g, name in [(1, "ROMANCE_SCAM"), (2, "CEO_SCAM"), (3, "FAT_FINGER_MISTAKE"),
                (4, "DUPLICATE_PAYMENT"), (5, "ACCOUNT_REPLACEMENT_SCAM"), (6, "CUSTOMER_RECALL")]:
    m1 = grp == g; m0 = grp == 0
    n1, n2 = int(m1.sum()), int(m0.sum())
    med1 = float(np.median(amt[m1])); med0 = float(np.median(amt[m0]))
    R1 = float(ranks[m1].sum())
    U1 = R1 - n1 * (n1 + 1) / 2.0
    mu = n1 * n2 / 2.0
    var_plain = n1 * n2 * (N + 1) / 12.0
    tie_corr = tie_term / (N * (N - 1))
    var_tie = var_plain * ((N + 1) - tie_corr) / (N + 1)   # = (n1*n2/12) * [(N+1) - corr]; (N+1) counted once
    z_plain = (U1 - mu) / math.sqrt(var_plain)
    z_tie = (U1 - mu) / math.sqrt(var_tie)
    rng = np.random.default_rng(2026)
    boots = np.median(amt[m1][rng.integers(0, n1, size=(10000, n1))], axis=1)
    b_lo, b_hi = float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975))
    rows_eff.append(dict(anomaly=name, n=n1, median_usd=med1, baseline_median=med0,
                         median_ratio=med1 / med0, U1=U1, z_plain=z_plain, z_tie_corrected=z_tie,
                         mw_r=abs(z_plain) / math.sqrt(N),
                         boot_median_lo=b_lo, boot_median_hi=b_hi, boot_reps=10000))
    print(f"N03/04 {name}: med={med1:,.2f} ratio={med1/med0:.4f} z_plain={z_plain:.2f} z_tie={z_tie:.2f} bootCI=[{b_lo:,.2f},{b_hi:,.2f}]")
eff = pd.DataFrame(rows_eff)
save(eff, "V_N02N03N04_anomaly_median_mw.csv")
v11_eff = {"ROMANCE_SCAM": (0.029883, -54.595508), "CEO_SCAM": (5.625032, 17.616457),
           "FAT_FINGER_MISTAKE": (71.054074, 36.061638), "DUPLICATE_PAYMENT": (0.788687, -2.321317),
           "ACCOUNT_REPLACEMENT_SCAM": (1.085928, 0.593140), "CUSTOMER_RECALL": (0.863864, -0.444829)}
for _, r in eff.iterrows():
    ratio11, z11 = v11_eff[r["anomaly"]]
    reg(f"median_ratio_{r['anomaly']}", ratio11, round(r["median_ratio"], 6), tol=0.0005)
    reg(f"mw_z_{r['anomaly']}", z11, round(r["z_plain"], 3), tol=0.005)
base_med_v11 = 3661.895
reg("baseline_median_amount", base_med_v11, round(float(np.median(amt[grp == 0])), 3), tol=0.001)

# ================= N02: top-100 + thresholds + FF concentration =================
t100 = con.execute("""
SELECT coalesce(ANOMALY_TYPE,'(unlabeled)') a, count(*) c FROM
 (SELECT ANOMALY_TYPE FROM payments ORDER BY USD_AMOUNT DESC LIMIT 100) s
 GROUP BY 1 ORDER BY c DESC""").fetchdf()
save(t100, "V_N02_top100_composition.csv")
lab_top100 = int(t100.loc[t100["a"] != "(unlabeled)", "c"].sum())
reg("N02_top100_labeled", 88, lab_top100)
reg("N02_top100_fatfinger", 88, int(t100.loc[t100["a"] == "FAT_FINGER_MISTAKE", "c"].sum()))
p, lo, hi = wilson(lab_top100, 100)
print(f"N02 top100 labeled Wilson: {p:.3f} [{lo:.3f}, {hi:.3f}]")

thr = con.execute("""
SELECT
 sum(CASE WHEN USD_AMOUNT >= 1e5  THEN 1 ELSE 0 END) n_ge100k,
 sum(CASE WHEN USD_AMOUNT >= 1e5  AND ANOMALY_TYPE IS NOT NULL THEN 1 ELSE 0 END) lab_ge100k,
 sum(CASE WHEN USD_AMOUNT >= 1e6  THEN 1 ELSE 0 END) n_ge1m,
 sum(CASE WHEN USD_AMOUNT >= 1e6  AND ANOMALY_TYPE IS NOT NULL THEN 1 ELSE 0 END) lab_ge1m,
 sum(CASE WHEN USD_AMOUNT >= 1e7  THEN 1 ELSE 0 END) n_ge10m,
 sum(CASE WHEN USD_AMOUNT >= 1e7  AND ANOMALY_TYPE IS NOT NULL THEN 1 ELSE 0 END) lab_ge10m,
 sum(CASE WHEN USD_AMOUNT >= 1e8  THEN 1 ELSE 0 END) n_ge100m,
 sum(CASE WHEN USD_AMOUNT >= 1e8  AND ANOMALY_TYPE IS NOT NULL THEN 1 ELSE 0 END) lab_ge100m
FROM payments""").fetchdf()
thr_rows = []
for tag, nn, ll in [(">=100k", int(thr["n_ge100k"][0]), int(thr["lab_ge100k"][0])),
                    (">=1M", int(thr["n_ge1m"][0]), int(thr["lab_ge1m"][0])),
                    (">=10M", int(thr["n_ge10m"][0]), int(thr["lab_ge10m"][0])),
                    (">=100M", int(thr["n_ge100m"][0]), int(thr["lab_ge100m"][0]))]:
    pp, l2, h2 = wilson(ll, nn)
    thr_rows.append(dict(threshold=tag, n=nn, labeled=ll, labeled_share=pp, wilson_lo=l2, wilson_hi=h2))
    print(f"N02 {tag}: {ll}/{nn} = {pp*100:.2f}% [{l2*100:.2f}, {h2*100:.2f}]")
save(pd.DataFrame(thr_rows), "V_N02_labeled_share_by_threshold.csv")

ff = con.execute("""
SELECT count(*) n_ff,
       sum(CASE WHEN USD_AMOUNT >= 1e5 THEN 1 ELSE 0 END) ge100k,
       sum(CASE WHEN USD_AMOUNT >= 1e6 THEN 1 ELSE 0 END) ge1m,
       sum(USD_AMOUNT) v_all,
       sum(CASE WHEN USD_AMOUNT >= 1e5 THEN USD_AMOUNT ELSE 0 END) v_ge100k
FROM payments WHERE ANOMALY_TYPE='FAT_FINGER_MISTAKE'""").fetchdf().iloc[0]
tot_val = con.execute("SELECT sum(USD_AMOUNT) FROM payments").fetchone()[0]
ffdf = pd.DataFrame([dict(n_ff=int(ff["n_ff"]), ge100k=int(ff["ge100k"]),
                          ge100k_share=ff["ge100k"] / ff["n_ff"], ge1m=int(ff["ge1m"]),
                          ge1m_share=ff["ge1m"] / ff["n_ff"],
                          ff_ge100k_value_share=ff["v_ge100k"] / tot_val)])
save(ffdf, "V_N02_fatfinger_concentration.csv")
reg("N02_ff_rows", 1940, int(ff["n_ff"]))
reg("N02_ff_ge100k", 1118, int(ff["ge100k"]))
reg("N02_ff_ge100k_share", 0.5763, round(ff["ge100k"] / ff["n_ff"], 4), tol=0.0005)
reg("N02_ff_ge1m_share", 0.3964, round(ff["ge1m"] / ff["n_ff"], 4), tol=0.0005)
reg("N02_ff_value_share_18pct", 0.180, round(ff["v_ge100k"] / tot_val, 3), tol=0.001)

# ================= N03: romance frequency probe (high-frequency claim?) =================
rom = con.execute("""
SELECT count(*) n_rows, count(DISTINCT ORDERING_ACCOUNT) n_acc_o,
       count(DISTINCT BENEFICIARY_ACCOUNT) n_acc_b
FROM payments WHERE ANOMALY_TYPE='ROMANCE_SCAM'""").fetchdf().iloc[0]
rom_top = con.execute("""
SELECT ORDERING_ACCOUNT a, count(*) c FROM payments
 WHERE ANOMALY_TYPE='ROMANCE_SCAM' GROUP BY 1 ORDER BY c DESC LIMIT 5""").fetchdf()
base_occ = con.execute("""
WITH oc AS (SELECT ORDERING_ACCOUNT a, count(*) c FROM payments GROUP BY 1)
SELECT count(*) n_acc, median(c) med_rows_per_acc, avg(c) mean_rows_per_acc, max(c) max_rows_per_acc
FROM oc""").fetchdf().iloc[0]
romdf = pd.DataFrame([dict(romance_rows=int(rom["n_rows"]), distinct_ordering_accounts=int(rom["n_acc_o"]),
                           distinct_beneficiary_accounts=int(rom["n_acc_b"]),
                           rows_per_ordering_account=rom["n_rows"] / rom["n_acc_o"],
                           baseline_rows_per_ordering_account=base_occ["mean_rows_per_acc"],
                           baseline_median_rows_per_account=base_occ["med_rows_per_acc"],
                           baseline_max_rows_per_account=int(base_occ["max_rows_per_acc"]),
                           max_rows_single_romance_account=int(rom_top["c"].max()),
                           verdict_note="see report")])
save(romdf, "V_N03_romance_frequency_probe.csv")
save(rom_top, "V_N03_romance_top_accounts.csv")
print("N03 romance rows/account:", round(rom["n_rows"] / rom["n_acc_o"], 2),
      "vs baseline mean:", round(base_occ["mean_rows_per_acc"], 2),
      "| max single romance account:", int(rom_top["c"].max()),
      "| baseline max:", int(base_occ["max_rows_per_acc"]))

# ================= N05: hidden hops, fresh shape =================
hop = con.execute("""
SELECT len(string_split(BIC8_PATH, '...')) - 1 AS hops, count(*) n_rows,
       count(ANOMALY_TYPE) lab, median(TOTAL_DURATION) med_dur, median(USD_AMOUNT) med_amt
FROM payments WHERE CONTINUITY_QFLAG='N' GROUP BY 1 ORDER BY 1""").fetchdf()
hop["rate"] = hop["lab"] / hop["n_rows"]
wil = [wilson(int(r["lab"]), int(r["n_rows"])) for _, r in hop.iterrows()]
hop["wilson_lo"] = [w[1] for w in wil]; hop["wilson_hi"] = [w[2] for w in wil]
save(hop, "V_N05_gap_hop_profile.csv")
v11_hop = {1: (708037, 503, 140.0), 2: (54648, 29, 293.0), 3: (4188, 9, 455.5),
           4: (302, 0, 505.5), 5: (28, 0, 382.0), 6: (1, 0, 52.0)}
for _, r in hop.iterrows():
    h = int(r["hops"]); n11, l11, d11 = v11_hop[h]
    reg(f"N05_hop{h}_n", n11, int(r["n_rows"]))
    reg(f"N05_hop{h}_labeled", l11, int(r["lab"]))
    reg(f"N05_hop{h}_med_dur", d11, float(r["med_dur"]), tol=0.001)
hop3 = hop[hop["hops"] == 3].iloc[0]
rest_lab = int(hop.loc[hop["hops"] != 3, "lab"].sum())
rest_n = int(hop.loc[hop["hops"] != 3, "n_rows"].sum())
z3, p3 = two_prop(int(hop3["lab"]), int(hop3["n_rows"]), rest_lab, rest_n)
pd.DataFrame([dict(hop3_labeled=int(hop3["lab"]), hop3_n=int(hop3["n_rows"]),
                   rest_labeled=rest_lab, rest_n=rest_n,
                   z=z3, p_value=p3, method="two-proportion z (pooled)")]).to_csv(
    os.path.join(OUT, "V_N05_hop3_vs_rest.csv"), index=False)
print(f"N05 3-hop vs rest: z={z3:.2f} p={p3:.5f} | hop3 rate {hop3['rate']*100:.3f}% "
      f"CI[{hop3['wilson_lo']*100:.3f},{hop3['wilson_hi']*100:.3f}] vs hop1 "
      f"{hop.iloc[0]['rate']*100:.3f}% CI[{hop.iloc[0]['wilson_lo']*100:.3f},{hop.iloc[0]['wilson_hi']*100:.3f}]")
reg("N05_gapped_total", 767204, int(hop["n_rows"].sum()))

# ================= N06: daily series fresh + weekend test =================
daily = con.execute("""
SELECT CAST(to_timestamp(EPOCH_SECONDS) AS DATE) d, strftime(to_timestamp(EPOCH_SECONDS), '%a') dow_name,
       count(*) n_rows, count(ANOMALY_TYPE) lab
FROM payments GROUP BY 1, 2 ORDER BY 1""").fetchdf()
save(daily, "V_N06_daily_series_fresh.csv")
reg("N06_days", 93, len(daily))
reg("N06_total_rows", 10000000, int(daily["n_rows"].sum()))
peak = daily.loc[daily["n_rows"].idxmax()]
reg("N06_peak_day", "2023-06-23", str(peak["d"])[:10])
reg("N06_peak_rows", 220212, int(peak["n_rows"]))
we = daily["dow_name"].isin(["Sat", "Sun"])
k_we, n_we = int(daily.loc[we, "lab"].sum()), int(daily.loc[we, "n_rows"].sum())
k_wd, n_wd = int(daily.loc[~we, "lab"].sum()), int(daily.loc[~we, "n_rows"].sum())
p_we, lo_we, hi_we = wilson(k_we, n_we)
p_wd, lo_wd, hi_wd = wilson(k_wd, n_wd)
z_w, p_w = two_prop(k_we, n_we, k_wd, n_wd)
print(f"N06 weekend {k_we}/{n_we}={p_we*100:.4f}% CI[{lo_we*100:.4f},{hi_we*100:.4f}] | "
      f"weekday {k_wd}/{n_wd}={p_wd*100:.4f}% CI[{lo_wd*100:.4f},{hi_wd*100:.4f}] | z={z_w:.2f} p={p_w:.4f}")
reg("N06_weekend_rate", 0.000744, round(p_we, 6), tol=0.0005)
reg("N06_weekday_rate", 0.000695, round(p_wd, 6), tol=0.0005)
ci_overlap = (hi_wd >= lo_we)
wk = pd.DataFrame([dict(weekend_k=k_we, weekend_n=n_we, weekend_rate=p_we, weekend_lo=lo_we, weekend_hi=hi_we,
                        weekday_k=k_wd, weekday_n=n_wd, weekday_rate=p_wd, weekday_lo=lo_wd, weekday_hi=hi_wd,
                        z=z_w, p_value=p_w, ci_overlap=ci_overlap,
                        conclusion="NOT significant at 0.05" if p_w >= 0.05 else "significant")])
save(wk, "V_N06_weekend_vs_weekday.csv")
reg("N06_weekday_weekend_ci_overlap", True, bool(ci_overlap))
# per-calendar-week Sunday vs Saturday ("consistently above"?)
dd = daily.copy(); dd["d"] = pd.to_datetime(dd["d"])
dd["wk"] = dd["d"].dt.isocalendar().week.astype(int) + dd["d"].dt.isocalendar().year * 100
pv = dd.pivot_table(index="wk", columns="dow_name", values="n_rows")
pv = pv.dropna(subset=["Sat", "Sun"])
cmp_rows = int((pv["Sun"] > pv["Sat"]).sum())
wkcmp = pd.DataFrame([dict(weeks_with_both=len(pv), weeks_sun_gt_sat=cmp_rows,
                           min_sunday=int(pv["Sun"].min()), max_saturday=int(pv["Sat"].max()),
                           note="aggregate claim check")])
save(wkcmp, "V_N06_sunday_vs_saturday_by_week.csv")
print(f"N06 per-week Sun>Sat: {cmp_rows}/{len(pv)} | min Sunday {int(pv['Sun'].min())} vs max Saturday {int(pv['Sat'].max())}")
reg("N06_dow_sat", 434935, int(daily.loc[daily["dow_name"] == "Sat", "n_rows"].sum()))
reg("N06_dow_sun", 683541, int(daily.loc[daily["dow_name"] == "Sun", "n_rows"].sum()))
# cross-check fresh daily vs v11 daily CSV
v11d = pd.read_csv(r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Analysis_Extension\evidence\D2_daily_series.csv")
v11d["d"] = pd.to_datetime(v11d["d"]).dt.strftime("%Y-%m-%d")
mg = daily.copy(); mg["d"] = pd.to_datetime(mg["d"]).dt.strftime("%Y-%m-%d")
mrg = v11d.merge(mg, on="d", suffixes=("_v11", "_v12"))
mism = int((mrg["n_rows_v11"] != mrg["n_rows_v12"]).sum() + (mrg["labeled"] != mrg["lab"]).sum())
reg("N06_daily_series_row_mismatches_vs_v11", 0, mism)

# ================= N07: concentration + pairs, fresh =================
def conc(col):
    c = con.execute(f"SELECT {col} b, count(*) c FROM payments GROUP BY 1").fetchdf()
    c = c.sort_values("c", ascending=False).reset_index(drop=True)
    nn = c["c"].sum(); sh = (c["c"] / nn).values
    hhi = float((sh ** 2).sum())
    srt = np.sort(sh)
    gini = float((2 * np.arange(1, len(srt) + 1) - len(srt) - 1).dot(srt) / (len(srt) * srt.sum()))
    return dict(n_bics=int(len(c)), hhi=hhi, gini=gini, top1=sh[0], top5=sh[:5].sum(),
                top10=sh[:10].sum(), top50=sh[:50].sum())
co, cb = conc("ORDERING_BIC8"), conc("BENEFICIARY_BIC8")
concdf = pd.DataFrame([dict(side="ordering", **co), dict(side="beneficiary", **cb)])
save(concdf, "V_N07_bic_concentration_recalc.csv")
reg("N07_hhi_ordering", 0.00198, round(co["hhi"], 5), tol=0.0005)
reg("N07_hhi_beneficiary", 0.00269, round(cb["hhi"], 5), tol=0.0005)
reg("N07_gini_ordering", 0.8620, round(co["gini"], 4), tol=0.0005)
reg("N07_gini_beneficiary", 0.8815, round(cb["gini"], 4), tol=0.0005)
reg("N07_top10_ordering", 0.0895, round(co["top10"], 4), tol=0.0005)
reg("N07_top10_beneficiary", 0.1130, round(cb["top10"], 4), tol=0.0005)
pairs = con.execute("""
WITH pc AS (SELECT ORDERING_BIC8 o, BENEFICIARY_BIC8 b, count(*) c FROM payments GROUP BY 1, 2)
SELECT count(*) npairs, sum(CASE WHEN c > 1 THEN 1 ELSE 0 END) nrep,
       sum(CASE WHEN c > 1 THEN c ELSE 0 END) rrows, sum(c) rtotal FROM pc""").fetchdf().iloc[0]
reg("N07_distinct_pairs", 1293631, int(pairs["npairs"]))
reg("N07_repeat_row_share", 0.933, round(pairs["rrows"] / pairs["rtotal"], 3), tol=0.0005)
reg("N07_rows_total_pairs", 10000000, int(pairs["rtotal"]))
pr = pd.DataFrame([dict(distinct_pairs=int(pairs["npairs"]), repeat_pairs=int(pairs["nrep"]),
                        rows_in_repeat_pairs=int(pairs["rrows"]), total_rows=int(pairs["rtotal"]),
                        repeat_row_share=pairs["rrows"] / pairs["rtotal"],
                        median_rows_per_pair=float(con.execute(
                            "SELECT median(c) FROM (SELECT count(*) c FROM payments GROUP BY ORDERING_BIC8, BENEFICIARY_BIC8)").fetchone()[0]))])
save(pr, "V_N07_pairs_recalc.csv")
accs = con.execute("""SELECT count(DISTINCT ORDERING_ACCOUNT) a_ord, count(DISTINCT BENEFICIARY_ACCOUNT) a_ben
                      FROM payments""").fetchdf()
save(accs, "V_N07_accounts_recalc.csv")
reg("N07_accounts_ordering", 391132, int(accs["a_ord"][0]))
reg("N07_accounts_beneficiary", 2590877, int(accs["a_ben"][0]))

# ================= write match matrix + summary =================
mm = pd.DataFrame(checks)
save(mm, "V_match_matrix.csv")
print("match matrix:", int(mm["match"].sum()), "PASS /", int((~mm["match"]).sum()), "FAIL of", len(mm))
con.close()
with open(os.path.join(OUT, "V_validation_summary.json"), "w") as f:
    json.dump(dict(passed=int(mm["match"].sum()), failed=int((~mm["match"]).sum()),
                   total=len(mm), cramers_v=V, chi2=chi2, min_expected=min_exp,
                   weekend_z=z_w, weekend_p=p_w, hop3_z=z3, hop3_p=p3,
                   top100_labeled=lab_top100), f, indent=1)
print("V12 DONE (read-only source)")
