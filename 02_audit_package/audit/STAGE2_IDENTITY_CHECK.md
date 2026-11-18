# Stage 2 — File-Identity & Row-Count Integrity Check

**Date:** 2026-11-16 · **Mode:** READ-ONLY (no dataset modified; no new EDA)
**Trigger:** teammate reported `pd.read_csv` → **1,048,575 rows**; question: is their file byte-identical to the audited original?

## Objects examined

| Object | Size (B) | SHA-256 |
|---|---:|---|
| Audited original CSV (protected) | 4,952,194,328 | `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363` (live-recomputed, matches record) |
| Teammate's current file (ZIP) | 1,563,561,489 | `5C7A6164E3BE2508F49F8EC2163004EED443FCD18F166147AC0CC34AE2E86D96` |
| ZIP member (auto-decompressed stream) | 4,952,194,328 | `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363` — **identical** |

ZIP central directory: 1 member (`swift_umdac_datathon_2026_fictitious_payment_data.csv`), deflate (method 8), zip64, uncompressed 4,952,194,328 B, CRC32 `0xD0C02491`.

## The 5 checks

1. **Recorded original SHA-256:** `86762A76…D8363` (per audit package MANIFEST); recomputed live on 2026-11-16 → match.
2. **Current file (teammate's ZIP):** 1,563,561,489 B, SHA-256 `5C7A6164…6D96`; inner member 4,952,194,328 B, SHA-256 `86762A76…D8363`.
3. **Same-file verdict: YES.** Triple proof — (a) member uncompressed size equals official size exactly; (b) CRC32 of member `0xD0C02491` equals CRC32 of official CSV; (c) SHA-256 streamed from the member equals official live hash equals recorded hash. The ZIP is a clean container of a byte-identical copy.
4. **Independent logical count on the current file:**
   - pandas 3.1.1 (C engine, RFC-aware) directly on the ZIP: **10,000,000** data rows.
   - Python `csv` module streaming the member: 10,000,001 lines incl. header → **10,000,000** logical records; header = `DISCLAIMER,EPOCH_SECONDS,CURRENCY_CODE,…,ANOMALY_TYPE` (21 cols).
   - DuckDB 2.0 direct ZIP read: **fails at dialect sniffing** (quoted multi-line disclaimer fields defeat the sniffer; tried explicit `columns`+`delim`, `new_line`, `escape`, `strict_mode=false`, `sample_size=-1`). Documented limitation — but v10 already counted the byte-identical CSV with DuckDB: **10,000,000**, epoch fingerprint Σ=16,869,273,737,817,294 matching `swift.duckdb`. By SHA-256 identity that count applies verbatim to the member's bytes.
   - Polars: no ZIP support in `read_csv`; v10 `scan_csv` on the byte-identical CSV: **10,000,000**.
5. **Why exactly 1,048,575:** it is 2²⁰−1 — the Excel/WPS worksheet capacity (1,048,576 rows incl. header → 1,048,575 data rows). Plain `pd.read_csv` on this ZIP/CSV provably yields 10,000,000, so the number can only originate downstream of the data: an extracted copy opened & re-saved in Excel/WPS (truncation warning), an `.xlsx` derivative read via `pandas.read_excel`, or an equivalent worksheet-cap round-trip. Ruled out: non-zip64 size clamp (4,952,194,328 mod 2³² = 657,227,032 ⇒ ~1.33 M rows, and the member is zip64 anyway); byte truncation of the member (SHA-256 identity disproves). Note the teammate's own `column_map.csv` (DISCLAIMER missing = 9,999,999) implies a full 10 M-row read — their two artifacts are mutually inconsistent.

## Verdict

- **The data is clean:** the teammate's ZIP contains a byte-identical copy of the audited original.
- **1,048,575 is not a property of the data.** It is the Excel/WPS sheet-cap signature introduced somewhere in the teammate's downstream chain.
- If their reported analysis used that derivative, it processed 8,951,425 fewer records — **89.51 % of the dataset dropped**, truncated at an epoch boundary (earliest-time bias, not random).

## Recommendation

1. Teammate re-runs `pd.read_csv` on the official CSV (or the ZIP — both give 10,000,000), with `keep_default_na=False` so `NA` remains the country code (F2 map: NA→NAD, n=2,677).
2. Teammate shares the exact command and checks for an Excel/WPS round-trip artifact (an `.xlsx` or a ~100–500 MB exported CSV) between download and read.
3. Any result computed on the 1,048,575-row derivative must be rebuilt from the full 10,000,000-row source.

## Scripts (all read-only, in `audit/build/`)

`v10_csv_identity_check.py` · `v10b_zip_identity_check.py` · `v10c_zip_sha256_duckdb.py` · `v10d_duckdb_zip_retry.py` · `v10e_header_dump.py` · `v10f_zip_file_sha256.py`

Tooling: Python 3.12, pandas 3.1.1, DuckDB 2.0, Polars (v10), stdlib zipfile/zlib/csv/hashlib.
