-- N08 cross-check against the ORIGINAL derived store, opened read-only.
-- DB:   C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb
--       (1,899,507,712 bytes; mtime 2026-11-15 09:45:38; DuckDB 2.0.0)
-- Data: official CSV SHA-256 86762A76...D8363, 10,000,000 rows.
-- Run:  python -c "import duckdb; con=duckdb.connect(DB, read_only=True); ..."
--       or: duckdb -readonly swift.duckdb < n08_duckdb_crosscheck.sql

-- Q1. Exact query used by v11b_compute.py (D3c) and v12_validate.py (N07 accounts).
--     Aliases renamed only because "do" is reserved in DuckDB 2.0.
SELECT count(DISTINCT ORDERING_ACCOUNT)   AS n_ord,
       count(DISTINCT BENEFICIARY_ACCOUNT) AS n_ben
FROM payments;
-- Result: 391132, 2590877

-- Q2. Row count / null sanity.
SELECT count(*) AS rows_total,
       count(*) FILTER (WHERE ORDERING_ACCOUNT IS NULL)   AS ord_null,
       count(*) FILTER (WHERE BENEFICIARY_ACCOUNT IS NULL) AS ben_null
FROM payments;
-- Result: 10000000, 0, 0

-- Q3. Root cause of the 600-account difference: trailing whitespace.
WITH d AS (SELECT DISTINCT BENEFICIARY_ACCOUNT b FROM payments),
     raw AS (SELECT b, trim(b) AS t FROM d)
SELECT count(*)                                                   AS distinct_raw,
       count(*) FILTER (WHERE b <> t)                             AS padded_distinct,
       count(*) FILTER (WHERE b <> t AND t IN (SELECT b FROM raw)) AS padded_colliding,
       count(DISTINCT t)                                          AS distinct_trimmed
FROM raw;
-- Result: 2590877, 57139, 600, 2590277

-- Q4. Concrete examples of the 600 collisions.
WITH d AS (SELECT DISTINCT BENEFICIARY_ACCOUNT b FROM payments)
SELECT b, trim(b) AS t, length(b) - length(trim(b)) AS pad_chars
FROM d
WHERE b <> trim(b) AND trim(b) IN (SELECT b FROM d)
ORDER BY b
LIMIT 20;
-- e.g. '_FAKE_0000000003 ' -> '_FAKE_0000000003' (1 trailing space)

-- Q5. Shape of the whitespace (all trailing spaces, no leading/tabs).
WITH d AS (SELECT DISTINCT BENEFICIARY_ACCOUNT b FROM payments)
SELECT count(*) FILTER (WHERE b LIKE ' %') AS leading_space,
       count(*) FILTER (WHERE b LIKE '% ') AS trailing_space
FROM d WHERE b <> trim(b);
-- Result: 0, 57139
