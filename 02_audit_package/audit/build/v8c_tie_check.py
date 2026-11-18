# -*- coding: utf-8 -*-
"""V8c (read-only): settle three questions about the home-currency map:
A) does F2_home_currency_full.csv really contain an 'NA' row (null-parsed by pandas defaults)?
B) do NA/ER appear as Direct ORDERING countries (i.e. belong in the map at all)?
C) how does the 1 EUR / 1 AUD NR tie resolve under the ORIGINAL eda3 F1/F2/F3 query shapes?
"""
import os
import duckdb
import pandas as pd

BASE = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
E3 = os.path.join(BASE, "eda3")
PKG = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package"
EV = os.path.join(PKG, "audit", "evidence")

raw = pd.read_csv(os.path.join(E3, "F2_home_currency_full.csv"), keep_default_na=False)
print("=== A. raw CSV read (keep_default_na=False) ===")
print("rows:", len(raw), "| NA row:", raw.loc[raw["cc"] == "NA"].to_dict("records"),
      "| ER row:", raw.loc[raw["cc"] == "ER"].to_dict("records"))

con = duckdb.connect(os.path.join(BASE, "swift.duckdb"), read_only=True)
print("\n=== B. Direct rows with NA / ER ordering or beneficiary country ===")
b = con.execute("""
    SELECT substr(ORDERING_BIC8,5,2) AS side_cc,
           sum(CASE WHEN TRANSACTION_TYPE_CODE='Direct' THEN 1 ELSE 0 END) AS direct_rows,
           count(*) AS all_rows
    FROM payments
    WHERE substr(ORDERING_BIC8,5,2) IN ('NA','ER') OR substr(BENEFICIARY_BIC8,5,2) IN ('NA','ER')
    GROUP BY 1 ORDER BY 1
""").df()
print("endpoint-involvement counts:")
print(b.to_string())
for cc in ("NA", "ER"):
    modes = con.execute(
        "SELECT CURRENCY_CODE, count(*) n FROM payments WHERE TRANSACTION_TYPE_CODE='Direct' "
        "AND substr(ORDERING_BIC8,5,2) = ? GROUP BY 1 ORDER BY 2 DESC, 1", [cc]).df()
    print("Direct ORDERING=NA currency modes:" if cc == "NA" else "Direct ORDERING=ER currency modes:")
    print(modes.to_string())

print("\n=== C. raw NR Direct tie (ordering side) ===")
tie = con.execute("""
    SELECT substr(ORDERING_BIC8,5,2) AS o_cc, substr(BENEFICIARY_BIC8,5,2) AS b_cc,
           CURRENCY_CODE, count(*) AS n
    FROM payments
    WHERE TRANSACTION_TYPE_CODE='Direct' AND substr(ORDERING_BIC8,5,2)='NR'
    GROUP BY 1,2,3 ORDER BY 3
""").df()
print(tie.to_string())

f2_sql = """WITH modes AS (
   SELECT substr(ORDERING_BIC8,5,2) AS cc, CURRENCY_CODE AS cur, count(*) n,
          row_number() OVER (PARTITION BY substr(ORDERING_BIC8,5,2) ORDER BY count(*) DESC) rn
   FROM payments WHERE TRANSACTION_TYPE_CODE='Direct' GROUP BY 1,2)
 SELECT cc, cur AS home_currency, n FROM modes WHERE rn=1 ORDER BY cc"""
f2n = con.execute(f2_sql).df()
print("verbatim F2 (standalone, ORDER BY cc): NR ->",
      f2n.loc[f2n["cc"] == "NR", ["home_currency", "n"]].to_dict("records"))

f1_sql = """WITH home AS (
   SELECT cc, cur FROM (
     SELECT substr(ORDERING_BIC8,5,2) AS cc, CURRENCY_CODE AS cur, count(*) n,
            row_number() OVER (PARTITION BY substr(ORDERING_BIC8,5,2) ORDER BY count(*) DESC) rn
     FROM payments WHERE TRANSACTION_TYPE_CODE='Direct' GROUP BY 1,2
   ) WHERE rn=1),
 seg AS (SELECT rowid, CURRENCY_CONVERSION_COUNT AS conv, string_split(BIC8_PATH, ';') AS segs
         FROM payments WHERE CONTINUITY_QFLAG='Y'),
 flat AS (
   SELECT s.rowid, s.conv, t.i, substr(t.x,5,2) AS cc,
          lead(substr(t.x,5,2)) OVER (PARTITION BY s.rowid ORDER BY t.i) AS cc_next
   FROM seg s, unnest(s.segs) WITH ORDINALITY AS t(x, i)),
 per_row AS (
   SELECT f.rowid, f.conv,
          sum(CASE WHEN f.cc_next IS NOT NULL AND coalesce(h1.cur,'?') <> coalesce(h2.cur,'?') THEN 1 ELSE 0 END) AS fx
   FROM flat f LEFT JOIN home h1 ON h1.cc = f.cc LEFT JOIN home h2 ON h2.cc = f.cc_next
   GROUP BY 1,2)
 SELECT conv, fx, count(*) n FROM per_row GROUP BY 1,2 ORDER BY 1,2"""
f1n = con.execute(f1_sql).df()
off = f1n[f1n["conv"] != f1n["fx"]]
print("verbatim F1 (inline home CTE): rows=%d, off-diagonal cells=%d, total=%d"
      % (len(f1n), len(off), int(f1n["n"].sum())))
if len(off):
    print(off.to_string())

f3_sql = f1_sql.replace(
    "SELECT conv, fx, count(*) n FROM per_row GROUP BY 1,2 ORDER BY 1,2",
    """SELECT p.TRANSACTION_TYPE_CODE, p.CURRENCY_CONVERSION_COUNT AS conv,
       substr(p.ORDERING_BIC8,5,2) AS o_cc, substr(p.BENEFICIARY_BIC8,5,2) AS b_cc,
       p.CURRENCY_CODE, p.PARTICIPANT_COUNT
FROM per_row r JOIN payments p ON p.rowid = r.rowid
WHERE r.conv <> r.fx""")
f3n = con.execute(f3_sql).df()
print("verbatim F3 exception rows (inline home CTE):", len(f3n))
if len(f3n):
    print(f3n.to_string())

tie_rows = con.execute("""
    SELECT EPOCH_SECONDS, CURRENCY_CODE, USD_AMOUNT, ORDERING_BIC8, BENEFICIARY_BIC8,
           substr(ORDERING_BIC8,5,2) AS ordering_country, substr(BENEFICIARY_BIC8,5,2) AS beneficiary_country,
           TRANSACTION_TYPE_CODE, CURRENCY_CONVERSION_COUNT
    FROM payments
    WHERE TRANSACTION_TYPE_CODE='Direct' AND (substr(ORDERING_BIC8,5,2)='NR' OR substr(BENEFICIARY_BIC8,5,2)='NR')
    ORDER BY EPOCH_SECONDS
""").df()
tie_rows.to_csv(os.path.join(EV, "NR_home_tie_source_rows.csv"), index=False)
print("saved NR_home_tie_source_rows.csv rows=%d" % len(tie_rows))
con.close()
print("V8C DONE")
