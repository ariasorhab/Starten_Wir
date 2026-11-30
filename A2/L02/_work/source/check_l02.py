#!/usr/bin/env python3
"""Acceptance check for the A2 L02 review booklet. Prints PASS/FAIL lines; exit 0 only if all pass.
Usage: python3 check_l02.py <work_dir>   (work_dir = A2/L02/_work)"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path
from pypdf import PdfReader

work = Path(sys.argv[1]).resolve(); src = work / "source"; pdf = work.parent.parent.parent / "Downloads" / "A2" / "L02" / "Deutsch-A2-L02.pdf"
fails = 0
def res(ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + msg); fails += (not ok)
def norm(s): return unicodedata.normalize("NFC", s).replace("’", "'").lower()

res(pdf.exists(), f"pdf exists {pdf.name}")
if pdf.exists():
    r = PdfReader(str(pdf)); n = len(r.pages); res(9 <= n <= 13, f"page count {n} in 9..13")
    fonts = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True).stdout
    res("Vazirmatn" in fonts, "Vazirmatn font embedded")
    text = norm(subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout)
    text = re.sub(r"\s+", " ", text)
    req = [l.strip() for l in (src / "required_words.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    missing = [w for w in req if norm(w) not in text]
    res(not missing, f"all {len(req)} lesson words in PDF text" + (f"; missing: {missing}" if missing else ""))
    res("{{" not in text and "todo" not in text and "lorem" not in text, "no placeholders in PDF")

qf = src / "questions.json"
try:
    q = json.loads(qf.read_text(encoding="utf-8"))
    res(len(q) == 20, f"questions.json has {len(q)} questions (need 20)")
    bad = [i for i, x in enumerate(q, 1) if not (x.get("question") and x.get("answer") and x.get("type") in ("gap", "short") and x.get("topics"))]
    res(not bad, "every question has type gap|short, question, answer, topics" + (f"; bad: {bad}" if bad else ""))
    gram = {"dieser", "welch", "komparativ", "nationalitaet"}
    covered = {t for x in q for t in x.get("topics", [])}
    res(gram <= covered, f"questions cover all 4 grammar topics (covered {sorted(covered & gram)})")
    mixed = sum(1 for x in q if "wortschatz" in x.get("topics", []) and set(x.get("topics", [])) & gram)
    res(mixed >= 12, f"{mixed} questions combine grammar + wortschatz (need >=12)")
except Exception as e:
    res(False, f"questions.json readable: {e}")

wf = src / "words.json"
try:
    w = json.loads(wf.read_text(encoding="utf-8"))
    keys = ("de", "en", "fa", "example_de", "example_fa", "level", "group")
    bad = [x.get("de") for x in w if not all(x.get(k) not in (None, "") for k in keys) or x.get("level") not in (1, 2, 3, 4, 5)]
    res(not bad, f"words.json {len(w)} entries complete, level 1-5" + (f"; bad: {bad[:8]}" if bad else ""))
except Exception as e:
    res(False, f"words.json readable: {e}")

html_files = list(src.glob("*.html"))
ext = [f.name for f in html_files if re.search(r"(src|href)\s*=\s*[\"']?\s*(https?:)?//", f.read_text(encoding="utf-8"), re.I)]
res(bool(html_files) and not ext, "source HTML present, no external resources")
print(f"SUMMARY {'PASS' if not fails else 'FAIL'} ({fails} failing)")
sys.exit(1 if fails else 0)
