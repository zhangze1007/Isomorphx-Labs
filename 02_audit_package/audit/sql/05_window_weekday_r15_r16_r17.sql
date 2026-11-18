-- =====================================================================
-- 05_window_weekday_r15_r16_r17.sql  --  temporal rules, Sec. 4.7
-- All timestamps are interpreted as UTC (epoch seconds -> to_timestamp).
-- =====================================================================

-- (a) R15: calendar window.  Expected: first 2023-04-30 11:22:26, last
--     2023-07-31 09:56:01 UTC; 93 DISTINCT calendar days
--     (revised: the original "92 days" under-counted; April spans 1 calendar
--     day, 2023-04-30, with 6,161 payments)
SELECT to_timestamp(min(EPOCH_SECONDS)) AS first_ts, to_timestamp(max(EPOCH_SECONDS)) AS last_ts,
       count(DISTINCT to_timestamp(EPOCH_SECONDS)::DATE) AS distinct_days
FROM payments;

-- (b) R15 support: per-month first/last date, distinct days, rows.
--     Expected: April 4: 2023-04-30..2023-04-30, 1 day, 6,161 rows
--               May 5: 31 days, 3,044,400 | June 6: 30 days, 4,050,160
--               July 7: 31 days, 2,899,279
SELECT month(to_timestamp(EPOCH_SECONDS)::DATE) AS m,
       min(to_timestamp(EPOCH_SECONDS)::DATE) AS first_date,
       max(to_timestamp(EPOCH_SECONDS)::DATE) AS last_date,
       count(DISTINCT to_timestamp(EPOCH_SECONDS)::DATE) AS distinct_days, count(*) AS rows
FROM payments GROUP BY 1 ORDER BY 1;

-- (c) R16: rows by ISO day of week (Mon=1 .. Sun=7).  Expected TOTALS:
--     Mon 1,833,685 | Tue 1,708,480 | Wed 1,704,615 | Thu 1,801,042
--     | Fri 1,833,702 | Sat 434,935 | Sun 683,541
--     (revised text drops the "/day" suffix - these are window totals; the
--     weekdays occur 13-14 calendar days each, Saturdays/Sundays 13 each)
SELECT isodow(to_timestamp(EPOCH_SECONDS)) AS dow, count(*) AS rows
FROM payments GROUP BY 1 ORDER BY 1;

-- (d) R16 support: distinct calendar dates per weekday.  Expected: 13-14
SELECT isodow(to_timestamp(EPOCH_SECONDS)) AS dow,
       count(DISTINCT to_timestamp(EPOCH_SECONDS)::DATE) AS n_dates
FROM payments GROUP BY 1 ORDER BY 1;

-- (e) R17: per-month x day-of-week per-day averages (weekday normalization).
--     Expected (per-day weekday averages): May 119.7k | Jun 165.5k | Jul 118.4k;
--     Saturday 28.3 / 39.6 / 32.7k; Sunday 44.7 / 62.5 / 49.7k
SELECT month(to_timestamp(EPOCH_SECONDS)::DATE) AS m,
       isodow(to_timestamp(EPOCH_SECONDS)) AS dow,
       count(*) AS rows,
       count(DISTINCT to_timestamp(EPOCH_SECONDS)::DATE) AS n_days,
       round(count(*) * 1.0 / count(DISTINCT to_timestamp(EPOCH_SECONDS)::DATE), 0) AS rows_per_day
FROM payments GROUP BY 1, 2 ORDER BY 1, 2;
