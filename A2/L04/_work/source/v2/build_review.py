#!/usr/bin/env python3
"""Build the A2 Lektion 4 booklet (v2, Starten wir!) as one A4 PDF.

Usage:  python3 A2/L04/_work/source/v2/build_review.py      (no arguments, run from the repo root)

Reads   v2/booklet.html, v2/words.json, v2/questions.json, v2/svgs.py and
        inputs/fonts/vazirmatn-*.woff2 (embedded as base64, no network).
Writes  Downloads/A2/L04/Deutsch-A2-L04.pdf   and   v2/_built.html (debug copy)
Exit    0 on success, 1 on any failure (missing input, layout overflow, render error).

booklet.html holds content and CSS. Slots filled here:
  {{FONT_CSS}}  {{SVG:name}}  {{ICON:name}}  {{VOCAB:<group>}}  {{Q:n}} (question n)  {{A:n}} (answer n)
Custom tags: <d>..</d> = German run (LTR span), <e>..</e> = English run (LTR span).
Any remaining Latin-script run inside Persian text is wrapped into an LTR span automatically.
"""
import base64
import html
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import svgs  # noqa: E402

WORK = HERE.parent.parent
LESSON = WORK.parent
FONT_DIR = WORK / "inputs" / "fonts"
OUT_PDF = LESSON.parent.parent / "Downloads" / "A2" / "L04" / "Deutsch-A2-L04.pdf"
OUT_HTML = HERE / "_built.html"
PW_FALLBACK = "/opt/pw-browsers"

UNICODE_RANGES = {
    "latin": ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
              "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
              "U+2212, U+2215, U+FEFF, U+FFFD"),
    "arabic": ("U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08E1, "
               "U+08E3-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, "
               "U+FE70-FEFC"),
}

# group name (words.json) -> (Persian label, header colour)
GROUPS = {
    "Haus und Wohnung tauschen": ("تعویض خانه و آپارتمان", "#7e2a5e"),
    "Wo liegt …?": ("… کجا قرار دارد؟", "#15803d"),
    "seine Meinung sagen": ("نظر دادن", "#be123c"),
    "Was gibt es in der Wohnung?": ("در آپارتمان چه چیزی هست؟", "#1d4ed8"),
    "Teile vom Haus": ("بخش‌های خانه", "#0f766e"),
    "eine Wohnung mieten": ("اجاره‌ی آپارتمان", "#c2410c"),
    "Natur, Wagen, iPad": ("واژه‌های دیگر", "#475569"),
    "in der Küche": ("در آشپزخانه", "#b45309"),
    "Wo oder wohin?": ("کجا یا به کجا؟", "#1d4ed8"),
}
GROUP_SHORT = {
    "Haus und Wohnung tauschen": "تعویض خانه", "Wo liegt …?": "کجا قرار دارد؟", "seine Meinung sagen": "نظر دادن",
    "Was gibt es in der Wohnung?": "وسایل خانه", "Teile vom Haus": "بخش‌های خانه", "eine Wohnung mieten": "اجاره",
    "Natur, Wagen, iPad": "دیگر", "in der Küche": "آشپزخانه", "Wo oder wohin?": "کجا / به کجا؟"
}
BREAKS = {
    "Das ist doch gefährlich / verrückt …": ["Das ist doch gefährlich /", "verrückt …"],
    "Ich finde die Idee gut / toll …": ["Ich finde die Idee gut /", "toll …"],
    "Das würde ich gerne machen …": ["Das würde ich gerne machen …"],
}
TOPIC_COLOURS = {"wechsel": "#1d4ed8", "verben": "#0f766e", "possessiv": "#c2410c",
                 "orientierung": "#15803d", "kommunikation": "#be123c"}
PAGES_FA = {"wechsel": "ص ۲–۴", "verben": "ص ۵–۶", "possessiv": "ص ۷–۸", "orient": "ص ۹–۱۰", "komm": "ص ۱۱",
            "wort": "ص ۱۲–۱۵", "fragen": "ص ۱۶–۱۹", "cheat": "ص ۲۰"}
TYPE_LABEL = {"gap": "جای خالی", "choose": "انتخابی", "short": "جواب کوتاه", "picture": "تصویری"}
TYPE_COLOUR = {"gap": "#7e2a5e", "choose": "#0f766e", "short": "#c2410c", "picture": "#1d4ed8"}

_TOK = r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'’\-]*[?!.…]*"
LATIN_RUN = re.compile(_TOK + r"(?:(?:[ ]+|[ ]*[+=/→][ ]*)" + _TOK + r")*")
COMPACT = set()
ARTICLE = re.compile(r"^(der|die|das)\s+")
VOID = {"br", "hr", "img", "col", "meta", "input", "link"}


class BuildError(Exception):
    pass


def esc(text):
    return html.escape(str(text), quote=False)


def read_json(name):
    path = HERE / name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BuildError(f"cannot read {path}: {exc}")


def wrap_latin(text):
    """Escape Persian text; every Latin-script run goes into its own LTR span."""
    out, pos = [], 0
    for m in LATIN_RUN.finditer(text):
        out.append(esc(text[pos:m.start()]))
        out.append(f'<span dir="ltr" lang="de">{esc(m.group(0))}</span>')
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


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


# ------------------------------------------------------------------ vocabulary
def headword_html(entry):
    text = entry["de"]
    m = ARTICLE.match(text)
    if text in BREAKS:
        body = "<br>".join(esc(p) for p in BREAKS[text])
        inner = body
    elif m:
        rest = text[m.end():]
        inner = f'<span class="art {m.group(1).lower()}">{esc(m.group(1))}</span> {esc(rest)}'
    else:
        inner = esc(text)
    cell = f'<span class="de hw" dir="ltr" lang="de">{inner}</span>'
    if entry.get("outside"):
        cell += '<span class="out">خارج از درس</span>'
    return cell


def render_vocab_group(words, gname, nohead=False):
    items = [w for w in words if w["group"] == gname]
    if not items:
        raise BuildError(f"no words for group {gname!r}")
    fa, colour = GROUPS[gname]
    if gname in COMPACT:
        cells = []
        for w in items:
            lv = int(w["level"])
            dots = "".join('<i class="on"></i>' if i < lv else "<i></i>" for i in range(5))
            cells.append(
                f'<div class="zc"><span class="zh">{headword_html(w)}</span>'
                f'<span class="en" dir="ltr" lang="en">{esc(w["en"])}</span><span class="zf">{wrap_latin(w["fa"])}</span>'
                f'<span class="dots" style="--g:{colour}">{dots}</span></div>')
        return (f'<div class="zb" style="--g:{colour}"><div class="zt" style="background:{colour}">'
                f'<span class="gde" dir="ltr" lang="de">{esc(gname)}</span><span class="gfa">{esc(fa)}</span>'
                f'<span class="gn">{len(items)}</span></div><div class="zg">{"".join(cells)}</div></div>')
    rows = []
    for w in items:
        lv = int(w["level"])
        dots = "".join('<i class="on"></i>' if i < lv else "<i></i>" for i in range(5))
        rows.append(
            "<tr>"
            f'<td class="c-de">{headword_html(w)}</td>'
            f'<td class="c-mean"><span class="en" dir="ltr" lang="en">{esc(w["en"])}</span>'
            f'<span class="fa">{wrap_latin(w["fa"])}</span></td>'
            f'<td class="c-ex"><span class="xd" dir="ltr" lang="de">{esc(w["example_de"])}</span>'
            f'<span class="xf">{wrap_latin(w["example_fa"])}</span></td>'
            f'<td class="c-lv"><span class="dots" style="--g:{colour}">{dots}</span></td>'
            "</tr>")
    head = ""
    if not nohead:
        head = ('<tr class="hdr"><th>آلمانی</th><th><span dir="ltr" lang="en">English</span> · فارسی</th>'
                '<th>مثال (آلمانی و ترجمه)</th><th>سختی</th></tr>')
    return (
        '<table class="vt2"><colgroup><col style="width:27%"><col style="width:23%"><col style="width:42%">'
        '<col style="width:8%"></colgroup>'
        f'<thead><tr class="grp"><th colspan="4" style="background:{colour}">'
        f'<span class="gde" dir="ltr" lang="de">{esc(gname)}</span><span class="gfa">{esc(fa)}</span>'
        f'<span class="gn">{len(items)}</span></th></tr>{head}</thead>'
        f'<tbody>{"".join(rows)}</tbody></table>')


# ------------------------------------------------------------------ questions
def topic_colour(q):
    for t in q.get("topics", []):
        if t in TOPIC_COLOURS:
            return TOPIC_COLOURS[t]
    return "#7e2a5e"


def check_questions(questions):
    if len(questions) != 20:
        raise BuildError(f"questions.json must hold 20 items, has {len(questions)}")
    for i, q in enumerate(questions, 1):
        if (q.get("n") != i or q.get("type") not in TYPE_LABEL or not q.get("question")
                or not q.get("answer") or not q.get("expl")):
            raise BuildError(f"question {i} is invalid")
        if q["type"] == "choose" and (q.get("answer") not in q.get("options", [])):
            raise BuildError(f"question {i}: answer not among options")


def render_quiz(questions, lo, hi):
    out = []
    for q in questions:
        if not lo <= q["n"] <= hi:
            continue
        col = topic_colour(q)
        tcol = TYPE_COLOUR[q["type"]]
        opts = ""
        if q["type"] == "choose":
            opts = '<div class="opts">' + "".join(
                f'<span class="op"><i class="cb"></i><span class="de" dir="ltr" lang="de">{esc(o)}</span></span>'
                for o in q["options"]) + "</div>"
        ref = ""
        if q["type"] == "picture":
            ref = '<span class="ref">' + ("بخش «اتاق» (صفحه‌ی ۴)" if q.get("ref") == "room" else "نقشه‌ی شهر") + "</span>"
        line = "" if q["type"] == "choose" else '<span class="ln"></span>'
        out.append(
            f'<div class="qi" style="--tc:{col}">'
            f'<span class="no">{q["n"]}</span>'
            f'<div class="qb"><div class="qh"><span class="ty" style="background:{tcol}">{TYPE_LABEL[q["type"]]}</span>{ref}'
            f'<span class="qt" dir="ltr" lang="de">{esc(q["question"])}</span></div>'
            f'<div class="qa">{opts}{line}<span class="hn">{wrap_latin(q["hint_fa"])}</span></div></div></div>')
    return "\n".join(out)


def render_answers(questions, lo, hi):
    out = []
    for q in questions:
        if not lo <= q["n"] <= hi:
            continue
        out.append(
            f'<div class="ans" style="--tc:{topic_colour(q)}">'
            f'<span class="no">{q["n"]}</span>'
            f'<div><span class="aa" dir="ltr" lang="de">{esc(q["answer"])}</span>'
            f'<span class="ee">{wrap_latin(q["expl"])}</span></div></div>')
    return "\n".join(out)


# ------------------------------------------------------------------ assembling
def convert_tags(page):
    page = re.sub(r'<d(\s+class="([^"]*)")?\s*>', lambda m: f'<span class="de {m.group(2) or ""}" dir="ltr" lang="de">', page)
    page = page.replace("</d>", "</span>")
    page = re.sub(r'<e(\s+class="([^"]*)")?\s*>', lambda m: f'<span class="en {m.group(2) or ""}" dir="ltr" lang="en">', page)
    page = page.replace("</e>", "</span>")
    return page


def auto_wrap(page):
    """Wrap stray Latin runs inside Persian text nodes (outside svg/style/script/ltr elements)."""
    tokens = re.split(r"(<!--.*?-->|<[^>]+>)", page, flags=re.S)
    stack = []          # (tag, ltr_or_skip)
    out = []
    skip_tags = {"svg", "style", "script", "template", "title"}
    for tok in tokens:
        if tok.startswith("<!--"):
            out.append(tok)
            continue
        if tok.startswith("<"):
            m = re.match(r"</\s*([a-zA-Z0-9]+)", tok)
            if m:
                name = m.group(1).lower()
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == name:
                        del stack[i:]
                        break
            else:
                m = re.match(r"<\s*([a-zA-Z0-9]+)", tok)
                if m:
                    name = m.group(1).lower()
                    selfclose = tok.rstrip().endswith("/>") or name in VOID
                    inherited = bool(stack and stack[-1][1])
                    own = name in skip_tags or 'dir="ltr"' in tok or re.search(r'lang="(de|en)"', tok) is not None
                    if not selfclose:
                        stack.append((name, inherited or own))
            out.append(tok)
            continue
        if stack and stack[-1][1]:
            out.append(tok)
            continue
        parts = re.split(r"(&[#\w]+;)", tok)
        res = []
        for p in parts:
            if p.startswith("&") and p.endswith(";"):
                res.append(p)
            else:
                res.append(LATIN_RUN.sub(lambda mm: f'<span dir="ltr" lang="de">{mm.group(0)}</span>', p))
        out.append("".join(res))
    return "".join(out)


def build_html():
    src = HERE / "booklet.html"
    try:
        page = src.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read {src}: {exc}")
    words = read_json("words.json")
    questions = read_json("questions.json")
    check_questions(questions)

    unknown = sorted({w["group"] for w in words} - set(GROUPS))
    if unknown:
        raise BuildError(f"unknown group(s) in words.json: {unknown}")
    order = list(GROUPS)
    ctx = {
        "pages": PAGES_FA,
        "groups": [(GROUP_SHORT[g], sum(1 for w in words if w["group"] == g), GROUPS[g][1]) for g in order
                   if any(w["group"] == g for w in words)],
        "levels": [sum(1 for w in words if int(w["level"]) == k) for k in range(1, 6)],
    }

    def svg_slot(m):
        name = m.group(1)
        if name not in svgs.SVGS:
            raise BuildError(f"unknown SVG slot {name!r}")
        return svgs.SVGS[name](ctx)

    page = page.replace("{{FONT_CSS}}", font_css())
    page = re.sub(r"\{\{SVG:([\w]+)\}\}", svg_slot, page)
    page = re.sub(r"\{\{ICON:(\w+)\}\}", lambda m: svgs.icon(m.group(1)), page)
    page = re.sub(r"\{\{VOCAB:([^}]+)\}\}", lambda m: render_vocab_group(words, m.group(1).split("|")[0], m.group(1).endswith("|n")), page)
    page = re.sub(r"\{\{Q:(\d+)\}\}", lambda m: render_quiz(questions, int(m.group(1)), int(m.group(1))), page)
    page = re.sub(r"\{\{A:(\d+)\}\}", lambda m: render_answers(questions, int(m.group(1)), int(m.group(1))), page)
    if "{{" in page:
        left = re.findall(r"\{\{[^}]*\}\}", page)
        raise BuildError(f"unfilled template slot(s): {left[:5]}")
    page = convert_tags(page)
    page = auto_wrap(page)
    OUT_HTML.write_text(page, encoding="utf-8")
    return page


FOOTER = ('<div style="width:100%;font-size:8px;color:#64748b;display:flex;justify-content:space-between;'
          'padding:0 12mm;font-family:Arial,sans-serif"><span>Deutsch A2 - Lektion 4 - Die Ferienwohnung</span>'
          '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')

OVERFLOW_JS = """() => {
  const bad = [];
  document.querySelectorAll('section.page').forEach(e => {
    const pr = e.getBoundingClientRect();
    if (e.scrollHeight - e.clientHeight > 1 || e.scrollWidth - e.clientWidth > 1)
      bad.push(e.dataset.name + ' (+' + (e.scrollHeight - e.clientHeight) + 'px high, +' + (e.scrollWidth - e.clientWidth) + 'px wide)');
    e.querySelectorAll('*').forEach(c => {
      if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') return;
      const r = c.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) return;
      if (r.right > pr.right + 1.5 || r.left < pr.left - 1.5 || r.bottom > pr.bottom + 1.5)
        bad.push(e.dataset.name + ': <' + c.tagName.toLowerCase() + '> sticks out: ' + (c.textContent || '').trim().slice(0, 40));
    });
  });
  document.querySelectorAll('td.c-de').forEach(e => {
    if (e.scrollWidth - e.clientWidth > 1) bad.push('headword cell too narrow: ' + e.textContent.trim());
  });
  return bad.slice(0, 30);
}"""


SLACK_JS = """() => [...document.querySelectorAll('section.page')].map(e => {
  const pr = e.getBoundingClientRect(); let last = 0;
  [...e.children].forEach(c => { last = Math.max(last, c.getBoundingClientRect().bottom); });
  const kids = [...e.children].reduce((a, c) => a + c.getBoundingClientRect().height, 0);
  return e.dataset.name + ' free=' + ((pr.bottom - last) * 0.2646).toFixed(1) + 'mm  content=' + (kids * 0.2646).toFixed(1) + 'mm';
})"""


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
                if os.environ.get("L04_DEBUG"):
                    for row in page.evaluate(SLACK_JS):
                        print("slack", row)
                    problems = [x for x in problems if "(+" in x] if os.environ.get("L04_DEBUG") == "1" else problems
                if problems and os.environ.get("L04_DEBUG") != "2":
                    raise BuildError("layout overflow: " + "; ".join(problems))
                OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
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
