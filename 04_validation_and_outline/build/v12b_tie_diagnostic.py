# -*- coding: utf-8 -*-
"""v12b (READ-ONLY): tie-structure diagnostic for the Mann-Whitney assumption check.
Quantifies exact-duplicate runs in USD_AMOUNT and their impact on MW variance."""
import os

import duckdb
import numpy as np
import pandas as pd

DB = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work\swift.duckdb"
OUT = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Validation_and_Slide_Outline\validation_evidence"
os.makedirs(OUT, exist_ok=True)

con = duckdb.connect(DB, read_only=True)
amt = con.execute("SELECT USD_AMOUNT FROM payments").fetchnumpy()["USD_AMOUNT"]
con.close()

order = np.argsort(amt, kind="stable")
sa = amt[order]
bnd = np.r_[True, sa[1:] != sa[:-1]]
run_start = np.flatnonzero(bnd)
run_len = np.diff(np.r_[run_start, len(sa)]).astype(np.float64)
run_val = sa[run_start]

n_runs = len(run_len)
tie_term = float((run_len ** 3 - run_len).sum())
N = float(len(amt))
corr = tie_term / (N * (N - 1.0))
factor = (N + 1.0) - corr

top5 = pd.DataFrame({
    "amount_usd": run_val[np.argsort(-run_len)[:5]],
    "run_size": np.sort(run_len)[-5:][::-1],
})
rows = pd.DataFrame([
    dict(metric="n_rows", value=N),
    dict(metric="distinct_exact_values", value=n_runs),
    dict(metric="largest_run_size", value=run_len.max()),
    dict(metric="largest_run_amount_usd", value=run_val[run_len.argmax()]),
    dict(metric="rows_in_runs_ge_1000", value=float((run_len >= 1000).sum() and run_len[run_len >= 1000].sum())),
    dict(metric="runs_ge_1000", value=float((run_len >= 1000).sum())),
    dict(metric="tie_term_sum_t3_minus_t", value=tie_term),
    dict(metric="corr_term_tie_term_over_N_N1", value=corr),
    dict(metric="variance_factor_N_plus_1_minus_corr", value=factor),
    dict(metric="var_tie_over_var_plain", value=factor / (N + 1.0)),
])
rows.to_csv(os.path.join(OUT, "V_tie_structure.csv"), index=False)
top5.to_csv(os.path.join(OUT, "V_tie_structure_top5_runs.csv"), index=False)
print(rows.to_string(index=False))
print("top5 runs:\n", top5.to_string(index=False))
print("V12B DONE (read-only source)")
