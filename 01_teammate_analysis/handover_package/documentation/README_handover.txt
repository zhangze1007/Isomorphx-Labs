UM DATATHON 2026
DATA ENGINEERING HANDOVER
========================================

PROJECT OVERVIEW
This package contains the data engineering scripts
and generated outputs for the fictitious SWIFT payment dataset.

DATASET INFORMATION
Raw dataset: swift_umdac_datathon_2026_fictitious_payment_data.csv
Clean dataset: clean_data.rds (10,000,000 x 21)
Analysis dataset: analysis_data.rds (10,000,000 x 25)

The raw CSV and RDS datasets remain in the original project folder.
They are not duplicated inside this package because of their size.

SCRIPT EXECUTION ORDER
1. 01_load_and_map.R
2. 02_data_validation.R
3. 03_exploratory_analysis.R
4. 04_statistical_testing.R

The original long script is preserved in scripts/archive.

FOLDER CONTENTS
scripts/       Four current R scripts
scripts/archive/ Original backup script
validation/    Ten validation CSV outputs
eda/           Fourteen exploratory analysis CSV outputs
statistics/    Four statistical result CSV outputs
documentation/ Column map and project documentation

VALIDATION SUMMARY
All five structural rules passed with zero violations.
Missing values were zero in all columns.
One exact duplicate pair was identified and retained.
Do not remove the duplicate without team or organiser approval.

IMPORTANT INTERPRETATION NOTES
The dataset is synthetic and fictitious.
Blank anomaly labels do not necessarily mean a transaction is safe.
Statistical significance does not automatically imply practical importance.
A printed p-value of zero can indicate numerical underflow.
Timestamps were analysed in UTC.

HOW TO USE
Keep the datasets in the original project folder.
The scripts currently use the original absolute project path.
If the project is moved to another computer, update the setwd path
in the scripts before running them.

Prepared as a data engineering handover package.
