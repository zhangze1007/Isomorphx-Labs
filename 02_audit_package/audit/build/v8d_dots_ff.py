# -*- coding: utf-8 -*-
"""V8d (read-only): two residual verification items.
1) per gapped row: does the count of '...' segments equal extra = nseg - participants?
2) FAT_FINGER concentration above $100k: row-share and USD-value share (>= $100k and >= $1M).
"""
import os
import duckdb
import pandas as pd

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
EV = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package\audit\evidence"

con = duckdb.connect(os.path.join(BASE, "swift.duckdb"), read_only=True)

print("=== 1. dots count vs extra per gapped row ===")
dd = con.execute("""
    WITH v AS (SELECT (len(BIC8_PATH) - length(replace(BIC8_PATH, '...', ''))) / 3 AS dots,
                      len(string_split(BIC8_PATH,';')) - PARTICIPANT_COUNT AS extra
               FROM payments WHERE CONTINUITY_QFLAG = 'N')
    SELECT dots, extra, count(*) AS rows FROM v GROUP BY 1, 2 ORDER BY 2, 1
""").df()
print(dd.to_string())
dd.to_csv(os.path.join(EV, "R4_dots_vs_extra_gapped.csv"), index=False)
print("saved R4_dots_vs_extra_gapped.csv rows=%d" % len(dd))
eq = con.execute("""
    SELECT sum(CASE WHEN (len(BIC8_PATH) - length(replace(BIC8_PATH, '...', ''))) / 3
                      = len(string_split(BIC8_PATH,';')) - PARTICIPANT_COUNT THEN 1 ELSE 0 END),
           count(*)
    FROM payments WHERE CONTINUITY_QFLAG = 'N'
""").fetchone()
print("gapped rows with dots == extra: %s / %s" % (eq[0], eq[1]))

print("\n=== 2. FAT_FINGER concentration above $100k ===")
ff = con.execute("""
    SELECT count(*) AS ff_rows,
           sum(CASE WHEN USD_AMOUNT >= 100000 THEN 1 ELSE 0 END) AS ff_ge100k,
           sum(CASE WHEN USD_AMOUNT >= 1000000 THEN 1 ELSE 0 END) AS ff_ge1m,
           sum(USD_AMOUNT) AS ff_value,
           sum(CASE WHEN USD_AMOUNT >= 100000 THEN USD_AMOUNT ELSE 0 END) AS ff_value_ge100k,
           sum(CASE WHEN USD_AMOUNT >= 1000000 THEN USD_AMOUNT ELSE 0 END) AS ff_value_ge1m
    FROM payments WHERE ANOMALY_TYPE = 'FAT_FINGER_MISTAKE'
""").fetchone()
big = con.execute("SELECT count(*), sum(USD_AMOUNT) FROM payments WHERE USD_AMOUNT >= 100000").fetchone()
allv = con.execute("SELECT count(*), sum(USD_AMOUNT) FROM payments").fetchone()
print("FF rows=%s | FF>=100k rows=%s (%.2f%% of FF rows) | FF>=1M rows=%s (%.2f%% of FF rows)"
      % (ff[0], ff[1], 100.0 * ff[1] / ff[0], ff[2], 100.0 * ff[2] / ff[0]))
print("FF total value=%.2f | FF value>=100k as %% of FF value=%.2f%% | as %% of ALL value=%.2f%%"
      % (ff[3], 100.0 * ff[5] / ff[3], 100.0 * ff[5] / allv[1]))
print("rows>=100k: %s of %s (%.4f%% of all rows) | their value share of ALL value: n/a here"
      % (big[0], allv[0], 100.0 * big[0] / allv[0]))
out = pd.DataFrame([
    ["FF rows >= $100k / all FF rows", int(ff[1]), int(ff[0]), round(100.0 * ff[1] / ff[0], 2)],
    ["FF rows >= $1M / all FF rows", int(ff[2]), int(ff[0]), round(100.0 * ff[2] / ff[0], 2)],
    ["FF value >= $100k / all FF value", None, None, round(100.0 * ff[5] / ff[3], 2)],
    ["FF value >= $100k / all payment value", None, None, round(100.0 * ff[5] / allv[1], 2)],
    ["FF rows >= $100k / all rows >= $100k", int(ff[1]), int(big[0]), round(100.0 * ff[1] / big[0], 4)],
], columns=["metric", "num", "den", "pct"])
out.to_csv(os.path.join(EV, "FF_concentration_above_100k.csv"), index=False)
print("saved FF_concentration_above_100k.csv")

con.close()
print("V8D DONE")
