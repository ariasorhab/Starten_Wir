"""Build the printable draft of the Persian-first A2 Lektion 5 booklet."""

import base64
import html
import json
import re
from collections import Counter
from itertools import batched
from pathlib import Path

from atlas_packaging import PACKAGING_TOPICS
from atlas_topics import RECIPE_TOPICS, RESTAURANT_TOPICS, SHOPPING_TOPICS
from guide_art import GUIDE_ICONS
from guide_content import DAILY_EXPLANATIONS, GUIDE_BOARDS, GUIDE_PAGES
from visual_art import FRIDGE_ART, TABLE_ART


ROOT = Path(__file__).resolve().parent
FONT_DIR = ROOT.parents[2] / "L04" / "_work" / "inputs" / "fonts"
OUT = ROOT / "booklet.html"
DETAIL_OFFSET = len(GUIDE_PAGES)
ATLAS_INDEX_PAGE = 31 + DETAIL_OFFSET
DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
LATIN = re.compile(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9'-]*(?:[ /-][A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9'-]*)*")
ARABIC = "U+0600-08FF,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF"
LATIN_RANGE = "U+0000-024F,U+2000-206F,U+20AC,U+2190-2199,U+2212"


def esc(value):
    return html.escape(str(value), quote=True)


def fa(value):
    parts = []
    end = 0
    for match in LATIN.finditer(value):
        parts.append(esc(value[end:match.start()].translate(DIGITS)))
        parts.append(de(match.group()))
        end = match.end()
    parts.append(esc(value[end:].translate(DIGITS)))
    return "".join(parts)


def de(value, tag="bdi", css="de"):
    return f'<{tag} class="{css}" dir="ltr" lang="de">{esc(value)}</{tag}>'


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8-sig"))


def fonts():
    faces = []
    for subset, codepoints in (("arabic", ARABIC), ("latin", LATIN_RANGE)):
        for weight in (400, 700):
            font_path = FONT_DIR / f"vazirmatn-{subset}-{weight}-normal.woff2"
            data = base64.b64encode(font_path.read_bytes()).decode("ascii")
            faces.append(
                f'@font-face{{font-family:Vazirmatn;font-weight:{weight};font-style:normal;'
                f'src:url(data:font/woff2;base64,{data}) format("woff2");unicode-range:{codepoints};}}'
            )
    return "".join(faces)


def panel(title, body, css=""):
    return f'<div class="panel {css}"><h2>{fa(title)}</h2>{body}</div>'


def callout(title, body, css=""):
    return f'<aside class="callout {css}"><h2>{fa(title)}</h2><p>{fa(body)}</p></aside>'


def callout_example(title, body, german):
    return (
        f'<aside class="callout warm"><h2>{fa(title)}</h2><p>{fa(body)}</p>'
        f'{de(german, "p", "de callout-example")}</aside>'
    )


def lead(text):
    return f'<p class="lead">{fa(text)}</p>'


def grid(parts, columns="two", css=""):
    return f'<div class="grid {columns} {css}">{"".join(parts)}</div>'


def example(german, persian):
    return f'<div class="example">{de(german, "div")}<p class="fa">{fa(persian)}</p></div>'


def examples(items):
    return '<div class="example-grid">' + "".join(example(german, persian) for german, persian in items) + "</div>"


def steps(items):
    cards = []
    for index, (title, description, german) in enumerate(items, 1):
        sentence = de(german, "div") if german else ""
        cards.append(
            '<div class="step">'
            f'<h3 class="step-label"><span class="num">{fa(str(index))}</span>{fa(title)}</h3>'
            f'<p>{fa(description)}</p>{sentence}</div>'
        )
    columns = {2: "two", 3: "three", 4: "four"}[len(cards)]
    return grid(cards, columns, "steps")


def foot(number):
    return (
        '<footer class="foot"><span class="page-no">'
        f'{fa(str(number))}</span><span>{de("Starten wir! A2 · Lektion 5")}</span></footer>'
    )


def page(number, topic, title, subtitle, body, tone="leaf", layout=""):
    assert isinstance(body, str), f"Invalid content on page {number}"
    return (
        f'<article class="sheet tone-{tone} {layout}" id="page-{number}">'
        f'<header class="page-head"><div><div class="eyebrow">{fa(topic)}</div>'
        f'<h1>{fa(title)}</h1></div>{de(subtitle, "div", "de head-code")}</header>'
        f'{body}{foot(number)}</article>'
    )


HERO = """<svg class="hero-art" viewBox="0 0 640 256" role="img" aria-label="تصویر بشقاب غذا، بطری و سبد خرید" xmlns="http://www.w3.org/2000/svg">
<path d="M37 193C151 233 206 13 370 39S525 223 622 159" fill="none" stroke="#92bb87" stroke-width="2" stroke-dasharray="4 9"/>
<path d="M27 169q11-33 47-42q-10 34-47 42M64 184q15-24 44-23q-19 25-44 23M551 77q11-30 47-35q-12 33-47 35M567 87q24-18 51-5q-26 16-51 5" fill="#a8cc79"/>
<path d="M130 94l22 18m-12-27l14 12M480 200l17 11m-4-23l10 6" stroke="#e9b850" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(314 132)">
<circle r="111" fill="#143624" opacity=".58" transform="translate(7 8)"/>
<circle r="108" fill="#fff5ce"/>
<circle r="91" fill="#e1e9b5" stroke="#3b7653" stroke-width="2"/>
<circle r="72" fill="#faf7e6" stroke="#87a970" stroke-width="2" stroke-dasharray="2 6"/>
<path d="M-58 18q-12-39 16-55q27 3 19 29q25-20 41 2q-15 28-45 26q6 24-19 32q-14-14-12-34" fill="#6ba157"/>
<path d="M2-48q30-17 42 13q20-6 28 16q-16 17-44 6q14 18-3 31q-24-11-25-38q-15-9 2-28" fill="#9abb67"/>
<path d="M-23-14q31 23 64 0M-25-2q35 25 68 0M-23 13q30 19 61 2" fill="none" stroke="#dea94f" stroke-width="7" stroke-linecap="round"/>
<g fill="#e46751" stroke="#ad4539" stroke-width="1.5">
<circle cx="-24" cy="-39" r="13"/><circle cx="53" cy="12" r="12"/><circle cx="14" cy="40" r="13"/>
</g>
<g fill="#f3a481"><circle cx="-24" cy="-39" r="6"/><circle cx="53" cy="12" r="5"/><circle cx="14" cy="40" r="6"/></g>
<path d="M-42 38q29-13 47 16q-28 15-47-16M25-46q14-18 34-5q-12 19-34 5" fill="#51946c"/>
</g>
<g transform="translate(86 89) rotate(-13)">
<path d="M4 23h86l-13 72H16Z" fill="#f5cf77" stroke="#ae7d41" stroke-width="3"/>
<path d="M23 27q1-34 23-34t24 34" fill="none" stroke="#fff1ba" stroke-width="6" stroke-linecap="round"/>
<path d="M15 43h65m-62 14h59m-56 14h54m-51 14h49" stroke="#c89a55" stroke-width="2"/>
<path d="M20 21q-12-18 4-23q21-2 23 18" fill="#ed745d"/>
<path d="M53 21q0-24 23-21q-2 18-23 21" fill="#a2c864"/>
</g>
<g transform="translate(497 102) rotate(12)">
<path d="M17 0h19v23q0 12 16 24v45q0 10-10 10H11Q1 102 1 92V47q16-10 16-24Z" fill="#a5d6db" stroke="#e9f4d0" stroke-width="3"/>
<rect x="14" y="-7" width="25" height="13" rx="4" fill="#efb855"/>
<path d="M2 57h50v25H2Z" fill="#fff0b8"/>
<path d="M16 70q11-11 21 0q-10 10-21 0" fill="#5c9c89"/>
</g>
<path d="M602 117q11 13 6 29m-19-20q7 9 6 19M74 210q12-8 26-3" fill="none" stroke="#ecb45b" stroke-width="3" stroke-linecap="round"/>
</svg>"""


def cover():
    topics = [
        ("آموزش تصویری", "از دیدن تا جمله‌گفتن", 2, 1 + DETAIL_OFFSET, "walk"),
        ("گرامر با مثال", "فعل، فاعل و ضمیر", 2 + DETAIL_OFFSET, 8 + DETAIL_OFFSET, "grammar"),
        ("موقعیت‌های روزمره", "خرید، رستوران و دستور غذا", 9 + DETAIL_OFFSET, 21 + DETAIL_OFFSET, "daily"),
        ("واژه‌های سه‌زبانه", "۷۶ واژه با مثال و تصویر", 22 + DETAIL_OFFSET, 25 + DETAIL_OFFSET, "words"),
        ("تمرین و مرور", "۲۰ سؤال با پاسخ تشریحی", 26 + DETAIL_OFFSET, 30 + DETAIL_OFFSET, "quiz"),
        ("مبحث‌ها در سه تصویر", "فهرست پیونددار ۶۰ مبحث", ATLAS_INDEX_PAGE, 51 + DETAIL_OFFSET, "atlas"),
    ]
    cards = "".join(
        f'<a class="map-card map-{placement}" href="#page-{first}"><strong>{fa(title)}</strong>'
        f'<small>{fa(desc)}</small><b>{fa(f"صفحهٔ {first} تا {last}")}</b></a>'
        for title, desc, first, last, placement in topics
    )
    connectors = (
        '<svg class="cover-links" viewBox="0 0 300 180" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M150 90 40 22m110 68 110-68m-110 68H39m111 0h111m-111 0-110 68m110-68 110 68" '
        'fill="none" stroke="#90aa94" stroke-width="2.1" stroke-dasharray="3 3"/>'
        '<circle cx="150" cy="90" r="32" fill="#e2eece"/></svg>'
    )
    map_art = (
        f'<div class="cover-map">{connectors}{cards}'
        '<div class="map-core"><span>درس ۵</span><bdi lang="de" dir="ltr">Guten Appetit!</bdi></div></div>'
    )
    return (
        '<article class="sheet cover cover-visual" id="page-1"><div class="hero">'
        f'<div class="kicker">{de("Starten wir! A2 · Lektion 5")}</div>'
        '<h1 lang="de">Guten Appetit!</h1>'
        '<p class="fa-title">نوش جان!</p>'
        '<p class="intro">تصویر را ببین، جمله را بساز و با توضیح فارسی دلیل هر انتخاب را بفهم.</p>'
        f'{HERO}</div>'
        + panel("نقشهٔ درس · روی هر شاخه بزن", map_art, "topic-map")
        + panel("هر تصویر را در سه قدم بخوان", steps([
            ("ببین", "اول شکل و موقعیت را بشناس.", ""),
            ("بگو", "از روی قطعه‌ها یک جمله بساز.", ""),
            ("چک کن", "جمله‌ات را با پاسخ فارسی مقایسه کن.", ""),
        ]))
        + foot(1) + "</article>"
    )


def syntax(title, tokens):
    parts = []
    for german, persian, kind in tokens:
        parts.append(
            f'<div class="token {kind}">{de(german, "strong")}'
            f'<small dir="rtl">{fa(persian)}</small></div>'
        )
    return f'<div class="diagram-title">{fa(title)}</div><div class="syntax">{"".join(parts)}</div>'


def form_table(index, show_syntax=True):
    if index < 2:
        rows = [
            ("ich", "hätte", "könnte"), ("du", "hättest", "könntest"),
            ("er / sie / es", "hätte", "könnte"), ("wir", "hätten", "könnten"),
            ("ihr", "hättet", "könntet"), ("sie / Sie", "hätten", "könnten"),
        ]
        if index == 0:
            line = syntax("نقشهٔ یک سفارش", [
                ("Ich", "چه کسی؟", ""), ("hätte", "فعل صرف‌شده", "hot"),
                ("gern", "با میل", ""), ("eine Suppe.", "چه چیزی؟", "end"),
            ])
        else:
            line = syntax("نقشهٔ یک سؤال بله یا خیر", [
                ("Könnten", "فعل صرف‌شده", "hot"), ("Sie", "چه کسی؟", ""),
                ("mir die Karte", "برای من، منو", ""), ("bringen?", "فعل اصلی در پایان", "end"),
            ])
        heading = "<tr>" + "".join(f"<th>{person}</th>" for person, *_ in rows) + "</tr>"
        content = "<tr>" + "".join(f'<td class="keycell">{row[index + 1]}</td>' for row in rows) + "</tr>"
        return f'{line}<table class="forms" lang="de">{heading}{content}</table>'

    heading = "<tr><th>Bezug</th><th>Nominativ</th><th>Akkusativ</th></tr>"
    rows = [
        ("der Becher", "einer", "einen", "der"),
        ("die Flasche", "eine", "eine", "die"),
        ("das Glas", "eins", "eins", "das"),
        ("die Teller (Plural)", "welche", "welche", "die"),
    ]
    content = "".join(
        f'<tr><td class="{gender}">{noun}</td><td class="{"keycell" if index == 2 else ""}">{nom}</td>'
        f'<td class="{"keycell" if index == 3 else ""}">{akk}</td></tr>'
        for noun, nom, akk, gender in rows
    )
    states = (
        [("Ein Becher", "اسم هنوز در جمله است", "end"), ("steht hier.", "فعل جمله", ""), ("Einer steht hier.", "ضمیر جای اسم و آرتیکل است", "hot")]
        if index == 2
        else [("Ich", "فاعل", ""), ("brauche", "فعل", ""), ("einen Becher.", "مفعول با اسم", "end"), ("… einen.", "مفعول بدون اسم", "hot")]
    )
    diagram = syntax("اسم را می‌دانیم، پس می‌توانیم ضمیر بگذاریم", states) if show_syntax else ""
    return diagram + f'<table class="forms" lang="de">{heading}{content}</table>'


def grammar_page(index, data):
    colors = ("rose", "blue", "plum", "gold")
    notes = grid(
        [f'<div class="step"><h3 class="step-label">{fa(x["title"])}</h3><p>{fa(x["fa"])}</p></div>' for x in data["notes"]],
        "three",
    )
    trap = data["trap"]
    contrast = (
        '<div class="grid two">'
        f'<del class="de" lang="de" dir="ltr">{esc(trap["wrong"])}</del>'
        f'<ins class="de" lang="de" dir="ltr">{esc(trap["correct"])}</ins></div>'
        f'<p>{fa(trap["fa"])}</p>'
    )
    body = (
        lead(data["lead"])
        + panel("فرمول و جدول", form_table(index), "tint")
        + notes
        + '<section><h2 class="section-title">مثال‌های کاربردی</h2>'
        + examples([(x["de"], x["fa"]) for x in data["examples"]])
        + "</section>"
        + panel("اشتباه رایج", contrast, "mistake")
    )
    return page(index + 2 + DETAIL_OFFSET, "گرامر", data["title"], data["subtitle"], body, colors[index], "grammar-sheet")


ICONS = {
    "bottle": '<path d="M21 5h14v9c0 3 2 6 6 9v20c0 4-3 6-7 6H22c-4 0-7-2-7-6V23c4-3 6-6 6-9z"/><path d="M16 28h24v10H16z" fill="#f9d376"/><path d="M21 9h14"/>',
    "bag": '<path d="M15 16h26l4 32H11z"/><path d="M21 20v-6a7 7 0 0 1 14 0v6" fill="none"/><path d="M19 30h18m-16 6h14" fill="none"/>',
    "can": '<path d="M14 13h28v30c0 7-28 7-28 0z"/><ellipse cx="28" cy="13" rx="14" ry="5" fill="#fff4d5"/><path d="M15 24h26v12H15z" fill="#f9d376"/><path d="M23 13h10"/>',
    "jar": '<path d="M14 17h28v25c0 5-4 7-9 7H23c-5 0-9-2-9-7z"/><rect x="13" y="12" width="30" height="7" rx="2" fill="#f9d376"/><path d="M18 27h20v13H18z" fill="#fff4d5"/>',
    "paper": '<path d="M14 7h19l10 10v32H14z"/><path d="M33 7v11h10M20 25h17M20 32h17M20 39h13" fill="none"/>',
    "apple": '<path d="M28 20c-4-8-14-7-18 1-4 9 3 25 12 27 3 0 5-2 6-2s3 2 6 2c9-2 16-18 12-27-4-8-14-9-18-1z" fill="#eea581"/><path d="M28 19q-4-10 0-14m2 8q6-9 13-7-2 8-13 7" fill="#a8cc79"/>',
    "scale": '<path d="M14 21h28l6 27H8z"/><path d="M13 18h30v5H13z" fill="#f9d376"/><circle cx="28" cy="35" r="7" fill="#fff4d5"/><path d="m28 35 3-4" fill="none"/>',
    "slice": '<path d="M8 36 42 19l7 19-34 10z" fill="#f9d376"/><path d="m8 36 5-10 29-7M15 48l-2-22v-6l29-10 7 13v15" fill="none"/><circle cx="35" cy="32" r="2" fill="#fff4d5"/>',
    "cake": '<path d="M9 29 44 14l4 15v16H9z" fill="#eab379"/><path d="M9 36h39v5H9z" fill="#fff3cd"/><path d="M9 29 44 14l4 15H9z" fill="#f6dac7"/><circle cx="33" cy="14" r="4" fill="#df755d"/><path d="M33 10l2-4" fill="none"/>',
    "packet": '<path d="m13 8 6 3 6-3 6 3 6-3 6 3 3 36-8-3-7 3-7-3-6 3-7-3z" fill="#f8e6ab"/><rect x="17" y="19" width="23" height="16" rx="3" fill="#fff5ce"/><path d="M23 27h11" fill="none"/>',
    "tomato": '<path d="M29 19c-10-8-22 0-22 12 0 11 8 18 21 18 14 0 21-7 21-18 0-12-11-18-20-12Z" fill="#ea9679"/><path d="m29 19-8-6 7 1 4-6 1 7 8-2-7 7-5-1z" fill="#9abb67"/><path d="M14 30q2-5 5-6" fill="none"/>',
    "cucumber": '<path d="M9 34 31 13q9-8 17-1t-2 17L24 48q-7 6-14-1t-1-13Z" fill="#a5cb85"/><path d="m21 33 4-4m3-3 4-3m4-4 3-3" stroke="#679767"/><ellipse cx="16" cy="42" rx="8" ry="7" transform="rotate(45 16 42)" fill="#e6edb8"/>',
    "spoon": '<ellipse cx="21" cy="16" rx="10" ry="12" transform="rotate(-32 21 16)" fill="#f6d280"/><path d="m27 25 14 21q4 5 7 2t-1-7L32 22" fill="#e1ead5"/><path d="m16 13 3-3" stroke="#fff4d5"/>',
    "pear": '<path d="M27 10c6 0 8 5 9 10 1 4 11 8 11 17 0 9-7 13-18 13-13 0-20-4-20-13 0-8 9-14 11-18 1-4 3-9 7-9Z" fill="#c7dc83"/><path d="M29 10q-1-5 5-7m0 7q8-10 15-3q-9 8-15 3" fill="#8bb17c"/><path d="M18 37q1-5 4-7" fill="none" stroke="#f0f3cb"/>',
    "steak": '<path d="M13 18q-8 6-7 18 2 11 16 11 5 0 8-5 7-4 16-6 10-7 3-17-7-8-16-5-10-3-20 4Z" fill="#e3a18a" stroke="#98614f"/><path d="M18 24q-6 5-4 12 3 6 11 4m3-15q9-8 16-4m-1 6-10 5" fill="none" stroke="#fff0d6"/>',
    "receipt": '<path d="M15 5h26v45l-6-4-7 4-6-4-7 4Z" fill="#fff4d6"/><path d="M21 15h13m-13 6h13m-13 6h8m-8 9h12m-12 5h6" fill="none"/>',
    "table": '<path d="M10 19h36v8H10z" fill="#e6c688"/><path d="M15 27v18m26-18v18M15 37h26" fill="none" stroke-width="3"/><path d="M20 17h16" fill="none" stroke="#a9bf75"/>',
    "tip": '<circle cx="23" cy="28" r="13" fill="#f7db87"/><circle cx="34" cy="34" r="13" fill="#e8b864"/><path d="M30 33h8m-8 4h7m3-7q-6-5-9 1-3 6 3 9 4 1 6-1" fill="none" stroke="#846629"/>',
}


def icon(name):
    shapes = ICONS.get(name) or GUIDE_ICONS[name]
    return (
        '<svg class="icon" viewBox="0 0 56 56" aria-hidden="true" '
        'xmlns="http://www.w3.org/2000/svg"><g fill="#c8e1c4" stroke="#42694e" '
        f'stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">{shapes}</g></svg>'
    )


def guide_picture(symbol):
    symbols = (symbol,) if isinstance(symbol, str) else symbol
    images = "".join(icon(name) for name in symbols)
    return f'<div class="guide-picture picture-count-{len(symbols)}" aria-hidden="true">{images}</div>'


def guide_scene_cards(items, flow=False):
    cards = []
    for symbol, label, german, persian in items:
        cards.append(
            f'<figure class="guide-scene-card">{guide_picture(symbol)}'
            f'<strong class="guide-scene-label">{fa(label)}</strong>{de(german, "div", "de guide-de")}'
            f'<figcaption>{fa(persian)}</figcaption></figure>'
        )
    flow_class = " scene-flow" if flow else ""
    return f'<div class="guide-scenes scene-cols-{len(items)}{flow_class}">{"".join(cards)}</div>'


def guide_formula(items):
    parts = []
    for german, persian, role in items:
        parts.append(
            f'<div class="guide-piece"><div class="guide-word role-{role}">{de(german)}</div>'
            f'<small dir="rtl">{fa(persian)}</small></div>'
        )
    arrow = '<span class="guide-arrow" aria-hidden="true">→</span>'
    return '<div class="guide-formula">' + arrow.join(parts) + "</div>"


def guide_quiz(items):
    prompt, german, reason = items
    return (
        '<div class="guide-check">'
        f'<div><strong>اول خودت بگو</strong><p>{fa(prompt)}</p></div>'
        f'<div>{de(german, "div", "de guide-de")}<p>{fa(reason)}</p></div></div>'
    )


def guide_fa(value):
    return "".join(
        de(part) if index % 2 else fa(part)
        for index, part in enumerate(re.split(r"⟦([^⟧]+)⟧", value))
    )


def guide_board(board):
    kind, title, *data = board
    if kind == "exchange":
        stem, options = data
        endpoints = "".join(
            '<div class="guide-branch-card">'
            f'{icon(symbol)}<div>{de(german, "div", "de guide-de")}<small>{fa(persian)}</small></div></div>'
            for symbol, german, persian in options
        )
        body = (
            f'<div class="guide-branch-stem">{de(stem)}</div>'
            '<svg class="guide-branch-lines" viewBox="0 0 170 18" aria-hidden="true">'
            '<path d="M85 1v6m-43 9V7h86v9m-89-3 3 3 3-3m80 0 3 3 3-3" '
            'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
            f'<div class="guide-branch-targets">{endpoints}</div>'
        )
    elif kind == "swap":
        before, after, ((source, target),) = data
        lanes = []
        for label, words in ((before, source), (after, target)):
            pieces = "".join(de(word, "span", "de guide-swap-piece") for word in words)
            lanes.append(f'<div class="guide-swap-lane"><strong>{fa(label)}</strong><div>{pieces}</div></div>')
        body = '<div class="guide-swap">' + '<span class="guide-down" aria-hidden="true">↓</span>'.join(lanes) + "</div>"
    elif kind == "count":
        symbol, have, total, have_text, need_text = data
        cells = "".join(
            f'<span class="guide-unit {"unit-have" if position < have else "unit-need"}">{icon(symbol)}</span>'
            for position in range(total)
        )
        body = (
            f'<div class="guide-units" role="img" aria-label="{esc(have_text + "، " + need_text)}">{cells}</div>'
            f'<div class="guide-unit-key"><span>{fa(have_text)}</span><span>{fa(need_text)}</span></div>'
        )
    elif kind == "money":
        body = stacked_bar(data[0])
    else:
        raise ValueError(f"Unknown guide board {kind}")
    return (
        f'<figure class="guide-board guide-board-{kind}">'
        f'<figcaption>{fa(title)}</figcaption>{body}</figure>'
    )


def walkthrough_page(number, data, board):
    body = (
        panel(data["scene_title"], guide_scene_cards(data["scene"], data.get("flow", False)))
        + '<div class="guide-rule"><b>به زبان ساده</b><p>' + guide_fa(data["rule"]) + '</p></div>'
        + panel(data["build_title"], guide_formula(data["build"]), "tint")
        + '<div class="guide-rule guide-rule-soft"><b>چرا این‌طوری است؟</b><p>' + guide_fa(data["move"]) + '</p></div>'
        + panel(data["compare_title"], guide_scene_cards(data["compare"]), "guide-small-scenes")
        + guide_board(board)
        + guide_quiz(data["quiz"])
    )
    return page(number, "آموزش تصویری قدم‌به‌قدم", data["title"], data["subtitle"], body, data["tone"], "walkthrough")


def visual_cards(items, columns="four"):
    return grid([
        f'<figure class="visual-card">{icon(symbol)}{de(german, "div")}<small>{fa(persian)}</small></figure>'
        for symbol, german, persian in items
    ], columns)


def packaging(number):
    pairs = visual_cards([
        ("bottle", "eine Flasche Saft", "یک بطری آب‌میوه"),
        ("bag", "eine Tüte Nudeln", "یک بسته ماکارونی"),
        ("can", "eine Dose Mais", "یک قوطی ذرت"),
        ("jar", "ein Glas Honig", "یک شیشه عسل"),
        ("packet", "ein Päckchen Salz", "یک بستهٔ کوچک نمک"),
        ("cake", "ein Stück Kuchen", "یک تکه کیک"),
        ("scale", "ein Kilo Birnen", "یک کیلو گلابی"),
        ("bottle", "ein Liter Milch", "یک لیتر شیر"),
    ])
    body = (
        lead("در فهرست خرید معمولاً اول مقدار یا ظرف می‌آید، بعد نام خوراکی. اسم ظرف به شما می‌گوید آرتیکل کدام است. در جملهٔ کامل، حالت دستوری هم مهم است.")
        + panel("بسته و مادهٔ غذایی را با هم یاد بگیرید", pairs)
        + panel(
            "سه قطعه را کنار هم بگذارید",
            syntax("مقدار + ظرف + خوراکی", [
                ("zwei", "چند تا؟", ""), ("Dosen", "چه ظرفی؟", "hot"), ("Bohnen", "چه خوراکی؟", "end"),
            ])
            + '<p>مثل فارسی می‌گوییم «دو قوطی لوبیا». در این الگوی خرید، بین ظرف و خوراکی معمولاً حرف اضافه‌ای نمی‌آید.</p>',
            "tint",
        )
        + examples([
            ("Ich brauche eine Flasche Apfelsaft.", "به یک بطری آب سیب نیاز دارم."),
            ("Wir kaufen zwei Gläser Marmelade.", "دو شیشه مربا می‌خریم."),
            ("Bitte 500 Gramm Tomaten.", "لطفاً پانصد گرم گوجه‌فرنگی."),
            ("Ich hätte gern ein Stück Käse.", "لطفاً یک تکه پنیر می‌خواهم."),
        ])
        + callout("یک نکتهٔ کوچک", "در مقدارهای رایج می‌گوییم zwei Kilo و zwei Liter. ولی اسم ظرف را جمع می‌بندیم: zwei Flaschen، drei Dosen.", "warm")
    )
    return page(number, "خرید و بسته‌بندی", "از قفسه تا فهرست خرید", "Verpackungen und Mengen", body, "leaf")


def waste(number):
    body = (
        lead("در بخش اول درس دربارهٔ بسته‌بندی و زباله حرف می‌زنیم. برای توضیح انتخاب‌تان یک دلیل کوتاه اضافه کنید.")
        + panel(
            "چه چیزی با چه گروهی جور است؟",
            visual_cards([
                ("apple", "Biomüll", "پوست میوه و سبزی"),
                ("paper", "Papier", "کاغذ تمیز"),
                ("can", "Verpackungen", "مثلاً قوطی خالی"),
                ("jar", "Altglas", "مثلاً شیشهٔ مربای خالی"),
            ])
            + '<p class="light">این‌ها نمونه‌های زبانی‌اند. برای سطل‌ها و ظرف‌های دارای ودیعه، راهنمای محلی را ببینید.</p>',
        )
        + panel("از جنس بسته تا کار بعدی", steps([
            ("اسم را بگویید", "این چیست؟", "Das ist ein leeres Glas."),
            ("گروه را پیدا کنید", "این شیشه در کدام دسته است؟", "Das gehört zum Altglas."),
            ("دلیلتان را بگویید", "چرا بستهٔ کمتری می‌خرید؟", "So haben wir weniger Müll."),
        ]), "tint")
        + panel("یک نظر کوتاه بسازید", examples([
            ("Ich finde den Laden gut, weil er wenig Verpackung braucht.", "به نظرم این فروشگاه خوب است، چون بسته‌بندی کمی لازم دارد."),
            ("Ich bringe meine Tasche mit. So brauche ich keine Plastiktüte.", "ساک خودم را می‌آورم. این‌طوری به کیسهٔ پلاستیکی نیاز ندارم."),
            ("Wir sortieren Papier und Glas.", "کاغذ و شیشه را جدا می‌کنیم."),
            ("Ich kaufe die Birnen ohne Verpackung.", "گلابی‌ها را بدون بسته‌بندی می‌خرم."),
        ]))
        + callout("شما بگویید", "یک چیز در آشپزخانه پیدا کنید. جمله را با Das ist … شروع کنید و سپس توضیح دهید چه کارش می‌کنید.")
    )
    return page(number, "خرید و بسته‌بندی", "بسته‌بندی کمتر، زبالهٔ کمتر", "Müll sortieren · seine Meinung sagen", body, "leaf")


def shopping(number):
    body = (
        lead("برای جشن یک فهرست دونفره درست کنید. اول بگویید چه دارید، بعد دربارهٔ چیزهایی که کم است یا باید بخرید تصمیم بگیرید.")
        + panel("آماده‌کردن جشن در سه قدم", steps([
            ("موجودی", "چه چیزی در یخچال داریم؟", "Wir haben noch Saft."),
            ("کمبود", "چه چیزی کم داریم؟", "Wir haben zu wenig Brot."),
            ("خرید", "چه کسی چه چیزی می‌خرد؟", "Ich kaufe zwei Tüten Chips."),
        ]), "tint")
        + grid([
            panel("فهرست خرید نمونه",
                  '<p class="de" dir="ltr" lang="de">2 Flaschen Apfelsaft<br>1 Kilo Birnen<br>1 Packung Brot<br>2 Tüten Chips</p>'
                  '<p class="light">عدد + ظرف یا واحد + خوراکی</p>'),
            panel("جملهٔ آماده برای مهمانی", examples([
                ("Wir brauchen noch Brot.", "هنوز نان لازم داریم."),
                ("Ich bringe eine Torte mit.", "من یک کیک می‌آورم."),
            ])),
        ])
        + panel(
            "خط فراوانی، از هرگز تا همیشه",
            '<div class="scale">'
            + "".join(f'<div>{de(g, "div")}<small dir="rtl">{fa(p)}</small></div>' for g, p in [
                ("nie", "هرگز"), ("manchmal", "گاهی"), ("oft", "اغلب"), ("immer", "همیشه"),
            ]) + "</div>"
            + '<p class="light">وقتی به‌طور کلی دربارهٔ خوراکی حرف می‌زنیم، گاهی آرتیکل نمی‌آید. مثال‌ها را مقایسه کنید.</p>',
        )
        + examples([
            ("Ich habe oft Käse im Kühlschrank.", "اغلب در یخچال پنیر دارم."),
            ("Heute habe ich ein Stück Käse.", "امروز یک تکه پنیر دارم."),
            ("Mein Geburtstag ist am achten Mai.", "تولدم هشتم ماه مه است."),
            ("Früher habe ich mit Freunden gefeiert.", "قبلاً با دوستانم جشن می‌گرفتم."),
        ])
        + callout("ریزه‌کاری امتحانی", "genug یعنی به اندازهٔ لازم. zu wenig یعنی کمتر از نیاز و zu viel یعنی بیشتر از نیاز.", "warm")
    )
    return page(number, "جشن و خرید", "برای جشن چه بخریم؟", "Kindergeburtstag · Einkaufsliste", body, "gold")


def restaurant_menu(number):
    dishes = [
        ("Tomatensuppe", "سوپ گوجه‌فرنگی", "5,50 €"),
        ("Kartoffelsalat", "سالاد سیب‌زمینی", "6,80 €"),
        ("Gemüse mit Reis", "سبزیجات با برنج", "11,90 €"),
        ("Apfelkuchen", "کیک سیب", "4,20 €"),
        ("Mineralwasser", "آب معدنی", "2,80 €"),
    ]
    menu = '<div class="menu"><h2 class="de" dir="ltr" lang="de">Speisekarte</h2>'
    for german, persian, cost in dishes:
        menu += f'<div class="dish"><div>{de(german, "div")}<small dir="rtl">{fa(persian)}</small></div>{de(cost)}</div>'
    menu += "</div>"
    body = (
        lead("برای دعوت، زمان و مکان را بگویید. در رستوران اول منو را بخواهید، بعد غذای خود را سفارش دهید.")
        + panel("دعوت تا سفارش", steps([
            ("دعوت", "با دوست خودمانی صحبت کنید.", "Möchtest du mit mir essen gehen?"),
            ("زمان و مکان", "پیشنهادتان را مشخص کنید.", "Am Freitag um sieben im Café?"),
            ("سفارش", "با لحن مؤدبانه غذا بخواهید.", "Ich hätte gern die Suppe."),
        ]), "tint")
        + grid([
            menu,
            panel("چه می‌خواهید بگویید؟", examples([
                ("Was empfehlen Sie?", "چه غذایی پیشنهاد می‌کنید؟"),
                ("Für mich bitte den Kartoffelsalat.", "برای من لطفاً سالاد سیب‌زمینی."),
                ("Könnte ich die Suppe ohne Sahne bekommen?", "می‌شود سوپ را بدون خامه بگیرم؟"),
            ])),
        ])
        + callout("تمرین با منو", "یک غذا و یک نوشیدنی انتخاب کنید، قیمتشان را جمع بزنید و با Ich hätte gern … سفارشتان را بلند بگویید.")
    )
    return page(number, "مکالمه", "دعوت و نگاه به منو", "Ein Essen in Wien · einladen und bestellen", body, "rose")


def restaurant_dialogue(number):
    lines = [
        ("مهمان", "Guten Abend! Haben Sie noch einen Tisch für zwei?", "عصر بخیر! هنوز یک میز برای دو نفر دارید؟"),
        ("پیشخدمت", "Ja, gerne. Hier ist die Speisekarte.", "بله، حتماً. بفرمایید، این هم منو."),
        ("مهمان", "Könnten Sie uns bitte zuerst ein Glas Wasser bringen?", "می‌شود لطفاً اول یک لیوان آب برایمان بیاورید؟"),
        ("پیشخدمت", "Natürlich. Möchten Sie schon bestellen?", "حتماً. الان می‌خواهید سفارش بدهید؟"),
        ("مهمان", "Ja, ich hätte gern die Tomatensuppe. Für meine Freundin bitte den Salat.", "بله، لطفاً برای من سوپ گوجه و برای دوستم سالاد."),
        ("پیشخدمت", "Gerne. Möchten Sie später noch einen Nachtisch?", "حتماً. بعداً دسر هم میل دارید؟"),
        ("مهمان", "Danke, heute nicht. Könnten wir bitte die Rechnung bekommen?", "ممنون، امروز نه. ممکن است لطفاً صورت‌حساب را بدهید؟"),
        ("پیشخدمت", "Natürlich. Zahlen Sie zusammen oder getrennt?", "حتماً. با هم حساب می‌کنید یا جدا؟"),
        ("مهمان", "Zusammen, bitte. Könnte ich mit Karte zahlen?", "با هم، لطفاً. می‌شود با کارت پرداخت کنم؟"),
    ]
    turns = '<div class="dialogue">' + "".join(
        f'<div class="turn"><b class="role">{fa(role)}</b><div>{de(german, "div")}<p class="fa">{fa(persian)}</p></div></div>'
        for role, german, persian in lines
    ) + "</div>"
    body = (
        lead("یک بار نقش مهمان و یک بار نقش پیشخدمت را بخوانید. در بار دوم، غذا یا شیوهٔ پرداخت را عوض کنید.")
        + turns
        + callout("جایگزین کنید", "خودتان انتخاب کنید: die Tomatensuppe، einen Salat یا ein Stück Kuchen. برای پرداخت هم بگویید mit Karte یا bar.", "warm")
    )
    return page(number, "مکالمه", "از پیدا کردن میز تا پرداخت", "Rollenspiel · Im Restaurant", body, "rose")


def restaurant_payment(number):
    amounts = [
        ("18,40 €", "صورت‌حساب"), ("+", ""), ("1,60 €", "انعام"), ("=", ""), ("20,00 €", "مبلغ پرداختی"),
    ]
    diagram = '<div class="bill">' + "".join(
        f'<div class="amount"><b>{de(value)}</b><small dir="rtl">{fa(label)}</small></div>'
        if label else f'<span class="operator">{esc(value)}</span>' for value, label in amounts
    ) + "</div>"
    body = (
        lead("وقتی غذا تمام شد، اول صورت‌حساب را بخواهید. بعد بگویید پرداخت یکجا است یا جداگانه، و با کارت است یا نقدی.")
        + panel("مسیر پرداخت", steps([
            ("صورت‌حساب", "صورت‌حساب را درخواست کنید.", "Die Rechnung, bitte."),
            ("یکجا یا جدا", "روش تقسیم مبلغ را بگویید.", "Getrennt, bitte."),
            ("کارت یا نقد", "شیوهٔ پرداخت را مشخص کنید.", "Ich zahle bar."),
        ]), "tint")
        + panel("مثال تصویری انعام", diagram + '<p class="light">انعام در این مثال اختیاری است. می‌توانید مبلغ نهایی را مشخص کنید یا بگویید بقیهٔ پول را نگه دارند.</p>')
        + examples([
            ("Könnten Sie uns bitte die Rechnung bringen?", "ممکن است لطفاً صورت‌حساب را برایمان بیاورید؟"),
            ("Zahlen wir zusammen oder getrennt?", "با هم حساب می‌کنیم یا جدا؟"),
            ("Machen Sie 20 Euro, bitte.", "لطفاً مبلغ نهایی را ۲۰ یورو حساب کنید."),
            ("Stimmt so, danke.", "بقیهٔ پول برای خودتان، ممنون."),
            ("Ich würde gern mit Karte zahlen.", "مایلم با کارت پرداخت کنم."),
        ])
        + callout("تمرین دونفره", "صورت‌حساب ۲۴٫۵۰ یورو است. شما می‌خواهید نقدی ۲۶ یورو بدهید. یک نفر مهمان باشد و دیگری پیشخدمت. از درخواست صورت‌حساب شروع کنید.", "warm")
    )
    return page(number, "مکالمه", "صورت‌حساب و انعام", "Bezahlen · Trinkgeld", body, "blue")


def reading_page(number):
    body = (
        lead("در یک دستور غذا، کلمه‌های زمان به شما می‌گویند هر کار در چه مرحله‌ای انجام می‌شود. در این مثال کوتاه، اول مواد را پیدا کنید و بعد ترتیب کار را ببینید.")
        + panel(
            "مواد لازم برای دو نفر",
            visual_cards([
                ("tomato", "zwei Tomaten", "دو عدد گوجه‌فرنگی"),
                ("cucumber", "eine Gurke", "یک خیار"),
                ("slice", "100 g Käse", "صد گرم پنیر"),
                ("spoon", "zwei Esslöffel Öl", "دو قاشق غذاخوری روغن"),
            ]),
        )
        + panel("دستور کوتاه سالاد", steps([
            ("اول", "گوجه و خیار را خرد کنید.", "Zuerst die Tomaten und die Gurke schneiden."),
            ("بعد", "پنیر و روغن را اضافه کنید.", "Dann Käse und Öl dazugeben."),
            ("آخر", "همه را مخلوط و سرو کنید.", "Zum Schluss alles mischen und servieren."),
        ]), "tint")
        + panel("جمله‌ها در دستور غذا", examples([
            ("Die Tomaten waschen.", "گوجه‌ها را بشویید. در صورت دستورِ کوتاه، فعل به شکل مصدر آمده است."),
            ("Dann gebe ich das Öl dazu.", "بعد روغن را اضافه می‌کنم. در جملهٔ کامل، gebe صرف می‌شود و dazu آخر می‌رود."),
            ("Für den Salat brauche ich noch eine Gurke.", "برای سالاد هنوز یک خیار لازم دارم."),
            ("Hast du eine Gurke? Ja, ich habe eine.", "خیار داری؟ بله، یکی دارم. این بار یک ضمیر جای اسم نشسته است."),
        ]))
        + callout("یک جمله بنویسید", "برای سالاد یا غذای دلخواهتان سه جمله بسازید. به‌ترتیب از zuerst، dann و zum Schluss استفاده کنید.")
    )
    return page(number, "خواندن", "دستور غذا را مرحله‌به‌مرحله بخوانید", "Xtra Lesen · Ein einfaches Rezept", body, "gold")


def route(question, options, question_language="fa"):
    connector = (
        '<svg class="route-connector" viewBox="0 0 360 28" aria-hidden="true">'
        '<path d="M180 1v10m-90 14V11h180v14m-184-4 4 5 4-5m172 0 4 5 4-5" '
        'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )
    cards = []
    for label, cue, german in options:
        cards.append(
            f'<div class="route-node"><strong>{fa(label)}</strong><small>{fa(cue)}</small>'
            f'{de(german, "div")}</div>'
        )
    question_text = de(question) if question_language == "de" else fa(question)
    return f'<div class="route-start">{question_text}</div>{connector}<div class="route-fork">{"".join(cards)}</div>'


def marked_sentence(sentence, word):
    parts = re.split(rf"\b({re.escape(word)})\b", sentence, flags=re.IGNORECASE)
    content = "".join(
        f'<mark class="chosen">{esc(part)}</mark>' if i % 2 else esc(part)
        for i, part in enumerate(parts)
    )
    return f'<p class="de german-line" dir="ltr" lang="de">{content}</p>'


def pronoun_map(number, items):
    cards = []
    for item in items:
        cards.append(
            '<div class="case-card"><div class="case-label">'
            f'{de(item["noun"])}{de(item["case"], css="de flow-tag")}</div>'
            f'{de(item["prompt"], "p", "de german-line case-path")}'
            '<div class="route-arrow" aria-hidden="true">↓</div>'
            f'{marked_sentence(item["answer"], item["mark"])}<p class="why">{fa(item["why"])}</p></div>'
        )
    body = (
        lead("وقتی اسم را از قبل می‌دانیم، می‌توانیم ضمیر بگذاریم. نقشِ ضمیر را از جملهٔ جواب پیدا کنید و جنس یا جمع بودن اسم را از سؤال به خاطر بسپارید.")
        + panel("درخت انتخاب ضمیر", route("در جواب، ضمیر چه نقشی دارد؟", [
            ("فاعل", "چیزی که خودش هست، می‌ایستد یا قرار دارد.", "Nominativ · einer"),
            ("مفعول مستقیم", "چیزی که کسی می‌گیرد، می‌خرد یا لازم دارد.", "Akkusativ · einen"),
        ]) + '<p class="route-caption">نمونهٔ بالا برای اسمِ مذکر است. شکل‌های دیگر را در کارت‌های پایین ببینید.</p>', "tint")
        + panel("چهار مسیر از سؤال تا جواب", f'<div class="case-grid">{"".join(cards)}</div>')
        + callout(
            "کلید تشخیص",
            "به فعلِ جواب نگاه کنید: در Einer liegt … ضمیر فاعل است. در Ich nehme einen فاعل Ich است و ضمیر نقش مفعول را دارد.",
            "warm",
        )
    )
    return page(number, "گرامر تصویری", "از اسم به ضمیر", "Welches Pronomen passt?", body, "plum", "visual-sheet")


def request_map(number, items):
    rows = []
    for item in items:
        rows.append(
            '<div class="shift-row">'
            f'<h3 class="shift-title">{fa(item["purpose"])}</h3>'
            f'<div class="shift-phrases">{de(item["start"], "p", "de german-line")}'
            '<span class="to" aria-hidden="true">→</span>'
            f'{de(item["polite"], "p", "de german-line polite")}</div>'
            f'<p class="shift-note">{fa(item["fa"])} <span class="light">{fa(item["why"])}</span></p></div>'
        )
    body = (
        lead("از چپ به راست نگاه کنید. در هر ردیف، همان منظور را با یک الگوی مؤدبانه‌تر یا پیشنهادی بیان می‌کنیم.")
        + panel("چهار تبدیل جمله", f'<div class="shift-table">{"".join(rows)}</div>')
        + panel("جای فعل‌ها در یک درخواست", syntax("فعل صرف‌شده اول، مصدر آخر", [
            ("Könnten", "فعل صرف‌شده", "hot"), ("Sie", "فاعل", ""),
            ("uns zwei Gabeln", "به ما دو چنگال", ""), ("bringen?", "مصدر", "end"),
        ]), "tint")
        + callout("تمرین با جایگزینی", "در درخواست بالا به‌جای zwei Gabeln بگویید die Speisekarte. جمله را کامل و با صدای بلند تکرار کنید.", "warm")
    )
    return page(number, "گرامر تصویری", "جمله را مؤدبانه‌تر کنید", "Direkt fragen · höflich bitten", body, "blue", "visual-sheet")


def shopping_chart(number):
    purchases = [("Flaschen Saft", 2), ("Dosen Mais", 3), ("Glas Marmelade", 1), ("Tüten Chips", 4)]
    ticks = "".join(f"<span>{i}</span>" for i in range(5))
    bars = [
        f'<div class="quantity-row">{de(label, "div")}'
        f'<div class="chart-track"><div class="chart-bar" style="--extent:{count * 25}%">{count}</div></div></div>'
        for label, count in purchases
    ]
    chart = (
        '<div class="quantity-chart" role="img" aria-label="نمودار تعداد بسته‌ها: دو بطری، سه قوطی، یک شیشه، چهار بسته">'
        f'<div class="chart-axis"><small class="chart-axis-label" lang="de">Anzahl</small><div class="chart-ticks">{ticks}</div></div>'
        f'{"".join(bars)}</div>'
        '<p class="route-caption">طول هر میله تعداد بسته‌هاست. یک میلهٔ دوواحدی یعنی دو ظرف از همان نوع.</p>'
    )
    meter = '<div class="meter">' + "".join(
        f'<div class="meter-card"><span class="meter-count">{fa(count)}</span>'
        f'{de(german, "div")}<p>{fa(persian)}</p></div>'
        for count, german, persian in [
            ("۱", "zu wenig", "یک بطری داریم. هنوز یک بطری کم است."),
            ("۲", "genug", "دو بطری داریم. به اندازهٔ لازم است."),
            ("۳", "zu viel", "سه بطری داریم. یک بطری بیشتر از فهرست است."),
        ]
    ) + "</div>"
    body = (
        lead("این یک فهرست نمونه برای جشن است. خواندن نمودار را تمرین کنید و سپس تعداد موجود در خانه را با فهرست مقایسه کنید.")
        + panel("نمودار تعداد بسته‌های مورد نیاز", chart)
        + panel("برای مهمانی دو بطری آب‌میوه لازم است", meter, "tint")
        + panel("از نمودار به جمله", examples([
            ("Wir brauchen drei Dosen Mais.", "سه قوطی ذرت لازم داریم."),
            ("Wir haben erst eine Flasche Saft.", "تا الان فقط یک بطری آب‌میوه داریم."),
            ("Wir kaufen noch eine Flasche.", "یک بطری دیگر می‌خریم."),
            ("Jetzt haben wir genug Saft.", "الان به‌اندازهٔ کافی آب‌میوه داریم."),
        ]))
        + callout("حالا شما", "اگر دو بسته چیپس در خانه دارید، با توجه به نمودار چند بستهٔ دیگر باید بخرید؟ جواب را با Wir brauchen noch … بگویید.", "warm")
    )
    return page(number, "خرید تصویری", "فهرست خرید روی نمودار", "Mengen lesen und vergleichen", body, "gold", "visual-sheet")


def restaurant_route(number):
    stages = [
        ("Hätten Sie noch einen Tisch für zwei?", "میز برای دو نفر می‌خواهید.", "Ja, dieser Tisch hier ist frei.", "پیشخدمت میز خالی نشان می‌دهد."),
        ("Könnten Sie uns die Karte bringen?", "منو را درخواست می‌کنید.", "Natürlich, hier ist die Karte.", "پیشخدمت منو را می‌آورد."),
        ("Ich hätte gern Gemüse mit Reis.", "غذایتان را انتخاب می‌کنید.", "Möchten Sie etwas trinken?", "پیشخدمت دربارهٔ نوشیدنی می‌پرسد."),
        ("Könnten wir bitte zahlen?", "درخواست پرداخت می‌کنید.", "Ja. Zusammen oder getrennt?", "پیشخدمت می‌پرسد پرداخت یکجا باشد یا جدا."),
    ]
    rows = ['<div class="lane"><span></span><span class="lane-head">مهمان</span><span class="lane-head">پیشخدمت</span></div>']
    for index, (guest, gp, staff, sp) in enumerate(stages, 1):
        rows.append(
            f'<div class="lane"><span class="num">{fa(str(index))}</span>'
            f'<div class="lane-item">{de(guest, "div")}<p class="fa">{fa(gp)}</p></div>'
            f'<div class="lane-item staff">{de(staff, "div")}<p class="fa">{fa(sp)}</p></div></div>'
        )
    body = (
        lead("اول از بالا به پایین مسیر را دنبال کنید. در هر مرحله جملهٔ مهمان را بخوانید، سپس واکنش پیشخدمت را بلند بگویید.")
        + panel("دو نقش، چهار مرحله", f'<div class="lane-grid">{"".join(rows)}</div>')
        + panel("نمودار انتخاب پاسخ", route("پیشخدمت: آماده‌اید سفارش بدهید؟", [
            ("بله، انتخاب کرده‌ام", "سفارش‌تان را بگویید.", "Ja, ich hätte gern die Suppe."),
            ("هنوز تصمیم نگرفته‌ام", "زمان بیشتری بخواهید.", "Könnten Sie uns noch einen Moment geben?"),
        ]), "tint")
        + callout("گفت‌وگو بسازید", "کارتِ غذا را ببینید و نقش‌ها را عوض کنید. این‌بار مهمان برای انتخاب غذا زمان می‌خواهد و بعد یک نوشیدنی هم سفارش می‌دهد.", "warm")
    )
    return page(number, "رستوران تصویری", "مسیر گفت‌وگو در رستوران", "Vom Tisch bis zur Rechnung", body, "rose", "visual-sheet")


def receipt_card(title, rows):
    lines = []
    for name, value in rows:
        css = " total" if name == "Summe" else ""
        lines.append(f'<div class="receipt-line{css}">{de(name)}{de(value)}</div>')
    return f'<div class="receipt-card"><h3>{fa(title)}</h3>{"".join(lines)}</div>'


def stacked_bar(segments):
    pieces, labels = [], []
    total = sum(cents for cents, *_ in segments)
    for cents, color, label in segments:
        euros = f"{cents // 100},{cents % 100:02d} €"
        share = 100 * cents / total
        css = " tip" if share < 15 else ""
        value = euros if share >= 15 else ""
        pieces.append(
            f'<span class="chunk{css}" style="--chunk-tone:{color};--share:{share:.6f}%">{de(value)}</span>'
        )
        labels.append(f'<span style="--chunk-tone:{color}">{fa(label)} · {de(euros)}</span>')
    return f'<div class="stack" aria-hidden="true">{"".join(pieces)}</div><div class="stack-notes">{"".join(labels)}</div>'


def receipt_chart(number):
    receipts = [
        receipt_card("نفر اول", [("Gemüse mit Reis", "11,90 €"), ("Summe", "11,90 €")]),
        receipt_card("نفر دوم", [("Tomatensuppe", "5,50 €"), ("Mineralwasser", "2,80 €"), ("Summe", "8,30 €")]),
    ]
    split = stacked_bar([(1190, "#305b88", "نفر اول"), (830, "#9c5621", "نفر دوم")])
    paid = stacked_bar([(2020, "#397350", "صورت‌حساب"), (180, "#9c3f56", "انعام اختیاری")])
    body = (
        lead("با قیمت‌های منوی همین جزوه حساب می‌کنیم. اول مبلغ هر نفر را ببینید. بعد تصمیم بگیرید که می‌خواهید با هم حساب کنید یا جدا.")
        + panel("دو سفارش روی صورتحساب", f'<div class="receipt-paths">{"".join(receipts)}</div>')
        + panel("نمودار پرداخت: سهم هر نفر و مبلغ نهایی", (
            '<h3>جمع دو سفارش · <bdi dir="ltr" lang="de">20,20 €</bdi></h3>'
            f'{split}<h3>با انعام اختیاری · <bdi dir="ltr" lang="de">22,00 €</bdi></h3>{paid}'
        ), "tint")
        + panel("هنگام پرداخت چه بگوییم؟", route("پیشخدمت: پرداخت یکجا یا جدا؟", [
            ("یکجا", "هر دو سفارش را با یک پرداخت حساب کنیم.", "Zusammen, bitte."),
            ("جدا", "هر نفر فقط سفارش خودش را بپردازد.", "Getrennt, bitte."),
        ]))
        + '<aside class="callout warm"><h2>اگر ۲۲ یورو پرداخت می‌کنید</h2>'
        f'<p>در این مثال می‌توانید بگویید {de("Machen Sie 22 Euro, bitte.")} '
        'یک یورو و هشتاد سنت به صورت‌حساب اضافه می‌شود.</p></aside>'
    )
    return page(number, "رستوران تصویری", "یک صورت‌حساب، دو راه پرداخت", "Zusammen oder getrennt?", body, "blue", "visual-sheet")


def verb_wheel(number):
    entries = [
        ("ich", "ich", "hätte", "könnte"),
        ("du", "du", "hättest", "könntest"),
        ("third", "er / sie / es", "hätte", "könnte"),
        ("wir", "wir", "hätten", "könnten"),
        ("ihr", "ihr", "hättet", "könntet"),
        ("sie", "sie / Sie", "hätten", "könnten"),
    ]
    cards = []
    for location, person, have, can in entries:
        cards.append(
            f'<div class="wheel-card w-{location}">{de(person, "strong", "de wheel-person")}'
            f'<div class="wheel-forms">{de(have, "span", "de form-have")}'
            f'{de(can, "span", "de form-can")}</div></div>'
        )
    connectors = (
        '<svg class="wheel-connectors" viewBox="0 0 300 180" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M150 90 60 24m90 66 90-66m-90 66H49m101 0h101m-101 0-90 66m90-66 90 66" '
        'stroke="#9e89b7" stroke-width="2.1" fill="none" stroke-linecap="round"/>'
        '<circle cx="150" cy="90" r="29" fill="#eaddf7"/>'
        '<circle cx="150" cy="90" r="33" fill="none" stroke="#cbb7e2" stroke-width="1.25" stroke-dasharray="2 3"/></svg>'
    )
    wheel = (
        f'<div class="wheel">{connectors}{"".join(cards)}'
        '<div class="wheel-core"><bdi class="de" lang="de">Konjunktiv II</bdi><small dir="rtl">فاعل را انتخاب کنید</small></div></div>'
        '<div class="shape-legend">'
        f'<span><i class="shape-dot"></i>{de("haben")} <small>برای سفارش با gern</small></span>'
        f'<span><i class="shape-hex"></i>{de("können")} <small>برای درخواست یا پیشنهاد</small></span></div>'
    )
    body = (
        lead("یک نفر را از چرخ انتخاب کنید. از همان کارت بخوانید که برای سفارش با hätte gern یا جمله با könnte چه شکلی از فعل لازم است.")
        + panel("چرخ صرف برای شش فاعل", wheel)
        + panel("یک درخواست، سه مخاطب", steps([
            ("یک دوست", "با یک نفر خودمانی حرف می‌زنید.", "Könntest du Brot mitbringen?"),
            ("چند دوست", "با چند نفر خودمانی حرف می‌زنید.", "Könntet ihr Brot mitbringen?"),
            ("خطاب رسمی", "با پیشخدمت مؤدبانه حرف می‌زنید.", "Könnten Sie Brot bringen?"),
        ]), "tint")
        + callout_example(
            "از روی چرخ کامل کنید",
            "به‌جای Wir در Wir hätten gern Wasser از Ich استفاده کنید و فعل را هم عوض کنید.",
            "Ich hätte gern Wasser.",
        )
    )
    return page(number, "گرامر تصویری", "چرخ صرف فعل‌های مؤدبانه", "hätte und könnte · Formenrad", body, "plum", "visual-sheet")


def packaging_puzzle(number):
    assembly_rows = [
        ("ein", "Glas", "Honig"),
        ("zwei", "Dosen", "Bohnen"),
        ("drei", "Tüten", "Chips"),
        ("500", "Gramm", "Tomaten"),
    ]
    rows = ['<div class="assembly assembly-head"><span>تعداد</span><span></span><span>ظرف یا واحد</span>'
            '<span></span><span>خوراکی</span><span></span><span>عبارت خرید</span></div>']
    for number_text, container, food in assembly_rows:
        rows.append(
            f'<div class="assembly">{de(number_text, "span", "de assembly-token first")}'
            f'<span class="assembly-op" aria-hidden="true">+</span>{de(container, "span", "de assembly-token container")}'
            f'<span class="assembly-op" aria-hidden="true">+</span>{de(food, "span", "de assembly-token food")}'
            f'<span class="assembly-op" aria-hidden="true">→</span>{de(f"{number_text} {container} {food}", "span", "de assembly-result")}</div>'
        )
    units = []
    for symbol, singular, plural in [
        ("jar", "ein Glas", "zwei Gläser"),
        ("can", "eine Dose", "zwei Dosen"),
        ("bag", "eine Tüte", "zwei Tüten"),
        ("bottle", "eine Flasche", "zwei Flaschen"),
    ]:
        units.append(
            f'<div class="unit-card">{icon(symbol)}{de(singular, "div")}'
            f'<span class="route-arrow" aria-hidden="true">↓</span>{de(plural, "div", "de unit-plural")}</div>'
        )
    body = (
        lead("از چپ به راست، سه قطعهٔ رنگی را کنار هم قرار دهید. وقتی ظرف را جمع می‌بندید، اسم خوراکی لزوماً تغییر نمی‌کند.")
        + panel("پازل سه‌تکهٔ فهرست خرید", f'<div class="pack-workbench">{"".join(rows)}</div>')
        + panel("یک ظرف و دو ظرف", grid(units, "four"), "tint")
        + grid([
            panel("بسته را می‌شمارم", example("zwei Flaschen Wasser", "دو بطری آب. تعداد برای بطری است.")),
            panel("مقدار را اندازه می‌گیرم", example("zwei Liter Wasser", "دو لیتر آب. تعداد برای واحد اندازه‌گیری است.")),
        ])
        + callout("پازل را عوض کنید", "به‌جای Honig بگذارید Marmelade. حالا عبارت را برای دو شیشه بگویید: zwei Gläser Marmelade.", "warm")
    )
    return page(number, "نمودار خرید", "پازل مقدار و بسته‌بندی", "Menge + Verpackung + Lebensmittel", body, "gold", "visual-sheet")


def scene_key(items):
    lines = []
    for index, (german, persian) in enumerate(items, 1):
        lines.append(
            f'<div class="scene-keyline"><span class="num" dir="ltr">{index}</span>'
            f'<div>{de(german, "div")}<p class="fa">{fa(persian)}</p></div></div>'
        )
    return f'<div class="scene-key">{"".join(lines)}</div>'


def picture_notes(items):
    return grid([
        f'<div class="picture-note">{de(german, "div")}<p class="fa">{fa(persian)}</p></div>'
        for german, persian in items
    ])


def fridge_scene(number):
    key = scene_key([
        ("zwei Flaschen Saft", "دو بطری آب‌میوه"),
        ("die Milch", "شیر"),
        ("drei Birnen", "سه گلابی"),
        ("die Butter", "کره"),
        ("der Käse", "پنیر"),
        ("vier Eier", "چهار تخم‌مرغ"),
    ])
    notes = [
        ("Ist noch Milch da? Ja, wir haben noch Milch.", "هنوز شیر داریم؟ بله، هنوز شیر داریم."),
        ("Sind noch Birnen da? Ja, da liegen welche.", "هنوز گلابی هست؟ بله، چند تا آنجاست."),
        ("Wie viele Eier haben wir? Vier.", "چند تخم‌مرغ داریم؟ چهار تا."),
        ("Haben wir Tomaten? Nein, wir brauchen noch welche.", "گوجه داریم؟ نه، هنوز چند تا لازم داریم."),
    ]
    body = (
        lead("شماره‌ها را روی تصویر پیدا کنید و از روی یخچال بگویید چه دارید و چه باید بخرید. برای جواب دادن لازم نیست همیشه اسم خوراکی را تکرار کنید.")
        + panel("داخل یخچال چه داریم؟", f'<figure class="scene-figure">{FRIDGE_ART}</figure>')
        + key
        + panel("از تصویر به سؤال و جواب", picture_notes(notes), "tint")
        + callout_example(
            "یک فهرست از روی تصویر",
            "برای جشن شش تخم‌مرغ لازم دارید و چهار تا در یخچال است. چند تا می‌خرید؟",
            "Wir kaufen noch zwei Eier.",
        )
    )
    return page(number, "خواندن تصویر", "یخچال را باز کنید", "Was ist noch im Kühlschrank?", body, "leaf", "visual-sheet")


def table_scene(number):
    key = scene_key([
        ("der Teller", "بشقاب"),
        ("die Gabel", "چنگال"),
        ("das Messer", "چاقوی غذاخوری"),
        ("das Glas", "لیوان"),
        ("die Serviette", "دستمال سفره"),
    ])
    notes = [
        ("Könnten Sie mir bitte einen Teller bringen?", "می‌شود لطفاً یک بشقاب برایم بیاورید؟"),
        ("Ich hätte gern ein Glas Wasser.", "لطفاً یک لیوان آب می‌خواهم."),
        ("Haben Sie ein Messer und eine Gabel für mich?", "برای من یک چاقو و یک چنگال دارید؟"),
        ("Könnten Sie mir noch eine Serviette geben?", "می‌شود یک دستمال دیگر به من بدهید؟"),
    ]
    body = (
        lead("از نمای بالا به میز نگاه کنید. هر بار یک شماره را انتخاب کنید و برای همان وسیله یا برای آب یک درخواست بسازید.")
        + panel("نمای بالای یک میز چیده‌شده", f'<figure class="scene-figure">{TABLE_ART}</figure>')
        + key
        + panel("از وسیله تا جملهٔ کاربردی", picture_notes(notes), "tint")
        + callout_example(
            "نقش‌ها را عوض کنید",
            "یکی مهمان باشد و جمله‌ای از روی تصویر بگوید. دیگری در نقش پیشخدمت پاسخ دهد.",
            "Ja, natürlich. Einen Moment, bitte.",
        )
    )
    return page(number, "خواندن تصویر", "روی میز رستوران چه می‌بینید؟", "Auf dem Tisch · Dinge erbitten", body, "rose", "visual-sheet")


GROUPS = [
    ("food", "خوراکی‌ها", "Lebensmittel", "leaf"),
    ("packaging", "بسته‌بندی و زباله", "Verpackungen und Müll", "gold"),
    ("shopping", "خرید و مقدارها", "Einkaufen und Mengen", "blue"),
    ("restaurant", "در رستوران", "Im Restaurant", "rose"),
]


WORD_PICTURES = {
    "food": [("pear", "die Birne", "گلابی"), ("tomato", "die Tomate", "گوجه‌فرنگی"), ("steak", "das Steak", "استیک")],
    "packaging": [("can", "die Dose", "قوطی"), ("jar", "das Glas", "شیشه"), ("bottle", "die Flasche", "بطری")],
    "shopping": [("scale", "500 Gramm", "وزن"), ("bottle", "ein Liter", "حجم"), ("cake", "ein Stück", "یک تکه")],
    "restaurant": [("table", "der Tisch", "میز"), ("receipt", "die Rechnung", "صورت‌حساب"), ("tip", "das Trinkgeld", "انعام")],
}


def vocab_pictures(group):
    cards = [
        f'<div class="vocab-symbol">{icon(symbol)}<div>{de(word, "div")}<small>{fa(hint)}</small></div></div>'
        for symbol, word, hint in WORD_PICTURES[group]
    ]
    return (
        '<section class="vocab-pictures"><h2 class="diagram-title">با تصویر به خاطر بسپارید</h2>'
        f'{grid(cards, "three")}</section>'
    )


def vocabulary_page(number, group, title, subtitle, tone, items):
    rows = []
    for item in items:
        word = item["de"]
        article = re.match(r"^(der|die|das) (.+)$", word)
        if article:
            prefix, rest = article.groups()
            headword = f'<b class="art-{prefix}">{prefix}</b> {esc(rest)}'
        else:
            headword = esc(word)
        extra = '<span class="extra" aria-label="واژهٔ تکمیلی">★</span> ' if item["extra"] else ""
        rows.append(
            f'<tr><td lang="de"><b>{headword}</b></td><td lang="en">{esc(item["en"])}</td>'
            f'<td lang="fa" class="fa">{extra}{fa(item["fa"])}</td>'
            f'<td lang="de">{esc(item["example"])}</td>'
            f'<td class="rank"><span class="rank-chip rank-{item["level"]}">{fa(str(item["level"]))}</span></td></tr>'
        )
    table = (
        '<table class="vocab"><colgroup><col style="width:23%"><col style="width:17%">'
        '<col style="width:22%"><col style="width:32%"><col style="width:6%"></colgroup>'
        '<thead><tr><th lang="de">Deutsch</th><th lang="en">English</th><th class="fa" lang="fa">فارسی</th>'
        '<th lang="de">Beispiel</th><th class="fa" lang="fa">سطح</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>'
    )
    body = lead("از روی مثال، معنای واژه را حدس بزنید. اسم را با آرتیکلش تکرار کنید.") + table + (
        '<p class="light"><small>★ واژهٔ تکمیلی («خارج از درس») · درجهٔ دشواری در این جزوه از ۱ (آسان) تا ۵ (چالش‌برانگیز) است.</small></p>'
    ) + vocab_pictures(group)
    return page(number, "واژه‌نامهٔ آلمانی، انگلیسی و فارسی", title, subtitle, body, tone)


def quiz_page(number, data, answers=False):
    items = []
    for item in data:
        label = f'<span class="num">{fa(str(item["id"]))}</span>'
        if answers:
            items.append(
                f'<div class="answer" id="a-{item["id"]}">{label}<div>'
                f'{de(item["answer"], "div", "de solution")}<p class="reason">{fa(item["why"])}</p></div></div>'
            )
        else:
            items.append(
                f'<div class="question" id="q-{item["id"]}">{label}<div>'
                f'<p class="instruction">{fa(item["instruction"])}</p>{de(item["prompt"], "div", "de prompt")}'
                '<div class="writing-line"></div></div></div>'
            )
    first, last = data[0]["id"], data[-1]["id"]
    span = f"{first}–{last}"
    if answers:
        title, section, intro = f"پاسخ سؤال‌های {first} تا {last}", "پاسخ تشریحی", "برای هر سؤال، دلیل فارسی را بخوانید. برای جمله‌سازی، پاسخ‌های هم‌معنی هم می‌توانند درست باشند."
    else:
        title, section, intro = f"سؤال‌های {first} تا {last}", "آزمون مرور", "اول خودتان پاسخ بدهید. برای جمله‌سازی، لحن موقعیت و معنی خواسته‌شده را در نظر بگیرید."
    body = lead(intro) + f'<div class="{"answers" if answers else "quiz-list"}">{"".join(items)}</div>'
    return page(number, section, title, ("Lösungen" if answers else "Übungen") + " " + span, body, "plum")


def summary_page(number):
    body = (
        lead("قبل از آزمون با صدای بلند یک سفارش بدهید، یک درخواست مؤدبانه بسازید و برای هر جنسِ اسم یک ضمیر انتخاب کنید.")
        + panel("چه می‌خواهم بگویم؟", steps([
            ("سفارش", "یک خوراکی یا نوشیدنی می‌خواهم.", "Ich hätte gern ein Glas Wasser."),
            ("درخواست", "می‌خواهم کسی کاری انجام دهد.", "Könnten Sie uns die Karte bringen?"),
            ("پیشنهاد", "می‌خواهم یک کار پیشنهاد بدهم.", "Wir könnten heute zusammen kochen."),
        ]), "tint")
        + panel("جدول جیبی ضمیرها", form_table(3, show_syntax=False))
        + panel("سه نکته قبل از امتحان", examples([
            ("Ein Becher ist da. → Einer ist da.", "اگر ضمیر فاعل باشد، نومیناتیو است."),
            ("Ich brauche einen Becher. → Ich brauche einen.", "اگر اسم مفعول مستقیم باشد، ضمیر آکوزاتیو می‌گیرد."),
            ("Wir brauchen Servietten. → Wir brauchen welche.", "برای اسم جمع در این الگو از welche استفاده می‌کنیم."),
        ]))
        + '<div class="panel sources"><h2>منابع و دامنهٔ جزوه</h2>'
        '<p>ترتیب مباحث بر پایهٔ فهرست و برنامهٔ آموزشی ناشر برای درس ۵ است. مثال‌ها، واژه‌نامهٔ گزینشی و سؤال‌ها برای این جزوه نوشته شده‌اند.</p>'
        '<p><a href="https://legacy.hueber.de/media/36/978-3-19-046000-7_Inhalt.pdf#page=2">فهرست رسمی کتاب</a>'
        '<a href="https://www.hueber.de/media/36/Starten_wir_A2_Unterrichtsplan_L5.pdf">برنامهٔ آموزشی درس ۵</a></p></div>'
    )
    return page(number, "مرور سریع", "برگهٔ مرور پیش از آزمون", "Lektion 5 auf einen Blick", body, "leaf")


ATLAS_NODE_COUNTS = {
    "chain": (2, 3),
    "fork": (3,),
    "matrix": (4,),
    "tiles": (2, 3, 4),
    "scale": (3, 4),
}


def atlas_groups():
    def explained(topics, explanations):
        return [dict(topic, explanation=explanation) for topic, explanation in zip(topics, explanations, strict=True)]

    daily = iter(DAILY_EXPLANATIONS)
    shopping, restaurant, recipe = [list(next(daily) for _ in topics) for topics in (
        SHOPPING_TOPICS, RESTAURANT_TOPICS, RECIPE_TOPICS
    )]
    return [
        ("گرامر و ساخت جمله", "Grammatik", "plum", explained(read("grammar/micro_visuals.json"), read("grammar/micro_explanations.json"))),
        ("بسته‌بندی، واحدها و پسماند", "Verpackungen und Müll", "gold", explained(PACKAGING_TOPICS, read("vocabulary/micro_explanations.json"))),
        ("جشن، یخچال و خرید", "Einkauf und Feier", "leaf", explained(SHOPPING_TOPICS, shopping)),
        ("از دعوت تا پرداخت", "Im Restaurant", "rose", explained(RESTAURANT_TOPICS, restaurant)),
        ("دستور غذا", "Ein Rezept lesen", "blue", explained(RECIPE_TOPICS, recipe)),
    ]


def atlas_node(value):
    if re.search(r"[\u0600-\u06ff]", value):
        return f'<span dir="rtl">{fa(value)}</span>'
    return de(value)


def atlas_diagram(figure):
    kind, values = figure["kind"], figure["nodes"]
    assert len(values) in ATLAS_NODE_COUNTS[kind]
    nodes = [f'<div class="atlas-node">{atlas_node(value)}</div>' for value in values]
    arrow = '<span class="atlas-arrow" aria-hidden="true">→</span>'
    if kind == "matrix":
        markup = (
            f'<div class="atlas-map-row">{nodes[0]}{arrow}{nodes[1]}</div>'
            f'<div class="atlas-map-row">{nodes[2]}{arrow}{nodes[3]}</div>'
        )
    elif kind == "fork":
        markup = (
            nodes[0]
            + '<svg class="atlas-branch" viewBox="0 0 170 20" aria-hidden="true">'
            '<path d="M85 0v7m-46 12V7h92v12m-95-4 3 4 3-4m86 0 3 4 3-4" '
            'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
            f'<div class="atlas-children">{nodes[1]}{nodes[2]}</div>'
        )
    elif kind == "chain":
        down = '<span class="atlas-down" aria-hidden="true">↓</span>'
        markup = down.join(nodes)
    elif kind == "scale":
        markup = "".join(
            '<div class="atlas-scale-part"><i aria-hidden="true"></i>' + node + "</div>"
            for node in nodes
        )
    else:
        markup = "".join(nodes)
    return (
        f'<figure class="atlas-card" data-visual="{kind}">'
        f'<h3>{fa(figure["title"])}</h3>'
        f'<div class="atlas-figure atlas-{kind}">{markup}</div>'
        f'<figcaption>{fa(figure["caption"])}</figcaption></figure>'
    )


def atlas_topic(topic, index):
    visuals = topic["visuals"]
    assert len(visuals) == 3 and len({figure["kind"] for figure in visuals}) == 3
    charts = "".join(atlas_diagram(figure) for figure in visuals)
    return (
        f'<section class="atlas-topic" id="visual-topic-{index}">'
        f'<header class="atlas-topic-head"><span class="num">{fa(str(index))}</span>'
        f'<h2>{fa(topic["title"])}</h2>{de(topic["de"], "div", "de atlas-de-title")}</header>'
        f'<p class="atlas-explain"><strong>این‌طور نگاه کن</strong> {fa(topic["explanation"])}</p>'
        f'<div class="atlas-triplet">{charts}</div></section>'
    )


def atlas_section_pages(groups, start=ATLAS_INDEX_PAGE + 1):
    pages = []
    number, index = start, 1
    for label, german, tone, topics in groups:
        for batch in batched(topics, 3):
            body = "".join(atlas_topic(topic, index + offset) for offset, topic in enumerate(batch))
            pages.append(page(number, "سه تصویر برای هر مبحث", label, german, body, tone, "atlas-sheet"))
            number += 1
            index += len(batch)
    return pages


def atlas_index(groups):
    section_rows = []
    number, index = ATLAS_INDEX_PAGE + 1, 1
    for label, _, tone, topics in groups:
        rows = []
        for batch in batched(topics, 3):
            topics_cells = "".join(
                f'<td><a href="#visual-topic-{index + offset}">{fa(topic["title"])}</a></td>'
                for offset, topic in enumerate(batch)
            )
            rows.append(
                f'<tr><td class="atlas-index-page"><a href="#page-{number}">{fa(str(number))}</a></td>'
                f'{topics_cells}</tr>'
            )
            number += 1
            index += len(batch)
        section_rows.append(
            f'<section class="atlas-index-section tone-{tone}"><h2>{fa(label)}</h2>'
            '<table aria-label="فهرست صفحه‌ها و مباحث">'
            f'<tbody>{"".join(rows)}</tbody></table></section>'
        )
    intro = lead("از فهرست زیر مبحث دلخواه را باز کنید. زیر هر مبحث سه نمودار یا شکل می‌بینید. اول شکل‌ها را بخوانید، سپس مثال آلمانی را بلند بگویید.")
    body = intro + '<div class="atlas-index">' + "".join(section_rows) + "</div>"
    return page(ATLAS_INDEX_PAGE, "فهرست مرور تصویری", "هر مبحث در سه تصویر", "Bildregister · Lektion 5", body, "leaf", "atlas-index-sheet")


def main():
    grammar = read("grammar/grammar.json")
    visuals = read("grammar/visual_drills.json")
    quiz = read("quiz/quiz.json")
    words = read("vocabulary/words.json")
    assert len(grammar) == 4 and all(len(item["examples"]) == 5 for item in grammar)
    assert len(visuals["pronouns"]) == len(visuals["requests"]) == 4
    assert [item["id"] for item in quiz] == list(range(1, 21))
    assert Counter(item["group"] for item in words) == {group: 19 for group, *_ in GROUPS}
    assert len({item["de"] for item in words}) == 76

    d = DETAIL_OFFSET
    pages = [cover()]
    pages.extend(
        walkthrough_page(number, item, board)
        for number, (item, board) in enumerate(zip(GUIDE_PAGES, GUIDE_BOARDS, strict=True), 2)
    )
    pages.extend(grammar_page(i, item) for i, item in enumerate(grammar))
    pages.extend([
        pronoun_map(6 + d, visuals["pronouns"]), request_map(7 + d, visuals["requests"]),
        verb_wheel(8 + d), packaging(9 + d), packaging_puzzle(10 + d), waste(11 + d), shopping(12 + d),
        fridge_scene(13 + d), shopping_chart(14 + d), restaurant_menu(15 + d), restaurant_route(16 + d),
        table_scene(17 + d), restaurant_dialogue(18 + d), restaurant_payment(19 + d), receipt_chart(20 + d), reading_page(21 + d),
    ])
    for number, (group, title, subtitle, tone) in enumerate(GROUPS, 22 + d):
        pages.append(vocabulary_page(number, group, title, subtitle, tone, [item for item in words if item["group"] == group]))
    pages.extend([quiz_page(26 + d, quiz[:10]), quiz_page(27 + d, quiz[10:]), quiz_page(28 + d, quiz[:10], True), quiz_page(29 + d, quiz[10:], True)])
    pages.append(summary_page(30 + d))
    groups = atlas_groups()
    assert [len(topics) for _, _, _, topics in groups] == [18, 18, 6, 15, 3]
    pages.append(atlas_index(groups))
    pages.extend(atlas_section_pages(groups))
    assert len(pages) == 51 + DETAIL_OFFSET
    css = (ROOT / "style.css").read_text(encoding="utf-8")
    OUT.write_text(
        '<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8">'
        '<title>Starten wir! A2 · Lektion 5 · Guten Appetit!</title>'
        f'<style>{fonts()}{css}</style><body>{"".join(pages)}</body></html>',
        encoding="utf-8",
    )
    print(f"Built {len(pages)} pages, {len(words)} terms, {len(quiz)} exercises.")


if __name__ == "__main__":
    main()
