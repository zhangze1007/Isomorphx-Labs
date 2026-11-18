# ============================================================
# 04_statistical_testing.R
# UM Datathon 2026 — Statistical Testing
# ============================================================

library(data.table)

# 1. Load dataset
setwd("C:/Users/yeet/Documents/a_DATATHON")

dt <- readRDS("analysis_data.rds")

cat("\nDATASET DIMENSIONS\n")
print(dim(dt))


# 2. Helper function: Chi-square + Cramer's V
calculate_chisq <- function(tab, test_name) {
  
  test <- chisq.test(tab)
  
  n <- sum(tab)
  
  cramers_v <- sqrt(
    as.numeric(test$statistic) /
      (n * min(nrow(tab) - 1, ncol(tab) - 1))
  )
  
  data.table(
    test = test_name,
    chi_square = as.numeric(test$statistic),
    degrees_of_freedom = as.numeric(test$parameter),
    p_value = test$p.value,
    cramers_v = cramers_v,
    minimum_expected = min(test$expected)
  )
}


# 3. Transaction Type × Currency Conversion Rule
conversion_test_data <- dt[
  ,
  .(
    equal = sum(
      CURRENCY_CONVERSION_COUNT == PARTICIPANT_COUNT - 1
    ),
    lower = sum(
      CURRENCY_CONVERSION_COUNT < PARTICIPANT_COUNT - 1
    )
  ),
  by = TRANSACTION_TYPE_CODE
]

conversion_matrix <- as.matrix(
  conversion_test_data[, .(equal, lower)]
)

rownames(conversion_matrix) <-
  conversion_test_data$TRANSACTION_TYPE_CODE

conversion_chisq <- calculate_chisq(
  conversion_matrix,
  "Transaction Type x Conversion Rule"
)


# 4. Transaction Type × Labelled Anomaly
transaction_anomaly_data <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = TRANSACTION_TYPE_CODE
]

transaction_matrix <- as.matrix(
  transaction_anomaly_data[, .(labelled, unlabelled)]
)

rownames(transaction_matrix) <-
  transaction_anomaly_data$TRANSACTION_TYPE_CODE

transaction_chisq <- calculate_chisq(
  transaction_matrix,
  "Transaction Type x Labelled Anomaly"
)


# 5. Weekday × Labelled Anomaly
weekday_anomaly_data <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = WEEKDAY
]

weekday_matrix <- as.matrix(
  weekday_anomaly_data[, .(labelled, unlabelled)]
)

rownames(weekday_matrix) <- weekday_anomaly_data$WEEKDAY

weekday_chisq <- calculate_chisq(
  weekday_matrix,
  "Weekday x Labelled Anomaly"
)


# 6. Hour × Labelled Anomaly
hourly_anomaly_data <- dt[
  ,
  .(
    labelled = sum(ANOMALY_TYPE != ""),
    unlabelled = sum(ANOMALY_TYPE == "")
  ),
  by = HOUR
]

hourly_matrix <- as.matrix(
  hourly_anomaly_data[, .(labelled, unlabelled)]
)

rownames(hourly_matrix) <- hourly_anomaly_data$HOUR

hourly_chisq <- calculate_chisq(
  hourly_matrix,
  "Hour x Labelled Anomaly"
)


# 7. Anomaly Type × Transaction Type
labelled_dt <- dt[ANOMALY_TYPE != ""]

anomaly_type_data <- labelled_dt[
  ,
  .(transactions = .N),
  by = .(ANOMALY_TYPE, TRANSACTION_TYPE_CODE)
]

anomaly_type_matrix <- dcast(
  anomaly_type_data,
  ANOMALY_TYPE ~ TRANSACTION_TYPE_CODE,
  value.var = "transactions",
  fill = 0
)

rownames(anomaly_type_matrix) <- anomaly_type_matrix$ANOMALY_TYPE

anomaly_type_matrix[, ANOMALY_TYPE := NULL]

anomaly_type_matrix <- as.matrix(anomaly_type_matrix)

anomaly_type_chisq <- calculate_chisq(
  anomaly_type_matrix,
  "Anomaly Type x Transaction Type"
)


# 8. Combine Chi-square results
chisq_results <- rbindlist(list(
  conversion_chisq,
  transaction_chisq,
  weekday_chisq,
  hourly_chisq,
  anomaly_type_chisq
))

print(chisq_results)

fwrite(
  chisq_results,
  "stat_chisquare_results.csv"
)


# 9. Kruskal-Wallis: Amount × Anomaly Type
kruskal_result <- kruskal.test(
  USD_AMOUNT ~ ANOMALY_TYPE,
  data = labelled_dt
)

print(kruskal_result)


# 10. Pairwise Wilcoxon: Amount × Anomaly Type
pairwise_amount_test <- pairwise.wilcox.test(
  labelled_dt$USD_AMOUNT,
  labelled_dt$ANOMALY_TYPE,
  p.adjust.method = "bonferroni",
  exact = FALSE
)

print(pairwise_amount_test)

pairwise_amount_table <- as.data.table(
  as.table(pairwise_amount_test$p.value)
)

setnames(
  pairwise_amount_table,
  c("anomaly_1", "anomaly_2", "adjusted_p_value")
)

pairwise_amount_table <- pairwise_amount_table[
  !is.na(adjusted_p_value)
]

fwrite(
  pairwise_amount_table,
  "stat_pairwise_amount_anomaly.csv"
)


# 11. Wilcoxon: Indirect vs Covered Conversion Count
indirect_covered_test <- wilcox.test(
  CURRENCY_CONVERSION_COUNT ~ TRANSACTION_TYPE_CODE,
  data = dt[
    TRANSACTION_TYPE_CODE %in% c("Indirect", "Covered")
  ],
  exact = FALSE
)

print(indirect_covered_test)


# 12. Spearman: Participant Count × Duration
participant_duration_test <- cor.test(
  dt$PARTICIPANT_COUNT,
  dt$TOTAL_DURATION,
  method = "spearman",
  exact = FALSE
)

print(participant_duration_test)


# 13. Spearman: Conversion Count × Duration
conversion_duration_test <- cor.test(
  dt$CURRENCY_CONVERSION_COUNT,
  dt$TOTAL_DURATION,
  method = "spearman",
  exact = FALSE
)

print(conversion_duration_test)


# 14. Save correlation results
spearman_results <- data.table(
  relationship = c(
    "Participant Count x Duration",
    "Conversion Count x Duration"
  ),
  correlation = c(
    unname(participant_duration_test$estimate),
    unname(conversion_duration_test$estimate)
  ),
  p_value = c(
    participant_duration_test$p.value,
    conversion_duration_test$p.value
  )
)

print(spearman_results)

fwrite(
  spearman_results,
  "stat_spearman_results.csv"
)


# 15. Save non-parametric test results
nonparametric_results <- data.table(
  test = c(
    "Kruskal-Wallis: Amount x Anomaly Type",
    "Wilcoxon: Indirect vs Covered Conversion Count"
  ),
  statistic = c(
    unname(kruskal_result$statistic),
    unname(indirect_covered_test$statistic)
  ),
  p_value = c(
    kruskal_result$p.value,
    indirect_covered_test$p.value
  )
)

print(nonparametric_results)

fwrite(
  nonparametric_results,
  "stat_nonparametric_results.csv"
)


# 16. Final completion summary
cat("\n====================================\n")
cat("STATISTICAL TESTING COMPLETED\n")
cat("====================================\n")

cat("Rows analysed:", nrow(dt), "\n")
cat("Chi-square tests:", nrow(chisq_results), "\n")
cat("Spearman tests:", nrow(spearman_results), "\n")
cat("Non-parametric tests:", nrow(nonparametric_results), "\n")

cat("\nAll statistical result files saved in:\n")
cat(getwd(), "\n")