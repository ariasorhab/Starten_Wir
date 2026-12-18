#!/usr/bin/env python3
"""Builds the Persian review booklet 'Starten wir! A2 - Lektion 6: Trends & mehr'.

Reads words.json, grammar.json, quiz.json (same folder) and writes
booklet/booklet.html (fonts embedded, no network resources).
"""
import base64
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE.parents[2] / "L04" / "_work" / "inputs" / "fonts"
OUT = HERE / "booklet" / "booklet.html"
DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
ARABIC = "U+0600-08FF,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF"
LATIN_RANGE = "U+0000-024F,U+2000-206F,U+20AC,U+2190-2199,U+2212"

WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
GRAM = {g["id"]: g for g in json.loads((HERE / "grammar.json").read_text(encoding="utf-8"))}
QUIZ = json.loads((HERE / "quiz.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- colours
RASP, DARK, PALE = "#C2185B", "#880E4F", "#FCE4EC"
TOPIC = {  # accent, dark, pale
    "reflexive": ("#00897B", "#00574B", "#E0F2F1"),
    "prep_acc": ("#3949AB", "#1A237E", "#E8EAF6"),
    "dies_dat": ("#EF8F00", "#8A4B00", "#FFF3D6"),
    "time_prep": ("#2E7D32", "#1B5E20", "#E8F5E9"),
    "verb_noun": ("#7B1FA2", "#4A148C", "#F3E5F5"),
}
GENDER = {"m": "#1E88E5", "f": "#E53935", "n": "#2E9E4F", "p": "#8E24AA"}
GROUPS = {  # key: (fa title, de title, accent, bg, dark, icon)
    "trends": ("ترند و شهر", "Streetart & Trends", "#E64A19", "#FFF0EA", "#8C2B0B", "spray"),
    "feelings": ("احساس و فعل‌های بازتابی", "Gefühle", "#00897B", "#E6F5F3", "#00574B", "face_happy"),
    "travel": ("سفر و قرار", "Reise & Termine", "#3949AB", "#ECEEF9", "#1A237E", "rucksack"),
    "film": ("فیلم و سینما", "Film & Kino", "#EF8F00", "#FFF6E0", "#8A4B00", "projector"),
    "poetry": ("شعر و اجرا", "Poetry Slam", "#7B1FA2", "#F6EAF9", "#4A148C", "mic"),
}


def esc(v):
    return html.escape(str(v), quote=True)


def de(v, cls="de"):
    return f'<bdi class="{cls}" dir="ltr" lang="de">{esc(v)}</bdi>'


WORD = r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9'’\-]*"
RUN = re.compile(rf"{WORD}(?:(?:[ ]?[/+→=][ ]?|[ ]){WORD})*[\?!]?")


def fa(s):
    """Persian text; German runs become LTR bdi spans automatically."""
    out, end = [], 0
    for m in RUN.finditer(s):
        out.append(esc(s[end:m.start()]).translate(DIGITS))
        out.append(de(m.group()))
        end = m.end()
    out.append(esc(s[end:]).translate(DIGITS))
    return "".join(out)


def fad(s):
    """Persian text with explicit {{German}} marks."""
    out, end = [], 0
    for m in re.finditer(r"\{\{(.+?)\}\}", s):
        out.append(esc(s[end:m.start()]).translate(DIGITS))
        out.append(de(m.group(1)))
        end = m.end()
    out.append(esc(s[end:]).translate(DIGITS))
    return "".join(out)


def pn(n):
    return str(n).translate(DIGITS)


def fonts():
    faces = []
    for subset, cp in (("arabic", ARABIC), ("latin", LATIN_RANGE)):
        for wt in (400, 700):
            data = base64.b64encode((FONT_DIR / f"vazirmatn-{subset}-{wt}-normal.woff2").read_bytes()).decode()
            faces.append(
                f"@font-face{{font-family:Vazirmatn;font-weight:{wt};font-style:normal;"
                f"src:url(data:font/woff2;base64,{data}) format('woff2');unicode-range:{cp};}}"
            )
    return "".join(faces)


# ---------------------------------------------------------------- icons
def _s(inner, vb="0 0 48 48", cls="ic"):
    return f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true">{inner}</svg>'


def face_svg(kind):
    base = '<circle cx="24" cy="24" r="21" fill="{f}" stroke="#a97f10" stroke-width="1.6"/>'
    fills = {"happy": "#FFE082", "angry": "#FF9E80", "sad": "#B3E5FC", "bored": "#E0E0E0", "tired": "#D1C4E9", "worry": "#FFE0B2"}
    s = base.format(f=fills[kind])
    eye = '<circle cx="16.5" cy="20" r="2.4" fill="#333"/><circle cx="31.5" cy="20" r="2.4" fill="#333"/>'
    if kind == "happy":
        s += eye + '<path d="M13 28 Q24 41 35 28" fill="none" stroke="#333" stroke-width="2.6" stroke-linecap="round"/>'
        s += '<circle cx="12" cy="27" r="2.4" fill="#FF8A80" opacity=".7"/><circle cx="36" cy="27" r="2.4" fill="#FF8A80" opacity=".7"/>'
    elif kind == "angry":
        s += eye + '<path d="M11 13 L21 17 M37 13 L27 17" stroke="#b71c1c" stroke-width="3" stroke-linecap="round"/>'
        s += '<path d="M15 35 Q24 28 33 35" fill="none" stroke="#333" stroke-width="2.6" stroke-linecap="round"/>'
    elif kind == "sad":
        s += eye + '<path d="M15 36 Q24 28 33 36" fill="none" stroke="#333" stroke-width="2.6" stroke-linecap="round"/>'
        s += '<path d="M16 24 q-2 5 0 7 q2-2 0-7z" fill="#4FC3F7"/><path d="M12 14 L20 16 M36 14 L28 16" stroke="#555" stroke-width="2" stroke-linecap="round"/>'
    elif kind == "bored":
        s += '<path d="M12 20 h9 M27 20 h9" stroke="#333" stroke-width="2.8" stroke-linecap="round"/><path d="M16 33 h16" stroke="#333" stroke-width="2.8" stroke-linecap="round"/>'
    elif kind == "tired":
        s += '<path d="M12 21 q4 3 8 0 M28 21 q4 3 8 0" fill="none" stroke="#333" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="24" cy="33" rx="4" ry="3" fill="#7e57c2"/>'
        s += '<text x="36" y="12" font-size="9" font-weight="700" fill="#5e35b1" font-family="sans-serif">z</text>'
    else:
        s += eye + '<path d="M15 34 q3-3 6 0 t6 0 t6 0" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round"/><path d="M38 10 q-3 5 0 7 q3-2 0-7z" fill="#4FC3F7"/>'
    return s


def ic(name, c=RASP, d=DARK, cls="ic"):
    if name.startswith("face_"):
        return _s(face_svg(name[5:]), cls=cls)
    I = {
        "spray": f'<rect x="15" y="19" width="18" height="25" rx="3" fill="{c}"/><rect x="15" y="27" width="18" height="7" fill="#fff" opacity=".85"/>'
                 f'<rect x="17" y="12" width="14" height="8" rx="2" fill="#fff" stroke="{d}" stroke-width="2"/><rect x="22" y="6" width="5" height="6" fill="{d}"/>'
                 f'<circle cx="14" cy="8" r="1.8" fill="{c}"/><circle cx="9" cy="11" r="1.5" fill="#FFB300"/><circle cx="15" cy="13" r="1.4" fill="#26A69A"/><circle cx="8" cy="5" r="1.4" fill="{d}"/>',
        "rucksack": f'<path d="M13 19 Q13 8 24 8 Q35 8 35 19 V40 A4 4 0 0 1 31 44 H17 A4 4 0 0 1 13 40Z" fill="{c}"/>'
                    f'<rect x="17" y="27" width="14" height="11" rx="2.5" fill="#fff" opacity=".88"/><path d="M17 31 H31" stroke="{d}" stroke-width="1.8"/>'
                    f'<path d="M19 11 Q24 3 29 11" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/><path d="M12 24 V36 M36 24 V36" stroke="{d}" stroke-width="2.4"/>',
        "projector": f'<circle cx="14" cy="13" r="8" fill="{c}"/><circle cx="31" cy="12" r="7" fill="{c}"/><circle cx="14" cy="13" r="2.6" fill="#fff"/><circle cx="31" cy="12" r="2.4" fill="#fff"/>'
                     f'<rect x="5" y="22" width="30" height="16" rx="3" fill="{d}"/><path d="M35 27 L46 22 V38 L35 33Z" fill="{c}"/><circle cx="12" cy="30" r="2.4" fill="#fff"/>'
                     f'<path d="M12 38 L9 45 M28 38 L31 45" stroke="{d}" stroke-width="2.4" stroke-linecap="round"/>',
        "mic": f'<rect x="17" y="4" width="14" height="24" rx="7" fill="{c}"/><path d="M20 10 H28 M20 15 H28 M20 20 H28" stroke="#fff" stroke-width="1.6" opacity=".8"/>'
               f'<path d="M11 21 Q11 35 24 35 Q37 35 37 21" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/><path d="M24 35 V42 M16 44 H32" stroke="{d}" stroke-width="3" stroke-linecap="round"/>',
        "person": f'<circle cx="24" cy="12" r="7.5" fill="{c}"/><path d="M9 45 Q9 25 24 25 Q39 25 39 45Z" fill="{c}"/>',
        "mirror": f'<ellipse cx="24" cy="21" rx="14" ry="17" fill="#d8f0fb" stroke="{d}" stroke-width="3.2"/><path d="M15 14 Q18 9 24 8 M15 20 Q16 17 18 15" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
                  f'<rect x="21" y="38" width="6" height="4" fill="{d}"/><rect x="14" y="42" width="20" height="4" rx="2" fill="{d}"/>',
        "clock": f'<circle cx="24" cy="25" r="18" fill="#fff" stroke="{c}" stroke-width="3.4"/><path d="M24 14 V25 L32 30" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/><circle cx="24" cy="25" r="2" fill="{d}"/><path d="M10 8 L16 4 M38 8 L32 4" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
        "calendar": f'<rect x="6" y="9" width="36" height="34" rx="4" fill="#fff" stroke="{c}" stroke-width="3"/><rect x="6" y="9" width="36" height="9" rx="3" fill="{c}"/><path d="M14 5 V13 M34 5 V13" stroke="{d}" stroke-width="3" stroke-linecap="round"/>'
                    f'<g fill="{d}"><circle cx="15" cy="26" r="2"/><circle cx="24" cy="26" r="2"/><circle cx="33" cy="26" r="2"/><circle cx="15" cy="35" r="2"/><circle cx="24" cy="35" r="2"/></g>',
        "sun": f'<circle cx="24" cy="24" r="9" fill="#FFB300"/><g stroke="#FFB300" stroke-width="3.2" stroke-linecap="round"><path d="M24 4 V10 M24 38 V44 M4 24 H10 M38 24 H44 M10 10 L14 14 M34 34 L38 38 M38 10 L34 14 M10 38 L14 34"/></g>',
        "cup": f'<path d="M8 16 H34 V30 A10 10 0 0 1 24 40 H18 A10 10 0 0 1 8 30Z" fill="{c}"/><path d="M34 20 H38 A5 5 0 0 1 38 30 H34" fill="none" stroke="{c}" stroke-width="3"/><path d="M15 5 q3 4 0 7 M22 5 q3 4 0 7 M29 5 q3 4 0 7" fill="none" stroke="{d}" stroke-width="2.2" stroke-linecap="round"/>',
        "clap": f'<rect x="6" y="20" width="36" height="22" rx="3" fill="{d}"/><path d="M6 20 L10 9 L42 15 L40 20Z" fill="{c}"/><path d="M15 11 L19 20 M26 13 L30 20 M36 15 L40 20" stroke="#fff" stroke-width="3"/><path d="M13 31 H35 M13 36 H28" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>',
        "hand": f'<rect x="20" y="19" width="22" height="19" rx="7" fill="#FFCC80" stroke="#a9742b" stroke-width="2"/><rect x="3" y="21" width="24" height="8" rx="4" fill="#FFCC80" stroke="#a9742b" stroke-width="2"/>'
                f'<path d="M26 38 V43 M32 38 V43 M38 36 V41" stroke="#a9742b" stroke-width="2" stroke-linecap="round"/><path d="M26 19 q2-5 7-3" fill="none" stroke="#a9742b" stroke-width="2" stroke-linecap="round"/>',
        "envelope": f'<rect x="4" y="10" width="40" height="29" rx="4" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M5 12 L24 28 L43 12" fill="none" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>',
        "check": '<circle cx="24" cy="24" r="20" fill="#43A047"/><path d="M14 25 L21 32 L35 16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        "cross": '<circle cx="24" cy="24" r="20" fill="#E53935"/><path d="M16 16 L32 32 M32 16 L16 32" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
        "bubble": f'<path d="M6 8 H42 A3 3 0 0 1 45 11 V29 A3 3 0 0 1 42 32 H24 L14 41 V32 H6 A3 3 0 0 1 3 29 V11 A3 3 0 0 1 6 8Z" fill="{c}"/><g fill="#fff"><circle cx="15" cy="20" r="2.4"/><circle cx="24" cy="20" r="2.4"/><circle cx="33" cy="20" r="2.4"/></g>',
        "star": f'<path d="M24 4 L29.5 17 L43.5 18 L33 27.5 L36.5 41 L24 33.5 L11.5 41 L15 27.5 L4.5 18 L18.5 17Z" fill="#FFB300" stroke="#c78500" stroke-width="1.6" stroke-linejoin="round"/>',
        "book": f'<path d="M5 9 Q15 6 24 11 Q33 6 43 9 V38 Q33 35 24 40 Q15 35 5 38Z" fill="#fff" stroke="{c}" stroke-width="3" stroke-linejoin="round"/><path d="M24 11 V40" stroke="{c}" stroke-width="2.6"/><path d="M10 16 Q15 15 19 17 M10 22 Q15 21 19 23 M29 17 Q33 15 38 16 M29 23 Q33 21 38 22" stroke="{d}" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
        "bulb": f'<path d="M24 4 A14 14 0 0 1 32 29 V33 H16 V29 A14 14 0 0 1 24 4Z" fill="#FFD54F" stroke="#c79100" stroke-width="2"/><rect x="17" y="35" width="14" height="4" rx="2" fill="{d}"/><rect x="19.5" y="40" width="9" height="4" rx="2" fill="{d}"/>',
        "pencil": f'<path d="M8 40 L10 31 L33 8 L40 15 L17 38Z" fill="{c}"/><path d="M8 40 L10 31 L17 38Z" fill="#FFE0B2"/><path d="M33 8 L40 15 L43 12 Q44 9 41 6 Q38 4 36 5Z" fill="{d}"/>',
        "warn": '<path d="M24 5 L45 42 H3Z" fill="#FFC107" stroke="#b78500" stroke-width="2.4" stroke-linejoin="round"/><path d="M24 17 V30" stroke="#333" stroke-width="4" stroke-linecap="round"/><circle cx="24" cy="36" r="2.6" fill="#333"/>',
        "heart": f'<path d="M24 41 C4 27 6 11 17 11 C21 11 24 14 24 17 C24 14 27 11 31 11 C42 11 44 27 24 41Z" fill="{c}"/>',
        "hourglass": f'<path d="M12 5 H36 M12 43 H36 M14 5 Q14 20 24 24 Q34 20 34 5 M14 43 Q14 28 24 24 Q34 28 34 43" fill="#FFE082" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>',
        "pin": f'<path d="M24 44 C14 30 10 25 10 18 A14 14 0 0 1 38 18 C38 25 34 30 24 44Z" fill="{c}"/><circle cx="24" cy="18" r="5" fill="#fff"/>',
        "arrowr": f'<path d="M5 24 H35 M26 13 L38 24 L26 35" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        "puzzle": f'<path d="M6 14 H18 Q16 8 22 8 Q28 8 26 14 H38 V26 Q32 24 32 29 Q32 34 38 32 V42 H6Z" fill="{c}"/>',
        "noun": f'<rect x="6" y="6" width="36" height="36" rx="6" fill="{c}"/><path d="M15 34 V14 L33 34 V14" fill="none" stroke="#fff" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"/>',
    }
    return _s(I[name], cls=cls)


def arrow_r(c=RASP, w=22, h=12, cls="ar"):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true"><path d="M1 {h/2} H{w-5} M{w-10} 1.5 L{w-1} {h/2} L{w-10} {h-1.5}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def arrow_d(c=RASP, cls="dn"):
    return f'<svg class="{cls}" viewBox="0 0 10 16" aria-hidden="true"><path d="M5 1 V14 M1.5 9.5 L5 14.5 L8.5 9.5" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def dots(level):
    cs = "".join(
        f'<circle cx="{4 + i * 8}" cy="4" r="3.2" fill="{"#C2185B" if i < level else "#f3d3df"}"/>' for i in range(5)
    )
    return f'<svg class="dots" viewBox="0 0 40 8" role="img" aria-label="{level}/5">{cs}</svg>'


# ---------------------------------------------------------------- layout helpers
def accent(key):
    if key in TOPIC:
        return TOPIC[key]
    return (RASP, DARK, PALE)


def style_for(key):
    a, d, p = accent(key)
    return f"--ac:{a};--dark:{d};--pale:{p};--edge:{a}66"


def sheet(n, title, sub, key, body, icon="book", gap=None):
    a, d, p = accent(key)
    return (
        f'<section class="sheet" id="p{n}" style="{style_for(key)}{";gap:%smm" % gap if gap else ""}">'
        f'<header class="head" style="background:{a}"><span class="hnum" style="color:{a}">{pn(n)}</span>'
        f'<h1>{fa(title)}<div class="sub">{esc(sub)}</div></h1><span class="hic">{ic(icon, a, d)}</span></header>'
        f'{body}<footer class="foot"><span>{de("Starten wir! A2 · Lektion 6: Trends & mehr", "ltr")}</span><span>صفحهٔ {pn(n)} از ۱۴</span></footer></section>'
    )


def explain(items, key="rasp", icon="bulb"):
    lis = "".join(f"<li>{fa(i)}</li>" for i in items)
    return f'<div class="fa-explain"><div class="fe-tag">{ic(icon, accent(key)[0], accent(key)[1])}<span>در یک نگاه</span></div><ul>{lis}</ul></div>'


def why(text, label="چرا؟"):
    return f'<div class="why">{ic("bulb")}<div><b>«{label}»</b> {fa(text)}</div></div>'


def pit(text):
    return f'<div class="pit">{ic("warn")}<div><b>اشتباه رایج:</b> {fa(text)}</div></div>'


def dia(title, body, cls=""):
    return f'<section class="v2-diagram {cls}"><h3>{fa(title)}</h3>{body}</section>'


def examples_html(topic, n=None):
    ex = GRAM[topic]["examples"][:n]
    rows = "".join(f'<tr><td class="l">{de(e["de"])}</td><td>{fa(e["fa"])}</td></tr>' for e in ex)
    return f'<table class="tb"><tbody>{rows}</tbody></table>'


# ================================================================= PAGES
def p1():
    hero = (
        '<div class="hero"><div class="ht"><h1>Starten wir! A2</h1><h2>Lektion 6 · Trends &amp; mehr</h2>'
        '<p>جزوهٔ مرور درس ششم: ساده، تصویری و پر از نمودار. با هر صفحه یک قدم جلو می‌روی.</p></div>'
        f'<div class="art">{ic("spray", "#C2185B", "#880E4F")}{ic("rucksack", "#EF6C00", "#8a3a00")}{ic("projector", "#3949AB", "#1A237E")}{ic("mic", "#00897B", "#00574B")}</div></div>'
    )
    ex = explain([
        "این جزوه ۱۴ صفحه دارد: دستور زبان، ایمیل، واژه‌ها، تمرین و جواب.",
        "درس ۶ چهار بخش دارد: A تا D. هر بخش یک موضوع و یک نماد دارد.",
        "پنج موضوع دستوری یاد می‌گیری. هر کدام در جزوه رنگ خودش را دارد.",
        "اول صفحه‌ها را بخوان، بعد واژه‌ها را مرور کن، آخر سؤال‌ها را جواب بده.",
    ], "rasp", "book")
    stops = [
        ("A", "spray", "Streetart", "از ترند و شهر حرف می‌زنیم و می‌گوییم چه چیزی را در شهرمان دوست داریم.", RASP, DARK),
        ("B", "rucksack", "Mit dem Rucksack", "ایمیل نیمه‌رسمی می‌نویسیم، قرار می‌گذاریم و تأخیر را توضیح می‌دهیم.", "#EF6C00", "#8a3a00"),
        ("C", "projector", "Open-Air-Kino", "از فیلم محبوب می‌گوییم و فیلم برای دیدن با هم پیدا می‌کنیم.", "#3949AB", "#1A237E"),
        ("D", "mic", "Poetry Slam", "شعر کوتاه می‌نویسیم و رفتار آدم‌های یک عکس را توصیف می‌کنیم.", "#00897B", "#00574B"),
    ]
    parts = []
    for i, (l, icn, t, d, c, dk) in enumerate(stops):
        parts.append(f'<div class="stop" style="border-color:{c}88"><span class="letter" style="background:{c}">{l}</span>{ic(icn, c, dk)}<b style="color:{dk}">{de(t)}</b><small>{fa(d)}</small></div>')
        if i < 3:
            parts.append(f'<div class="link">{arrow_r(RASP, 20, 12, "ar").replace("<path", "<g transform=\"translate(20 0) scale(-1 1)\"><path").replace("</svg>", "</g></svg>")}</div>')
    route = dia("مسیر درس: چهار ایستگاه A تا D", f'<div class="route">{"".join(parts)}</div>')
    # what you learn: bars from quiz counts
    cnt = {k: sum(1 for q in QUIZ if q["topic"] == k) for k in TOPIC}
    names = [("reflexive", "فعل‌های بازتابی", "Reflexive Verben", "mirror"), ("prep_acc", "فعل + حرف اضافه + Akk.", "Verb + Präp.", "puzzle"),
             ("dies_dat", "dies- در داتیو", "dies- im Dativ", "hand"), ("time_prep", "in و während", "Zeit", "clock"), ("verb_noun", "فعل ← اسم", "Verb → Nomen", "noun")]
    bars = []
    for k, t, g, icn in names:
        a, d, p = TOPIC[k]
        w = cnt[k] * 100 / 5
        bars.append(
            f'<div class="bar">{ic(icn, a, d)}<span>{fa(t)}</span>'
            f'<svg class="b" viewBox="0 0 100 6" preserveAspectRatio="none"><rect width="100" height="6" rx="3" fill="{p}"/><rect width="{w}" height="6" rx="3" fill="{a}"/></svg>'
            f'<span class="val">{pn(cnt[k])}</span></div>'
        )
    learn = dia("تو چه یاد می‌گیری؟ تعداد سؤال تمرین برای هر موضوع", f'<div class="bars">{"".join(bars)}</div>')
    labels = ["معرفی", "بازتابی ۱", "بازتابی ۲", "فعل+حرف ۱", "فعل+حرف ۲", "dies-", "in/während", "فعل←اسم", "ایمیل", "واژه ۱", "واژه ۲", "سؤال", "جواب", "خلاصه"]
    cols = [RASP, "#00897B", "#00897B", "#3949AB", "#3949AB", "#EF8F00", "#2E7D32", "#7B1FA2", RASP, RASP, RASP, RASP, RASP, RASP]
    tiles = "".join(f'<div class="tile" style="--tc:{cols[i]}"><b>{pn(i + 1)}</b><small>{fa(labels[i])}</small></div>' for i in range(14))
    pm = dia("نقشهٔ جزوه: ۱۴ صفحه، هر رنگ یک موضوع", f'<div class="tiles">{tiles}</div>')
    stats = (
        f'<div class="stats"><div class="stat">{ic("book")}<div><b>{pn(len(WORDS))}</b><span>واژه</span></div></div>'
        f'<div class="stat">{ic("pencil")}<div><b>{pn(len(QUIZ))}</b><span>سؤال تمرین</span></div></div>'
        f'<div class="stat">{ic("star")}<div><b>۵</b><span>موضوع دستوری</span></div></div></div>'
    )
    st = dia("درس ششم با عدد", stats)
    return sheet(1, "درس ۶: ترند و بیشتر", "Lektion 6 · Trends & mehr", "rasp", hero + ex + route + learn + pm + st, "star", gap=4.5)


def mirror_cards():
    cards = []
    spec = [("ich", "mich", 1, "Ich freue mich."), ("du", "dich", 1, "Du freust dich."), ("er / sie / es", "sich", 1, "Er freut sich."),
            ("wir", "uns", 2, "Wir freuen uns."), ("ihr", "euch", 2, "Ihr freut euch."), ("sie / Sie", "sich", 2, "Sie freuen sich.")]
    for pr, rf, k, exs in spec:
        people = "".join(
            f'<g transform="translate({6 + i * 20} 6) scale(.36)">{ic("person", "#00897B").split(">", 1)[1].rsplit("</svg>", 1)[0]}</g>' for i in range(k)
        )
        mx = 66
        svg = (
            f'<svg class="m" viewBox="0 0 100 40" aria-hidden="true">{people}'
            f'<path d="M{6 + k * 20 - 2} 14 Q{40} 38 {48} 14" fill="none" stroke="#C2185B" stroke-width="1.6" stroke-dasharray="3 2"/>'
            f'<path d="M45 12 L48.5 15 L44 17" fill="none" stroke="#C2185B" stroke-width="1.6"/>'
            f'<g transform="translate({mx} 2) scale(.7)">{ic("mirror", "#00897B", "#00574B").split(">", 1)[1].rsplit("</svg>", 1)[0]}</g></svg>'
        )
        cards.append(f'<div class="mir">{svg}<div class="pr">{de(pr)}<span class="arrow">←</span><span class="refl">{de(rf)}</span></div><small>{de(exs)}</small></div>')
    return f'<div class="cols3">{"".join(cards)}</div>'


def p2():
    g = GRAM["reflexive"]
    ex = explain([
        "فعل بازتابی یعنی کار به خود فاعل برمی‌گردد: {{Ich freue mich}} = من خودم خوشحالم.".replace("{{", "").replace("}}", ""),
        "ضمیر بازتابی مثل آینه است: همان شخص فاعل را دوباره نشان می‌دهد.",
        "این ضمیر با هر شخص عوض می‌شود: mich، dich، sich، uns، euch، sich.",
        "در فارسی «خود» داریم، ولی در آلمانی باید ضمیر را همیشه بنویسی.",
    ], "reflexive", "mirror")
    d1 = dia("آینهٔ ضمیرها: شخص ← آینه ← ضمیر بازتابی", mirror_cards())
    rows = []
    for r in g["table"]["rows"]:
        rows.append(f'<tr><td class="l"><span class="chip" style="--cc:#00897B">{esc(r[0])}</span></td><td class="l"><span class="chip soft" style="--cc:#C2185B">{esc(r[1])}</span></td><td class="l">{de(r[2])}</td></tr>')
    d2 = dia("جدول کامل ضمیرهای بازتابی", f'<table class="tb"><thead><tr><th>شخص</th><th>ضمیر</th><th>مثال</th></tr></thead><tbody>{"".join(rows)}</tbody></table>')
    cmp = (
        f'<div class="cmp"><div class="side s1"><svg viewBox="0 0 100 40" aria-hidden="true"><g transform="translate(6 3) scale(.7)">{ic("person", "#3949AB").split(">", 1)[1].rsplit("</svg>", 1)[0]}</g>'
        f'<path d="M30 20 H62" stroke="#3949AB" stroke-width="2.4"/><path d="M56 14 L64 20 L56 26" fill="none" stroke="#3949AB" stroke-width="2.4"/>'
        f'<g transform="translate(66 3) scale(.7)">{ic("person", "#EF8F00").split(">", 1)[1].rsplit("</svg>", 1)[0]}</g></svg>'
        f'{de("Ich ärgere dich.")}<span class="sm">کار به شخص دیگر می‌رسد: من تو را اذیت می‌کنم.</span></div>'
        f'<div class="side s2"><svg viewBox="0 0 100 40" aria-hidden="true"><g transform="translate(36 3) scale(.7)">{ic("person", "#00897B").split(">", 1)[1].rsplit("</svg>", 1)[0]}</g>'
        f'<path d="M30 30 Q16 38 20 18 Q22 12 36 14" fill="none" stroke="#C2185B" stroke-width="2.4"/><path d="M31 9 L37 14 L30 18" fill="none" stroke="#C2185B" stroke-width="2.4"/></svg>'
        f'{de("Ich ärgere mich.")}<span class="sm">کار به خودم برمی‌گردد: من عصبانی هستم.</span></div></div>'
    )
    d3 = dia("فرق جملهٔ عادی و جملهٔ بازتابی", cmp)
    w = why("چون ضمیر باید همان کسی باشد که کار را انجام می‌دهد. اگر بگویی Ich freue dich، یعنی «من تو را خوشحال می‌کنم». برای «من خوشحالم» باید بگویی Ich freue mich.")
    return sheet(2, "فعل‌های بازتابی ۱: آینهٔ ضمیر", "Reflexive Verben (1)", "reflexive", ex + d1 + d2 + d3 + w, "mirror", gap=4)


def p3():
    g = GRAM["reflexive"]
    ex = explain([
        "فعل در جملهٔ خبری جای دوم است. ضمیر بازتابی بعد از فعل می‌آید.",
        "در سؤال بله/نه فعل اول است، بعد فاعل، بعد ضمیر بازتابی.",
        "با فعل کمکی (muss، habe) ضمیر کنار فاعل می‌ماند.",
        "احساس‌ها را با چهره یاد بگیر: sich freuen، sich ärgern، sich fühlen …",
    ], "reflexive", "face_happy")

    def slots(items):
        cls = {"who": "sl-who", "verb": "sl-verb", "ref": "sl-ref", "rest": "sl-rest", "end": "sl-end"}
        parts = []
        for i, (kind, txt, lab) in enumerate(items, 1):
            parts.append(f'<div class="slot {cls[kind]}"><i>{i}</i>{esc(txt)}<small>{lab}</small></div>')
        return f'<div class="slots">{"".join(parts)}</div>'

    rows = [
        ("خبری", [("who", "Ich", "فاعل"), ("verb", "freue", "فعل"), ("ref", "mich", "بازتابی"), ("rest", "auf das Kino", "ادامه")]),
        ("سؤال", [("verb", "Freust", "فعل"), ("who", "du", "فاعل"), ("ref", "dich", "بازتابی"), ("rest", "auf das Kino?", "ادامه")]),
        ("فعل کمکی", [("who", "Ich", "فاعل"), ("verb", "muss", "کمکی"), ("ref", "mich", "بازتابی"), ("end", "beeilen", "مصدر آخر")]),
        ("گذشته", [("who", "Ich", "فاعل"), ("verb", "habe", "کمکی"), ("ref", "mich", "بازتابی"), ("end", "geärgert", "قسمت آخر")]),
    ]
    sr = "".join(f'<div class="slotrow"><div class="lab">{fa(l)}</div>{slots(s)}</div>' for l, s in rows)
    d1 = dia("جای کلمه‌ها در جمله: فعل همیشه سر جایش است", sr)
    faces = [
        ("face_happy", "sich freuen", "Ich freue mich über das Geschenk.", "خوشحال بودن"),
        ("face_angry", "sich ärgern", "Er ärgert sich über den Lärm.", "عصبانی شدن"),
        ("face_tired", "sich fühlen", "Ich fühle mich müde.", "احساس کردن"),
        ("face_worry", "sich beschweren", "Sie beschweren sich über das Essen.", "شکایت کردن"),
        ("face_sad", "sich entschuldigen", "Ich entschuldige mich.", "عذرخواهی کردن"),
        ("face_bored", "sich langweilen", "Du langweilst dich im Kino.", "حوصله‌ام سر رفتن"),
    ]
    fc = "".join(f'<div class="face">{ic(i)}<span class="de">{esc(v)}</span><span class="fa">{fa(m)}</span><span class="ex">{de(s, "ltr")}</span></div>' for i, v, s, m in faces)
    d2 = dia("چهره‌های احساس: شش فعل بازتابی", f'<div class="cols3">{fc}</div>')
    refl = [w for w in WORDS if w["de"].startswith("sich ")]
    chips = "".join(f'<span class="chip soft" style="--cc:#00897B;margin:.4mm">{esc(w["de"])}</span>' for w in refl)
    d3 = dia(f"{len(refl)} فعل بازتابی این درس", f'<div style="direction:ltr;text-align:center;line-height:1.9">{chips}</div>')
    d4 = dia("جمله‌های نمونه", examples_html("reflexive", 5))
    return sheet(3, "فعل‌های بازتابی ۲: جای ضمیر و احساس‌ها", "Reflexive Verben (2)", "reflexive", ex + d1 + d2 + d4 + pit(g["pitfall"]), "face_happy", gap=4)


PREPCOL = {"auf": "#1E88E5", "über": "#2E9E4F", "an": "#EF6C00", "für": "#E53935"}


def p4():
    g = GRAM["prep_acc"]
    ex = explain([
        "بعضی فعل‌ها یک حرف اضافهٔ ثابت دارند: {{warten auf}}، {{denken an}}.".replace("{{", "").replace("}}", ""),
        "فعل و حرف اضافه را با هم یاد بگیر، مثل یک بستهٔ دو تکه.",
        "بعد از حرف اضافه، اسم در حالت آکوزاتیو (Akk.) است: der → den.",
        "چهار حرف اضافه کافی است: auf، über، an، für.",
    ], "prep_acc", "puzzle")
    rows = g["table"]["rows"]
    n = len(rows)
    order = [3, 7, 1, 5, 0, 8, 2, 6, 4]  # shuffled target positions
    verbs = "".join(f'<div class="vb">{de(r[0] + (" " if False else ""))}</div>' for r in rows)
    preps = [None] * n
    for i, r in enumerate(rows):
        preps[order[i]] = r[1]
    pcol = "".join(f'<div class="pp" style="background:{PREPCOL[p]}">{de(p)}</div>' for p in preps)
    H = n * 6.8 + n * 0.9
    lines = []
    rh = 6.8 + 0.9
    for i, r in enumerate(rows):
        y1 = i * rh + rh / 2
        y2 = order[i] * rh + rh / 2
        lines.append(f'<path d="M0 {y1:.1f} C14 {y1:.1f} 14 {y2:.1f} 28 {y2:.1f}" fill="none" stroke="{PREPCOL[r[1]]}" stroke-width="1.6" vector-effect="non-scaling-stroke"/>')
        lines.append(f'<circle cx="1.2" cy="{y1:.1f}" r="1.2" fill="{PREPCOL[r[1]]}"/><circle cx="26.8" cy="{y2:.1f}" r="1.2" fill="{PREPCOL[r[1]]}"/>')
    mid = f'<div><svg class="lines" viewBox="0 0 28 {H:.1f}" preserveAspectRatio="none" aria-hidden="true">{"".join(lines)}</svg></div>'
    # verbs: need the verb word with the 'sich' form
    d1 = dia("وصل کن: هر فعل را به حرف اضافهٔ خودش برسان", f'<div class="match" style="direction:ltr"><div class="col">{verbs}</div>{mid}<div class="col">{pcol}</div></div>')
    trs = []
    for r in rows:
        c = PREPCOL[r[1]]
        trs.append(f'<tr><td class="l">{de(r[0])}</td><td class="l"><span class="chip" style="--cc:{c}">{esc(r[1])}</span></td><td>{fa(r[2])}</td><td class="l">{de(r[3])}</td></tr>')
    d2 = dia("جدول رنگی: رنگ هر حرف اضافه ثابت است", f'<table class="tb"><thead><tr><th>فعل</th><th>حرف</th><th>معنی</th><th>مثال</th></tr></thead><tbody>{"".join(trs)}</tbody></table>')
    # freuen auf vs über timeline
    t = (
        '<svg class="tl" viewBox="0 0 400 54" aria-hidden="true"><line x1="10" y1="30" x2="390" y2="30" stroke="#999" stroke-width="2"/><path d="M382 24 L392 30 L382 36" fill="none" stroke="#999" stroke-width="2"/>'
        '<circle cx="200" cy="30" r="6" fill="#3949AB"/><text x="200" y="52" font-size="10" text-anchor="middle" font-family="Vazirmatn" fill="#1A237E">الان</text>'
        '<path d="M180 30 Q120 4 60 28" fill="none" stroke="#2E9E4F" stroke-width="2.4" stroke-dasharray="4 3"/><path d="M66 20 L58 28 L68 33" fill="none" stroke="#2E9E4F" stroke-width="2.4"/>'
        '<path d="M220 30 Q280 4 340 28" fill="none" stroke="#1E88E5" stroke-width="2.4"/><path d="M332 20 L341 28 L330 33" fill="none" stroke="#1E88E5" stroke-width="2.4"/>'
        '<text x="62" y="14" font-size="11" font-weight="700" text-anchor="middle" fill="#2E9E4F" font-family="Vazirmatn">sich freuen über</text><text x="338" y="14" font-size="11" font-weight="700" text-anchor="middle" fill="#1E88E5" font-family="Vazirmatn">sich freuen auf</text>'
        '<text x="62" y="48" font-size="10" text-anchor="middle" fill="#2E9E4F" font-family="Vazirmatn">گذشته/حال</text><text x="338" y="48" font-size="10" text-anchor="middle" fill="#1E88E5" font-family="Vazirmatn">آینده</text></svg>'
    )
    d3 = dia("{{sich freuen}}: auf برای آینده و über برای حال یا گذشته".replace("{{", "").replace("}}", ""),
             t + f'<div class="row sm" style="margin-top:.5mm"><div>{de("Ich freue mich auf den Urlaub.")}<br>{fa("از الان برای تعطیلات ذوق دارم.")}</div><div>{de("Ich freue mich über das Geschenk.")}<br>{fa("از هدیه خوشحالم.")}</div></div>')
    w = why("حرف اضافه‌های آلمانی را نمی‌شود از فارسی حدس زد. مثلاً در فارسی می‌گوییم «منتظر اتوبوس»، اما در آلمانی «auf» لازم است. پس فعل را همراه حرف اضافه یاد بگیر.")
    return sheet(4, "فعل + حرف اضافه + آکوزاتیو ۱", "Verben mit Präposition + Akkusativ (1)", "prep_acc", ex + d1 + d2 + d3 + w, "puzzle")


def p5():
    g = GRAM["prep_acc"]
    ex = explain([
        "برای سؤال دربارهٔ چیز: {{wo}} + حرف اضافه، مثل {{Worauf?}} و {{Woran?}}.".replace("{{", "").replace("}}", ""),
        "قبل از حرف صدادار یک r می‌آید: wo + r + auf = worauf.",
        "برای آدم: حرف اضافه + {{wen}}، مثل {{Auf wen?}}.".replace("{{", "").replace("}}", ""),
        "در جواب می‌توانی {{da + حرف اضافه}} بگویی: darauf، daran، darüber.".replace("{{", "").replace("}}", ""),
    ], "prep_acc", "bubble")

    def qrows(items, color_key):
        out = []
        for q, a in items:
            out.append(f'<div class="qrow"><span class="q" style="--qc:{PREPCOL[color_key[q.split()[0] if " " in q else q]]}">{esc(q)}</span><span class="a">{esc(a)}</span></div>')
        return "".join(out)

    things = [("Worauf", "Worauf wartest du? – Auf den Bus."), ("Woran", "Woran denkst du? – An den Urlaub."), ("Worüber", "Worüber sprecht ihr? – Über den Film."), ("Wofür", "Wofür interessierst du dich? – Für Kunst.")]
    people = [("Auf wen", "Auf wen wartest du? – Auf meinen Bruder."), ("An wen", "An wen denkst du? – An meine Mutter."), ("Über wen", "Über wen spricht sie? – Über den Künstler."), ("Für wen", "Für wen interessiert er sich? – Für den Schauspieler.")]
    key = {"Worauf": "auf", "Woran": "an", "Worüber": "über", "Wofür": "für", "Auf": "auf", "An": "an", "Über": "über", "Für": "für"}

    def rows(items):
        return "".join(
            f'<div class="qrow"><span class="q" style="--qc:{PREPCOL[key[q.split()[0]]]}">{esc(q + "?")}</span><span class="a">{esc(a.split("? ", 1)[1] if False else a)}</span></div>'
            for q, a in items
        )

    d1 = dia(
        "کلمهٔ پرسشی: برای چیز و برای آدم",
        f'<div class="cols2"><div class="qw th"><h4>{ic("noun", "#3949AB")}برای چیز (Sache)</h4>{rows(things)}</div>'
        f'<div class="qw pe"><h4>{ic("person", "#EF8F00")}برای آدم (Person)</h4>{rows(people)}</div></div>',
    )
    # da- diagram
    pairs = [("auf", "darauf"), ("an", "daran"), ("über", "darüber"), ("für", "dafür")]
    cells = "".join(
        f'<div class="card4" style="--c:{PREPCOL[a]}"><span class="de">{esc(a)}</span>{arrow_d(PREPCOL[a])}<span class="de" style="font-size:12pt">{esc(b)}</span></div>' for a, b in pairs
    )
    d2 = dia("جواب کوتاه با da-: حرف اضافه ← darauf، daran …", f'<div class="cols4">{cells}</div><div class="sm" style="margin-top:.8mm;text-align:center">{de("Freust du dich auf das Kino? – Ja, ich freue mich darauf.")}</div>')
    dl = [
        [("a", "Worauf freust du dich?"), ("b", "Ich freue mich auf das Open-Air-Kino. Und du?"), ("a", "Ich freue mich auf den Poetry Slam.")],
        [("a", "Warum ärgerst du dich?"), ("b", "Ich ärgere mich über die Verspätung."), ("a", "Der Zug kommt wirklich oft zu spät!")],
        [("a", "Erinnerst du dich an den Sommer?"), ("b", "Ja, ich denke oft an die Reise."), ("a", "Ich auch. Sie war toll!")],
    ]
    dls = "".join(f'<div class="dlg">{"".join(f"<div class=\"bub {s}\">{esc(t)}</div>" for s, t in d)}</div>' for d in dl)
    d3 = dia("سه گفت‌وگوی کوتاه", f'<div class="cols3">{dls}</div>')
    d4 = dia("جمله‌های نمونه", examples_html("prep_acc", 5))
    return sheet(5, "فعل + حرف اضافه + آکوزاتیو ۲: سؤال و گفت‌وگو", "Fragen und Dialoge", "prep_acc", ex + d1 + d2 + d3 + d4 + pit(g["pitfall"]), "bubble", gap=3)


def p6():
    g = GRAM["dies_dat"]
    ex = explain([
        "{{dies-}} یعنی «این». پایانش مثل پایان {{der / die / das}} عوض می‌شود.".replace("{{", "").replace("}}", ""),
        "بعد از mit، bei، von، zu، aus، nach حالت داتیو داریم.",
        "داتیو: der → diesem، die → dieser، das → diesem، جمع → diesen.",
        "در جمع، به اسم هم یک n اضافه می‌شود: mit diesen Freunden.",
    ], "dies_dat", "hand")
    items = [("m", "der Rucksack", "dieser", "diesem", "مذکر", "mit diesem Rucksack"), ("f", "die Stadt", "diese", "dieser", "مؤنث", "in dieser Stadt"),
             ("n", "das Wetter", "dieses", "diesem", "خنثی", "bei diesem Wetter"), ("p", "die Freunde", "diese", "diesen", "جمع", "mit diesen Freunden")]
    cards = "".join(
        f'<div class="tfc" style="--c:{GENDER[k]}"><span class="g">{fa(t)}</span><span class="de">{esc(a)}</span>{arrow_d(GENDER[k])}'
        f'<span class="pill soft de">{esc(n_)}</span>{arrow_d(GENDER[k])}<span class="pill de">{esc(d_)}</span><span class="ex">{esc(e)}</span></div>'
        for k, a, n_, d_, t, e in items
    )
    d1 = dia("تبدیل: آرتیکل ← dies- در نومیناتیو ← dies- در داتیو", f'<div class="tf">{cards}</div>')
    cmp = (
        f'<div class="cmp"><div class="side s1"><span class="sm">Nominativ · {fa("فاعل")}</span>'
        f'<div class="de">Dieser<span style="color:#1E88E5"> </span>Film ist toll.</div>'
        f'<svg viewBox="0 0 100 10" aria-hidden="true" style="height:7mm"><rect x="6" y="2" width="30" height="6" rx="3" fill="#1E88E5"/><rect x="40" y="2" width="54" height="6" rx="3" fill="#dce6f5"/></svg>'
        f'<span class="sm">پایان: {de("-er")}</span></div>'
        f'<div class="side s2"><span class="sm">Dativ · {fa("بعد از in")}</span>'
        f'<div class="de">In diesem Film spielt ein Hund.</div>'
        f'<svg viewBox="0 0 100 10" aria-hidden="true" style="height:7mm"><rect x="6" y="2" width="40" height="6" rx="3" fill="#C2185B"/><rect x="50" y="2" width="44" height="6" rx="3" fill="#f6d2e0"/></svg>'
        f'<span class="sm">پایان: {de("-em")}</span></div></div>'
    )
    d2 = dia("مقایسه: نومیناتیو در برابر داتیو (میله طول پایان را نشان می‌دهد)", cmp)
    hs = [("m", "Mit diesem Rucksack reise ich gern.", "mit + مذکر"), ("f", "In dieser Stadt gibt es viel Streetart.", "in + مؤنث"),
          ("n", "Bei diesem Wetter bleibe ich zu Hause.", "bei + خنثی"), ("p", "Ich gehe mit diesen Freunden ins Kino.", "mit + جمع")]
    hh = "".join(f'<div class="hand" style="--c:{GENDER[k]}">{ic("hand", GENDER[k]).replace("<svg", "<svg style=\"transform:scaleX(-1)\"", 1)}<div>{de(s, "ltr")}<div class="sm">{fa(l)}</div></div></div>' for k, s, l in hs)
    d3 = dia("انگشت اشاره: چهار جملهٔ نمونه", f'<div class="cols2">{hh}</div>')
    rows = []
    for r in g["table"]["rows"][:2]:
        rows.append("<tr>" + f'<td><b>{fa(r[0])}</b></td>' + "".join(f'<td class="l" style="color:{c};font-weight:700">{esc(x)}</td>' for x, c in zip(r[1:], [GENDER["m"], GENDER["f"], GENDER["n"], GENDER["p"]])) + "</tr>")
    d4 = dia("جدول خلاصه", f'<table class="tb"><thead><tr><th></th><th>maskulin</th><th>feminin</th><th>neutral</th><th>Plural</th></tr></thead><tbody>{"".join(rows)}</tbody></table>')
    chips = "".join(f'<span class="chip" style="--cc:#EF8F00">{esc(p)}</span>' for p in ["mit", "bei", "von", "zu", "aus", "nach", "in (wo?)", "an (wo?)"])
    d5 = dia("حرف اضافه‌هایی که داتیو می‌خواهند", f'<div class="ends" style="justify-content:center">{chips}</div>')
    w = why("حرف اضافه مثل mit به اسم «نقش» می‌دهد. در داتیو نشانهٔ نقش در پایان کلمه است (-em، -er، -en). پس اگر dies- را بدون پایان درست بگذاری، شنونده نقش را نمی‌فهمد.")
    return sheet(6, "dies- در حالت داتیو", "dieser, diese, dieses im Dativ", "dies_dat", ex + d1 + d2 + d3 + d5 + w + pit(g["pitfall"]), "hand", gap=5)


def p7():
    g = GRAM["time_prep"]
    ex = explain([
        "{{in}} با داتیو: {{im Sommer}}، {{in der Pause}}. یعنی «در» یک زمان.".replace("{{", "").replace("}}", ""),
        "in + مدت یعنی «بعد از این مدت»: {{in einer Stunde}} = یک ساعت دیگر.".replace("{{", "").replace("}}", ""),
        "{{während}} با ژنتیو: {{während des Films}} = در طول فیلم.".replace("{{", "").replace("}}", ""),
        "در حرف زدن گاهی {{während dem Film}} هم می‌شنوی.".replace("{{", "").replace("}}", ""),
    ], "time_prep", "clock")
    tl = (
        '<svg class="tl" viewBox="0 0 400 96" aria-hidden="true"><line x1="8" y1="52" x2="392" y2="52" stroke="#777" stroke-width="2.4"/><path d="M382 45 L393 52 L382 59" fill="none" stroke="#777" stroke-width="2.4"/>'
        '<circle cx="40" cy="52" r="6" fill="#2E7D32"/><text x="40" y="72" font-size="11" text-anchor="middle" font-family="Vazirmatn" font-weight="700" fill="#1B5E20">jetzt</text>'
        '<path d="M44 44 Q100 6 150 44" fill="none" stroke="#EF8F00" stroke-width="2.6" stroke-dasharray="5 3"/><path d="M142 34 L151 44 L139 47" fill="none" stroke="#EF8F00" stroke-width="2.6"/>'
        '<circle cx="150" cy="52" r="6" fill="#EF8F00"/><text x="150" y="72" font-size="11" text-anchor="middle" font-family="Vazirmatn" font-weight="700" fill="#8A4B00">in einer Stunde</text><text x="94" y="14" font-size="10" text-anchor="middle" font-family="Vazirmatn" fill="#8A4B00">یک ساعت دیگر</text>'
        '<circle cx="224" cy="52" r="6" fill="#1E88E5"/><text x="224" y="72" font-size="11" text-anchor="middle" font-family="Vazirmatn" font-weight="700" fill="#1565C0">in der Pause</text><text x="224" y="34" font-size="10" text-anchor="middle" font-family="Vazirmatn" fill="#1565C0">یک لحظه</text>'
        '<rect x="262" y="40" width="120" height="24" rx="12" fill="#7B1FA2" opacity=".9"/><text x="322" y="56" font-size="11" text-anchor="middle" font-family="Vazirmatn" font-weight="700" fill="#fff">während des Films</text>'
        '<path d="M262 28 V36 M382 28 V36 M262 32 H382" stroke="#7B1FA2" stroke-width="2" fill="none"/><text x="322" y="22" font-size="10" text-anchor="middle" font-family="Vazirmatn" fill="#4A148C">در طول یک رویداد</text>'
        '<text x="322" y="88" font-size="10" text-anchor="middle" font-family="Vazirmatn" fill="#4A148C">شروع ← پایان</text></svg>'
    )
    d1 = dia("محور زمان: نقطه در برابر مدت", tl)
    cards = [("sun", "im Sommer", "در تابستان", "#EF8F00"), ("calendar", "im Mai", "در ماه مه", "#2E7D32"), ("clock", "in einer Stunde", "یک ساعت دیگر", "#1E88E5"),
             ("cup", "in der Pause", "در زنگ تفریح", "#8E24AA"), ("clap", "während des Films", "در طول فیلم", "#7B1FA2"), ("rucksack", "während der Reise", "در طول سفر", "#E53935")]
    cs = "".join(f'<div class="card4" style="--c:{c}">{ic(i, c)}<span class="de">{esc(t)}</span><span class="sm">{fa(f)}</span></div>' for i, t, f, c in cards)
    d2 = dia("کارت‌های زمان", f'<div class="cols3">{cs}</div>')
    gen = (
        '<div class="cols4">'
        + "".join(
            f'<div class="tfc" style="--c:{GENDER[k]}"><span class="g">{fa(t)}</span><span class="de">{esc(a)}</span>{arrow_d(GENDER[k])}<span class="pill de">{esc(b)}</span><span class="ex">{esc(e)}</span></div>'
            for k, t, a, b, e in [("m", "مذکر", "der Film", "des Films", "während des Films"), ("f", "مؤنث", "die Reise", "der Reise", "während der Reise"), ("n", "خنثی", "das Konzert", "des Konzerts", "während des Konzerts"), ("p", "جمع", "die Ferien", "der Ferien", "während der Ferien")]
        )
        + "</div>"
    )
    d3 = dia("آرتیکل بعد از während (ژنتیو): به اسم مذکر و خنثی s هم اضافه می‌شود", gen)
    d4 = dia("جدول خلاصه", f'<table class="tb"><thead><tr><th>حرف</th><th>حالت</th><th>معنی</th><th>مثال</th></tr></thead><tbody>'
             + "".join(f'<tr><td class="l"><span class="chip" style="--cc:#2E7D32">{esc(r[0])}</span></td><td class="l">{esc(r[1])}</td><td>{fa(r[2])}</td><td class="l">{de(r[3])}</td></tr>' for r in g["table"]["rows"]) + "</tbody></table>")
    d5 = dia("جمله‌های نمونه", examples_html("time_prep", 2))
    w = why("هر دو در فارسی «در» هستند، اما در آلمانی کار متفاوت دارند: in برای یک نقطه یا فصل است و während برای مدتِ یک رویداد. اگر بپرسی «کِی؟» و جواب یک لحظه است، in می‌گذاری.")
    return sheet(7, "حرف اضافهٔ زمان: in و während", "Temporale Präpositionen", "time_prep", ex + d1 + d2 + d3 + d5 + w + pit(g["pitfall"]), "clock", gap=2.4)


def machine(inp, label, out, color, art_color, note):
    return (
        f'<svg class="mach" viewBox="0 0 300 62" aria-hidden="true">'
        f'<rect x="4" y="44" width="292" height="7" rx="3.5" fill="#cfcfcf"/>'
        + "".join(f'<circle cx="{x}" cy="56" r="3.6" fill="#8d8d8d"/>' for x in range(14, 296, 18))
        + f'<rect x="4" y="8" width="58" height="30" rx="7" fill="#fff" stroke="#666" stroke-width="2"/><text x="33" y="27.5" font-size="11.5" font-weight="700" text-anchor="middle" font-family="Vazirmatn" fill="#333">{esc(inp)}</text>'
        f'<path d="M65 23 H75" stroke="{color}" stroke-width="2.6"/><path d="M70 18 L76 23 L70 28" fill="none" stroke="{color}" stroke-width="2.6"/>'
        f'<rect x="79" y="2" width="92" height="42" rx="7" fill="{color}"/>'
        f'<text x="125" y="28" font-size="12" font-weight="700" text-anchor="middle" font-family="Vazirmatn" fill="#fff">{esc(label)}</text>'
        f'<path d="M174 23 H184" stroke="{color}" stroke-width="2.6"/><path d="M179 18 L185 23 L179 28" fill="none" stroke="{color}" stroke-width="2.6"/>'
        f'<rect x="188" y="8" width="108" height="30" rx="7" fill="{art_color}"/><text x="242" y="27.5" font-size="12" font-weight="700" text-anchor="middle" font-family="Vazirmatn" fill="#fff">{esc(out)}</text></svg>'
    )


def p8():
    g = GRAM["verb_noun"]
    ex = explain([
        "از فعل می‌توانی اسم بسازی. دو راه ساده داریم.",
        "راه ۱: {{das}} + مصدر. مثال: malen ← das Malen. این اسم خنثی است.".replace("{{", "").replace("}}", ""),
        "راه ۲: ریشهٔ فعل + {{-ung}}. مثال: erinnern ← die Erinnerung. این اسم همیشه مؤنث است.".replace("{{", "").replace("}}", ""),
        "اسم‌ها در آلمانی حرف اول بزرگ دارند.",
    ], "verb_noun", "noun")
    m1 = machine("malen", "das + Infinitiv", "das Malen", "#2E9E4F", "#2E9E4F", "")
    d1 = dia("ماشین ۱: فعل ← das + مصدر ← اسم خنثی", m1 + f'<div class="sm" style="text-align:center">{de("Das Malen macht mir Spaß.")}</div>')
    m2 = machine("erinnern", "Stamm + -ung", "die Erinnerung", "#E53935", "#E53935", "")
    d2 = dia("ماشین ۲: فعل ← ریشه + ung ← اسم مؤنث", m2 + f'<div class="sm" style="text-align:center">{de("Das ist eine schöne Erinnerung.")}</div>')
    ns = [r for r in g["table"]["rows"]]
    das = "".join(f"<span>{esc(r[1])}</span>" for r in ns if r[2].startswith("das"))
    die = "".join(f"<span>{esc(r[1])}</span>" for r in ns if r[2].startswith("die"))
    d3 = dia("نمودار رنگ آرتیکل: سبز = das، قرمز = die", f'<div class="achart"><div class="acol" style="--c:#2E9E4F"><h4>{ic("noun", "#2E9E4F")}das (خنثی)</h4><div class="chips">{das}</div></div><div class="acol" style="--c:#E53935"><h4>{ic("noun", "#E53935")}die (مؤنث)</h4><div class="chips">{die}</div></div></div>')
    trs = "".join(f'<tr><td class="l">{de(r[0])}</td><td class="l"><span class="chip" style="--cc:{"#2E9E4F" if r[2].startswith("das") else "#E53935"}">{esc(r[1])}</span></td><td class="l">{esc(r[3])}</td></tr>' for r in ns)
    d4 = dia("جدول فعل ← اسم", f'<table class="tb"><thead><tr><th>Verb</th><th>Nomen</th><th>Regel</th></tr></thead><tbody>{trs}</tbody></table>')
    d5 = dia("جمله‌های نمونه", examples_html("verb_noun", 5))
    w = why("در فارسی اسم جنسیت ندارد، پس شکل اسم کمک نمی‌کند. در آلمانی پایان کلمه به تو می‌گوید: هر اسم با -ung مؤنث است. این یک قاعدهٔ مطمئن است و کلی وقت صرفه‌جویی می‌کند.")
    return sheet(8, "ساختن اسم از فعل", "Wortbildung: Verb → Nomen", "verb_noun", ex + f'<div class="cols2">{d1}{d2}</div>' + d3 + d5 + w + pit(g["pitfall"]), "noun", gap=5)


def p9():
    ex = explain([
        "ایمیل نیمه‌رسمی چهار بخش دارد: سلام، دلیل، قرار، خداحافظی.",
        "برای کسی که کم می‌شناسی بنویس: {{Liebe Frau Becker}} یا {{Sehr geehrter Herr Keller}}.".replace("{{", "").replace("}}", ""),
        "قرار را با {{vereinbaren}} می‌گذاریم، با {{bestätigen}} تأیید می‌کنیم.".replace("{{", "").replace("}}", ""),
        "اگر نشد، {{verschieben}} (عقب انداختن) یا {{absagen}} (لغو کردن).".replace("{{", "").replace("}}", ""),
    ], "rasp", "envelope")
    mail = (
        '<div class="mail"><div class="bar2"><span>An: <b>f.becker@example.de</b></span><span>Betreff: <b>Termin am Donnerstag</b></span></div>'
        '<div class="seg s1">Liebe Frau Becker,</div>'
        '<div class="seg s2">ich schreibe Ihnen, weil ich mich am Donnerstag leider verspäten werde.</div>'
        '<div class="seg s3">Können wir uns um 15 Uhr statt um 14 Uhr treffen?</div>'
        '<div class="seg s4">Bitte bestätigen Sie den neuen Termin kurz. Vielen Dank!</div>'
        '<div class="seg s6">Viele Grüße<br>Sara Rahimi</div></div>'
    )
    labs = "".join(
        f'<div class="lab" style="--c:{c}"><b>{t}</b> {fa(d)}</div>'
        for t, d, c in [("Anrede", "سلام و احترام: Liebe / Sehr geehrte …", "#C2185B"), ("Grund", "چرا می‌نویسی؟ با weil یا «ich möchte …».", "#1E88E5"),
                        ("Termin", "پیشنهاد روز و ساعت را بده.", "#EF8F00"), ("Bitte", "از او بخواه جواب بدهد: bestätigen.", "#2E9E4F"), ("Gruß", "پایان: Viele Grüße + اسم تو.", "#8E24AA")]
    )
    d1 = dia("کالبد یک ایمیل نیمه‌رسمی", f'<div class="mailwrap">{mail}<div class="labs">{labs}</div></div>')

    def node(t, txt, c):
        return f'<div class="fnode" style="--c:{c}"><b>{fa(t)}</b><span class="de">{esc(txt)}</span></div>'

    fl = (
        '<div class="cols3">'
        f'<div class="flow">{node("۱. قرار گذاشتن", "Können wir uns am Montag treffen?", "#1E88E5")}<div class="fdown">{arrow_d("#1E88E5")}</div>{node("۲. تأیید", "Der Termin passt mir gut. Ich bestätige ihn.", "#2E9E4F")}<div class="fdown">{arrow_d("#2E9E4F")}</div><div class="fnode dec"><b>{fa("آیا همه چیز خوب است؟")}</b></div></div>'
        f'<div class="flow"><div class="fnode dec" style="border-color:#2E9E4F"><b style="color:#2E9E4F">{ic("check")}{fa("بله")}</b><span class="de">Bis Montag! Bis dann!</span></div><div class="fdown">{arrow_d("#EF8F00")}</div>{node("نه: عقب بینداز", "Leider muss ich den Termin verschieben.", "#EF8F00")}<div class="fdown">{arrow_d("#E53935")}</div>{node("یا لغو کن", "Ich muss den Termin leider absagen.", "#E53935")}</div>'
        f'<div class="flow">{node("تأخیر توضیح بده", "Der Zug hat zehn Minuten Verspätung.", "#8E24AA")}{node("عذرخواهی کن", "Entschuldigung für die Verspätung.", "#8E24AA")}{node("زمان جدید", "Ich bin um zehn nach drei da.", "#8E24AA")}</div></div>'
    )
    d2 = dia("نمودار گام‌ها: قرار ← تأیید ← عقب انداختن یا لغو", fl)
    ph = [("hourglass", "Ich verspäte mich um zehn Minuten.", "ده دقیقه دیر می‌رسم."), ("pin", "Ich bin gleich da.", "همین الان می‌رسم."), ("envelope", "Ich schreibe Ihnen, weil …", "برایتان می‌نویسم چون …"), ("heart", "Vielen Dank für Ihre Hilfe.", "از کمکتان بسیار ممنونم.")]
    pc = "".join(f'<div class="card4" style="--c:#C2185B">{ic(i)}<span class="sm" style="direction:ltr;font-weight:700;color:#880E4F">{esc(d_)}</span><span class="sm">{fa(f)}</span></div>' for i, d_, f in ph)
    d3 = dia("جمله‌های آماده برای هر موقعیت", f'<div class="cols4">{pc}</div>')
    cl = [("Anrede ✓", "#C2185B"), ("Grund ✓", "#1E88E5"), ("Termin ✓", "#EF8F00"), ("Gruß ✓", "#8E24AA")]
    ch = "".join(f'<div class="check">{ic("check")}<span>{esc(t)}</span></div>' for t, c in cl)
    d4 = dia("قبل از فرستادن چک کن", f'<div class="cols4" style="direction:ltr">{ch}</div>')
    w = why("ایمیل نیمه‌رسمی بین «دوستانه» و «اداری» است. با Sie و یک سلام مؤدبانه می‌نویسی، اما کوتاه و روشن. هر بخش یک کار دارد و خواننده سریع می‌فهمد چه می‌خواهی.")
    return sheet(9, "ارتباط: ایمیل و قرار", "E-Mail, Termin, Verspätung", "rasp", ex + d1 + d2 + d3 + d4 + w, "envelope")


def vocab_entries(group):
    ws = [w for w in WORDS if w["group"] == group]
    ga, gb, gd = GROUPS[group][2], GROUPS[group][3], GROUPS[group][4]
    ent = []
    for w in ws:
        en = re.split(r"[;,/]", re.sub(r"\s*\(.*?\)", "", w["en"]))[0].strip()
        fp = [x.strip() for x in re.split(r"[،؛]", re.sub(r"\s*\(.*?\)", "", w["fa"])) if x.strip()]
        fshort = "، ".join(fp[:2]) if len("، ".join(fp[:2])) <= 24 else fp[0]
        tag = '<span class="tag">خارج از درس</span>' if w["extra"] else ""
        ent.append(
            f'<div class="ve" style="--gb:{gb};--ge:{ga}66;--gd:{gd}"><div class="l1"><span class="w">{esc(w["de"])} <small>· {esc(en)}</small></span><span class="p">{esc(fshort)}{tag}</span></div>'
            f'<div class="l2"><span class="x">{esc(w["example"])}</span>{dots(w["level"])}</div></div>'
        )
    return ws, ent


def vgroup(group):
    ws, ent = vocab_entries(group)
    t, g_de, a, b, d, icn = GROUPS[group]
    head = f'<div class="vg-h" style="--gd:{d}">{ic(icn, a, d)}<b>{fa(t)} · {esc(g_de)}</b><span class="cnt">({pn(len(ws))} واژه)</span></div>'
    return f'<section class="v2-diagram" style="--edge:{a}77">{head}<div class="vgrid">{"".join(ent)}</div></section>'


def charts():
    cnt = {k: sum(1 for w in WORDS if w["group"] == k) for k in GROUPS}
    mx = max(cnt.values())
    bars = []
    for i, (k, (t, gd_, a, b, d, icn)) in enumerate(GROUPS.items()):
        w = cnt[k] / mx * 60
        y = i * 4.8
        bars.append(
            f'<rect x="38" y="{y + .4}" width="60" height="4" rx="1.6" fill="{b}"/><rect x="38" y="{y + .4}" width="{w:.1f}" height="4" rx="1.6" fill="{a}"/>'
            f'<text x="36" y="{y + 3.6}" font-size="3.9" text-anchor="end" font-family="Vazirmatn" fill="{d}">{esc(gd_.split(" ")[0])}</text><text x="{36 + w:.1f}" y="{y + 3.6}" font-size="3.6" font-weight="700" fill="#fff" text-anchor="end" font-family="Vazirmatn">{cnt[k]}</text>'
        )
    c1 = f'<svg viewBox="0 0 100 24" style="width:100%;height:22mm" aria-hidden="true">{"".join(bars)}</svg>'
    lv = [sum(1 for w in WORDS if w["level"] == i) for i in range(1, 6)]
    m2 = max(lv)
    cols = ["#7CB342", "#C0CA33", "#FDD835", "#FB8C00", "#E53935"]
    bs = "".join(
        f'<rect x="{6 + i * 18}" y="{18 - lv[i] / m2 * 14}" width="13" height="{lv[i] / m2 * 14 + .01}" rx="1.4" fill="{cols[i]}"/><text x="{12.5 + i * 18}" y="{17 - lv[i] / m2 * 14}" font-size="3.9" font-weight="700" text-anchor="middle" font-family="Vazirmatn" fill="#333">{lv[i]}</text><text x="{12.5 + i * 18}" y="22.6" font-size="3.9" text-anchor="middle" font-family="Vazirmatn" fill="#555">{"●" * 0}{i + 1}</text>'
        for i in range(5)
    )
    c2 = f'<svg viewBox="0 0 100 24" style="width:100%;height:22mm" aria-hidden="true"><path d="M3 18.3 H98" stroke="#aaa" stroke-width=".4"/>{bs}</svg>'
    return c1, c2


def p10():
    ex = explain([
        "هر واژه: آلمانی، انگلیسی، فارسی، جمله و نقطه‌های سختی (۱ = آسان … ۵ = سخت).",
        "برچسب «خارج از درس» یعنی واژهٔ کمکی. اول جمله را بخوان، بعد واژه را به آن وصل کن.",
    ], "rasp", "book")
    c1, c2 = charts()
    d1 = dia("تعداد واژه در هر گروه", c1)
    d2 = dia("چند واژه در هر درجهٔ سختی؟", c2)
    return sheet(10, "واژه‌ها ۱: احساس و سفر", "Wortschatz (1)", "rasp", ex + f'<div class="cols2">{d1}{d2}</div>' + vgroup("feelings") + vgroup("travel"), "book", gap=.7)


def p11():
    ex = explain([
        "این صفحه واژه‌های ترند، فیلم و شعر را دارد.",
        "برچسب «خارج از درس» یعنی واژهٔ اضافی ولی مفید. هر روز پنج واژه را بلند بخوان.",
    ], "rasp", "book")
    return sheet(11, "واژه‌ها ۲: ترند، فیلم و شعر", "Wortschatz (2)", "rasp", ex + vgroup("trends") + vgroup("film") + vgroup("poetry"), "book", gap=.7)


def quiz_item(q):
    c = TOPIC[q["topic"]][0]
    return f'<div class="qq" style="--c:{c}"><span class="n">{pn(q["id"])}</span><div class="pr"><span dir="ltr">{esc(q["prompt"])}</span></div></div>'


def p12():
    ex = explain([
        "۲۰ سؤال داری. در هر جمله یک جای خالی (___) هست.",
        "دستور هر سؤال: جای خالی را با کلمهٔ درست پر کن.",
        "رنگ دایرهٔ شماره موضوع را نشان می‌دهد؛ همان رنگ جزوه.",
        "اول خودت جواب بده، بعد صفحهٔ ۱۳ را ببین.",
    ], "rasp", "pencil")
    names = {"reflexive": "فعل بازتابی", "prep_acc": "فعل + حرف اضافه", "dies_dat": "dies- در داتیو", "time_prep": "in / während", "verb_noun": "فعل ← اسم"}
    parts = []
    for k in TOPIC:
        qs = [q for q in QUIZ if q["topic"] == k]
        a = TOPIC[k][0]
        body = f'<div class="sm" style="margin-bottom:.8mm">{fa(qs[0]["instruction"])}</div><div class="qgrid">{"".join(quiz_item(q) for q in qs)}</div>'
        parts.append(f'<section class="v2-diagram" style="--edge:{a}88;--ac:{a};--dark:{TOPIC[k][1]}"><h3>{fa(names[k])} · سؤال {pn(qs[0]["id"])} تا {pn(qs[-1]["id"])}</h3>{body}</section>')
    return sheet(12, "۲۰ سؤال تمرین", "Übungen", "rasp", ex + "".join(parts), "pencil", gap=3.5)


def p13():
    ex = explain([
        "جواب هر سؤال و دلیلش را ببین؛ فقط جواب را حفظ نکن.",
        "اگر اشتباه کردی، به صفحهٔ همان رنگ برگرد.",
        "در پایین نمودار امتیاز را ببین و نتیجه‌ات را پیدا کن.",
    ], "rasp", "check")
    items = []
    for q in QUIZ:
        a, d, p = TOPIC[q["topic"]]
        items.append(
            f'<div class="ans" style="--c:{a};--cd:{d};--cb:{p}"><span class="n">{pn(q["id"])}</span><span class="a">{esc(q["answer"])}</span><span class="w">{esc(q["why"])}</span></div>'
        )
    legend = "".join(f'<span class="chip" style="--cc:{TOPIC[k][0]}">{esc(t)}</span>' for k, t in [("reflexive", "reflexiv"), ("prep_acc", "Verb+Präp."), ("dies_dat", "dies-"), ("time_prep", "in/während"), ("verb_noun", "Verb→Nomen")])
    d1 = dia("پاسخ‌نامه همراه دلیل (رنگ = موضوع)", f'<div class="ends" style="justify-content:center;margin-bottom:1mm">{legend}</div><div class="keylist">{"".join(items)}</div>')
    legend = "".join(f'<span class="chip" style="--cc:{TOPIC[k][0]}">{esc(t)}</span>' for k, t in [("reflexive", "reflexiv"), ("prep_acc", "Verb+Präp."), ("dies_dat", "dies-"), ("time_prep", "in/während"), ("verb_noun", "Verb→Nomen")])
    d2 = dia("راهنمای رنگ موضوع‌ها", f'<div class="ends" style="justify-content:center">{legend}</div>')
    steps = [("۰–۹", "دوباره صفحه‌های ۲ تا ۸", "#E53935", 10), ("۱۰–۱۴", "خوب است؛ اشتباه‌ها را مرور کن", "#FB8C00", 14), ("۱۵–۱۸", "خیلی خوب", "#7CB342", 18), ("۱۹–۲۰", "عالی!", "#2E9E4F", 20)]
    sb = "".join(
        f'<rect x="{4 + i * 24.5}" y="{26 - (i + 1) * 5.4}" width="22" height="{(i + 1) * 5.4}" rx="1.6" fill="{c}"/><text x="{15 + i * 24.5}" y="{23.6 - (i + 1) * 5.4}" font-size="3.8" font-weight="700" text-anchor="middle" font-family="Vazirmatn" fill="#333">{t}</text>'
        for i, (t, _, c, _) in enumerate(steps)
    )
    msg = "".join(f'<div class="sm" style="text-align:center;color:{c};font-weight:700">{fa(m)}</div>' for _, m, c, _ in steps)
    d3 = dia("نمودار امتیاز: تعداد جواب درست از ۲۰", f'<svg viewBox="0 0 100 28" style="width:100%;height:24mm" aria-hidden="true">{sb}</svg><div class="cols4" style="direction:ltr">{msg}</div>')
    return sheet(13, "پاسخ‌نامه و امتیاز", "Lösungen", "rasp", ex + d1 + d3, "check")


def p14():
    ex = explain([
        "این صفحه خلاصهٔ کل درس است؛ قبل از امتحان فقط همین را مرور کن.",
        "هر کادر یک موضوع است و رنگ خودش را دارد.",
        "پایین صفحه فهرست «می‌توانم …» است. هر چیزی که بلدی علامت بزن.",
    ], "rasp", "star")

    def cs(k, title, sub, body, note, icn="star"):
        a = TOPIC[k][0]
        return f'<section class="v2-diagram cs" style="--c:{a};--edge:{a}88"><h3 style="color:{a}">{ic(icn, a, TOPIC[k][1])}{fa(title)} <span class="de">{esc(sub)}</span></h3>{body}<div class="sm">{fa(note)}</div><div class="exl">{de(GRAM[k]["examples"][0]["de"], "ltr")} — {fa(GRAM[k]["examples"][0]["fa"])}</div></section>'

    refl = '<div class="mini">' + "".join(f'<span class="tg{" soft" if i % 2 else ""}">{esc(t)}</span>' for i, t in enumerate(["ich → mich", "du → dich", "er → sich", "wir → uns", "ihr → euch", "sie → sich"])) + "</div>"
    prep = '<div class="mini">' + "".join(f'<span class="tg" style="background:{c}">{esc(t)}</span>' for t, c in [("warten auf", PREPCOL["auf"]), ("denken an", PREPCOL["an"]), ("sprechen über", PREPCOL["über"]), ("sich interessieren für", PREPCOL["für"])]) + f'{arrow_r("#3949AB", 22, 12)}<span class="tg soft">+ Akk.</span></div>'
    dies = '<div class="mini">' + "".join(f'<span class="tg" style="background:{GENDER[k]}">{esc(a)} → {esc(b)}</span>' for k, a, b in [("m", "der", "diesem"), ("f", "die", "dieser"), ("n", "das", "diesem"), ("p", "die", "diesen")]) + "</div>"
    tp = '<div class="mini"><span class="tg">in + Dativ</span><span class="tg soft">im Sommer</span>' + arrow_r("#2E7D32", 22, 12) + '<span class="tg">während + Genitiv</span><span class="tg soft">des Films</span></div>'
    vn = '<div class="mini"><span class="tg">malen → das Malen</span><span class="tg" style="background:#E53935">erinnern → die Erinnerung</span></div>'
    c1 = cs("reflexive", "فعل بازتابی", "Reflexive Verben", refl, "ضمیر با فاعل عوض می‌شود؛ فعل جای دوم است.", "mirror")
    c2 = cs("prep_acc", "فعل + حرف + Akk.", "Verb + Präposition", prep, "حرف اضافه ثابت است؛ برای چیز Wo(r)- و برای آدم wen.", "puzzle")
    c3 = cs("dies_dat", "dies- در داتیو", "dies- im Dativ", dies, "-em / -er / -em / -en؛ در جمع اسم هم n می‌گیرد.", "hand")
    c4 = cs("time_prep", "in و während", "Zeitpräpositionen", tp, "in = نقطه یا بعد از مدت؛ während = در طول رویداد.", "clock")
    c5 = cs("verb_noun", "فعل ← اسم", "Wortbildung", vn, "das + مصدر = خنثی؛ -ung = مؤنث (die).", "noun")
    can = [
        "می‌توانم ضمیر بازتابی را برای هر شخص بگویم.", "فعل و حرف اضافهٔ ثابت را می‌دانم و Akk. می‌گذارم.", "می‌توانم با dies- و داتیو جمله بسازم.",
        "فرق in و während را می‌دانم.", "می‌توانم از فعل اسم بسازم (das Malen، die Einladung).", "می‌توانم ایمیل کوتاه برای قرار بنویسم.",
        "می‌توانم تأخیر را توضیح بدهم و قرار را عقب بیندازم.", "می‌توانم از فیلم محبوبم حرف بزنم.",
    ]
    ch = "".join(
        f'<div class="check"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="2" y="2" width="16" height="16" rx="3.5" fill="#fff" stroke="{RASP}" stroke-width="2"/><path d="M5.5 10.5 L9 14 L15 6" fill="none" stroke="{RASP}" stroke-width="2.2" stroke-linecap="round"/></svg><span>{fa(t)}</span></div>'
        for t in can
    )
    d = dia("فهرست یادگیری: می‌توانم …", f'<div class="cols2">{ch}</div>')
    return sheet(14, "برگهٔ تقلب: خلاصهٔ درس ۶", "Spickzettel", "rasp", ex + c1 + c2 + c3 + c4 + c5 + d, "star", gap=3)


def main():
    pages = [p1(), p2(), p3(), p4(), p5(), p6(), p7(), p8(), p9(), p10(), p11(), p12(), p13(), p14()]
    css = (HERE / "l06.css").read_text(encoding="utf-8")
    doc = (
        '<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">'
        "<title>Starten wir! A2 - Lektion 6: Trends &amp; mehr</title>"
        f"<style>{fonts()}{css}</style></head><body>{''.join(pages)}</body></html>"
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc, encoding="utf-8")
    print("wrote", OUT, len(doc) // 1024, "KB", doc.count("<svg"), "svg", doc.count("v2-diagram"), "diagrams")


if __name__ == "__main__":
    main()
