
library(data.table)

# Set project working directory
setwd("C:/Users/yeet/Documents/a_DATATHON")

# Load analysis-ready dataset
dt <- readRDS("analysis_data.rds")



# Verify dataset
print(dim(dt))



# Recreate derived columns for analysis

dt[, PATH_LENGTH := lengths(strsplit(BIC8_PATH, ";"))]

dt[, TRANSACTION_DATETIME := as.POSIXct(
  EPOCH_SECONDS,
  origin = "1970-01-01",
  tz = "UTC"
)]

dt[, WEEKDAY := weekdays(TRANSACTION_DATETIME)]

dt[, HOUR := as.integer(
  format(TRANSACTION_DATETIME, "%H")
)]




# 2. Convert columns to numeric
dt[, USD_AMOUNT := as.numeric(USD_AMOUNT)]
dt[, EPOCH_SECONDS := as.numeric(EPOCH_SECONDS)]

# 3. Check missing values
missing_check <- dt[, lapply(.SD, function(x) {
  sum(is.na(x))
})]

print(missing_check)


# 4. Save a fast compressed R data file (replaces arrow/parquet)
saveRDS(dt, "clean_data.rds", compress = FALSE)

# 5. Create a basic Column Map

col_map <- data.table(
  column_name = names(dt),
  
  type = vapply(dt, function(x) {
    paste(class(x), collapse = ", ")
  }, character(1)),
  
  missing_or_blank = vapply(dt, function(x) {
    if (is.character(x)) {
      sum(is.na(x) | x == "")
    } else {
      sum(is.na(x))
    }
  }, numeric(1)),
  
  example = vapply(dt, function(x) {
    as.character(x[1])
  }, character(1))
)

# Save Column Map
fwrite(col_map, "column_map.csv")

# Display Column Map
View(col_map)

# Find the 5 largest transaction amounts efficiently

n <- nrow(dt)

cutoff <- sort.int(
  dt$USD_AMOUNT,
  partial = n - 4L
)[n - 4L]

top5 <- dt[USD_AMOUNT >= cutoff][
  order(-USD_AMOUNT)
][1:5, .(
  USD_AMOUNT,
  CURRENCY_CODE,
  ORDERING_BIC8,
  BENEFICIARY_BIC8,
  TOTAL_DURATION,
  PARTICIPANT_COUNT,
  ANOMALY_TYPE
)]

# Save results
fwrite(top5, "top5_transactions.csv")

# Count transactions for each currency
currency_count <- dt[, .N, by = CURRENCY_CODE][order(-N)]

# Display results
print(currency_count)

# Save results
fwrite(currency_count, "currency_count.csv")

# Count transactions by transaction type
transaction_type_count <- dt[, .N, by = TRANSACTION_TYPE_CODE][order(-N)]

# Display results
print(transaction_type_count)

# Save results
fwrite(transaction_type_count, "transaction_type_count.csv")


# Count ordering types
ordering_type_count <- dt[, .N, by = ORDERING_TYPE][order(-N)]

# Count beneficiary types
beneficiary_type_count <- dt[, .N, by = BENEFICIARY_TYPE][order(-N)]

print(ordering_type_count)
print(beneficiary_type_count)

# Save results
fwrite(ordering_type_count, "ordering_type_count.csv")
fwrite(beneficiary_type_count, "beneficiary_type_count.csv")


continuity_count <- dt[, .N, by = CONTINUITY_QFLAG][order(-N)]

print(continuity_count)

fwrite(continuity_count, "continuity_count.csv")


anomaly_count <- dt[, .N, by = ANOMALY_TYPE][order(-N)]

print(anomaly_count)

fwrite(anomaly_count, "anomaly_count.csv")


conversion_count <- dt[, .N, by = CURRENCY_CONVERSION_COUNT][order(CURRENCY_CONVERSION_COUNT)]

print(conversion_count)

fwrite(conversion_count, "conversion_count.csv")


participant_count <- dt[, .N, by = PARTICIPANT_COUNT][order(PARTICIPANT_COUNT)]

print(participant_count)

fwrite(participant_count, "participant_count.csv")


direct_check <- dt[TRANSACTION_TYPE_CODE == "Direct", .(
  total_direct = .N,
  participants_2 = sum(PARTICIPANT_COUNT == 2),
  participants_not_2 = sum(PARTICIPANT_COUNT != 2)
)]

print(direct_check)


two_participant_check <- dt[PARTICIPANT_COUNT == 2, .(
  total = .N,
  direct = sum(TRANSACTION_TYPE_CODE == "Direct"),
  not_direct = sum(TRANSACTION_TYPE_CODE != "Direct")
)]

print(two_participant_check)


indirect_check <- dt[TRANSACTION_TYPE_CODE == "Indirect", .(
  total = .N,
  min_participants = min(PARTICIPANT_COUNT),
  max_participants = max(PARTICIPANT_COUNT),
  average_participants = mean(PARTICIPANT_COUNT)
)]

print(indirect_check)


covered_check <- dt[TRANSACTION_TYPE_CODE == "Covered", .(
  total = .N,
  min_participants = min(PARTICIPANT_COUNT),
  max_participants = max(PARTICIPANT_COUNT),
  average_participants = mean(PARTICIPANT_COUNT)
)]

print(covered_check)


high_participant_check <- dt[PARTICIPANT_COUNT >= 3, .(
  total = .N,
  direct = sum(TRANSACTION_TYPE_CODE == "Direct"),
  indirect = sum(TRANSACTION_TYPE_CODE == "Indirect"),
  covered = sum(TRANSACTION_TYPE_CODE == "Covered")
)]

print(high_participant_check)


continuity_check <- dt[, .(
  total = .N,
  missing = sum(is.na(CONTINUITY_QFLAG)),
  blank = sum(CONTINUITY_QFLAG == ""),
  valid_Y = sum(CONTINUITY_QFLAG == "Y"),
  valid_N = sum(CONTINUITY_QFLAG == "N")
)]

print(continuity_check)


party_type_check <- dt[, .(
  ordering_invalid = sum(!ORDERING_TYPE %in% c("B", "C")),
  beneficiary_invalid = sum(!BENEFICIARY_TYPE %in% c("B", "C"))
)]

print(party_type_check)


duration_check <- dt[, .(
  minimum = min(TOTAL_DURATION),
  maximum = max(TOTAL_DURATION),
  zero_count = sum(TOTAL_DURATION == 0),
  negative_count = sum(TOTAL_DURATION < 0),
  missing = sum(is.na(TOTAL_DURATION))
)]

print(duration_check)



# Find the 5 longest transaction durations efficiently

n <- nrow(dt)

duration_cutoff <- sort.int(
  dt$TOTAL_DURATION,
  partial = n - 4L
)[n - 4L]

longest_transactions <- dt[
  TOTAL_DURATION >= duration_cutoff
][
  order(-TOTAL_DURATION)
][1:5, .(
  TOTAL_DURATION,
  TRANSACTION_TYPE_CODE,
  PARTICIPANT_COUNT,
  CURRENCY_CONVERSION_COUNT,
  ANOMALY_TYPE
)]

print(longest_transactions)

fwrite(longest_transactions, "longest_transactions.csv")





duration_by_type <- dt[, .(
  count = .N,
  average_duration = mean(TOTAL_DURATION),
  median_duration = median(TOTAL_DURATION),
  maximum_duration = max(TOTAL_DURATION)
), by = TRANSACTION_TYPE_CODE][order(-average_duration)]

print(duration_by_type)

fwrite(duration_by_type, "duration_by_type.csv")


duration_percentiles <- dt[, .(
  median = median(TOTAL_DURATION),
  p90 = quantile(TOTAL_DURATION, 0.90),
  p95 = quantile(TOTAL_DURATION, 0.95)
), by = TRANSACTION_TYPE_CODE]

print(duration_percentiles)


duplicate_count <- sum(duplicated(dt))

print(duplicate_count)

duplicate_rows <- dt[duplicated(dt)]

print(duplicate_rows)


duplicate_positions <- which(duplicated(dt))

original_positions <- which(
  duplicated(dt, fromLast = TRUE)
)

print(duplicate_positions)
print(original_positions)


dt[c(3487189, 3487191)]


duplicate_summary <- data.table(
  original_row = 3487189,
  duplicate_row = 3487191,
  exact_match = TRUE,
  anomaly_type = "DUPLICATE_PAYMENT"
)

fwrite(duplicate_summary, "duplicate_summary.csv")


numeric_validation <- dt[, .(
  invalid_usd_amount = sum(USD_AMOUNT <= 0, na.rm = TRUE),
  invalid_duration = sum(TOTAL_DURATION <= 0, na.rm = TRUE),
  invalid_participants = sum(PARTICIPANT_COUNT < 2, na.rm = TRUE),
  invalid_conversion = sum(CURRENCY_CONVERSION_COUNT < 0, na.rm = TRUE)
)]

print(numeric_validation)


final_relationship_check <- dt[, .(
  direct_not_2 = sum(
    TRANSACTION_TYPE_CODE == "Direct" &
      PARTICIPANT_COUNT != 2
  ),
  indirect_below_3 = sum(
    TRANSACTION_TYPE_CODE == "Indirect" &
      PARTICIPANT_COUNT < 3
  )
)]

print(final_relationship_check)


dt[, PATH_LENGTH := lengths(strsplit(BIC8_PATH, ";"))]

# Convert Unix timestamps into UTC datetime
dt[, TRANSACTION_DATETIME := as.POSIXct(
  EPOCH_SECONDS,
  origin = "1970-01-01",
  tz = "UTC"
)]


dt[, WEEKDAY := weekdays(TRANSACTION_DATETIME)]

weekday_count <- dt[
  ,
  .N,
  by = WEEKDAY
]

print(weekday_count)


weekday_days <- unique(
  dt[, .(DATE = as.Date(TRANSACTION_DATETIME),
         WEEKDAY)]
)[
  ,
  .(days = .N),
  by = WEEKDAY
]

weekday_average <- merge(
  weekday_count,
  weekday_days,
  by = "WEEKDAY"
)

weekday_average[
  ,
  average_per_day := N / days
][order(-average_per_day)]

print(weekday_average)


weekday_type <- dt[
  ,
  .N,
  by = .(WEEKDAY, TRANSACTION_TYPE_CODE)
]

weekday_type[
  ,
  percentage := N / sum(N) * 100,
  by = WEEKDAY
]

print(weekday_type[order(WEEKDAY, TRANSACTION_TYPE_CODE)])


weekday_anomaly <- dt[
  ,
  .(
    total = .N,
    labelled = sum(ANOMALY_TYPE != "")
  ),
  by = WEEKDAY
]

weekday_anomaly[
  ,
  anomaly_rate := labelled / total * 100
]

print(weekday_anomaly[order(-anomaly_rate)])



# Weekday × Labelled Anomaly Status — Chi-square test

weekday_anomaly_test <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = WEEKDAY
]

weekday_matrix <- as.matrix(
  weekday_anomaly_test[, .(labelled, unlabelled)]
)

rownames(weekday_matrix) <- weekday_anomaly_test$WEEKDAY

weekday_chi_test <- chisq.test(weekday_matrix)

print(weekday_matrix)
print(weekday_chi_test)
print(weekday_chi_test$expected)



dt[, HOUR := as.integer(
  format(TRANSACTION_DATETIME, "%H")
)]

hourly_count <- dt[
  ,
  .N,
  by = HOUR
][order(HOUR)]

print(hourly_count)


hourly_daily <- dt[
  ,
  .N,
  by = .(
    DATE = as.Date(TRANSACTION_DATETIME),
    HOUR
  )
]

hourly_average <- hourly_daily[
  ,
  .(
    average_transactions = mean(N)
  ),
  by = HOUR
][order(-average_transactions)]

print(hourly_average)




# Hour × Labelled Anomaly Status — Chi-square test

hourly_anomaly_test <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = HOUR
]

hourly_matrix <- as.matrix(
  hourly_anomaly_test[, .(labelled, unlabelled)]
)

rownames(hourly_matrix) <- hourly_anomaly_test$HOUR

hourly_chi_test <- chisq.test(hourly_matrix)

print(hourly_matrix)
print(hourly_chi_test)
print(hourly_chi_test$expected)




hourly_anomaly_rate <- dt[
  ANOMALY_TYPE != "",
  .N,
  by = .(HOUR, ANOMALY_TYPE)
]

hourly_anomaly_rate <- merge(
  hourly_anomaly_rate,
  dt[, .(total = .N), by = HOUR],
  by = "HOUR"
)

hourly_anomaly_rate[
  ,
  anomaly_rate := N / total * 100
]

print(
  hourly_anomaly_rate[
    order(ANOMALY_TYPE, -anomaly_rate)
  ]
)



dt[
  ,
  .(
    total = .N,
    violations = sum(
      CURRENCY_CONVERSION_COUNT >
        PARTICIPANT_COUNT - 1
    ),
    equal = sum(
      CURRENCY_CONVERSION_COUNT ==
        PARTICIPANT_COUNT - 1
    ),
    lower = sum(
      CURRENCY_CONVERSION_COUNT <
        PARTICIPANT_COUNT - 1
    )
  ),
  by = TRANSACTION_TYPE_CODE
]



conversion_rule_test <- dt[
  ,
  .(
    equal = sum(
      CURRENCY_CONVERSION_COUNT ==
        PARTICIPANT_COUNT - 1
    ),
    lower = sum(
      CURRENCY_CONVERSION_COUNT <
        PARTICIPANT_COUNT - 1
    )
  ),
  by = TRANSACTION_TYPE_CODE
]

conversion_matrix <- as.matrix(
  conversion_rule_test[, .(equal, lower)]
)

rownames(conversion_matrix) <- conversion_rule_test$TRANSACTION_TYPE_CODE

conversion_chi_test <- chisq.test(conversion_matrix)

print(conversion_matrix)
print(conversion_chi_test)
print(conversion_chi_test$expected)


dt[
  TRANSACTION_TYPE_CODE != "Direct",
  .(
    total = .N,
    equal = sum(
      CURRENCY_CONVERSION_COUNT ==
        PARTICIPANT_COUNT - 1
    ),
    lower = sum(
      CURRENCY_CONVERSION_COUNT <
        PARTICIPANT_COUNT - 1
    )
  ),
  by = .(TRANSACTION_TYPE_CODE, PARTICIPANT_COUNT)
][order(TRANSACTION_TYPE_CODE, PARTICIPANT_COUNT)]


rule_validation <- data.table(
  rule = c(
    "Direct has 2 participants",
    "Indirect has >= 3 participants",
    "Covered has >= 3 participants",
    "Conversions <= participants - 1",
    "Path length >= participants"
  ),
  
  violations = c(
    dt[TRANSACTION_TYPE_CODE == "Direct" &
         PARTICIPANT_COUNT != 2, .N],
    
    dt[TRANSACTION_TYPE_CODE == "Indirect" &
         PARTICIPANT_COUNT < 3, .N],
    
    dt[TRANSACTION_TYPE_CODE == "Covered" &
         PARTICIPANT_COUNT < 3, .N],
    
    dt[CURRENCY_CONVERSION_COUNT >
         PARTICIPANT_COUNT - 1, .N],
    
    dt[PATH_LENGTH < PARTICIPANT_COUNT, .N]
  )
)

rule_validation[
  ,
  status := ifelse(violations == 0,
                   "PASS", "FAIL")
]

print(rule_validation)


dt[
  ,
  .(
    total = .N,
    avg_path_length = mean(PATH_LENGTH),
    avg_conversion_count = mean(CURRENCY_CONVERSION_COUNT),
    avg_extra_path = mean(
      PATH_LENGTH - PARTICIPANT_COUNT
    )
  ),
  by = TRANSACTION_TYPE_CODE
]



# Transaction Type × Labelled Anomaly Status — Chi-square test

transaction_anomaly_test <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = TRANSACTION_TYPE_CODE
]

transaction_matrix <- as.matrix(
  transaction_anomaly_test[, .(labelled, unlabelled)]
)

rownames(transaction_matrix) <-
  transaction_anomaly_test$TRANSACTION_TYPE_CODE

transaction_chi_test <- chisq.test(transaction_matrix)

transaction_cramers_v <- sqrt(
  as.numeric(transaction_chi_test$statistic) /
    (sum(transaction_matrix) *
       min(nrow(transaction_matrix) - 1,
           ncol(transaction_matrix) - 1))
)

print(transaction_matrix)
print(transaction_chi_test)
print(transaction_chi_test$expected)
print(transaction_cramers_v)




dt[
  ,
  .(
    total = .N,
    avg_conversion = mean(
      CURRENCY_CONVERSION_COUNT
    ),
    median_conversion = median(
      CURRENCY_CONVERSION_COUNT
    )
  ),
  by = .(
    TRANSACTION_TYPE_CODE,
    EXTRA_PATH = PATH_LENGTH - PARTICIPANT_COUNT
  )
][order(TRANSACTION_TYPE_CODE, EXTRA_PATH)]