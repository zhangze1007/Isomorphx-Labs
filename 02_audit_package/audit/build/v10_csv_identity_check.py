# -*- coding: utf-8 -*-
"""v10 (READ-ONLY): teammate-CSV identity check.
1) independent logical record counts on the official CSV: DuckDB direct read,
   pandas, physical newline scan, Polars (if installed)
2) epoch-sum fingerprint vs the previously audited derived DB (swift.duckdb)
No dataset is modified; no new EDA.
"""
import os

CSV = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data\swift_umdac_datathon_2026_fictitious_payment_data.csv"
DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"

print("file:", CSV)
print("size_bytes:", os.path.getsize(CSV))

# ---- 1. physical line scan (binary, chunked) ----
n_nl = 0
with open(CSV, "rb") as f:
    while True:
        b = f.read(1 << 24)
        if not b:
            break
        n_nl += b.count(b"\n")
print("physical_newlines:", n_nl)

# ---- 2. DuckDB direct logical count + epoch fingerprint on the CSV itself ----
import duckdb
con = duckdb.connect()
sql = ("SELECT count(*), sum(EPOCH_SECONDS), min(EPOCH_SECONDS), max(EPOCH_SECONDS) "
       "FROM read_csv('%s', header=true)" % CSV)
rows, esum, emin, emax = con.execute(sql).fetchone()
print("duckdb_direct_csv: rows=%s epoch_sum=%s epoch_min=%s epoch_max=%s" % (rows, esum, emin, emax))

# ---- 3. previous audit fingerprint (derived DB) ----
con2 = duckdb.connect(DB, read_only=True)
r2 = con2.execute("SELECT count(*), sum(EPOCH_SECONDS), min(EPOCH_SECONDS), max(EPOCH_SECONDS) FROM payments").fetchone()
print("audit_db_swift:    rows=%s epoch_sum=%s epoch_min=%s epoch_max=%s" % r2)
print("fingerprint_match:", (rows, esum, emin, emax) == r2)
con2.close()

# ---- 4. pandas independent count (single cheap column; name first, index fallback) ----
import pandas as pd
try:
    df = pd.read_csv(CSV, usecols=["EPOCH_SECONDS"])
    print("pandas_rows (usecols=['EPOCH_SECONDS']):", len(df))
except ValueError as e:
    print("name-based usecols failed (%s); falling back to index 1" % e)
    df = pd.read_csv(CSV, usecols=[1])
    print("pandas_rows (usecols=[1]):", len(df))
print("pandas engine/version:", pd.__version__)

# ---- 5. Polars (optional, streaming count) ----
try:
    import polars as pl
    n = pl.scan_csv(CSV).select(pl.len()).collect().item()
    print("polars_rows (scan_csv):", n)
except Exception as e:
    print("polars unavailable or failed:", type(e).__name__, str(e)[:120])

print("V10 DONE (read-only)")
