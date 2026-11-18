# ============================================================
# 03_exploratory_analysis.R
# UM Datathon 2026 — Exploratory Data Analysis
# ============================================================

library(data.table)

# 1. Load dataset
setwd("C:/Users/yeet/Documents/a_DATATHON")

dt <- readRDS("analysis_data.rds")

cat("\nDATASET DIMENSIONS\n")
print(dim(dt))


# 2. Currency distribution
currency_summary <- dt[
  ,
  .(transactions = .N),
  by = CURRENCY_CODE
][order(-transactions)]

print(currency_summary)
fwrite(currency_summary, "eda_currency_summary.csv")


# 3. Transaction type distribution
transaction_summary <- dt[
  ,
  .(transactions = .N),
  by = TRANSACTION_TYPE_CODE
][order(-transactions)]

print(transaction_summary)
fwrite(transaction_summary, "eda_transaction_summary.csv")


# 4. Transaction amount summary
amount_summary <- dt[
  ,
  .(
    minimum = min(USD_AMOUNT),
    median = median(USD_AMOUNT),
    mean = mean(USD_AMOUNT),
    maximum = max(USD_AMOUNT)
  )
]

print(amount_summary)
fwrite(amount_summary, "eda_amount_summary.csv")


# 5. Transaction duration by type
duration_by_type <- dt[
  ,
  .(
    total = .N,
    mean_duration = mean(TOTAL_DURATION),
    median_duration = median(TOTAL_DURATION),
    minimum = min(TOTAL_DURATION),
    maximum = max(TOTAL_DURATION)
  ),
  by = TRANSACTION_TYPE_CODE
][order(-mean_duration)]

print(duration_by_type)
fwrite(duration_by_type, "eda_duration_by_type.csv")


# 6. Anomaly distribution
anomaly_summary <- dt[
  ,
  .(transactions = .N),
  by = ANOMALY_TYPE
][order(-transactions)]

print(anomaly_summary)
fwrite(anomaly_summary, "eda_anomaly_summary.csv")


# 7. Amount distribution by labelled anomaly type
amount_by_anomaly <- dt[
  ANOMALY_TYPE != "",
  .(
    total = .N,
    mean_amount = mean(USD_AMOUNT),
    median_amount = median(USD_AMOUNT),
    minimum = min(USD_AMOUNT),
    maximum = max(USD_AMOUNT)
  ),
  by = ANOMALY_TYPE
][order(-median_amount)]

print(amount_by_anomaly)
fwrite(amount_by_anomaly, "eda_amount_by_anomaly.csv")


# 8. BIC8 path analysis
path_summary <- dt[
  ,
  .(
    total = .N,
    matched = sum(PATH_LENGTH == PARTICIPANT_COUNT),
    path_longer = sum(PATH_LENGTH > PARTICIPANT_COUNT),
    path_shorter = sum(PATH_LENGTH < PARTICIPANT_COUNT)
  )
]

print(path_summary)
fwrite(path_summary, "eda_path_summary.csv")


# 9. Path length by transaction type
path_by_type <- dt[
  ,
  .(
    total = .N,
    average_path_length = mean(PATH_LENGTH),
    average_participants = mean(PARTICIPANT_COUNT),
    average_conversions = mean(CURRENCY_CONVERSION_COUNT)
  ),
  by = TRANSACTION_TYPE_CODE
]

print(path_by_type)
fwrite(path_by_type, "eda_path_by_type.csv")


# 10. Time range
time_range <- dt[
  ,
  .(
    earliest = min(TRANSACTION_DATETIME),
    latest = max(TRANSACTION_DATETIME)
  )
]

print(time_range)
fwrite(time_range, "eda_time_range.csv")


# 11. Monthly transaction volume
dt[, MONTH := format(TRANSACTION_DATETIME, "%Y-%m")]

monthly_summary <- dt[
  ,
  .(transactions = .N),
  by = MONTH
][order(MONTH)]

print(monthly_summary)
fwrite(monthly_summary, "eda_monthly_summary.csv")


# 12. Weekday transaction volume
dt[, DATE := as.Date(TRANSACTION_DATETIME)]

daily_summary <- dt[
  ,
  .(transactions = .N),
  by = .(DATE, WEEKDAY)
]

weekday_summary <- daily_summary[
  ,
  .(
    total_transactions = sum(transactions),
    number_of_days = .N,
    average_per_day = mean(transactions)
  ),
  by = WEEKDAY
][order(-average_per_day)]

print(weekday_summary)
fwrite(weekday_summary, "eda_weekday_summary.csv")


# 13. Hourly transaction volume
hourly_summary <- dt[
  ,
  .(transactions = .N),
  by = HOUR
][order(HOUR)]

print(hourly_summary)
fwrite(hourly_summary, "eda_hourly_summary.csv")


# 14. Labelled anomaly rate by hour
hourly_anomaly_summary <- dt[
  ,
  .(
    total = .N,
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = HOUR
]

hourly_anomaly_summary[
  ,
  labelled_rate_percent := labelled / total * 100
]

print(hourly_anomaly_summary)
fwrite(
  hourly_anomaly_summary,
  "eda_hourly_anomaly_summary.csv"
)


# 15. Labelled anomaly rate by weekday
weekday_anomaly_summary <- dt[
  ,
  .(
    total = .N,
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = WEEKDAY
]

weekday_anomaly_summary[
  ,
  labelled_rate_percent := labelled / total * 100
]

print(weekday_anomaly_summary)
fwrite(
  weekday_anomaly_summary,
  "eda_weekday_anomaly_summary.csv"
)


# 16. Final completion summary
cat("\n====================================\n")
cat("EXPLORATORY ANALYSIS COMPLETED\n")
cat("====================================\n")

cat("Rows analysed:", nrow(dt), "\n")
cat("Columns loaded:", ncol(dt), "\n")
cat("CSV summary files saved in:", getwd(), "\n")