"""Acceptance check for the A2 L05 v2 booklet.

Usage: python3 -I validate_v2.py <booklet.html> <booklet.pdf>
Prints one PASS/FAIL line per check; exit code 0 only if all pass.
"""
import html
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader
from playwright.sync_api import sync_playwright

SRC = Path(__file__).resolve().parent / "source"
html_path, pdf_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
raw = html_path.read_text(encoding="utf-8")
text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
text = re.sub(r"\s+", " ", text.replace("\u00ad", ""))
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f" ({detail})" if detail else ""))


reader = PdfReader(str(pdf_path))
check("pdf has 12 pages", len(reader.pages) == 12, f"{len(reader.pages)} pages")
w, h = (float(v) for v in reader.pages[0].mediabox[2:])
check("pdf is A4", abs(w - 595.3) < 3 and abs(h - 841.9) < 3, f"{w:.0f}x{h:.0f}pt")

svgs = raw.count("<svg")
check("at least 110 svg graphics", svgs >= 110, f"{svgs}")
diagrams = len(re.findall(r'class="[^"]*\bv2-diagram\b', raw))
check("at least 24 v2-diagram blocks", diagrams >= 24, f"{diagrams}")
explains = len(re.findall(r'class="[^"]*\bfa-explain\b', raw))
check("at least 12 fa-explain boxes", explains >= 12, f"{explains}")

words = json.loads((SRC / "vocabulary/words.json").read_text(encoding="utf-8"))
missing = [x["de"] for x in words if re.sub(r"\s+", " ", x["de"]) not in text]
check("all 76 vocabulary words present", not missing, ", ".join(missing[:5]))
quiz = json.loads((SRC / "quiz/quiz.json").read_text(encoding="utf-8"))
qmiss = [q["id"] for q in quiz if re.sub(r"\s+", " ", q["prompt"]) not in text]
check("all 20 question prompts present", not qmiss, str(qmiss))
amiss = [q["id"] for q in quiz if re.sub(r"\s+", " ", q["why"]) not in text]
check("all 20 Persian answer explanations present", not amiss, str(amiss))

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    page = browser.new_page()
    page.goto(html_path.as_uri())
    page.emulate_media(media="print")
    sheets = page.evaluate(
        "() => [...document.querySelectorAll('.sheet')].map(s => [s.scrollHeight, s.clientHeight, s.scrollWidth, s.clientWidth])"
    )
    browser.close()
check("html has 12 .sheet pages", len(sheets) == 12, f"{len(sheets)}")
over = [i + 1 for i, (sh, ch, sw, cw) in enumerate(sheets) if sh > ch + 2 or sw > cw + 2]
check("no page overflows", not over, f"pages {over}")

sys.exit(0 if all(results) else 1)
