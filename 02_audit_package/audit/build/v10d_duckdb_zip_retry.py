# -*- coding: utf-8 -*-
"""v10d (READ-ONLY): last DuckDB-on-zip attempt with fully explicit dialect.
Byte-identity is already proven by SHA-256 (v10c); this is a best-effort direct count.
No dataset is modified; no new EDA.
"""
import duckdb

ZIP = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data.zip"
COLS = ["DISCLAIMER", "EPOCH_SECONDS", "CURRENCY_CODE", "USD_AMOUNT", "ORDERING_BIC8",
        "BENEFICIARY_BIC8", "BIC8_PATH", "TOTAL_DURATION", "CONTINUITY_QFLAG",
        "CURRENCY_CONVERSION_COUNT", "PARTICIPANT_COUNT", "TRANSACTION_TYPE_CODE",
        "ORDERING_ACCOUNT", "BENEFICIARY_ACCOUNT", "ORDERING_DETAILS", "ORDERING_TOKENS",
        "BENEFICIARY_DETAILS", "BENEFICIARY_TOKENS", "ORDERING_TYPE",
        "BENEFICIARY_TYPE", "ANOMALY_TYPE"]

colmap = ", ".join(
    ("'EPOCH_SECONDS': 'BIGINT'" if c == "EPOCH_SECONDS" else "'%s': 'VARCHAR'" % c)
    for c in COLS
)

ATTEMPTS = [
    ("A explicit newline",
     "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv(?, header=true, delim=',', new_line=E'\\n', columns={%s})" % colmap),
    ("B explicit escape+newline",
     "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv(?, header=true, delim=',', quote='\"', escape='\"', new_line=E'\\n', columns={%s})" % colmap),
    ("C strict_mode=false",
     "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv(?, header=true, delim=',', strict_mode=false, columns={%s})" % colmap),
    ("D sample_size=-1 (full sniff)",
     "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv(?, header=true, delim=',', sample_size=-1, columns={%s})" % colmap),
]

ok = False
for tag, sql in ATTEMPTS:
    try:
        con = duckdb.connect()
        n, esum = con.execute(sql, [ZIP]).fetchone()
        con.close()
        print("%s -> rows: %s | epoch_sum: %s" % (tag, n, esum))
        print("epoch_sum_matches_v10_baseline:", esum == 16869273737817294)
        ok = True
        break
    except Exception as e:
        print("%s FAILED: %s | %s" % (tag, type(e).__name__, str(e)[:200]))

print("duckdb_direct_zip_count_succeeded:", ok)
print("V10D DONE (read-only)")
