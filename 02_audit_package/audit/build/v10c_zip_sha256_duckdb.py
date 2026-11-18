# -*- coding: utf-8 -*-
"""v10c (READ-ONLY): cryptographic identity of the zip member + DuckDB explicit count.
1) SHA-256 of the zip member streamed straight from the archive (no extraction to disk)
2) SHA-256 of the official CSV, streamed live, compared with the recorded audit hash
   -> full cryptographic byte-identity verdict (CRC32 in v10b is only 32-bit)
3) DuckDB count + EPOCH_SECONDS sum on the ZIP with explicit dialect/columns
   (v10b sniffing failed because quoted multi-line fields break the sniffer)
No dataset is modified; no new EDA.
"""
import hashlib
import os
import zipfile

ZIP = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data.zip"
CSV = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data\swift_umdac_datathon_2026_fictitious_payment_data.csv"
RECORDED_CSV_SHA = "86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363"

def sha256_path(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 24)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def sha256_zip_member(zip_path):
    zf = zipfile.ZipFile(zip_path)
    member = zf.infolist()[0].filename
    h = hashlib.sha256()
    n = 0
    with zf.open(member) as raw:
        while True:
            b = raw.read(1 << 24)
            if not b:
                break
            h.update(b)
            n += len(b)
    return member, n, h.hexdigest()

# ---- 0) header line -> column list (from official CSV, first physical line) ----
with open(CSV, "rb") as f:
    header_line = f.readline().decode("utf-8").strip()
cols = header_line.split(",")
print("header_fields:", len(cols))
print("header_line:", header_line[:300])

# ---- 1) SHA-256 of zip member, streamed ----
member, inner_bytes, member_sha = sha256_zip_member(ZIP)
print("zip_member:", member)
print("zip_member_uncompressed_bytes:", inner_bytes)
print("zip_member_sha256:", member_sha.upper())

# ---- 2) SHA-256 of official CSV, live ----
official_size = os.path.getsize(CSV)
official_sha = sha256_path(CSV)
print("official_csv_size:", official_size)
print("official_csv_sha256_live:", official_sha.upper())
print("official_csv_sha256_recorded:", RECORDED_CSV_SHA)
print("official_matches_recorded_hash:", official_sha.upper() == RECORDED_CSV_SHA)
print("size_member_vs_official:", inner_bytes == official_size)
print("BYTE_IDENTITY_SHA256:", member_sha.upper() == official_sha.upper())

# ---- 3) DuckDB explicit-dialect count on the zip ----
duck_ok = False
try:
    import duckdb
    colmap = ", ".join(
        ("'EPOCH_SECONDS': 'BIGINT'" if c == "EPOCH_SECONDS" else "'%s': 'VARCHAR'" % c)
        for c in cols
    )
    con = duckdb.connect()
    n_dd, esum = con.execute(
        "SELECT count(*), sum(EPOCH_SECONDS) FROM read_csv(?, header=true, delim=',', columns={%s})"
        % colmap, [ZIP]).fetchone()
    con.close()
    duck_ok = True
    print("duckdb_rows_on_zip:", n_dd, "| epoch_sum:", esum)
    print("duckdb_epoch_sum_matches_v10_baseline:", esum == 16869273737817294)
except Exception as e:
    print("duckdb_zip_read FAILED:", type(e).__name__, str(e)[:400])

print("V10C DONE (read-only)")
