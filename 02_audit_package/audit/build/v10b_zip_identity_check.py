# -*- coding: utf-8 -*-
"""v10b (READ-ONLY): teammate file = the ZIP itself.
1) zip central directory: members, sizes, CRC32, method, zip64 flag
2) CRC32 of the official CSV -> byte-identity verdict vs the zip member
3) independent logical record counts on the zip member: pandas + DuckDB
   (+ csv-module streaming fallback), physical-newline count of the inner stream
4) if inner count != 10,000,000: prefix-truncation fingerprint test
No dataset is modified; no new EDA.
"""
import csv
import io
import os
import zipfile
import zlib

ZIP = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data.zip"
CSV = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data\swift_umdac_datathon_2026_fictitious_payment_data.csv"
DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"

print("zip_size_bytes:", os.path.getsize(ZIP))
z = zipfile.ZipFile(ZIP)
infos = z.infolist()
print("member_count:", len(infos))
for i in infos:
    print("member:", i.filename, "| uncompressed:", i.file_size, "| compressed:", i.compress_size,
          "| CRC32:", hex(i.CRC), "| method:", i.compress_type,
          "| zip64:", (i.file_size >= 0xFFFFFFFF or i.compress_size >= 0xFFFFFFFF))
member = infos[0].filename

crc = 0
with open(CSV, "rb") as f:
    while True:
        b = f.read(1 << 24)
        if not b:
            break
        crc = zlib.crc32(b, crc)
print("official_csv_crc32:", hex(crc))
same = any(i.CRC == crc for i in infos)
print("byte_identity_by_crc32:", same)

# ---- pandas count on the zip (first member; single cheap column) ----
import pandas as pd
n_pd = None
try:
    df = pd.read_csv(ZIP, usecols=["EPOCH_SECONDS"])
    n_pd = len(df)
    print("pandas_plain_zip_read: OK")
except Exception as e:
    print("pandas_plain_zip_read FAILED:", type(e).__name__, str(e)[:300])
    try:
        df = pd.read_csv(ZIP, compression={"method": "zip", "member": member}, usecols=[1])
        n_pd = len(df)
    except Exception as e2:
        print("pandas_explicit_member_read FAILED:", type(e2).__name__, str(e2)[:300])
print("pandas_rows_on_zip:", n_pd)

# ---- DuckDB count on the zip ----
import duckdb
con = duckdb.connect()
n_dd = esum = None
try:
    n_dd, esum = con.execute(
        "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv('%s', header=true)" % ZIP).fetchone()
except Exception as e:
    print("duckdb_zip_read FAILED:", type(e).__name__, str(e)[:300])
print("duckdb_rows_on_zip:", n_dd, "| epoch_sum:", esum)

# ---- csv-module streaming fallback count + inner newline scan (only if needed) ----
if n_dd is None:
    n_total = 0
    n_nl_inner = 0
    first_row = None
    err = None
    with zipfile.ZipFile(ZIP) as zz:
        with zz.open(member) as raw:
            reader = csv.reader(io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline=""))
            try:
                for row in reader:
                    if first_row is None:
                        first_row = row[:3]
                    n_total += 1
            except Exception as e:
                err = "%s: %s" % (type(e).__name__, str(e)[:200])
    print("csv_module_total_lines_incl_header:", n_total, "| logical_records:", None if n_total == 0 else n_total - 1)
    print("csv_module_first_row:", first_row, "| stream_error:", err)

# ---- prefix-truncation fingerprint if inner count differs from the audit population ----
if n_dd is not None and n_dd != 10000000:
    con2 = duckdb.connect(DB, read_only=True)
    fp = con2.execute("SELECT sum(EPOCH_SECONDS) FROM (SELECT EPOCH_SECONDS FROM payments "
                      "ORDER BY rowid LIMIT %d)" % int(n_dd)).fetchone()[0]
    con2.close()
    print("official_first_%d_rows_epoch_sum: %s | matches_inner: %s" % (n_dd, fp, fp == esum))

print("V10B DONE (read-only)")
