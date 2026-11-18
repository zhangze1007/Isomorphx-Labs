
# ============================================================
# 02_data_validation.R
# UM Datathon 2026 — Data Validation
# ============================================================

library(data.table)

# 1. Set project directory and load dataset
setwd("C:/Users/yeet/Documents/a_DATATHON")

dt <- readRDS("analysis_data.rds")

cat("\nDATASET DIMENSIONS\n")
print(dim(dt))


# ============================================================
# 2. Check missing and blank values
# ============================================================

missing_check <- data.table(
  column_name = names(dt),
  missing = vapply(dt, function(x) {
    sum(is.na(x))
  }, numeric(1)),
  blank = vapply(dt, function(x) {
    if (is.character(x)) {
      sum(!is.na(x) & trimws(x) == "")
    } else {
      0
    }
  }, numeric(1))
)

print(missing_check)

fwrite(missing_check, "validation_missing_values.csv")


# ============================================================
# 3. Check numeric validity
# ============================================================

numeric_validation <- dt[, .(
  invalid_usd_amount = sum(USD_AMOUNT <= 0, na.rm = TRUE),
  invalid_duration = sum(TOTAL_DURATION <= 0, na.rm = TRUE),
  invalid_participants = sum(PARTICIPANT_COUNT < 2, na.rm = TRUE),
  invalid_conversion = sum(CURRENCY_CONVERSION_COUNT < 0, na.rm = TRUE)
)]

print(numeric_validation)

fwrite(numeric_validation, "validation_numeric.csv")


# ============================================================
# 4. Check categorical validity
# ============================================================

party_type_check <- dt[, .(
  ordering_invalid = sum(
    !ORDERING_TYPE %in% c("B", "C")
  ),
  beneficiary_invalid = sum(
    !BENEFICIARY_TYPE %in% c("B", "C")
  )
)]

print(party_type_check)

fwrite(party_type_check, "validation_party_types.csv")


continuity_check <- dt[, .(
  total = .N,
  missing = sum(is.na(CONTINUITY_QFLAG)),
  blank = sum(CONTINUITY_QFLAG == ""),
  valid_Y = sum(CONTINUITY_QFLAG == "Y"),
  valid_N = sum(CONTINUITY_QFLAG == "N")
)]

print(continuity_check)

fwrite(continuity_check, "validation_continuity.csv")


# ============================================================
# 5. Transaction Type × Participant Count
# ============================================================

participant_type_check <- dt[
  ,
  .(total = .N),
  by = .(TRANSACTION_TYPE_CODE, PARTICIPANT_COUNT)
][order(TRANSACTION_TYPE_CODE, PARTICIPANT_COUNT)]

print(participant_type_check)

fwrite(
  participant_type_check,
  "validation_participant_type.csv"
)


direct_check <- dt[
  TRANSACTION_TYPE_CODE == "Direct",
  .(
    total_direct = .N,
    participants_2 = sum(PARTICIPANT_COUNT == 2),
    participants_not_2 = sum(PARTICIPANT_COUNT != 2)
  )
]

print(direct_check)


two_participant_check <- dt[
  PARTICIPANT_COUNT == 2,
  .(
    total = .N,
    direct = sum(TRANSACTION_TYPE_CODE == "Direct"),
    not_direct = sum(TRANSACTION_TYPE_CODE != "Direct")
  )
]

print(two_participant_check)


indirect_check <- dt[
  TRANSACTION_TYPE_CODE == "Indirect",
  .(
    total = .N,
    min_participants = min(PARTICIPANT_COUNT),
    max_participants = max(PARTICIPANT_COUNT)
  )
]

print(indirect_check)


covered_check <- dt[
  TRANSACTION_TYPE_CODE == "Covered",
  .(
    total = .N,
    min_participants = min(PARTICIPANT_COUNT),
    max_participants = max(PARTICIPANT_COUNT)
  )
]

print(covered_check)


# ============================================================
# 6. Currency Conversion Constraint
# ============================================================

conversion_validation <- dt[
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

print(conversion_validation)

fwrite(
  conversion_validation,
  "validation_conversion_rule.csv"
)


# ============================================================
# 7. BIC8_PATH Length Validation
# ============================================================

path_validation <- dt[
  ,
  .(
    total = .N,
    matched = sum(PATH_LENGTH == PARTICIPANT_COUNT),
    path_longer = sum(PATH_LENGTH > PARTICIPANT_COUNT),
    path_shorter = sum(PATH_LENGTH < PARTICIPANT_COUNT)
  )
]

print(path_validation)

fwrite(path_validation, "validation_path_length.csv")


path_validation_by_type <- dt[
  ,
  .(
    total = .N,
    matched = sum(PATH_LENGTH == PARTICIPANT_COUNT),
    mismatched = sum(PATH_LENGTH != PARTICIPANT_COUNT)
  ),
  by = TRANSACTION_TYPE_CODE
]

path_validation_by_type[
  ,
  mismatch_rate := mismatched / total * 100
]

print(path_validation_by_type)

fwrite(
  path_validation_by_type,
  "validation_path_by_type.csv"
)


# ============================================================
# 8. Exact Duplicate Detection
# ============================================================

duplicate_count <- sum(duplicated(dt))

print(duplicate_count)

duplicate_positions <- which(duplicated(dt))

original_positions <- which(
  duplicated(dt, fromLast = TRUE)
)

print(duplicate_positions)
print(original_positions)

duplicate_rows <- dt[duplicated(dt)]

print(duplicate_rows)

fwrite(
  duplicate_rows,
  "validation_duplicate_rows.csv"
)


# ============================================================
# 9. Final Structural Rule Validation
# ============================================================

rule_validation <- data.table(
  rule = c(
    "Direct has exactly 2 participants",
    "Indirect has at least 3 participants",
    "Covered has at least 3 participants",
    "Conversions <= participants - 1",
    "Path length >= participants"
  ),
  
  violations = c(
    dt[
      TRANSACTION_TYPE_CODE == "Direct" &
        PARTICIPANT_COUNT != 2,
      .N
    ],
    
    dt[
      TRANSACTION_TYPE_CODE == "Indirect" &
        PARTICIPANT_COUNT < 3,
      .N
    ],
    
    dt[
      TRANSACTION_TYPE_CODE == "Covered" &
        PARTICIPANT_COUNT < 3,
      .N
    ],
    
    dt[
      CURRENCY_CONVERSION_COUNT >
        PARTICIPANT_COUNT - 1,
      .N
    ],
    
    dt[
      PATH_LENGTH < PARTICIPANT_COUNT,
      .N
    ]
  )
)

rule_validation[
  ,
  status := ifelse(
    violations == 0,
    "PASS",
    "FAIL"
  )
]

print(rule_validation)

fwrite(
  rule_validation,
  "validation_final_rules.csv"
)


# ============================================================
# 10. Validation Summary
# ============================================================

cat("\n====================================\n")
cat("DATA VALIDATION COMPLETED\n")
cat("====================================\n")

cat("Rows:", nrow(dt), "\n")
cat("Columns:", ncol(dt), "\n")
cat("Exact duplicate records:", duplicate_count, "\n")

cat("\nStructural Rule Results:\n")
print(rule_validation)

cat("\nAll structural rules passed:",
    all(rule_validation$status == "PASS"),
    "\n")
