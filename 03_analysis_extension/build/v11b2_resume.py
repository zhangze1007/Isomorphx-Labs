# -*- coding: utf-8 -*-
"""v11b2 (READ-ONLY source): resume of v11b from D3c onward (D1-D2 already saved).
'sdo'/'sdb' aliases replace the reserved word 'do'. Same output conventions."""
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

n_all = 10000000

# ---------- D3c accounts ----------
acc = q("""SELECT count(DISTINCT ORDERING_ACCOUNT) n_ord_acc, count(DISTINCT BENEFICIARY_ACCOUNT) n_ben_acc
           FROM payments""").fetchone()
top_acc = q("""SELECT ORDERING_ACCOUNT a, count(*) c, sum(USD_AMOUNT) s FROM payments
               GROUP BY 1 ORDER BY c DESC LIMIT 10""").fetchdf()
save(top_acc, "D3_top_accounts.csv")
print("D3c distinct accounts: ordering", acc[0], "beneficiary", acc[1])

# ---------- D3d FF probe ----------
ffc = q("""SELECT ORDERING_BIC8 b, count(*) c FROM payments WHERE ORDERING_BIC8 LIKE 'FF%' GROUP BY 1
           UNION ALL SELECT BENEFICIARY_BIC8, count(*) FROM payments WHERE BENEFICIARY_BIC8 LIKE 'FF%' GROUP BY 1
           ORDER BY c DESC LIMIT 8""").fetchdf()
print("D3d FF candidates:\n", ffc.to_string(index=False))
save(ffc, "D3_ff_candidates.csv")

# FF-in-path probe (any segment starting FF)
ffp = q("""SELECT count(*) n,
                  count(*) FILTER (WHERE USD_AMOUNT >= 100000) ge100k,
                  sum(USD_AMOUNT) usd_sum
           FROM payments WHERE BIC8_PATH LIKE '%FF%'""").fetchone()
print("D3d FF-in-path rows:", ffp)

# ---------- D4a amount distribution ----------
amt = q("SELECT USD_AMOUNT FROM payments").fetchnumpy()["USD_AMOUNT"]
qts = [0.001, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999]
qv = np.quantile(amt, qts)
save(pd.DataFrame({"quantile": qts, "usd_amount": qv}), "D4_amount_quantiles.csv")
sk = float(pd.Series(amt).skew()); ku = float(pd.Series(amt).kurt())
save(pd.DataFrame([dict(n=len(amt), mean=float(amt.mean()), median=float(np.median(amt)),
                        skew=sk, kurtosis=ku, min=float(amt.min()), max=float(amt.max()))]),
     "D4_amount_moments.csv")
print("D4a skew:", round(sk, 3), "kurtosis:", round(ku, 1), "p99:", round(float(qv[7]), 2), "p99.9:", round(float(qv[8]), 2))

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
lab_top100 = int(r["ANOMALY_TYPE"].notna().sum())
print("D4d top100 labeled:", lab_top100, "/100")

# ---------- D4e duration distribution ----------
dur = q("SELECT TOTAL_DURATION FROM payments").fetchnumpy()["TOTAL_DURATION"]
qv_d = np.quantile(dur, qts)
save(pd.DataFrame({"quantile": qts, "duration_s": qv_d}), "D4_duration_quantiles.csv")
print("D4e duration p50/p95/p99:", qv_d[3], qv_d[6], qv_d[7])

# ---------- D4f per-currency profile ----------
r = q("""SELECT CURRENCY_CODE, count(*) n_rows, median(USD_AMOUNT) med_usd, mean(USD_AMOUNT) mean_usd,
                sum(USD_AMOUNT) usd_sum
         FROM payments GROUP BY 1 ORDER BY n_rows DESC LIMIT 12""").fetchdf()
save(r, "D4_currency_profile.csv")

# ---------- D5 Wilson CIs ----------
def wilson(k, n, z=1.959963985):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h

labeled_total = q("SELECT count(ANOMALY_TYPE) FROM payments").fetchone()[0]
annex = []
for tag, k, n_ in [("overall_anomaly_rate", labeled_total, n_all),
                   ("top100_amounts_labeled", lab_top100, 100)]:
    p, lo, hi = wilson(k, n_)
    annex.append(dict(metric=tag, k=k, n=n_, point=p, ci95_low=lo, ci95_high=hi, method="Wilson"))
# weekday vs weekend anomaly rate from daily series
ds = pd.read_csv(os.path.join(OUT, "D2_daily_series.csv"))
we_mask = ds["dow"].isin(["Saturday", "Sunday"])
k_we, n_we = int(ds.loc[we_mask, "labeled"].sum()), int(ds.loc[we_mask, "n_rows"].sum())
k_wd, n_wd = int(ds.loc[~we_mask, "labeled"].sum()), int(ds.loc[~we_mask, "n_rows"].sum())
for tag, k, n_ in [("anomaly_rate_weekday", k_wd, n_wd), ("anomaly_rate_weekend", k_we, n_we)]:
    p, lo, hi = wilson(k, n_)
    annex.append(dict(metric=tag, k=k, n=n_, point=p, ci95_low=lo, ci95_high=hi, method="Wilson"))
annexdf = pd.DataFrame(annex)
save(annexdf, "D5_wilson_intervals.csv")
print("D5 Wilson:\n", annexdf.to_string(index=False))

# ---------- D5 bootstrap medians ----------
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
print("V11B2 DONE (read-only source)")
