# -*- coding: utf-8 -*-
"""v11a (READ-ONLY): schema + value-domain probe of swift.duckdb for the
Analysis-Extension round. No data is modified; no outputs written yet."""
import duckdb

DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"
con = duckdb.connect(DB, read_only=True)

print("== tables ==")
print(con.execute("SHOW TABLES").fetchall())

print("== schema ==")
for r in con.execute("DESCRIBE payments").fetchall():
    print(r[0], "|", r[1])

print("== row count ==")
print(con.execute("SELECT count(*) FROM payments").fetchone()[0])

def one(sql, tag):
    try:
        print(tag, "->", con.execute(sql).fetchall()[:25])
    except Exception as e:
        print(tag, "FAILED:", type(e).__name__, str(e)[:200])

one("SELECT count(DISTINCT TRANSACTION_TYPE_CODE), count(DISTINCT ANOMALY_TYPE), "
    "count(DISTINCT CURRENCY_CODE), count(DISTINCT ORDERING_BIC8), count(DISTINCT BENEFICIARY_BIC8) FROM payments",
    "distinct counts [type,anomaly,ccy,obic8,bbic8]")
one("SELECT TRANSACTION_TYPE_CODE, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC", "type codes")
one("SELECT ANOMALY_TYPE, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC", "anomaly codes")
one("SELECT CONTINUITY_QFLAG, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC", "continuity flag")
one("SELECT ORDERING_TYPE, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC", "ordering_type")
one("SELECT BENEFICIARY_TYPE, count(*) FROM payments GROUP BY 1 ORDER BY 2 DESC", "beneficiary_type")
one("SELECT min(EPOCH_SECONDS), max(EPOCH_SECONDS), "
    "min(USD_AMOUNT), max(USD_AMOUNT), quantile_cont(USD_AMOUNT, 0.5), "
    "min(TOTAL_DURATION), max(TOTAL_DURATION), quantile_cont(TOTAL_DURATION, 0.5), "
    "min(PARTICIPANT_COUNT), max(PARTICIPANT_COUNT), max(CURRENCY_CONVERSION_COUNT) FROM payments",
    "ranges [epoch, amount, duration, participants, conv]")
one("SELECT CURRENCY_CODE, count(*) c, sum(USD_AMOUNT) FROM payments GROUP BY 1 ORDER BY c DESC LIMIT 12", "top currencies")
one("SELECT BIC8_PATH FROM payments WHERE BIC8_PATH IS NOT NULL AND length(BIC8_PATH)>12 LIMIT 3", "gapped path samples")
one("SELECT BIC8_PATH FROM payments LIMIT 3", "plain path samples")
one("SELECT ORDERING_DETAILS FROM payments WHERE length(ORDERING_DETAILS)>40 LIMIT 2", "ordering_details samples")
one("SELECT ORDERING_TOKENS FROM payments WHERE length(ORDERING_TOKENS)>40 LIMIT 2", "ordering_tokens sample")
one("SELECT ORDERING_ACCOUNT, BENEFICIARY_ACCOUNT FROM payments LIMIT 5", "account samples")
one("SELECT DISCLAIMER FROM payments LIMIT 1", "disclaimer head")
con.close()
print("V11A DONE (read-only)")
