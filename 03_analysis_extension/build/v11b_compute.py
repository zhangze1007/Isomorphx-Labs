# -*- coding: utf-8 -*-
"""v11b (READ-ONLY source): Analysis-Extension compute pass.
Four directions (cross-dim, temporal, network, distribution) + stats annex.
Source: swift.duckdb (read-only). Outputs: analysis extension evidence/ CSVs.
Nothing in the audit package or any protected artifact is modified."""
import json
import math
import os

import duckdb
import numpy as np
import pandas as pd

DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"
OUT = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Analysis_Extension\evidence"
os.makedirs(OUT, exist_ok=True)

con = duckdb.connect(DB, read_only=True)
con.execute("SET TimeZone='UTC'")

def save(df, name):
    df.to_csv(os.path.join(OUT, name), index=False)
    print("[saved]", name, "rows:", len(df))

def q(sql):
    return con.execute(sql)

results = {}   # for stats annex / findings assembly

# ---------- validation anchors (must reconcile with audit) ----------
n_all = q("SELECT count(*) FROM payments").fetchone()[0]
type_counts = q("SELECT TRANSACTION_TYPE_CODE, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC").fetchall()
gapped = q("SELECT count(*) FROM payments WHERE CONTINUITY_QFLAG='N'").fetchone()[0]
print("VALIDATION rows:", n_all, "| types:", type_counts, "| gapped:", gapped)

# ---------- D1a type x anomaly contingency + Cramer's V ----------
r = q("""SELECT coalesce(TRANSACTION_TYPE_CODE,'?') t, coalesce(ANOMALY_TYPE,'UNLABELED') a, count(*) c
         FROM payments GROUP BY 1,2""").fetchdf()
tab = r.pivot(index="t", columns="a", values="c").fillna(0).astype(int)
save(r, "D1_type_anomaly_contingency.csv")
obs = tab.values.astype(float)
n = obs.sum(); rs = obs.sum(1, keepdims=True); cs = obs.sum(0, keepdims=True)
e = rs @ cs / n
chi2 = ((obs - e) ** 2 / e).sum()
V = math.sqrt(chi2 / (n * (min(obs.shape) - 1)))
results["cramers_v_type_anomaly"] = dict(chi2=chi2, V=V, n=int(n))
print("D1a Cramer V type~anomaly:", round(V, 4), "chi2:", round(chi2, 1))

# ---------- D1b type x participants contingency + V ----------
r = q("""SELECT coalesce(TRANSACTION_TYPE_CODE,'?') t, PARTICIPANT_COUNT p, count(*) c
         FROM payments GROUP BY 1,2""").fetchdf()
save(r, "D1_type_participants_contingency.csv")
tab = r.pivot(index="t", columns="p", values="c").fillna(0).astype(int)
obs = tab.values.astype(float)
n = obs.sum(); rs = obs.sum(1, keepdims=True); cs = obs.sum(0, keepdims=True)
e = rs @ cs / n
chi2 = ((obs - e) ** 2 / e).sum()
V = math.sqrt(chi2 / (n * (min(obs.shape) - 1)))
results["cramers_v_type_participants"] = dict(chi2=chi2, V=V, n=int(n))
print("D1b Cramer V type~participants:", round(V, 4))

# ---------- D1c labeled-anomaly amount profile + MW rank effect ----------
prof = q("""SELECT coalesce(ANOMALY_TYPE,'UNLABELED') a, count(*) n_rows,
                    median(USD_AMOUNT) med, mean(USD_AMOUNT) mean, sum(USD_AMOUNT) usd_sum,
                    quantile_cont(USD_AMOUNT,0.25) p25, quantile_cont(USD_AMOUNT,0.75) p75
             FROM payments GROUP BY 1 ORDER BY n_rows DESC""").fetchdf()
save(prof, "D1_anomaly_amount_profile.csv")
rk = q("""SELECT coalesce(ANOMALY_TYPE,'UNLABELED') a, avg(rn) avg_rn, count(*) n_rows FROM
          (SELECT ANOMALY_TYPE, row_number() OVER (ORDER BY USD_AMOUNT) rn FROM payments)
          GROUP BY 1""").fetchdf()
N = int(rk["n_rows"].sum())
eff = []
for _, row in rk[rk["a"] != "UNLABELED"].iterrows():
    n1 = int(row["n_rows"]); n2 = N - n1
    U1 = row["avg_rn"] * n1 - n1 * (n1 + 1) / 2
    mu = n1 * n2 / 2
    sd = math.sqrt(n1 * n2 * (N + 1) / 12)
    z = (U1 - mu) / sd
    eff.append(dict(anomaly=row["a"], n1=n1, U1=float(U1), z=float(z), mw_r=abs(float(z)) / math.sqrt(N),
                    median_ratio=float(prof.loc[prof["a"] == row["a"], "med"].iloc[0]) / float(prof.loc[prof["a"] == "UNLABELED", "med"].iloc[0])))
effdf = pd.DataFrame(eff)
save(effdf, "D1_anomaly_mw_effect.csv")
print("D1c MW effect sizes:\n", effdf.to_string(index=False))

# ---------- D1d anomaly rate by conversion level ----------
r = q("""SELECT CURRENCY_CONVERSION_COUNT lvl, count(*) n_rows,
                count(ANOMALY_TYPE) labeled, count(ANOMALY_TYPE)/count(*)::double rate,
                median(USD_AMOUNT) med
         FROM payments GROUP BY 1 ORDER BY 1""").fetchdf()
save(r, "D1_anomaly_rate_by_conversion.csv")
print("D1d head:\n", r.head(8).to_string(index=False))

# ---------- D1e gapped rows: profile by hidden-hop count (extra) ----------
r = q("""SELECT (length(BIC8_PATH) - length(replace(BIC8_PATH,'...','')))/3 AS extra_hops,
                count(*) n_rows, count(ANOMALY_TYPE) labeled,
                count(ANOMALY_TYPE)/count(*)::double rate, median(TOTAL_DURATION) med_dur,
                median(USD_AMOUNT) med_amt
         FROM payments WHERE CONTINUITY_QFLAG='N'
         GROUP BY 1 ORDER BY 1""").fetchdf()
save(r, "D1_gap_extra_profile.csv")
print("D1e:\n", r.to_string(index=False))

# ---------- D2a daily series ----------
r = q("""SELECT CAST(to_timestamp(EPOCH_SECONDS) AS DATE) d, count(*) n_rows,
                sum(USD_AMOUNT) usd_sum, count(ANOMALY_TYPE) labeled,
                count(ANOMALY_TYPE)/count(*)::double rate
         FROM payments GROUP BY 1 ORDER BY 1""").fetchdf()
r["dow"] = pd.to_datetime(r["d"]).dt.day_name()
save(r, "D2_daily_series.csv")
wk = r[~r["dow"].isin(["Saturday", "Sunday"])]["rate"]
we = r[r["dow"].isin(["Saturday", "Sunday"])]["rate"]
print("D2a days:", len(r), "| date range:", r["d"].min(), r["d"].max(),
      "| weekday rate mean:", round(wk.mean(), 6), "| weekend rate mean:", round(we.mean(), 6),
      "| peak day:", r.loc[r["n_rows"].idxmax(), ["d", "n_rows"]].tolist())

# ---------- D2b hour x dow matrix ----------
r = q("""SELECT extract(hour FROM to_timestamp(EPOCH_SECONDS)) h,
                isodow(to_timestamp(EPOCH_SECONDS)) dow_n, count(*) c
         FROM payments GROUP BY 1,2""").fetchdf()
save(r, "D2_hour_dow_long.csv")
wide = r.pivot(index="h", columns="dow_n", values="c").fillna(0).astype(int)
save(wide.reset_index(), "D2_hour_dow_wide.csv")

# dow validation vs audit R16 (Sat 434,935 / Sun 683,541)
dow_tot = q("""SELECT isodow(to_timestamp(EPOCH_SECONDS)) d, count(*) c FROM payments GROUP BY 1 ORDER BY 1""").fetchdf
dow_tot = dow_tot()
dow_map = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}
dow_tot["name"] = dow_tot["d"].map(dow_map)
sat = int(dow_tot.loc[dow_tot["name"] == "Sat", "c"].iloc[0])
sun = int(dow_tot.loc[dow_tot["name"] == "Sun", "c"].iloc[0])
print("VALIDATION dow Sat/Sun:", sat, sun, "| audit R16: 434935/683541 | match:", sat == 434935 and sun == 683541)
save(dow_tot, "D2_dow_totals.csv")

# ---------- D2c anomaly rate by hour / dow ----------
r = q("""SELECT extract(hour FROM to_timestamp(EPOCH_SECONDS)) h, count(*) n_rows,
                count(ANOMALY_TYPE) labeled, count(ANOMALY_TYPE)/count(*)::double rate
         FROM payments GROUP BY 1 ORDER BY 1""").fetchdf()
save(r, "D2_anomaly_rate_by_hour.csv")
r = q("""SELECT isodow(to_timestamp(EPOCH_SECONDS)) d, count(*) n_rows,
                count(ANOMALY_TYPE) labeled, count(ANOMALY_TYPE)/count(*)::double rate
         FROM payments GROUP BY 1 ORDER BY 1""").fetchdf()
save(r, "D2_anomaly_rate_by_dow.csv")
print("D2c rate by hour min/max:", r is not None)

# ---------- D3a BIC concentration (both sides) ----------
def concentration(col, tag):
    cnt = q(f"SELECT {col} b, count(*) c, sum(USD_AMOUNT) s FROM payments GROUP BY 1").fetchdf()
    cnt = cnt.sort_values("c", ascending=False).reset_index(drop=True)
    n = cnt["c"].sum()
    shares = (cnt["c"] / n).values
    hhi = float((shares ** 2).sum())
    srt = np.sort(shares)
    gini = float((2 * np.arange(1, len(srt) + 1) - len(srt) - 1).dot(srt) / (len(srt) * srt.sum()))
    summary = dict(side=tag, n_bics=int(len(cnt)), hhi=hhi, gini=gini,
                   top1_share=float(shares[0]), top5_share=float(shares[:5].sum()),
                   top10_share=float(shares[:10].sum()), top50_share=float(shares[:50].sum()))
    cnt.head(20).to_csv(os.path.join(OUT, f"D3_bic_top20_{tag}.csv"), index=False)
    print(f"D3 {tag}: HHI={hhi:.5f} Gini={gini:.4f} top1={summary['top1_share']:.4f} top10={summary['top10_share']:.4f}")
    return cnt, summary

cnt_o, sum_o = concentration("ORDERING_BIC8", "ordering")
cnt_b, sum_b = concentration("BENEFICIARY_BIC8", "beneficiary")
conc = pd.DataFrame([sum_o, sum_b])
save(conc, "D3_bic_concentration_summary.csv")
results["bic_concentration"] = dict(ordering=sum_o, beneficiary=sum_b)
print("D3 top ordering BICs:\n", cnt_o.head(6).to_string(index=False))
print("D3 top beneficiary BICs:\n", cnt_b.head(6).to_string(index=False))

# ---------- D3b pairs ----------
pairs = q("""SELECT ORDERING_BIC8 o, BENEFICIARY_BIC8 b, count(*) c, sum(USD_AMOUNT) s
             FROM payments GROUP BY 1,2""").fetchdf()
pairs.sort_values("c", ascending=False).head(20).to_csv(os.path.join(OUT, "D3_pairs_top20_count.csv"), index=False)
pairs.sort_values("s", ascending=False).head(20).to_csv(os.path.join(OUT, "D3_pairs_top20_value.csv"), index=False)
n_pairs = len(pairs)
rep_pairs = int((pairs["c"] > 1).sum()); rep_rows = int(pairs.loc[pairs["c"] > 1, "c"].sum())
results["pairs"] = dict(distinct_pairs=n_pairs, repeat_pairs=rep_pairs, rows_in_repeat_pairs=rep_rows,
                        repeat_row_share=rep_rows / n_all)
save(pd.DataFrame([results["pairs"]]), "D3_repeat_pair_share.csv")
print("D3b distinct pairs:", n_pairs, "| repeat rows share:", round(rep_rows / n_all, 4))

# ---------- D3c accounts ----------
acc = q("""SELECT count(DISTINCT ORDERING_ACCOUNT) do, count(DISTINCT BENEFICIARY_ACCOUNT) db FROM payments""").fetchone()
top_acc = q("""SELECT ORDERING_ACCOUNT a, count(*) c, sum(USD_AMOUNT) s FROM payments GROUP BY 1 ORDER BY c DESC LIMIT 10""").fetchdf()
save(top_acc, "D3_top_accounts.csv")
results["accounts"] = dict(distinct_ordering=int(acc[0]), distinct_beneficiary=int(acc[1]))
print("D3c distinct accounts:", acc)

# ---------- D3d FF probe + concentration ----------
ffc = q("""SELECT ORDERING_BIC8 b, count(*) c FROM payments WHERE ORDERING_BIC8 LIKE 'FF%' GROUP BY 1
           UNION ALL SELECT BENEFICIARY_BIC8, count(*) FROM payments WHERE BENEFICIARY_BIC8 LIKE 'FF%' GROUP BY 1
           ORDER BY c DESC LIMIT 8""").fetchdf()
print("D3d FF candidates:\n", ffc.to_string(index=False))

# ---------- D4a amount distribution ----------
amt = q("SELECT USD_AMOUNT FROM payments").fetchnumpy()["USD_AMOUNT"]
qts = [0.001, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999]
qv = np.quantile(amt, qts)
qu = pd.DataFrame({"quantile": qts, "usd_amount": qv})
save(qu, "D4_amount_quantiles.csv")
sk = float(pd.Series(amt).skew()); ku = float(pd.Series(amt).kurt())
moments = pd.DataFrame([dict(n=len(amt), mean=float(amt.mean()), median=float(np.median(amt)),
                             skew=sk, kurtosis=ku, min=float(amt.min()), max=float(amt.max()))])
save(moments, "D4_amount_moments.csv")
print("D4a amount skew:", round(sk, 3), "kurtosis:", round(ku, 1), "p99:", round(qv[7], 2), "p999:", round(qv[8], 2))

# ---------- D4b round amounts ----------
r = q("""SELECT count(*) FILTER (WHERE abs(USD_AMOUNT - round(USD_AMOUNT)) < 1e-6) exact_int,
                count(*) FILTER (WHERE abs(USD_AMOUNT/100 - round(USD_AMOUNT/100)) < 1e-9) round100,
                count(*) FILTER (WHERE abs(USD_AMOUNT/1000 - round(USD_AMOUNT/1000)) < 1e-9) round1000,
                count(*) n FROM payments""").fetchdf()
r["int_share"] = r["exact_int"] / r["n"]; r["round100_share"] = r["round100"] / r["n"]; r["round1000_share"] = r["round1000"] / r["n"]
save(r, "D4_round_amounts.csv")
print("D4b:", r.to_dict("records"))

# ---------- D4c log10 histogram ----------
r = q("""SELECT floor(log10(USD_AMOUNT)) b, count(*) n_rows, count(ANOMALY_TYPE) labeled
         FROM payments GROUP BY 1 ORDER BY 1""").fetchdf()
save(r, "D4_log_amount_histogram.csv")

# ---------- D4d top-100 amounts ----------
r = q("""SELECT row_number() OVER (ORDER BY USD_AMOUNT DESC) rank_no, USD_AMOUNT, CURRENCY_CODE,
                TRANSACTION_TYPE_CODE, PARTICIPANT_COUNT, ANOMALY_TYPE, ORDERING_BIC8, BENEFICIARY_BIC8,
                TOTAL_DURATION, EPOCH_SECONDS
         FROM payments ORDER BY USD_AMOUNT DESC LIMIT 100""").fetchdf()
save(r, "D4_top100_amounts.csv")
labeled_top100 = int(r["ANOMALY_TYPE"].notna().sum())
print("D4d top100 labeled share:", labeled_top100, "/100")

# ---------- D4e duration distribution ----------
dur = q("SELECT TOTAL_DURATION FROM payments").fetchnumpy()["TOTAL_DURATION"]
qv_d = np.quantile(dur, qts)
du = pd.DataFrame({"quantile": qts, "duration_s": qv_d})
save(du, "D4_duration_quantiles.csv")
print("D4e duration p50/p95/p99:", qv_d[3], qv_d[6], qv_d[7])

# ---------- D4f per-currency profile (top 12 by rows) ----------
r = q("""SELECT CURRENCY_CODE, count(*) n_rows, median(USD_AMOUNT) med_usd, mean(USD_AMOUNT) mean_usd,
                sum(USD_AMOUNT) usd_sum
         FROM payments GROUP BY 1 ORDER BY n_rows DESC LIMIT 12""").fetchdf()
save(r, "D4_currency_profile.csv")

# ---------- stats annex: Wilson CIs for key proportions ----------
def wilson(k, n, z=1.959963985):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h

labeled_total = q("SELECT count(ANOMALY_TYPE) FROM payments").fetchone()[0]
ff_rows, ff_big = q("""SELECT count(*), count(*) FILTER (WHERE USD_AMOUNT >= 100000)
                        FROM payments WHERE ORDERING_BIC8 LIKE 'FF%' OR BENEFICIARY_BIC8 LIKE 'FF%'""").fetchone()
mis_o, mis_b = q("""SELECT count(*) FILTER (WHERE ORDERING_BIC8 IS NULL), count(*) FILTER (WHERE BENEFICIARY_BIC8 IS NULL)
                    FROM payments""").fetchone()
annex = []
for tag, k, n_ in [("overall_anomaly_rate", labeled_total, n_all),
                   ("ff_rows_ge_100k", ff_big, ff_rows),
                   ("top100_labeled", labeled_top100, 100)]:
    p, lo, hi = wilson(k, n_)
    annex.append(dict(metric=tag, k=k, n=n_, point=p, ci95_low=lo, ci95_high=hi, method="Wilson"))
annexdf = pd.DataFrame(annex)
save(annexdf, "D5_wilson_intervals.csv")
print("D5 Wilson:\n", annexdf.to_string(index=False))

# ---------- bootstrap CI for median duration & median amount ----------
rng = np.random.default_rng(42)
def boot_median(x, reps=1000, sub=200000):
    meds = np.empty(reps)
    n = len(x)
    for i in range(reps):
        idx = rng.integers(0, n, size=sub)
        meds[i] = np.median(x[idx])
    return np.quantile(meds, [0.025, 0.5, 0.975])
bm_d = boot_median(dur)
bm_a = boot_median(amt)
boot = pd.DataFrame([dict(metric="median_total_duration_s", lo=bm_d[0], med=bm_d[1], hi=bm_d[2]),
                     dict(metric="median_usd_amount", lo=bm_a[0], med=bm_a[1], hi=bm_a[2])])
save(boot, "D5_bootstrap_medians.csv")
print("D5 bootstrap:\n", boot.to_string(index=False))

con.close()
with open(os.path.join(OUT, "..", "build", "v11b_results.json"), "w") as f:
    json.dump(results, f, indent=1, default=str)
print("V11B DONE (read-only source)")
