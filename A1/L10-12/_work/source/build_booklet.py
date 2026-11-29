#!/usr/bin/env python3
"""Assemble the Persian/German grammar booklet (Lektion 10-12) from lesson fragments.

Usage:
    python3 build_booklet.py OUTPUT_PDF FRAGMENT1 [FRAGMENT2 ...]

Fragments are placed in the order given. The assembled HTML is written next to
OUTPUT_PDF with the same name and a .html suffix. Exit codes: 0 success,
1 rendering or build failure, 2 usage or fragment input error.

The cover is rendered as its own page (no footer, zero margins) and the body
is rendered with a footer; the two PDFs are joined with pypdf. Fonts are
embedded as base64 from inputs/fonts, and no network is used.
"""

import base64
import html
import io
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE.parent / "inputs" / "fonts"
PW_BROWSERS_FALLBACK = "/opt/pw-browsers"
LESSON_KEYS = ("l10", "l11", "l12")

# Contract rules from inputs/booklet_interface.md that a fragment must not break.
FORBIDDEN = (
    (re.compile(r"<\s*/?\s*(html|head|body|style|script|link|meta|iframe|img|object|embed|image|foreignObject)\b", re.I),
     "forbidden tag"),
    (re.compile(r"\bstyle\s*=", re.I), "style attribute"),
    (re.compile(r"\b(href|src)\s*=\s*[\"']?\s*(https?:)?//", re.I), "external link or resource"),
)
SECTION_RE = re.compile(r"<section\b[^>]*\bclass\s*=\s*[\"']([^\"']*)[\"'][^>]*>", re.I)
H2_RE = re.compile(r"<h2\b[^>]*>(.*?)</h2\s*>", re.I | re.S)
H3_RE = re.compile(r"<h3\b[^>]*>(.*?)</h3\s*>", re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")

UNICODE_RANGES = {
    "latin": ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
              "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
              "U+2212, U+2215, U+FEFF, U+FFFD"),
    "arabic": ("U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08E1, "
               "U+08E3-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, "
               "U+FE70-FEFC"),
}


class BuildError(Exception):
    """Raised for input or rendering problems that the user must fix."""


class Fragment:
    def __init__(self, path, key, title_html, topics, body):
        self.path = path
        self.key = key
        self.title_html = title_html
        self.topics = topics
        self.body = body


def strip_tags(fragment_html):
    return " ".join(html.unescape(TAG_RE.sub("", fragment_html)).split())


def read_fragment(path_text):
    path = Path(path_text).absolute()
    try:
        body = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise BuildError(f"cannot read fragment {path_text}: {exc}")

    for pattern, label in FORBIDDEN:
        match = pattern.search(body)
        if match:
            raise BuildError(f"{path_text}: {label} near {match.group(0)!r}")

    section = None
    for match in SECTION_RE.finditer(body):
        classes = match.group(1).split()
        if "lesson" in classes:
            section = classes
            break
    if section is None:
        raise BuildError(f"{path_text}: no <section class=\"lesson lN\"> found")
    keys = [k for k in section if k in LESSON_KEYS]
    if len(keys) != 1:
        raise BuildError(f"{path_text}: section needs exactly one of l10, l11, l12")

    h2 = H2_RE.search(body)
    if h2 is None:
        raise BuildError(f"{path_text}: no <h2> lesson title found")
    topics = [m.group(1).strip() for m in H3_RE.finditer(body)]
    return Fragment(path_text, keys[0], h2.group(1).strip(), topics, body.strip())


def font_face_css(weights):
    rules = []
    for weight in weights:
        for subset in ("arabic", "latin"):
            font_path = FONT_DIR / f"vazirmatn-{subset}-{weight}-normal.woff2"
            if not font_path.is_file():
                raise BuildError(f"missing font file {font_path}")
            encoded = base64.b64encode(font_path.read_bytes()).decode("ascii")
            rules.append(
                "@font-face{font-family:\"Vazirmatn\";font-style:normal;"
                f"font-weight:{weight};font-display:block;"
                f"src:url(data:font/woff2;base64,{encoded}) format(\"woff2\");"
                f"unicode-range:{UNICODE_RANGES[subset]};}}"
            )
    return "\n".join(rules)


def build_cover(fragments):
    pills = "\n".join(
        f'<div class="pill {f.key}">{f.title_html}</div>' for f in fragments
    )
    return (
        '<section class="cover">\n'
        '<div class="cover-orb o1"></div><div class="cover-orb o2"></div>\n'
        '<div class="cover-body">\n'
        '<h1 class="cover-title">خلاصه‌ی گرامر</h1>\n'
        '<div class="cover-sub de">Grammatik-Übersicht · Lektion 10–12</div>\n'
        f'<div class="pills">\n{pills}\n</div>\n'
        '<div class="cover-fa">ویژه‌ی زبان‌آموزان فارسی‌زبان · سطح A1</div>\n'
        "</div>\n</section>"
    )


def build_toc(fragments):
    lessons = []
    for f in fragments:
        items = "\n".join(f"<li>{t}</li>" for t in f.topics)
        lessons.append(
            f'<div class="toc-lesson {f.key}">\n'
            f'<div class="toc-head">{f.title_html}</div>\n'
            f'<ol class="toc-list">\n{items}\n</ol>\n</div>'
        )
    return (
        '<section class="toc">\n<div class="toc-title">فهرست مطالب</div>\n'
        + "\n".join(lessons)
        + "\n</section>"
    )


def build_document(fragments, font_css):
    lessons = "\n".join(f.body for f in fragments)
    return (
        "<!DOCTYPE html>\n"
        '<html dir="rtl" lang="fa">\n<head>\n<meta charset="utf-8">\n'
        "<title>خلاصه‌ی گرامر · Grammatik-Übersicht</title>\n"
        "<style>\n" + font_css + "\n" + CSS + "\n</style>\n</head>\n<body>\n"
        + build_cover(fragments) + "\n"
        '<div class="content">\n' + build_toc(fragments) + "\n" + lessons + "\n</div>\n"
        "</body>\n</html>\n"
    )


def build_footer(font_css_small):
    return (
        "<style>" + font_css_small + "</style>"
        '<div style="width:100%;box-sizing:border-box;padding:0 16mm;'
        "font-family:Vazirmatn,sans-serif;font-size:8pt;color:#64748B;direction:rtl;"
        'text-align:center;border-top:0.5pt solid #CBD5E1;padding-top:1.5mm;">'
        'صفحه <span class="pageNumber"></span> از <span class="totalPages"></span>'
        "</div>"
    )


def render_pdfs(document_html, footer_html):
    from playwright.sync_api import sync_playwright

    if "PLAYWRIGHT_BROWSERS_PATH" not in os.environ and os.path.isdir(PW_BROWSERS_FALLBACK):
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = PW_BROWSERS_FALLBACK

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            page = browser.new_page()
            page.set_content(document_html, wait_until="load")
            page.evaluate("document.fonts.ready.then(() => true)")

            page.evaluate("document.body.className = 'pass-cover'")
            cover = page.pdf(
                format="A4",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                display_header_footer=False,
                page_ranges="1",
            )

            page.evaluate("document.body.className = 'pass-content'")
            content = page.pdf(
                format="A4",
                print_background=True,
                # Horizontal spacing comes from .content padding: Chromium places
                # RTL pages incorrectly when left/right page margins are set.
                margin={"top": "16mm", "right": "0", "bottom": "18mm", "left": "0"},
                display_header_footer=True,
                header_template="<span></span>",
                footer_template=footer_html,
            )
        finally:
            browser.close()
    return cover, content


def merge_pdfs(cover_bytes, content_bytes):
    from pypdf import PdfReader, PdfWriter

    writer = PdfWriter()
    cover_reader = PdfReader(io.BytesIO(cover_bytes))
    if len(cover_reader.pages) != 1:
        raise BuildError(f"cover rendered {len(cover_reader.pages)} pages, expected 1")
    writer.append(cover_reader)
    writer.append(PdfReader(io.BytesIO(content_bytes)))
    buffer = io.BytesIO()
    writer.write(buffer)
    return buffer.getvalue(), len(writer.pages)


CSS = r"""
:root{--ink:#1F2937;--muted:#64748B}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:"Vazirmatn",sans-serif;font-size:10.5pt;line-height:1.85;color:var(--ink);
  -webkit-print-color-adjust:exact;print-color-adjust:exact;text-rendering:optimizeLegibility}
@page{size:A4}
.de,table.grammar{direction:ltr;unicode-bidi:isolate}
.fa{direction:rtl}
.l10,.l7{--c:#2563EB;--tint:#EFF6FF;--dark:#1E40AF;--line:#BFDBFE}
.l11,.l8{--c:#0D9488;--tint:#F0FDFA;--dark:#0F766E;--line:#99F6E4}
.l12,.l9{--c:#EA580C;--tint:#FFF7ED;--dark:#C2410C;--line:#FED7AA}

/* cover */
.cover{position:relative;width:210mm;height:297mm;overflow:hidden;color:#fff;
  background:linear-gradient(160deg,#1E3A8A 0%,#7C3AED 100%);
  display:flex;align-items:center;justify-content:center;text-align:center;padding:24mm 22mm}
.cover-orb{position:absolute;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 70%)}
.o1{width:170mm;height:170mm;top:-55mm;inset-inline-end:-60mm}
.o2{width:140mm;height:140mm;bottom:-50mm;inset-inline-start:-50mm}
.cover-body{position:relative;z-index:1;width:100%}
.cover-title{font-size:56pt;font-weight:700;line-height:1.6;margin:0 0 6mm;color:#fff;
  text-shadow:0 2mm 6mm rgba(0,0,0,.25)}
.cover-sub{font-size:19pt;font-weight:400;margin:0 0 16mm;opacity:.95}
.pills{display:flex;flex-direction:column;align-items:center;gap:5mm;margin-bottom:16mm}
.pill{min-width:112mm;max-width:150mm;padding:4mm 9mm;border-radius:999px;color:#fff;
  background:linear-gradient(120deg,var(--c),var(--dark));border:1px solid rgba(255,255,255,.5);
  box-shadow:0 2mm 6mm rgba(0,0,0,.25)}
.pill .de,.pill .fa{display:block}
.pill .de{font-size:14pt;font-weight:700}
.pill .fa{font-size:12pt;margin-top:1mm;opacity:.95}
.cover-fa{font-size:14pt;font-weight:400}

/* page body: horizontal inset (the page itself has no left/right margin) */
.content{padding:0 16mm}

/* table of contents */
.toc{break-before:page}
.toc-title{font-size:30pt;font-weight:700;color:#312E81;margin:0 0 9mm;padding-bottom:4mm;
  border-bottom:3px solid #7C3AED;line-height:1.6}
.toc-lesson{margin-bottom:9mm;break-inside:avoid}
.toc-head{color:#fff;font-size:15pt;font-weight:700;line-height:1.6;padding:3mm 5mm;
  border-radius:3mm;margin-bottom:3mm;background:linear-gradient(120deg,var(--c),var(--dark))}
.toc-head .de,.toc-head .fa{display:inline}
.toc-list{list-style:none;margin:0;padding:0}
.toc-list li{margin-bottom:1.5mm;padding:1.4mm 4mm;border-radius:2mm;background:var(--tint);
  border-inline-start:3px solid var(--c);color:var(--dark);font-size:11pt;break-inside:avoid}

/* lesson */
.lesson{break-before:page;padding-top:0}
/* full-width band: bleeds across the .content padding; negative top margin would split pages */
.lesson-title{margin:0 -16mm 9mm;padding:8mm 16mm 9mm;color:#fff;
  font-size:22pt;font-weight:700;line-height:1.55;text-align:start;break-after:avoid;
  background:linear-gradient(135deg,var(--c) 0%,var(--dark) 100%)}
.lesson-title .de{display:block;text-align:right}
.lesson-title .fa{display:block;font-size:16pt;font-weight:400;margin-top:2mm;opacity:.95}
.intro{font-size:12.5pt;line-height:2;color:#334155;background:var(--tint);
  border-inline-start:4px solid var(--c);border-radius:3mm;padding:4mm 5mm;margin:0 0 8mm}
.topic{margin:0 0 7mm}
.topic h3{font-size:14pt;font-weight:700;color:var(--dark);line-height:1.6;margin:0 0 3mm;
  padding:1mm 0 1mm 3mm;border-inline-start:5px solid var(--c);border-bottom:1.5px solid var(--line);
  break-after:avoid}
.topic h3 .fa{font-size:12pt;font-weight:400;color:#475569}
p{margin:0 0 2.5mm}
ul,ol{margin:1mm 0 3mm;padding-inline-start:6mm}
li{margin-bottom:1.2mm}
h4{font-size:13pt;font-weight:700;color:var(--dark);margin:0 0 2mm;break-after:avoid}
i{font-style:italic}
b{font-weight:700}

.rule{color:#fff;font-weight:700;font-size:12pt;text-align:center;padding:3mm 5mm;margin:3mm 0 4mm;
  border-radius:2.5mm;background:linear-gradient(90deg,var(--c),var(--dark));
  box-shadow:0 1mm 2mm rgba(15,23,42,.15);break-inside:avoid}

table.grammar{width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--line);
  border-radius:3mm;overflow:hidden;margin:3mm 0 5mm;font-size:10.5pt;break-inside:avoid}
table.grammar th{background:var(--c);color:#fff;font-weight:700;padding:2.2mm 3mm;text-align:left}
table.grammar td{padding:2mm 3mm;border-top:1px solid var(--line);background:#fff}
table.grammar tr:nth-child(even) td{background:var(--tint)}
b.hl{background:#FEF9C3;color:#991B1B;font-weight:700;padding:0 1mm;border-radius:1mm}

.example{background:#fff;border:1px solid var(--line);border-inline-start:4px solid var(--c);
  border-radius:3mm;padding:3mm 4mm;margin:3mm 0;box-shadow:0 .6mm 1.5mm rgba(15,23,42,.06);
  break-inside:avoid}
.example p{margin:0}
.example p.de{font-weight:700;font-size:11pt;color:#0F172A}
.example p.fa{font-size:10pt;color:#6B7280;margin-top:1mm}

.tip,.warn{border:1px solid;border-inline-start-width:4px;border-radius:3mm;padding:3mm 4mm;
  margin:3mm 0;break-inside:avoid}
.tip{background:#DCFCE7;border-color:#22C55E;color:#14532D}
.warn{background:#FEE2E2;border-color:#EF4444;color:#7F1D1D}
.tip>b:first-child,.warn>b:first-child{display:inline-block;font-size:9pt;color:#fff;
  padding:.4mm 2.2mm;border-radius:2mm;margin-inline-end:2mm}
.tip>b:first-child{background:#22C55E}
.warn>b:first-child{background:#EF4444}
s,s.de{text-decoration:line-through;text-decoration-color:#DC2626;text-decoration-thickness:1.2px;
  color:#B91C1C}
.warn span.de{color:#166534;font-weight:700}

.quiz{background:#fff;border:1.5px dashed var(--c);border-radius:4mm;padding:4mm 5mm;margin:7mm 0;
  break-inside:avoid}
.quiz h4{color:var(--dark)}
.quiz ol{margin:0;padding-inline-start:7mm}
.quiz li{margin-bottom:2mm;direction:ltr;text-align:left}
.ans{font-size:9pt;color:#6B7280;margin-inline-start:1mm}
.ans::before{content:"→ "}

.summary{background:var(--tint);border:1px solid var(--line);border-radius:4mm;padding:4mm 5mm;
  margin:6mm 0 0;break-inside:avoid}
.summary h4{color:var(--dark)}
.summary ul{list-style:none;margin:0;padding-inline-start:0}
.summary li{position:relative;padding-inline-start:8mm;margin-bottom:2mm}
.summary li::before{content:"✓";position:absolute;inset-inline-start:0;top:.4mm;width:5mm;height:5mm;
  border-radius:50%;background:var(--c);color:#fff;font-size:8pt;font-weight:700;line-height:5mm;
  text-align:center}

/* version 2: diagrams and charts (all LTR unless noted) */
.slots,.flow,.compare,.chart,.timeline,.compass{break-inside:avoid;margin:4mm 0}
.slots{display:flex;flex-wrap:wrap;gap:2.5mm;direction:ltr;align-items:stretch}
.slot{display:flex;flex-direction:column;justify-content:center;padding:2.2mm 3.5mm;border-radius:3mm;
  background:#E5E7EB;color:#374151;font-weight:700;font-size:11pt;line-height:1.3;text-align:center}
.slot i{display:block;font-style:normal;font-weight:400;font-size:7.5pt;opacity:.9;margin-bottom:1mm}
.slot.pos0{background:#E5E7EB;color:#374151}
.slot.pos1{background:#2563EB;color:#fff}
.slot.verb{background:#E11D48;color:#fff;box-shadow:0 .8mm 1.8mm rgba(225,29,72,.35)}
.slot.mid{background:#F3F4F6;color:#374151}
.slot.end{background:#fff;color:#E11D48;border:2px solid #E11D48}

.flow{display:flex;flex-wrap:wrap;align-items:center;gap:2.5mm;direction:ltr}
.flow .box{padding:2mm 3.5mm;border:2px solid var(--c);border-radius:3mm;background:#fff;
  color:var(--dark);font-weight:600;font-size:11pt}
.flow .op{font-size:20pt;font-weight:700;color:var(--c);line-height:1}
.flow .box.result{background:var(--c);border-color:var(--c);color:#fff;font-weight:700}

.compare{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.side{background:#fff;border:1px solid #E5E7EB;border-top:4px solid var(--side);border-radius:3mm;
  padding:3mm 4mm;box-shadow:0 .6mm 1.5mm rgba(15,23,42,.06)}
.side.a{--side:#0EA5E9}
.side.b{--side:#DB2777}
.side h4{margin:0 0 2mm;color:var(--side)}
.side p{margin:0}

.chart{direction:ltr;background:#fff;border:1px solid #E5E7EB;border-radius:3mm;padding:3mm 4mm}
.chart .row{display:grid;grid-template-columns:34mm 1fr 14mm;align-items:center;gap:3mm;margin:1.6mm 0}
.chart .label{text-align:left;font-size:10.5pt;color:#1F2937}
.chart .bar{display:block;position:relative;height:4.5mm;border-radius:3mm;background:#E5E7EB;overflow:hidden}
.chart .bar::before{content:"";position:absolute;inset:0 auto 0 0;border-radius:3mm;background:var(--c)}
.chart .val{text-align:right;font-weight:700;font-size:10pt;color:var(--dark)}
.bar.w10::before{width:10%}
.bar.w20::before{width:20%}
.bar.w30::before{width:30%}
.bar.w40::before{width:40%}
.bar.w50::before{width:50%}
.bar.w60::before{width:60%}
.bar.w70::before{width:70%}
.bar.w80::before{width:80%}
.bar.w90::before{width:90%}
.bar.w100::before{width:100%}

.timeline{position:relative;display:flex;direction:ltr;padding:0 2mm}
.timeline::before{content:"";position:absolute;left:6mm;right:6mm;top:12mm;height:1.6mm;border-radius:1mm;
  background:linear-gradient(90deg,#94A3B8,var(--c))}
.tpoint{position:relative;flex:1;padding:16mm 2mm 0;text-align:center;font-size:10.5pt;color:#334155;line-height:1.5}
.tpoint i{position:absolute;top:0;left:2mm;right:2mm;font-style:normal;font-weight:700;font-size:9.5pt;color:#475569}
.tpoint::after{content:"";position:absolute;top:10.3mm;left:50%;width:5mm;height:5mm;margin-inline-start:-2.5mm;
  border-radius:50%;background:#94A3B8;border:2px solid #fff;box-shadow:0 0 0 .3mm #94A3B8}
.tpoint.now::after{background:var(--c);box-shadow:0 0 0 .3mm var(--c)}
.tpoint.now{color:var(--dark);font-weight:600}

.compass{display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:auto auto auto;
  grid-template-areas:". n ." "w c e" ". s .";gap:2.5mm;direction:ltr;max-width:120mm;margin:4mm auto}
.compass .n{grid-area:n}
.compass .w{grid-area:w}
.compass .c{grid-area:c}
.compass .e{grid-area:e}
.compass .s{grid-area:s}
.compass .n,.compass .w,.compass .e,.compass .s{background:var(--tint);border:1.5px solid var(--line);
  border-radius:3mm;padding:2.5mm 2mm;text-align:center;color:var(--dark);font-weight:600;font-size:10.5pt}
.compass .n::before,.compass .w::before,.compass .e::before,.compass .s::before{display:block;
  font-size:15pt;line-height:1.1;color:var(--c);font-weight:700}
.compass .n::before{content:"↑"}
.compass .s::before{content:"↓"}
.compass .e::before{content:"→"}
.compass .w::before{content:"←"}
.compass .c{aspect-ratio:1/1;border-radius:50%;background:var(--c);color:#fff;font-weight:700;
  display:flex;align-items:center;justify-content:center;text-align:center;padding:3mm;font-size:10.5pt}

.case{display:inline-block;padding:0 2.2mm;border-radius:999px;font-size:9pt;font-weight:700;
  line-height:1.6;white-space:nowrap}
.case.nom{background:#E5E7EB;color:#374151}
.case.akk{background:#FFEDD5;color:#C2410C}
.case.dat{background:#EDE9FE;color:#6D28D9}

.fig{break-inside:avoid;margin:4mm 0;text-align:center}
.fig svg{max-width:100%;height:auto;direction:ltr}
svg text{unicode-bidi:plaintext}
.fig p.fa{font-size:9.5pt;color:#64748B;margin-top:1mm}
/* print passes: cover-only and content-only */
.pass-cover .content{display:none}
.pass-content .cover{display:none}
"""


def main(argv):
    if len(argv) < 3:
        print("usage: build_booklet.py OUTPUT_PDF FRAGMENT1 [FRAGMENT2 ...]", file=sys.stderr)
        return 2

    out_pdf = Path(argv[1]).absolute()
    try:
        fragments = [read_fragment(p) for p in argv[2:]]
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    try:
        document_html = build_document(fragments, font_face_css(("400", "700")))
        footer_html = build_footer(font_face_css(("400",)))
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        out_html = out_pdf.with_suffix(".html")
        out_html.write_text(document_html, encoding="utf-8")

        cover_bytes, content_bytes = render_pdfs(document_html, footer_html)
        pdf_bytes, page_count = merge_pdfs(cover_bytes, content_bytes)
        out_pdf.write_bytes(pdf_bytes)
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # rendering or I/O failure
        print(f"error: build failed: {exc}", file=sys.stderr)
        return 1

    print(f"built {out_pdf} ({page_count} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
