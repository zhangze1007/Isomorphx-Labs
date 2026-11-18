
# ============================================================
# 01_load_and_map.R
# UM Datathon 2026 — Data Loading and Preparation
# ============================================================

library(data.table)

# 1. Set project directory
setwd("C:/Users/yeet/Documents/a_DATATHON")

# 2. Load cleaned dataset (21 columns)
cat("\nLOADING CLEAN DATASET...\n")

dt <- readRDS("clean_data.rds")

cat("Clean dataset dimensions:\n")
print(dim(dt))


# 3. Create derived analysis columns
cat("\nCREATING DERIVED COLUMNS...\n")

dt[, PATH_LENGTH := lengths(
  strsplit(BIC8_PATH, ";", fixed = TRUE)
)]

dt[, TRANSACTION_DATETIME := as.POSIXct(
  EPOCH_SECONDS,
  origin = "1970-01-01",
  tz = "UTC"
)]

dt[, WEEKDAY := weekdays(TRANSACTION_DATETIME)]

dt[, HOUR := as.integer(
  format(TRANSACTION_DATETIME, "%H")
)]


# 4. Save analysis-ready dataset (25 columns)
saveRDS(
  dt,
  "analysis_data.rds",
  compress = FALSE
)


# 5. Create Column Map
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


# 6. Save Column Map
fwrite(col_map, "column_map.csv")


# 7. Final verification
cat("\n====================================\n")
cat("DATA PREPARATION COMPLETED\n")
cat("====================================\n")

cat("Rows:", nrow(dt), "\n")
cat("Columns:", ncol(dt), "\n")
cat("Column Map entries:", nrow(col_map), "\n")

cat("\nFiles saved in:\n")
cat(getwd(), "\n")
