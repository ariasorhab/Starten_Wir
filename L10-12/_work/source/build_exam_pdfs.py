#!/usr/bin/env python3
"""Build the exam question PDF and the solutions PDF from a JSON question list.

usage: python3 build_exam_pdfs.py QUESTIONS_JSON LESSONS_JSON OUT_FRAGEN_PDF OUT_LOESUNGEN_PDF
"""
import base64
import html
import json
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", "/opt/pw-browsers")
from playwright.sync_api import sync_playwright  # noqa: E402

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE.parent / "inputs" / "fonts"

UNICODE_RANGES = {
    "latin": ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
              "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
              "U+2212, U+2215, U+FEFF, U+FFFD"),
    "arabic": ("U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08E1, "
               "U+08E3-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, "
               "U+FE70-FEFC"),
}

# Colour by position in LESSONS_JSON: base, dark, tint
PALETTE = [
    {"base": "#2563EB", "dark": "#1E40AF", "tint": "#EFF6FF"},
    {"base": "#0D9488", "dark": "#0F766E", "tint": "#F0FDFA"},
    {"base": "#EA580C", "dark": "#C2410C", "tint": "#FFF7ED"},
]

BAND = "#1E3A8A"
LATIN_RUN = re.compile(
    r"[A-Za-zÄÖÜäöüß](?:[A-Za-zÄÖÜäöüß0-9 .,:;?!'/+=\-]*[A-Za-zÄÖÜäöüß0-9])?"
)
BLANK = "___"

CSS = """
@page { size: A4; margin: 0 0 14mm 0; @bottom-center { content: "Seite " counter(page) " / " counter(pages); font-family: sans-serif; font-size: 7.5pt; color: #64748B; vertical-align: middle; } }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Vazirmatn", sans-serif; color: #1E293B; font-size: 10pt;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
section { display: flow-root; }
.cover { break-after: page; height: 280mm; padding: 44mm 22mm 0;
         background: linear-gradient(135deg, #1E3A8A 0%, #7C3AED 100%); color: #fff; }
.cover h1 { font-size: 30pt; line-height: 1.22; margin: 0 0 6mm; font-weight: 700; max-width: 170mm; }
.cover .sub { font-size: 12pt; opacity: .92; margin: 0 0 12mm; }
.pills { display: flex; flex-direction: column; align-items: flex-start; gap: 3mm; }
.pill-l { display: inline-block; border-radius: 999px; padding: 2.2mm 4.5mm; font-weight: 700;
          color: #fff; font-size: 10pt; }
.inhalt { margin-top: 16mm; background: rgba(255,255,255,.14); border-radius: 4mm; padding: 5mm 6mm; }
.inhalt h3 { font-size: 9pt; margin: 0 0 3mm; letter-spacing: .02em; }
.inhalt .grid { display: grid; grid-auto-flow: column; gap: 1.2mm 12mm; font-size: 9pt; }
.exam { break-before: page; }
.band { padding: 13mm 14mm 6mm; background: %(band)s; color: #fff; }
.band h2 { font-size: 20pt; margin: 0 0 1.5mm; font-weight: 700; }
.band p { font-size: 8.5pt; margin: 0; opacity: .85; }
.content { padding: 8mm 14mm 0; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.lbl { display: inline-block; color: #fff; font-weight: 700; font-size: 8.5pt; border-radius: 999px;
       padding: 1mm 3.5mm; margin: 0 0 3mm; break-after: avoid; }
.lesson-group + .lesson-group { margin-top: 3mm; }
.card { break-inside: avoid; display: flex; gap: 3mm; align-items: flex-start; border-radius: 3mm;
        border-left: 1.2mm solid var(--c); background: var(--tint); padding: 3.5mm 4mm; margin: 0 0 3mm; }
.num { flex: 0 0 auto; width: 6.2mm; height: 6.2mm; border-radius: 50%; background: var(--c); color: #fff;
       font-weight: 700; font-size: 9pt; display: flex; align-items: center; justify-content: center; }
.body { flex: 1; min-width: 0; }
.qid { font-size: 6.5pt; color: #64748B; margin-bottom: 1mm; }
.instr { color: var(--c); font-weight: 700; font-size: 9.5pt; }
.prompt { font-size: 10.5pt; margin-top: 1mm; line-height: 1.5; }
.blank { background: #FDE68A; border-bottom: 1.4px solid #B45309; padding: 0 1mm; font-weight: 700; }
.wline { height: 8mm; border-bottom: 1px solid #94A3B8; margin-top: 2mm; }
.qprompt { font-size: 8.5pt; color: #64748B; margin-top: 1mm; line-height: 1.45; }
.ans { display: inline-block; margin-top: 2mm; background: #DCFCE7; color: #166534; font-weight: 700;
       border-radius: 999px; padding: 1mm 3mm; font-size: 9.5pt; }
.also { font-size: 8pt; color: #64748B; margin-top: 1.2mm; }
.row { display: flex; gap: 2mm; align-items: flex-start; margin-top: 2mm; font-size: 8.5pt; color: #334155;
       line-height: 1.45; }
.badge { flex: 0 0 auto; font-size: 6.5pt; font-weight: 700; border-radius: 1mm; padding: .4mm 1.4mm;
         color: #1E40AF; background: #DBEAFE; line-height: 1.5; }
.fa { direction: rtl; display: flex; gap: 2mm; align-items: flex-start; margin-top: 2mm;
      background: #FFFBEB; border: 1px solid #FCD34D; border-radius: 2mm; padding: 2mm 3mm;
      font-size: 9pt; line-height: 1.7; }
.fa .badge { color: #92400E; background: #FDE68A; }
.fa-t { flex: 1; text-align: right; }
.ltr { direction: ltr; unicode-bidi: isolate; display: inline; }
"""


def esc(text):
    return html.escape(str(text), quote=False)


def font_css():
    rules = []
    for weight in (400, 700):
        for subset in ("latin", "arabic"):
            path = FONT_DIR / f"vazirmatn-{subset}-{weight}-normal.woff2"
            encoded = base64.b64encode(path.read_bytes()).decode("ascii")
            rules.append(
                '@font-face{font-family:"Vazirmatn";font-style:normal;'
                f"font-weight:{weight};"
                f'src:url(data:font/woff2;base64,{encoded}) format("woff2");'
                f"unicode-range:{UNICODE_RANGES[subset]};}}"
            )
    return "\n".join(rules)


def render_prompt(raw):
    """Escape a German prompt and turn each ___ into a yellow-underlined blank."""
    parts = raw.split(BLANK)
    return f'<span class="blank">{BLANK}</span>'.join(esc(p) for p in parts)


def render_fa(raw):
    """Escape a Persian text; Latin (German) runs are isolated as LTR."""
    out, pos = [], 0
    for m in LATIN_RUN.finditer(raw):
        out.append(esc(raw[pos:m.start()]))
        out.append(f'<span class="ltr">{esc(m.group())}</span>')
        pos = m.end()
    out.append(esc(raw[pos:]))
    return "".join(out)


def question_card(q, num, colour, mode):
    style = f'--c:{colour["base"]};--tint:{colour["tint"]};'
    if mode == "frag":
        inner = (
            f'<div class="qid">{esc(q["id"])}</div>'
            f'<div class="instr">{esc(q["instruction_de"])}</div>'
            f'<div class="prompt">{render_prompt(q["prompt_de"])}</div>'
        )
        if q.get("type") == "write":
            lines = 2 if len(q.get("model_answer", "")) > 40 else 1
            inner += '<div class="wline"></div>' * lines
    else:
        model = q.get("model_answer", "")
        others = [a for a in q.get("answers", []) if a != model]
        inner = (
            f'<div class="qid">{esc(q["id"])}</div>'
            f'<div class="qprompt">{render_prompt(q["prompt_de"])}</div>'
            f'<div><span class="ans">Antwort: {esc(model)}</span></div>'
        )
        if others:
            inner += f'<div class="also">Auch richtig: {esc(" · ".join(others))}</div>'
        if q.get("explain_de"):
            inner += (
                f'<div class="row"><span class="badge">DE</span>'
                f'<span>{esc(q["explain_de"])}</span></div>'
            )
        if q.get("explain_fa"):
            inner += (
                f'<div class="fa"><span class="badge">FA</span>'
                f'<span class="fa-t">{render_fa(q["explain_fa"])}</span></div>'
            )
    return (
        f'<div class="card" style="{style}"><div class="num">{num}</div>'
        f'<div class="body">{inner}</div></div>'
    )


def cover_html(title, subtitle, lessons, exam_nums):
    pills = "".join(
        f'<div class="pill-l" style="background:{PALETTE[i % 3]["base"]}">{esc(L["title"])}</div>'
        for i, L in enumerate(lessons)
    )
    half = (len(exam_nums) + 1) // 2
    items = "".join(f"<div>Prüfung {n}</div>" for n in exam_nums)
    return (
        '<section class="cover">'
        f"<h1>{esc(title).replace(' · je ', '\u00a0· je\u00a0')}</h1>"
        f'<div class="sub">{esc(subtitle)}</div>'
        f'<div class="pills">{pills}</div>'
        '<div class="inhalt"><h3>INHALT</h3>'
        f'<div class="grid" style="grid-template-rows:repeat({half},auto)">{items}</div>'
        "</div></section>"
    )


def build_document(kind, lessons, groups, meta):
    lesson_pos = {L["lesson"]: i for i, L in enumerate(lessons)}
    total = meta["total"]
    n_exams = meta["n_exams"]
    if meta["uniform"]:
        per = f'je {meta["per"]} Fragen'
    else:
        per = f'{meta["per_min"]}–{meta["per_max"]} Fragen pro Prüfung'
    lesson_range = f'Lektion {meta["lo"]}–{meta["hi"]}' if meta["lo"] != meta["hi"] else f'Lektion {meta["lo"]}'
    if kind == "frag":
        title = f"Deutsch {lesson_range} · {n_exams} Prüfungen · {per}"
        subtitle = f"{total} Fragen in {n_exams} Prüfungen"
    else:
        title = f"Deutsch {lesson_range} · Lösungen und Erklärungen"
        subtitle = "Antworten und Erklärungen auf Deutsch und Persisch"

    parts = [cover_html(title, subtitle, lessons, list(groups.keys()))]
    for exam_no, questions in groups.items():
        lesson_order = []
        for q in questions:
            if q["lesson"] not in lesson_order:
                lesson_order.append(q["lesson"])
        lessons_txt = " · ".join(str(l) for l in lesson_order)
        parts.append(
            '<section class="exam">'
            f'<div class="band"><h2>Prüfung {exam_no}</h2>'
            f'<p>{len(questions)} Fragen · Lektion {lessons_txt}</p></div>'
            '<div class="content">'
        )
        for lesson in lesson_order:
            colour = PALETTE[lesson_pos[lesson] % 3]
            parts.append(
                '<div class="lesson-group">'
                f'<div class="lbl" style="background:{colour["base"]}">Lektion {lesson}</div>'
            )
            for num, q in enumerate(questions, start=1):
                if q["lesson"] == lesson:
                    parts.append(question_card(q, num, colour, kind))
            parts.append("</div>")
        parts.append("</div></section>")

    return (
        "<!DOCTYPE html><html lang=\"de\"><head><meta charset=\"utf-8\">"
        f"<title>{esc(title)}</title><style>{font_css()}\n"
        + CSS.replace("%(band)s", BAND) + "</style></head><body>"
        + "".join(parts)
        + "</body></html>"
    )


def render_pdf(page, html_doc, out_path):
    page.set_content(html_doc, wait_until="load")
    page.evaluate("document.fonts.ready.then(() => true)")
    page.pdf(
        path=str(out_path),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
    )


def main(argv):
    if len(argv) != 4:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    questions_path, lessons_path, out_frag, out_sol = argv
    questions = json.loads(Path(questions_path).read_text(encoding="utf-8"))
    lessons = json.loads(Path(lessons_path).read_text(encoding="utf-8"))

    lesson_pos = {L["lesson"]: i for i, L in enumerate(lessons)}
    for q in questions:
        if q["lesson"] not in lesson_pos:
            print(f"Lesson {q['lesson']} of {q['id']} has no entry in LESSONS_JSON", file=sys.stderr)
            return 2

    ordered = sorted(
        enumerate(questions),
        key=lambda t: (t[1]["exam"], lesson_pos[t[1]["lesson"]], t[0]),
    )
    groups = {}
    for _, q in ordered:
        groups.setdefault(q["exam"], []).append(q)

    counts = [len(v) for v in groups.values()]
    lesson_nums = sorted({q["lesson"] for q in questions})
    meta = {
        "total": len(questions),
        "n_exams": len(groups),
        "uniform": len(set(counts)) == 1,
        "per": counts[0] if counts else 0,
        "per_min": min(counts) if counts else 0,
        "per_max": max(counts) if counts else 0,
        "lo": lesson_nums[0] if lesson_nums else 0,
        "hi": lesson_nums[-1] if lesson_nums else 0,
    }

    from playwright.sync_api import sync_playwright  # noqa: F811
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        render_pdf(page, build_document("frag", lessons, groups, meta), out_frag)
        render_pdf(page, build_document("sol", lessons, groups, meta), out_sol)
        browser.close()
    print(f"wrote {out_frag} and {out_sol}: {len(questions)} questions, {len(groups)} exams")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
