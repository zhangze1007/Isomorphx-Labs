"""Content QA for the 19-page UMDAC deck.

Run after build_deck.py:
    python 06_deliverables/deck/qa_deck.py

Checks structure, mandatory wording, banned phrases, exact numbers, fonts,
source lines, status chips, synthetic-data footers and speaker notes.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parents[2]
PPTX = ROOT / "06_deliverables" / "deck" / "UMDAC_Deck_v1.pptx"

prs = Presentation(PPTX)
slides = []
for s in prs.slides:
    text = "\n".join(sh.text for sh in s.shapes if sh.has_text_frame)
    notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
    slides.append((text, notes))

failures: list[str] = []
checks = 0


def check(cond: bool, msg: str) -> None:
    global checks
    checks += 1
    if not cond:
        failures.append(msg)


# ---------------------------------------------------------------- structure
check(len(slides) == 19, f"slide count is {len(slides)}, expected 19")
check(f"{prs.slide_width / 914400:.3f}" == "13.333", "slide width is not 13.333 in")
check(f"{prs.slide_height / 914400:.3f}" == "7.500", "slide height is not 7.5 in")

EXPECTED_CHIP = {
    1: "SYNTHETIC DATA · DATATHON 2026", 2: "OFFICIAL CASE STUDY",
    3: "AUDIT-VERIFIED", 4: "VERIFIED (v12)", 5: "PARTIALLY VERIFIED",
    6: "AUDIT-VERIFIED", 7: "AUDIT-VERIFIED", 8: "PARTIALLY VERIFIED",
    9: "AUDIT-VERIFIED", 10: "PARTIALLY VERIFIED", 11: "VERIFIED (N06)",
    12: "VERIFIED (N07)", 13: "MIXED", 14: "SYNTHESIS",
    15: "RECOMMENDATIONS", 16: "LIMITS", 17: "REFERENCES",
    18: "REFERENCES", 19: "CLOSING",
}

for i, (text, notes) in enumerate(slides, 1):
    check("Source:" in text, f"D{i:02d}: missing source line")
    check("Synthetic dataset (fictitious payment data)" in text,
          f"D{i:02d}: missing synthetic-data footer")
    check(f"{i:02d} / 19" in text, f"D{i:02d}: missing page number")
    check(EXPECTED_CHIP[i] in text, f"D{i:02d}: missing status chip {EXPECTED_CHIP[i]!r}")
    check(len(notes.strip()) > 80, f"D{i:02d}: speaker notes missing or too short")

all_on_slide = "\n".join(t for t, _ in slides)
all_text = "\n".join(t + "\n" + n for t, n in slides)

# ------------------------------------------------------------ banned wording
BANNED = [
    "driver", "dominant hub", "dominant-hub", "weekend risk",
    "lorem ipsum", "romance-only", "median ≈ 7", "all top-100", "median is 7",
]
for phrase in BANNED:
    check(phrase.lower() not in all_text.lower(), f"banned phrase present: {phrase!r}")

# "independence" is allowed only in a negated note ("never independence").
for m in re.finditer(r"(?i)independence", all_text):
    before = all_text[max(0, m.start() - 20):m.start()]
    check(bool(re.search(r"(?i)\b(never|not)\s+$", before)),
          f"'independence' used without negation: ...{all_text[max(0, m.start()-40):m.end()+30]!r}")

for m in re.finditer(r"(?i)high-frequency", all_text):
    before = all_text[max(0, m.start() - 40):m.start()]
    check(bool(re.search(r"(?i)\bnot\b", before)),
          f"'high-frequency' used without negation: ...{all_text[max(0, m.start()-40):m.end()+30]!r}")

# Only a standalone 0% rate matters; 0% inside 0.070% / 18.0% is not a zero-rate.
for m in re.finditer(r"(?<![\d.])0%", all_text):
    ctx = all_text[max(0, m.start() - 70):m.end() + 20].replace("\n", " ")
    allowed = re.search(r"(?i)not estimable|never report|never call|not a synonym|no single|not supported", ctx)
    check(bool(allowed), f"'0%' used without a guard: ...{ctx!r}")

# -------------------------------------------------------- mandatory wording
REQUIRED = {
    "practically negligible association": "N01 association wording",
    "small-amount": "N03 small-amount wording",
    "association, not causation": "association-not-driver framing",
    "not estimable": "N05 hops 4-6 wording",
    "reuse is the norm": "N07 reuse wording",
    "not significant": "N06 non-significance",
    "unlabelled ≠ normal": "unlabelled guard",
    "not a shortcut": "type-is-not-a-shortcut guard",
    "artifact pending": "N08-N10 pending status",
    "Synthetic dataset": "synthetic footer",
}
for phrase, why in REQUIRED.items():
    check(phrase.lower() in all_on_slide.lower(), f"missing mandatory wording ({why}): {phrase!r}")

# page-specific mandatory wording
per_page = {
    5: ["practically negligible association", "0.0032"],
    8: ["association, not causation", "not estimable", "0.215%"],
    10: ["small-amount", "unlabelled ≠ normal", "not a shortcut"],
    11: ["not risk", "not significant"],
    12: ["reuse is the norm"],
    16: ["artifact pending"],
}
for page, phrases in per_page.items():
    for phrase in phrases:
        check(phrase.lower() in slides[page - 1][0].lower(),
              f"D{page:02d}: missing {phrase!r}")

# Official Submission Format: restate the rule and explain the real-world behaviour.
for page in range(5, 13):
    text = slides[page - 1][0]
    check("RULE · " in text, f"D{page:02d}: missing RULE line")
    check("REAL-WORLD · " in text, f"D{page:02d}: missing REAL-WORLD line")
    check("SRC-" in text, f"D{page:02d}: REAL-WORLD line has no SRC anchor")

# ------------------------------------------------------------ exact numbers
NUMBERS = [
    "59/62", "12,045,967", "9,232,796", "767,204", "88/100", "54.18%",
    "0.73%", "0.070%", "0.215%", "1,293,631", "93.3%", "0.0020",
    "0.0027", "623,167", "7.7", "median 1", "0.0032", "0.7071",
    "4.99%", "95.17%", "1.84", "0.067", "41,425", "134,565",
    "4.95", "25.57", "505.5", "331", "45.82%", "321,148", "18.0%",
]
for num in NUMBERS:
    check(num.lower() in all_on_slide.lower(), f"missing exact number: {num}")

# ----------------------------------------------------------------- fonts
fonts = set()
for s in prs.slides:
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.text.strip():
                    fonts.add(r.font.name or "<theme>")
check(fonts <= {"Inter"}, f"non-Inter fonts found: {sorted(fonts)}")

# ---------------------------------------------------------------- report
print(f"Checked {checks} assertions across {len(slides)} slides.")
print(f"Fonts used: {sorted(fonts)}")
if failures:
    print(f"\nFAILED {len(failures)}:")
    for f in failures:
        print("  -", f)
    sys.exit(1)
print("\nPASS — deck content QA clean.")
