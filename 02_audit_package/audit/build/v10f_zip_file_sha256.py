# -*- coding: utf-8 -*-
"""v10f (READ-ONLY): SHA-256 of the teammate's zip file itself (the 'current file')."""
import hashlib

ZIP = r"C:\Users\fucha\Downloads\swift_umdac_datathon_2026_fictitious_payment_data.zip"
h = hashlib.sha256()
with open(ZIP, "rb") as f:
    while True:
        b = f.read(1 << 24)
        if not b:
            break
        h.update(b)
print("zip_sha256:", h.hexdigest().upper())
print("V10F DONE (read-only)")
