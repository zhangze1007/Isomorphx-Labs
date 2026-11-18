# -*- coding: utf-8 -*-
"""v10e (READ-ONLY): print the full header line of the official CSV."""
CSV = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data\swift_umdac_datathon_2026_fictitious_payment_data.csv"
with open(CSV, "rb") as f:
    line = f.readline().decode("utf-8").rstrip("\r\n")
cols = line.split(",")
print("count:", len(cols))
for i, c in enumerate(cols):
    print(i, c)
