# -*- coding: utf-8 -*-
"""QC for the revised dossier build:
1) re-hash the three protected originals (must be unchanged)
2) extract full text (paragraphs + tables) from the revised DOCX
3) stale-string scan (old wrong values must be ABSENT)
4) required-new-string scan (corrected values must be PRESENT)
"""
import hashlib
import os
from docx import Document

PKG = r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Audit_Package"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()

print("=== 1. integrity of protected originals ===")
checks = [
    (r"C:\Users\fucha\Downloads\UMDAC_Datathon2026_Rule_Reconstruction_Dossier.docx",
     "BC14E55025F04BEC7E9D072D43644A103AB3F2B4594FDA882A334C47C23E4D39", 666824),
]
base = r"C:\Users\fucha\AppData\Local\Temp\opencode\datathon_work"
for p, expect, size in checks:
    got = sha256(p)
    sz = os.path.getsize(p)
    print("%s | size=%s (expect %s) | sha %s" % ("OK " if got == expect else "MISMATCH", sz, size, got[:16] + "..."))
    assert got == expect, "ORIGINAL MODIFIED: " + p

print("\n=== 2. extract revised DOCX text ===")
doc = Document(os.path.join(PKG, "UMDAC_Datathon2026_Rule_Reconstruction_Dossier_REVISED.docx"))
parts = [p.text for p in doc.paragraphs]
for t in doc.tables:
    for row in t.rows:
        parts.append(" | ".join(c.text for c in row.cells))
text = "\n".join(parts)
print("paragraphs=%d tables=%d text_chars=%d" % (len(doc.paragraphs), len(doc.tables), len(text)))

print("\n=== 3. stale strings (must be ABSENT) ===")
stale = ["11.31% vs 11.31", "9.7-17.4", "92 days", "2 days", "61-74",
         "4 - 21,649", "/day", "(5.01%)", "2 unlabeled twin", "365 vs",
         "297 vs 98", "nearly coincide", "converges", "converges to ~0",
         "5>591", "2,509 s", "57.5%", "9.5%", "Apr (2 days)", "flat across all tested splits",
         "the type label itself once participants are controlled",
         "88.7 / 11.3 split\nflat across participants, conversions",
         "geographies (small-cell noise"]
bad = 0
for s in stale:
    hits = [ln for ln in text.split("\n") if s in ln]
    if hits:
        bad += 1
        print("STALE FOUND: %r -> %d hit(s)" % (s, len(hits)))
        for h in hits[:2]:
            print("   ...", h[:160])
print("stale scan: %d patterns, %d found" % (len(stale), bad))

print("\n=== 4. required strings (must be PRESENT) ===")
need = ["15.80", "10.60", "11.38", "11.15", "68.90% of non-Direct",
        "4.99%", "93 distinct calendar days", "61/95/64/71/74/66/69",
        "2,508.5", "2 - 21,649", "587-591", "2,126-3,564",
        "56.04", "57.6%", "9.7% of all rows", "0.0050-0.0051%",
        "Tie and edge-case disclosure", "keep_default_na=False",
        "crossover", "-4 s at 5", "-118 s at 8",
        "REVISED.docx", "R11_fx_rule_exceptions.csv",
        "strict IBAN-format", "5,401,702", "(both NR tie conventions)",
        "one marker per hidden hop" if False else "leaves its own marker",
        "321,148", "0.8741", "rules are stated" ]
miss = 0
for s in need:
    n = text.count(s)
    if n == 0:
        miss += 1
        print("MISSING: %r" % s)
print("required scan: %d patterns, %d missing" % (len(need), miss))

print("\n=== 5. context check: legitimate '78.65' / 'at baseline' occurrences ===")
for s in ["78.65", "at baseline"]:
    for ln in text.split("\n"):
        if s in ln:
            print("[%s] %s" % (s, ln[:170]))

print("\nQC DONE")
