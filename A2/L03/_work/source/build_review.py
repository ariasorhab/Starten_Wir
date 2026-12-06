#!/usr/bin/env python3
"""Build the Lektion 3 review booklet (Starten wir! A2) as one A4 PDF.

Usage:  python3 A2/L03/_work/source/build_review.py      (no arguments)

Reads   source/booklet.html, source/words.json, source/questions.json and
        inputs/fonts/vazirmatn-*.woff2 (embedded as base64, no network).
Writes  Downloads/A2/L03/Deutsch-A2-L03.pdf
Exit    0 on success, 1 on any failure (missing input, layout overflow, render error).

booklet.html holds the content and CSS. The slots {{FONT_CSS}}, {{VOCAB}},
{{QUIZ}} and {{ANSWERS}} are filled here from the JSON files and the fonts.
The answer explanations live in booklet.html inside <template id="expl">.
"""
import base64
import html
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
LESSON = WORK.parent
FONT_DIR = WORK / "inputs" / "fonts"
OUT_PDF = LESSON.parent.parent / "Downloads" / "A2" / "L03" / "Deutsch-A2-L03.pdf"
PW_FALLBACK = "/opt/pw-browsers"

UNICODE_RANGES = {
    "latin": ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
              "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
              "U+2212, U+2215, U+FEFF, U+FFFD"),
    "arabic": ("U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08E1, "
               "U+08E3-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, "
               "U+FE70-FEFC"),
}

# Group name (as in words.json) -> (Persian label, header colour)
GROUPS = [
    ("Familie", "خانواده", "#c2410c"),
    ("über den Charakter sprechen", "درباره‌ی شخصیت حرف زدن", "#7c3aed"),
    ("über das Aussehen sprechen", "درباره‌ی ظاهر حرف زدن", "#be185d"),
    ("soziale Medien", "شبکه‌های اجتماعی", "#1d4ed8"),
    ("seine Meinung sagen", "نظر دادن", "#15803d"),
    ("andere", "واژه‌های دیگر", "#475569"),
]

# Phrase headwords: explicit line breaks (never inside the checked phrases)
BREAKS = {
    "Ja, das glaube / finde ich auch.": ["Ja, das glaube / finde", "ich auch."],
    "Ich denke / meine, das ist richtig. / das ist falsch.": ["Ich denke / meine,", "das ist richtig. /", "das ist falsch."],
}
LATIN_RUN = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ0-9'’\-]*(?:[ ]+[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'’\-]*)*")
TOPIC_COLOURS = {"praeteritum": "#7c3aed", "sollen": "#1d4ed8", "reziprok": "#15803d", "un": "#be185d"}


def topic_colour(q):
    for t in q.get("topics", []):
        if t in TOPIC_COLOURS:
            return TOPIC_COLOURS[t]
    return "#c2410c"


ARTICLE = re.compile(r"^(der|die|das)\s+")


class BuildError(Exception):
    pass


def esc(text):
    return html.escape(str(text), quote=False)


def de(text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<span{c} dir="ltr" lang="de">{text}</span>'


def wrap_latin(text, lang="de"):
    """Escape Persian text and put every Latin-script run into its own LTR span."""
    out, pos = [], 0
    for m in LATIN_RUN.finditer(text):
        out.append(esc(text[pos:m.start()]))
        out.append(f'<span dir="ltr" lang="{lang}">{esc(m.group(0))}</span>')
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


def read_json(name):
    path = HERE / name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BuildError(f"cannot read {path}: {exc}")


def font_css():
    parts = []
    for subset in ("arabic", "latin"):
        for weight in (400, 700):
            path = FONT_DIR / f"vazirmatn-{subset}-{weight}-normal.woff2"
            try:
                data = base64.b64encode(path.read_bytes()).decode("ascii")
            except OSError as exc:
                raise BuildError(f"missing font {path}: {exc}")
            parts.append(
                '@font-face{font-family:"Vazirmatn";font-style:normal;'
                f"font-weight:{weight};font-display:block;"
                f'src:url(data:font/woff2;base64,{data}) format("woff2");'
                f"unicode-range:{UNICODE_RANGES[subset]};}}")
    return "\n".join(parts)


def split_long(text):
    """Break long headwords at a natural place (never inside a German word)."""
    if text in BREAKS:
        return "<br>".join(esc(p) for p in BREAKS[text])
    if len(text) <= 26:
        return esc(text)
    if " (" in text:
        i = text.index(" (")
        return esc(text[:i]) + "<br>" + esc(text[i + 1:])
    if text.count(", ") >= 2:
        i = text.rindex(", ")
        return esc(text[:i + 1]) + "<br>" + esc(text[i + 2:])
    return esc(text)


def headword_html(entry):
    text = entry["de"]
    m = ARTICLE.match(text)
    if m:
        art = m.group(1).lower()
        inner = f'<span class="art {art}">{esc(m.group(1))}</span> {split_long(text[m.end():])}'
    else:
        inner = split_long(text)
    cell = de(inner, "de")
    if entry.get("outside"):
        cell += '<span class="out b2">خارج از درس</span>' if len(text) > 20 else '<span class="out">خارج از درس</span>'
    return cell


def render_vocab(words):
    known = {g for g, _, _ in GROUPS}
    bad = sorted({w["group"] for w in words} - known)
    if bad:
        raise BuildError(f"unknown group(s) in words.json: {bad}")
    out = []
    first = True
    for gname, gfa, colour in GROUPS:
        items = [w for w in words if w["group"] == gname]
        if not items:
            continue
        head = ""
        if first:
            head = ('<tr><th>آلمانی</th><th>' + de("English", "") .replace('lang="de"', 'lang="en"') +
                    '</th><th>فارسی</th><th>مثال</th><th>سطح</th></tr>')
            first = False
        rows = []
        for w in items:
            lv = int(w["level"])
            dots = "".join('<i class="on"></i>' if i < lv else "<i></i>" for i in range(5))
            rows.append(
                "<tr>"
                f'<td class="c-de">{headword_html(w)}</td>'
                f'<td class="c-en"><span class="en" dir="ltr" lang="en">{esc(w["en"])}</span></td>'
                f'<td class="c-fa">{wrap_latin(w["fa"])}</td>'
                f'<td class="c-ex"><span class="xd" dir="ltr" lang="de">{esc(w["example_de"])}</span>'
                f'<span class="xf">{wrap_latin(w["example_fa"])}</span></td>'
                f'<td class="c-lv"><span class="dots" style="--g:{colour}">{dots}</span></td>'
                "</tr>")
        out.append(
            '<table class="vt2"><colgroup><col style="width:27%"><col style="width:14%"><col style="width:15%">'
            '<col style="width:36%"><col style="width:8%"></colgroup>'
            f'<thead><tr class="grp"><th colspan="5" style="background:{colour}">'
            f'<span class="gde" dir="ltr" lang="de">{esc(gname)}</span><span class="gfa">{esc(gfa)}</span></th></tr>{head}</thead>'
            f'<tbody>{"".join(rows)}</tbody></table>')
    return "\n".join(out)


def check_questions(questions):
    if len(questions) != 20:
        raise BuildError(f"questions.json must hold 20 items, has {len(questions)}")
    for i, q in enumerate(questions, 1):
        if q.get("n") != i or q.get("type") not in ("gap", "short") or not q.get("question") or not q.get("answer"):
            raise BuildError(f"question {i} is invalid")


def render_quiz(questions):
    out = []
    for q in questions:
        label = "جای خالی" if q["type"] == "gap" else "جواب کوتاه"
        hint = wrap_latin(q["hint_fa"]) if q.get("hint_fa") else ""
        out.append(
            f'<div class="qi" style="--tc:{topic_colour(q)}">'
            f'<span class="no">{q["n"]}</span>'
            f'<div><span class="ty {q["type"]}" style="background:{topic_colour(q)}">{label}</span>'
            f'<span class="qt" dir="ltr" lang="de" style="display:inline">{esc(q["question"])}</span></div>'
            f'<span class="hn">{hint}</span>'
            '<span class="ln"></span></div>')
    return "\n".join(out)


def render_answers(questions, template_html):
    expl = dict((int(n), body) for n, body in re.findall(r'<p data-n="(\d+)">(.*?)</p>', template_html, re.S))
    missing = [q["n"] for q in questions if q["n"] not in expl]
    if missing:
        raise BuildError(f"no explanation in booklet.html for question(s) {missing}")
    out = []
    for q in questions:
        out.append(
            f'<div class="ans" style="--tc:{topic_colour(q)}">'
            f'<span class="no">{q["n"]}</span>'
            f'<div><span class="aa" dir="ltr" lang="de">{esc(q["answer"])}</span>'
            f'<span class="ee">{expl[q["n"]]}</span></div></div>')
    return "\n".join(out)


def build_html():
    src = HERE / "booklet.html"
    try:
        page = src.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read {src}: {exc}")
    words = read_json("words.json")
    questions = read_json("questions.json")
    check_questions(questions)
    m = re.search(r'<template id="expl">(.*?)</template>', page, re.S)
    if not m:
        raise BuildError("booklet.html has no <template id=\"expl\">")
    page = re.sub(r'<template id="expl">.*?</template>', "", page, flags=re.S)
    slots = {
        "{{FONT_CSS}}": font_css(),
        "{{VOCAB}}": render_vocab(words),
        "{{QUIZ}}": render_quiz(questions),
        "{{ANSWERS}}": render_answers(questions, m.group(1)),
    }
    for key, value in slots.items():
        if key not in page:
            raise BuildError(f"slot {key} missing in booklet.html")
        page = page.replace(key, value)
    if "{{" in page:
        raise BuildError("unfilled template slot left in booklet.html")
    return page


FOOTER = ('<div style="width:100%;font-size:8px;color:#64748b;display:flex;justify-content:space-between;'
          'padding:0 12mm;font-family:Arial,sans-serif"><span>Deutsch A2 - Lektion 3</span>'
          '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')

OVERFLOW_JS = """() => {
  const bad = [];
  document.querySelectorAll('section.page').forEach(e => {
    if (e.scrollHeight - e.clientHeight > 1 || e.scrollWidth - e.clientWidth > 1)
      bad.push(e.dataset.name + ' (+' + (e.scrollHeight - e.clientHeight) + 'px high, +' + (e.scrollWidth - e.clientWidth) + 'px wide)');
  });
  document.querySelectorAll('td.c-de').forEach(e => {
    if (e.scrollWidth - e.clientWidth > 1) bad.push('headword cell too narrow: ' + e.textContent.trim());
  });
  return bad;
}"""


def render(page_html):
    from playwright.sync_api import sync_playwright

    def run():
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            try:
                # 718 px = 190 mm, the printable width of A4 with 10 mm side margins
                page = browser.new_page(viewport={"width": 718, "height": 1100})
                page.emulate_media(media="print")
                page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())
                page.set_content(page_html, wait_until="load")
                page.evaluate("document.fonts.ready.then(() => true)")
                problems = page.evaluate(OVERFLOW_JS)
                if problems:
                    raise BuildError("layout overflow: " + "; ".join(problems))
                page.pdf(path=str(OUT_PDF), format="A4", print_background=True,
                         display_header_footer=True, header_template="<div></div>",
                         footer_template=FOOTER,
                         margin={"top": "10mm", "bottom": "14mm", "left": "10mm", "right": "10mm"})
            finally:
                browser.close()

    try:
        run()
    except BuildError:
        raise
    except Exception as exc:
        if "PLAYWRIGHT_BROWSERS_PATH" in os.environ or not Path(PW_FALLBACK).exists():
            raise BuildError(f"rendering failed: {exc}")
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = PW_FALLBACK
        try:
            run()
        except BuildError:
            raise
        except Exception as exc2:
            raise BuildError(f"rendering failed: {exc2}")


def main():
    try:
        render(build_html())
    except BuildError as exc:
        print(f"build_review.py: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUT_PDF}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
