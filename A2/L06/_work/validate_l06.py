"""Acceptance checks for A2 L06 ("Trends & mehr").

Usage:
  python3 -I validate_l06.py content            # checks source/*.json (task T1)
  python3 -I validate_l06.py booklet HTML PDF   # checks the printed booklet (task T2)
Prints one PASS/FAIL line per check; exit 0 only if all pass.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "source"
results = []
FA = re.compile(r"[\u0600-\u06FF]")


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f" ({detail})" if detail else ""))


def load(name):
    return json.loads((SRC / name).read_text(encoding="utf-8"))


def content():
    words = load("words.json")
    keys = {"group", "de", "en", "fa", "example", "level", "extra"}
    check("words.json has 70-85 entries", 70 <= len(words) <= 85, str(len(words)))
    bad = [w.get("de") for w in words if set(w) != keys]
    check("every word has exactly the 7 keys", not bad, str(bad[:5]))
    groups = {w.get("group") for w in words}
    need = {"trends", "feelings", "travel", "film", "poetry"}
    check("groups are exactly trends/feelings/travel/film/poetry", groups == need, str(sorted(map(str, groups))))
    check("levels are 1-5", all(w.get("level") in (1, 2, 3, 4, 5) for w in words))
    check("Persian meaning in Persian script", all(FA.search(w.get("fa", "")) for w in words))
    check("every word has a German example", all(w.get("example") and not FA.search(w["example"]) for w in words))
    dup = sorted({w["de"] for w in words if [x["de"] for x in words].count(w["de"]) > 1})
    check("no duplicate headwords", not dup, str(dup))
    extra = sum(1 for w in words if w.get("extra") is True)
    check("4-12 words tagged extra (outside the lesson)", 4 <= extra <= 12, str(extra))
    refl = [w for w in words if w["de"].startswith("sich ")]
    check("at least 12 reflexive verbs", len(refl) >= 12, str(len(refl)))

    grammar = load("grammar.json")
    check("grammar.json has 5 topics", isinstance(grammar, list) and len(grammar) == 5, str(len(grammar)))
    gkeys = {"id", "title", "subtitle", "lead", "rules", "table", "examples", "pitfall"}
    check("every topic has the 8 keys", all(set(g) == gkeys for g in grammar))
    ids = [g.get("id") for g in grammar]
    check("topic ids in order", ids == ["reflexive", "prep_acc", "dies_dat", "time_prep", "verb_noun"], str(ids))
    check("every topic has 4+ examples with de and fa",
          all(len(g["examples"]) >= 4 and all(e.get("de") and FA.search(e.get("fa", "")) for e in g["examples"]) for g in grammar))
    check("every topic lead is Persian", all(FA.search(g["lead"]) for g in grammar))

    quiz = load("quiz.json")
    qkeys = {"id", "topic", "instruction", "prompt", "answer", "why"}
    check("quiz.json has 20 questions, ids 1-20", [q.get("id") for q in quiz] == list(range(1, 21)))
    check("every question has the 6 keys", all(set(q) == qkeys for q in quiz))
    check("every prompt has a ___ gap", all("___" in q["prompt"] for q in quiz))
    check("every reason is Persian", all(FA.search(q["why"]) for q in quiz))
    topics = {q["topic"] for q in quiz}
    check("quiz covers all 5 grammar topics", topics >= set(ids), str(sorted(topics)))


def booklet(html_path, pdf_path):
    from pypdf import PdfReader
    from playwright.sync_api import sync_playwright

    raw = Path(html_path).read_text(encoding="utf-8")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)).replace("\u00ad", ""))
    reader = PdfReader(str(pdf_path))
    n = len(reader.pages)
    check("pdf has 14 pages", n == 14, str(n))
    w, h = (float(v) for v in reader.pages[0].mediabox[2:])
    check("pdf is A4", abs(w - 595.3) < 3 and abs(h - 841.9) < 3, f"{w:.0f}x{h:.0f}")
    check("no remote resources", not re.search(r'(src|href)="https?:', raw))
    svgs = raw.count("<svg")
    check("at least 150 svg graphics", svgs >= 150, str(svgs))
    words = load("words.json")
    missing = [x["de"] for x in words if re.sub(r"\s+", " ", x["de"]) not in text]
    check("all vocabulary words present", not missing, ", ".join(missing[:5]))
    check("tag «خارج از درس» present", "خارج از درس" in text)
    quiz = load("quiz.json")
    check("all 20 prompts present", all(re.sub(r"\s+", " ", q["prompt"]) in text for q in quiz))
    check("all 20 Persian reasons present", all(re.sub(r"\s+", " ", q["why"]) in text for q in quiz))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("STARTEN_WIR_CHROMIUM"))
        pg = b.new_page()
        pg.goto(Path(html_path).resolve().as_uri())
        pg.emulate_media(media="print")
        info = pg.evaluate("""() => [...document.querySelectorAll('.sheet')].map(s => ({
            over: s.scrollHeight > s.clientHeight + 2 || s.scrollWidth > s.clientWidth + 2,
            dia: s.querySelectorAll('.v2-diagram').length,
            exp: s.querySelectorAll('.fa-explain').length}))""")
        b.close()
    check("html has 14 .sheet pages", len(info) == 14, str(len(info)))
    check("no page overflows", not any(i["over"] for i in info), str([k + 1 for k, i in enumerate(info) if i["over"]]))
    check("one fa-explain box on every interior page", all(i["exp"] >= 1 for i in info[1:]))
    low = [k + 1 for k, i in enumerate(info) if 1 <= k <= 12 and i["dia"] < 2]
    check("2+ v2-diagram blocks on each of pages 2-13", not low, str(low))
    total = sum(i["dia"] for i in info)
    check("at least 36 v2-diagram blocks", total >= 36, str(total))


if __name__ == "__main__":
    if sys.argv[1:2] == ["content"]:
        content()
    elif sys.argv[1:2] == ["booklet"] and len(sys.argv) == 4:
        booklet(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
    sys.exit(0 if all(results) else 1)
