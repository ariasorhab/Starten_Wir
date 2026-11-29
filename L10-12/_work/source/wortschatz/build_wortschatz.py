#!/usr/bin/env python3
"""Build the illustrated Persian/German vocabulary PDF (Wortschatz).

Usage:
    python3 build_wortschatz.py OUT_PDF FONT_DIR WORDS_JSON [WORDS_JSON ...]

Each WORDS_JSON describes one lesson (see the schema checks in load_lesson).
Exit code 0 on success, 1 on invalid input or a build failure.

The PDF is rendered from one HTML document with Playwright Chromium. Page
footers use CSS named pages and @page margin boxes, so no PDF merging library
is needed. Fonts (Vazirmatn) are embedded as base64; no network is used.
"""

import base64
import html
import json
import math
import os
import re
import sys
from pathlib import Path

PW_BROWSERS_FALLBACK = "/opt/pw-browsers"

UNICODE_RANGES = {
    "latin": ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
              "U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, "
              "U+2212, U+2215, U+FEFF, U+FFFD"),
    "arabic": ("U+0600-06FF, U+0750-077F, U+0870-088E, U+0890-0891, U+0898-08E1, "
               "U+08E3-08FF, U+200C-200E, U+2010-2011, U+204F, U+2E41, U+FB50-FDFF, "
               "U+FE70-FEFC"),
}

# D24 lesson colours (fallback purple for any other lesson number)
LESSON_COLORS = {
    10: ("#2563EB", "#EFF6FF", "#1E40AF", "#BFDBFE"),
    11: ("#0D9488", "#F0FDFA", "#0F766E", "#99F6E4"),
    12: ("#EA580C", "#FFF7ED", "#C2410C", "#FED7AA"),
}
FALLBACK_COLORS = ("#7C3AED", "#F5F3FF", "#5B21B6", "#DDD6FE")

# D40 difficulty colours
LEVEL_COLORS = {1: "#22C55E", 2: "#84CC16", 3: "#F59E0B", 4: "#F97316", 5: "#EF4444"}
LEVEL_NAMES = {1: "آسان", 2: "نسبتاً آسان", 3: "متوسط", 4: "نسبتاً سخت", 5: "سخت"}

# D41 article colours
ARTICLE_COLORS = {"der": "#2563EB", "die": "#DC2626", "das": "#16A34A"}

# part of speech: (emoji, Persian name, colour)
POS_INFO = {
    "noun": ("🏷️", "اسم", "#6366F1"),
    "verb": ("🏃", "فعل", "#EC4899"),
    "adj": ("🎨", "صفت", "#F59E0B"),
    "adv": ("⚡", "قید", "#14B8A6"),
    "phrase": ("💬", "عبارت", "#8B5CF6"),
    "prep": ("📍", "حرف اضافه", "#0EA5E9"),
    "conj": ("🔗", "حرف ربط", "#65A30D"),
    "pron": ("👤", "ضمیر", "#F97316"),
    "num": ("🔢", "عدد", "#64748B"),
    "other": ("✨", "سایر", "#94A3B8"),
}
POS_ORDER = list(POS_INFO)

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


class BuildError(Exception):
    """Invalid input or rendering problem the user must fix."""


# ---------------------------------------------------------------- helpers

def fa_num(n):
    return str(n).translate(PERSIAN_DIGITS)


def esc(text):
    return html.escape(str(text), quote=True)


def lt(text):
    """German/English text: escaped and isolated as a left-to-right run."""
    return f'<span class="lt">{esc(text)}</span>'


_LATIN_RUN = re.compile(
    r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9'’\-/]*(?:[ ][A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9'’\-/]*)*")


def fa(text):
    """Persian text: escaped, with every Latin run isolated (D30/D31)."""
    text = str(text)
    out, pos = [], 0
    for m in _LATIN_RUN.finditer(text):
        out.append(esc(text[pos:m.start()]))
        out.append(lt(m.group(0)))
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


def split_article(de, pos):
    parts = de.split(" ", 1)
    if pos == "noun" and len(parts) == 2 and parts[0].lower() in ARTICLE_COLORS:
        return parts[0].lower(), parts[1]
    return None, de


def sort_key(word):
    _, stem = split_article(word["de"], word["pos"])
    return (word["level"], stem.casefold())


def pos_key(pos):
    return pos if pos in POS_INFO else "other"


def lesson_range_fa(numbers):
    nums = sorted(set(numbers))
    if len(nums) == 1:
        return f"درس {fa_num(nums[0])}"
    if nums == list(range(nums[0], nums[-1] + 1)):
        return f"درس {fa_num(nums[0])} تا {fa_num(nums[-1])}"
    head = "، ".join(fa_num(n) for n in nums[:-1])
    return f"درس {head} و {fa_num(nums[-1])}"


def lesson_range_de(numbers):
    nums = sorted(set(numbers))
    if len(nums) == 1:
        return f"Lektion {nums[0]}"
    if nums == list(range(nums[0], nums[-1] + 1)):
        return f"Lektion {nums[0]}–{nums[-1]}"
    return "Lektion " + ", ".join(str(n) for n in nums)


# ---------------------------------------------------------------- input

def _need(cond, where, msg):
    if not cond:
        raise BuildError(f"{where}: {msg}")


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def load_lesson(path_text):
    path = Path(path_text)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        raise BuildError(f"cannot read {path_text}: {exc}")
    except json.JSONDecodeError as exc:
        raise BuildError(f"{path_text}: not valid JSON ({exc})")
    where = path_text
    _need(isinstance(data, dict), where, "top level must be a JSON object")
    _need(_is_int(data.get("lesson")), where, 'missing or invalid "lesson" (integer)')
    groups = data.get("groups")
    _need(isinstance(groups, list), where, 'missing or invalid "groups" (list)')
    for key in ("title_de", "title_fa"):
        _need(isinstance(data.get(key), str), where, f'missing or invalid "{key}" (string)')
    visuals = data.get("visuals", [])
    _need(isinstance(visuals, list), where, '"visuals" must be a list')
    for gi, g in enumerate(groups):
        gw = f"{where}: groups[{gi}]"
        _need(isinstance(g, dict), gw, "must be an object")
        for key in ("title_de", "title_en", "title_fa"):
            _need(isinstance(g.get(key), str), gw, f'missing or invalid "{key}"')
        g.setdefault("emoji", "")
        _need(isinstance(g["emoji"], str), gw, '"emoji" must be a string')
        _need(isinstance(g.get("words"), list), gw, 'missing or invalid "words" (list)')
        for wi, w in enumerate(g["words"]):
            ww = f"{gw}.words[{wi}]"
            _need(isinstance(w, dict), ww, "must be an object")
            for key in ("de", "en", "fa"):
                _need(isinstance(w.get(key), str) and w[key].strip(), ww, f'missing or empty "{key}"')
            for key in ("pos", "plural", "forms", "example_de", "example_fa", "source", "evidence"):
                w.setdefault(key, "")
                _need(isinstance(w[key], str), ww, f'"{key}" must be a string')
            _need(_is_int(w.get("level")) and 1 <= w["level"] <= 5, ww,
                  '"level" must be an integer from 1 to 5')
            _need(w["source"] in ("lesson", "related"), ww, '"source" must be "lesson" or "related"')
    for vi, v in enumerate(visuals):
        vw = f"{where}: visuals[{vi}]"
        _need(isinstance(v, dict), vw, "must be an object")
        for key in ("title_de", "title_fa", "svg"):
            _need(isinstance(v.get(key), str), vw, f'missing or invalid "{key}"')
    data["visuals"] = visuals
    return data


def all_words(lesson):
    return [w for g in lesson["groups"] for w in g["words"]]


# ---------------------------------------------------------------- fonts

def font_face_css(font_dir, weights):
    rules = []
    for weight in weights:
        for subset in ("arabic", "latin"):
            fp = Path(font_dir) / f"vazirmatn-{subset}-{weight}-normal.woff2"
            if not fp.is_file():
                raise BuildError(f"missing font file {fp}")
            enc = base64.b64encode(fp.read_bytes()).decode("ascii")
            rules.append(
                '@font-face{font-family:"Vazirmatn";font-style:normal;'
                f"font-weight:{weight};font-display:block;"
                f'src:url(data:font/woff2;base64,{enc}) format("woff2");'
                f"unicode-range:{UNICODE_RANGES[subset]};}}")
    return "\n".join(rules)


# ---------------------------------------------------------------- components

def dots(level):
    cells = "".join(
        f'<i class="dot{" on" if i <= level else ""}"></i>' for i in range(1, 6))
    return (f'<span class="dots lv{level}" title="{level}">{cells}'
            f'<b class="lvnum">{fa_num(level)}</b></span>')


def mk(n, on):
    return f'<b class="mk">{fa_num(n)}</b>' if on and n in on else ""


def card_html(w, marks=()):
    article, stem = split_article(w["de"], w["pos"])
    related = w["source"] == "related"
    badge = ""
    if article:
        badge = f'<span class="art {article}">{article}</span>'
    long_cls = " long" if len(stem) > 17 else ""
    emoji, pos_fa, pos_color = POS_INFO[pos_key(w["pos"])]
    parts = [f'<article class="card {"related" if related else "lesson-card"}">']
    parts.append(f'<div class="c-top">{mk(1, marks)}<span class="cw">{badge}'
                 f'<span class="lt c-de{long_cls}">{esc(stem)}</span></span></div>')
    forms = []
    if w["plural"]:
        forms.append(f'<span class="lbl">جمع</span>{lt(w["plural"])}')
    if w["forms"]:
        forms.append(f'<span class="lbl">صرف</span>{lt(w["forms"])}')
    if forms:
        parts.append(f'<div class="c-forms">{mk(2, marks)}' + '<span class="sep"></span>'.join(forms) + "</div>")
    parts.append(f'<div class="c-fa">{mk(3, marks)}{fa(w["fa"])}</div>')
    parts.append(f'<div class="c-en">{mk(4, marks)}<span class="entag">EN</span>{lt(w["en"])}</div>')
    if w["example_de"]:
        ex_fa = f'<p class="ex-fa">{fa(w["example_fa"])}</p>' if w["example_fa"] else ""
        parts.append(f'<div class="c-ex">{mk(5, marks)}<p class="ex-de">{lt(w["example_de"])}</p>{ex_fa}</div>')
    foot = [f'<span class="lvbox">{mk(6, marks)}{dots(w["level"])}</span>']
    foot.append(f'<span class="posbadge" data-pos="{pos_key(w["pos"])}">{mk(7, marks)}'
                f'<span class="pe">{emoji}</span>{pos_fa}</span>')
    if related:
        foot.append(f'<span class="relbadge">{mk(8, marks)}خارج از درس · <span class="lt">verwandt</span></span>')
    parts.append('<div class="c-foot">' + "".join(foot) + "</div>")
    parts.append("</article>")
    return "".join(parts)


def pos_css():
    rules = []
    for key, (_, _, color) in POS_INFO.items():
        rules.append(f'.posbadge[data-pos="{key}"]{{color:{color};border-color:{color}}}')
    return "\n".join(rules)


def level_css():
    rules = []
    for lv, col in LEVEL_COLORS.items():
        rules.append(f".dots.lv{lv} .dot.on{{background:{col}}}.dots.lv{lv} .lvnum{{color:{col}}}")
    return "\n".join(rules)


# ---------------------------------------------------------------- charts

def level_chart_svg(words, color_dark):
    counts = {lv: sum(1 for w in words if w["level"] == lv) for lv in range(1, 6)}
    top = max(max(counts.values()), 1)
    W, H = 600, 250
    base, plot_h = 190, 140
    bw, slot = 62, 108
    # RTL: level 1 is rightmost
    parts = [f'<svg class="chart-svg" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for frac in (0, 0.5, 1):
        y = base - plot_h * frac
        parts.append(f'<line x1="20" x2="{W-20}" y1="{y:.1f}" y2="{y:.1f}" stroke="#E2E8F0" stroke-width="1"/>')
    for lv in range(1, 6):
        cx = W - 20 - slot / 2 - (lv - 1) * slot
        h = plot_h * counts[lv] / top
        col = LEVEL_COLORS[lv]
        if counts[lv]:
            parts.append(f'<rect x="{cx-bw/2:.1f}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="9" fill="{col}"/>')
        else:
            parts.append(f'<rect x="{cx-bw/2:.1f}" y="{base-4}" width="{bw}" height="4" rx="2" fill="#CBD5E1"/>')
        parts.append(f'<text x="{cx:.1f}" y="{base-h-8:.1f}" text-anchor="middle" font-size="19" '
                     f'font-weight="700" fill="{color_dark}">{fa_num(counts[lv])}</text>')
        parts.append(f'<circle cx="{cx:.1f}" cy="{base+22}" r="11" fill="{col}"/>')
        parts.append(f'<text x="{cx:.1f}" y="{base+28}" text-anchor="middle" font-size="15" '
                     f'font-weight="700" fill="#fff">{fa_num(lv)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{base+54}" text-anchor="middle" font-size="12.5" '
                     f'fill="#475569">{LEVEL_NAMES[lv]}</text>')
    parts.append("</svg>")
    return "".join(parts)


def arc_path(cx, cy, r_out, r_in, a0, a1):
    def pt(r, a):
        return cx + r * math.sin(a), cy - r * math.cos(a)
    large = 1 if (a1 - a0) > math.pi else 0
    x0, y0 = pt(r_out, a0)
    x1, y1 = pt(r_out, a1)
    x2, y2 = pt(r_in, a1)
    x3, y3 = pt(r_in, a0)
    return (f"M{x0:.2f},{y0:.2f} A{r_out},{r_out} 0 {large} 1 {x1:.2f},{y1:.2f} "
            f"L{x2:.2f},{y2:.2f} A{r_in},{r_in} 0 {large} 0 {x3:.2f},{y3:.2f} Z")


def pos_chart_html(words, color_dark):
    counts = {}
    for w in words:
        counts[pos_key(w["pos"])] = counts.get(pos_key(w["pos"]), 0) + 1
    items = [(k, counts[k]) for k in POS_ORDER if k in counts]
    total = sum(c for _, c in items)
    cx = cy = 100
    r_out, r_in = 92, 56
    svg = [f'<svg class="donut-svg" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">']
    if total == 0:
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{(r_out+r_in)/2}" fill="none" stroke="#E2E8F0" stroke-width="{r_out-r_in}"/>')
    elif len(items) == 1:
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{(r_out+r_in)/2}" fill="none" '
                   f'stroke="{POS_INFO[items[0][0]][2]}" stroke-width="{r_out-r_in}"/>')
    else:
        a = 0.0
        for key, c in items:
            span = 2 * math.pi * c / total
            svg.append(f'<path d="{arc_path(cx, cy, r_out, r_in, a, a + span)}" fill="{POS_INFO[key][2]}" '
                       f'stroke="#fff" stroke-width="2.5"/>')
            a += span
    svg.append(f'<text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="30" font-weight="700" '
               f'fill="{color_dark}">{fa_num(total)}</text>')
    svg.append(f'<text x="{cx}" y="{cy+26}" text-anchor="middle" font-size="12" fill="#64748B">واژه</text>')
    svg.append("</svg>")
    rows = []
    for key, c in items:
        emoji, name, color = POS_INFO[key]
        pct = round(100 * c / total) if total else 0
        rows.append(f'<li><i class="sw" style="background:{color}"></i><span class="pe">{emoji}</span>'
                    f'<span class="ln">{name}</span><b>{fa_num(c)}</b>'
                    f'<span class="pc">{fa_num(pct)}٪</span></li>')
    return f'<div class="donut-wrap">{"".join(svg)}<ul class="legend-list">{"".join(rows)}</ul></div>'


# ---------------------------------------------------------------- sections

def build_cover(lessons):
    nums = [l["lesson"] for l in lessons]
    total = sum(len(all_words(l)) for l in lessons)
    pills = []
    for idx, l in enumerate(lessons):
        pills.append(
            f'<div class="pill lsn{idx}"><div class="pill-no">{fa_num(l["lesson"])}</div>'
            f'<div class="pill-txt"><div class="pill-fa">{fa(l["title_fa"])}</div>'
            f'<div class="pill-de">{lt(l["title_de"])}</div></div>'
            f'<div class="pill-cnt">{fa_num(len(all_words(l)))}<small>واژه</small></div></div>')
    deco = "".join(
        f'<span class="deco d{i}">{e}</span>'
        for i, e in enumerate(["✈️", "☀️", "🧳", "🌍", "📚", "🏖️", "🗺️", "🎒"]))
    return (
        '<section class="cover">'
        '<div class="cover-orb o1"></div><div class="cover-orb o2"></div>' + deco +
        '<div class="cover-body">'
        '<div class="cover-kicker">📖 ✨ 🇩🇪</div>'
        '<h1 class="cover-title">واژه‌نامه‌ی مصور آلمانی</h1>'
        f'<div class="cover-range">{lesson_range_fa(nums)}</div>'
        f'<div class="cover-sub">{lt("Wortschatz · " + lesson_range_de(nums))}</div>'
        f'<div class="pills">{"".join(pills)}</div>'
        f'<div class="cover-total">🎯 <b>{fa_num(total)}</b> واژه در مجموع</div>'
        f'<div class="cover-fa">ویژه‌ی زبان‌آموزان فارسی‌زبان · سطح {lt("A1")}</div>'
        '</div></section>')


def build_legend():
    demo = {"de": "der Urlaub", "pos": "noun", "plural": "die Urlaube", "forms": "",
            "en": "holiday, vacation", "fa": "تعطیلات، مرخصی",
            "example_de": "Wir machen Urlaub in Italien.",
            "example_fa": "ما در ایتالیا تعطیلات می‌گذرانیم.", "level": 1, "source": "lesson"}
    demo_rel = {"de": "der Koffer", "pos": "noun", "plural": "die Koffer", "forms": "",
                "en": "suitcase", "fa": "چمدان", "example_de": "", "example_fa": "", "level": 3, "source": "related"}
    notes = [
        "واژه‌ی آلمانی (بزرگ‌ترین نوشته‌ی کارت) و حرف تعریف آن",
        "جمع اسم یا صورت‌های فعل",
        "معنی فارسی",
        "معنی انگلیسی",
        "جمله‌ی نمونه با ترجمه‌ی فارسی",
        "سطح سختی (۱ تا ۵)",
        "نوع کلمه",
        "نشان «خارج از درس» برای واژه‌های مرتبط",
    ]
    note_html = "".join(f'<li><b class="mk">{fa_num(i+1)}</b><span>{n}</span></li>' for i, n in enumerate(notes))
    scale = "".join(
        f'<div class="sc"><span class="dots lv{lv}">'
        + "".join(f'<i class="dot{" on" if i <= lv else ""}"></i>' for i in range(1, 6))
        + f'<b class="lvnum">{fa_num(lv)}</b></span><span class="sc-n">{LEVEL_NAMES[lv]}</span></div>'
        for lv in range(1, 6))
    arts = (
        f'<div class="art-row"><span class="art der">der</span><span>مذکر · {lt("der Tisch")}</span></div>'
        f'<div class="art-row"><span class="art die">die</span><span>مؤنث · {lt("die Lampe")}</span></div>'
        f'<div class="art-row"><span class="art das">das</span><span>خنثی · {lt("das Buch")}</span></div>')
    pos_grid = "".join(
        f'<span class="posbadge" data-pos="{k}"><span class="pe">{e}</span>{n}</span>'
        for k, (e, n, _) in POS_INFO.items())
    return (
        '<section class="legend front">'
        '<div class="legend-head"><h2>راهنمای کارت‌ها</h2>'
        f'<div class="sub">{lt("So liest du die Karten")} 🃏</div></div>'
        '<div class="legend-top"><div class="demo">'
        f'{card_html(demo, marks=(1, 2, 3, 4, 5, 6, 7))}</div>'
        f'<ol class="notes">{note_html}</ol></div>'
        '<div class="legend-grid">'
        f'<div class="lbox diff"><h3>🎚️ سختی واژه <small>{lt("Schwierigkeit")}</small></h3>'
        f'<p>هر کارت پنج نقطه دارد؛ هرچه نقطه‌های رنگی بیشتر باشد، واژه سخت‌تر است (۱ = آسان … ۵ = سخت).</p>{scale}</div>'
        f'<div class="lbox"><h3>🎨 رنگ حرف تعریف <small>{lt("Artikel")}</small></h3>'
        f'<p>رنگ نشان کنار اسم، جنسیت آن را نشان می‌دهد.</p>{arts}</div>'
        f'<div class="lbox"><h3>🏷️ نوع کلمه <small>{lt("Wortart")}</small></h3>'
        f'<div class="pos-grid">{pos_grid}</div></div>'
        '<div class="lbox wide"><h3>🧩 واژه‌های مرتبط '
        f'<small>{lt("verwandt")}</small></h3>'
        '<div class="rel-row"><div class="rel-demo">' + card_html(demo_rel, marks=(8,)) + '</div>'
        '<div><p class="quote">«این واژه‌ها در خود درس نیستند، فقط به موضوع درس مربوط‌اند».</p>'
        '<p>کارت این واژه‌ها خط‌چین است و نشان «خارج از درس» دارد.</p></div></div></div>'
        '</div></section>')


def stat_tiles(words):
    total = len(words)
    rel = sum(1 for w in words if w["source"] == "related")
    les = total - rel
    p_les = 100 * les / total if total else 0
    p_rel = 100 - p_les if total else 0
    return (
        '<div class="tiles">'
        f'<div class="tile"><span class="tn">{fa_num(total)}</span><span class="tl">📚 همه‌ی واژه‌ها</span></div>'
        f'<div class="tile"><span class="tn">{fa_num(les)}</span><span class="tl">📘 واژه‌های خود درس</span></div>'
        f'<div class="tile rel"><span class="tn">{fa_num(rel)}</span>'
        f'<span class="tl">🧩 خارج از درس · {lt("verwandt")}</span></div></div>'
        '<div class="split"><div class="split-bar">'
        f'<span class="s-les" style="width:{p_les:.1f}%"></span>'
        f'<span class="s-rel" style="width:{p_rel:.1f}%"></span></div>'
        '<div class="split-cap"><span class="a">■ واژه‌های درس</span><span class="r">■ خارج از درس</span></div></div>')


def build_banner(lesson, idx):
    words = all_words(lesson)
    chips = "".join(
        f'<span class="gchip"><span class="pe">{esc(g["emoji"])}</span>{fa(g["title_fa"])}'
        f'<b>{fa_num(len(g["words"]))}</b></span>' for g in lesson["groups"])
    dark = (LESSON_COLORS.get(lesson["lesson"]) or FALLBACK_COLORS)[2]
    return (
        '<div class="banner">'
        f'<div class="b-no"><small>درس</small>{fa_num(lesson["lesson"])}</div>'
        f'<div class="b-txt"><div class="b-fa">{fa(lesson["title_fa"])}</div>'
        f'<div class="b-de">{lt(lesson["title_de"])}</div>'
        f'<div class="b-sub">{lt("Wortschatz · Lektion " + str(lesson["lesson"]))}</div></div></div>'
        + stat_tiles(words) +
        '<div class="chart-box"><h3>📊 واژه‌ها به تفکیک سختی '
        f'<small>{lt("Schwierigkeit")}</small></h3>{level_chart_svg(words, dark)}</div>'
        '<div class="chart-box"><h3>🍩 واژه‌ها به تفکیک نوع کلمه '
        f'<small>{lt("Wortart")}</small></h3>{pos_chart_html(words, dark)}</div>'
        f'<div class="gchips"><span class="gc-t">🗂️ بخش‌ها:</span>{chips}</div>')


def build_groups(lesson):
    out = []
    for g in lesson["groups"]:
        if not g["words"]:
            continue
        emoji = esc(g["emoji"]) or "📌"
        out.append(
            '<section class="group">'
            f'<div class="g-head"><span class="g-emoji">{emoji}</span>'
            f'<div class="g-titles"><div class="g-fa">{fa(g["title_fa"])}</div>'
            f'<div class="g-de">{lt(g["title_de"])} <span class="g-en">· {lt(g["title_en"])}</span></div></div>'
            f'<span class="g-count">{fa_num(len(g["words"]))} واژه</span></div>'
            '<div class="grid">' + "".join(card_html(w) for w in g["words"]) + "</div></section>")
    return "".join(out)


def build_visuals(lesson):
    if not lesson["visuals"]:
        return ""
    figs = []
    for v in lesson["visuals"]:
        figs.append(
            '<figure class="fig">'
            f'<figcaption><span class="v-fa">{fa(v["title_fa"])}</span>'
            f'<span class="v-de">{lt(v["title_de"])}</span></figcaption>'
            f'<div class="fig-svg">{v["svg"]}</div></figure>')
    return ('<section class="visuals"><h3 class="sec-h">🖼️ نمودار و تصویر '
            f'<small>{lt("Grafik")}</small></h3>{"".join(figs)}</section>')


def build_review(lesson):
    words = sorted(all_words(lesson), key=sort_key)
    if not words:
        return ""
    rows = []
    for w in words:
        article, stem = split_article(w["de"], w["pos"])
        art = f'<span class="art mini {article}">{article}</span>' if article else ""
        rel = ' class="rel"' if w["source"] == "related" else ""
        rows.append(
            f'<tr{rel}><td class="t-fa">{fa(w["fa"])}</td>'
            f'<td class="t-de"><span class="cw">{art}{lt(stem)}</span></td>'
            f'<td class="t-en">{lt(w["en"])}</td><td class="t-lv">{dots(w["level"])}</td></tr>')
    return (
        '<section class="review"><h3 class="sec-h">📝 جدول مرور '
        f'<small>{lt("Wiederholung")}</small></h3>'
        '<p class="rv-note">نوار نارنجی کنار ردیف = واژه‌ی خارج از درس · مرتب‌سازی: ابتدا سختی، سپس حروف الفبای آلمانی</p>'
        '<table class="rv"><thead><tr><th>فارسی</th><th>آلمانی</th><th>انگلیسی</th><th>سختی</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table></section>')


def lesson_label(lesson):
    return f"واژه‌نامه · درس {fa_num(lesson['lesson'])}"


def build_lesson(lesson, idx):
    return (f'<section class="lesson lsn{idx}">'
            f'<div class="banner-page">{build_banner(lesson, idx)}</div>'
            f'{build_groups(lesson)}{build_visuals(lesson)}{build_review(lesson)}</section>')


# ---------------------------------------------------------------- document

def page_rules(lessons):
    def box(label, color):
        return ("@bottom-center{content:\"" + label + "   ·   صفحه \" counter(page, persian);"
                f"width:182mm;direction:rtl;font-family:Vazirmatn,sans-serif;font-size:8.5pt;"
                f"color:{color};border-top:1.2pt solid {color};padding-top:1.8mm;vertical-align:top}}")
    rules = ["@page{size:A4;margin:14mm 0 18mm 0}", "@page cover{margin:0}",
             "@page front{" + box("واژه‌نامه · راهنما", "#7C3AED") + "}"]
    for idx, l in enumerate(lessons):
        c = (LESSON_COLORS.get(l["lesson"]) or FALLBACK_COLORS)
        rules.append(f"@page lsn{idx}{{" + box(lesson_label(l), c[0]) + "}")
    return "\n".join(rules)


def lesson_vars(lessons):
    rules = []
    for idx, l in enumerate(lessons):
        c, tint, dark, line = LESSON_COLORS.get(l["lesson"]) or FALLBACK_COLORS
        rules.append(f".lsn{idx}{{--c:{c};--tint:{tint};--dark:{dark};--line:{line};page:lsn{idx}}}")
    return "\n".join(rules)


def build_document(lessons, font_css):
    body = build_cover(lessons) + build_legend() + "".join(build_lesson(l, i) for i, l in enumerate(lessons))
    return ("<!DOCTYPE html>\n<html dir=\"rtl\" lang=\"fa\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<title>واژه‌نامه‌ی مصور آلمانی · Wortschatz</title>\n<style>\n"
            + font_css + "\n" + page_rules(lessons) + "\n" + lesson_vars(lessons) + "\n"
            + pos_css() + "\n" + level_css() + "\n" + CSS + "\n</style>\n</head>\n<body>\n"
            + body + "\n</body>\n</html>\n")


def render_pdf(document_html, out_pdf):
    from playwright.sync_api import sync_playwright

    if "PLAYWRIGHT_BROWSERS_PATH" not in os.environ and os.path.isdir(PW_BROWSERS_FALLBACK):
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = PW_BROWSERS_FALLBACK
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            page = browser.new_page()
            page.set_content(document_html, wait_until="load")
            page.evaluate("document.fonts.ready.then(() => true)")
            pdf = page.pdf(print_background=True, prefer_css_page_size=True,
                           display_header_footer=False)
        finally:
            browser.close()
    out_pdf.write_bytes(pdf)


CSS = r"""
:root{--ink:#1F2937;--muted:#64748B}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:"Vazirmatn","Noto Color Emoji",sans-serif;font-size:10pt;line-height:1.7;color:var(--ink);
  -webkit-print-color-adjust:exact;print-color-adjust:exact;text-rendering:optimizeLegibility}
.lt{direction:ltr;unicode-bidi:isolate;display:inline-block;text-align:left}
svg text{unicode-bidi:plaintext;font-family:"Vazirmatn",sans-serif}
small{font-weight:400}
.pe{font-family:"Noto Color Emoji","Vazirmatn",sans-serif;font-style:normal}
h2,h3,p{margin:0}

/* cover */
.cover{page:cover;position:relative;width:210mm;height:297mm;overflow:hidden;color:#fff;
  background:linear-gradient(160deg,#1E3A8A 0%,#7C3AED 100%);
  display:flex;align-items:center;justify-content:center;text-align:center;padding:20mm 18mm;
  break-after:page}
.cover-orb{position:absolute;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 70%)}
.o1{width:170mm;height:170mm;top:-55mm;right:-60mm}
.o2{width:140mm;height:140mm;bottom:-50mm;left:-50mm}
.deco{position:absolute;font-family:"Noto Color Emoji",sans-serif;opacity:.9}
.d0{font-size:40pt;top:16mm;left:20mm;transform:rotate(-12deg)}
.d1{font-size:44pt;top:22mm;right:22mm}
.d2{font-size:34pt;top:78mm;left:10mm;transform:rotate(10deg)}
.d3{font-size:38pt;top:80mm;right:10mm}
.d4{font-size:36pt;bottom:30mm;left:16mm;transform:rotate(-8deg)}
.d5{font-size:40pt;bottom:24mm;right:18mm}
.d6{font-size:30pt;bottom:70mm;right:8mm;transform:rotate(8deg)}
.d7{font-size:30pt;bottom:76mm;left:8mm}
.cover-body{position:relative;z-index:1;width:100%}
.cover-kicker{font-size:26pt;margin-bottom:3mm;font-family:"Noto Color Emoji",sans-serif}
.cover-title{font-size:48pt;font-weight:700;line-height:1.5;margin:0 0 3mm;color:#fff;
  text-shadow:0 2mm 6mm rgba(0,0,0,.25)}
.cover-range{display:inline-block;font-size:22pt;font-weight:700;padding:1mm 9mm;border-radius:999px;
  background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.55);margin-bottom:4mm}
.cover-sub{font-size:17pt;margin:0 0 12mm;opacity:.95}
.pills{display:flex;flex-direction:column;align-items:center;gap:4.5mm;margin-bottom:12mm}
.pill{width:138mm;display:flex;align-items:center;gap:4mm;padding:3mm 5mm;border-radius:999px;color:#fff;
  background:linear-gradient(120deg,var(--c),var(--dark));border:1px solid rgba(255,255,255,.5);
  box-shadow:0 2mm 6mm rgba(0,0,0,.25);text-align:right}
.pill-no{flex:none;width:12mm;height:12mm;border-radius:50%;background:#fff;color:var(--dark);
  font-size:18pt;font-weight:700;line-height:12mm;text-align:center}
.pill-txt{flex:1;min-width:0}
.pill-fa{font-size:13pt;font-weight:700;line-height:1.5}
.pill-de{font-size:10.5pt;opacity:.92;line-height:1.4}
.pill-cnt{flex:none;font-size:16pt;font-weight:700;text-align:center;line-height:1.2}
.pill-cnt small{display:block;font-size:8pt;opacity:.9}
.cover-total{font-size:16pt;margin-bottom:4mm}
.cover-total b{font-size:22pt}
.cover-fa{font-size:12pt}

/* legend */
.legend{page:front;break-after:page;padding:0 14mm}
.legend-head{margin-bottom:3mm;padding-bottom:2mm;border-bottom:3px solid #7C3AED}
.legend-head h2{font-size:22pt;font-weight:700;color:#312E81;line-height:1.5}
.legend-head .sub{font-size:12pt;color:#6D28D9}
.legend-top{display:flex;gap:6mm;align-items:flex-start;margin-bottom:4mm}
.demo{width:92mm;flex:none}
.notes{list-style:none;margin:0;padding:0;flex:1}
.notes li{display:flex;gap:2.5mm;align-items:center;margin-bottom:2mm;font-size:9.5pt;line-height:1.5}
.mk{display:inline-block;flex:none;width:5.2mm;height:5.2mm;border-radius:50%;background:#1E293B;color:#fff;
  font-size:7.5pt;line-height:5.2mm;text-align:center;font-weight:700;margin-inline-end:1.5mm;vertical-align:middle}
.legend-grid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.lbox{border:1.5px solid #DDD6FE;background:#FAF5FF;border-radius:4mm;padding:2.4mm 4mm;break-inside:avoid}
.lbox.wide{grid-column:1/-1}
.lbox.diff{grid-row:1/3}
.legend-grid{align-items:start}
.lbox h3{font-size:12pt;font-weight:700;color:#5B21B6;margin-bottom:1.5mm}
.lbox p{font-size:9.2pt;margin-bottom:2mm;line-height:1.65}
.sc{display:flex;align-items:center;gap:3mm;margin:1mm 0}
.sc-n{font-size:9.5pt}
.art-row{display:flex;align-items:center;gap:3mm;margin:1.5mm 0;font-size:10pt}
.rel-row{display:flex;gap:5mm;align-items:center}
.rel-demo{width:74mm;flex:none}
.quote{font-weight:700;color:#92400E}
.pos-grid{display:flex;flex-wrap:wrap;gap:2mm}

/* article badges and dots */
.art{display:inline-block;direction:ltr;unicode-bidi:isolate;color:#fff;font-weight:700;font-size:10pt;
  line-height:1.5;padding:0 2.6mm;border-radius:999px;margin-inline-end:2mm;vertical-align:middle}
.art.mini{font-size:8pt;padding:0 1.8mm;margin-inline-end:1.5mm}
.art.der{background:#2563EB}.art.die{background:#DC2626}.art.das{background:#16A34A}
.dots{display:inline-flex;align-items:center;gap:1mm;direction:ltr}
.dot{display:inline-block;width:2.6mm;height:2.6mm;border-radius:50%;background:#E2E8F0}
.lvnum{font-size:9pt;font-weight:700;margin-inline-start:1.2mm;direction:rtl}
.dots{direction:rtl}
.posbadge{display:inline-flex;align-items:center;gap:1mm;font-size:8pt;line-height:1.5;padding:0 2.2mm;
  border:1px solid;border-radius:999px;background:#fff;white-space:nowrap}

/* lessons */
.lesson{break-before:page;padding:0 14mm}
.banner-page{break-after:page}
.banner{margin:0 0 5mm;border-radius:5mm;padding:7mm 8mm 7mm;color:#fff;display:flex;align-items:center;gap:6mm;
  background:linear-gradient(135deg,var(--c) 0%,var(--dark) 100%)}
.b-no{flex:none;width:26mm;height:26mm;border-radius:50%;background:#fff;color:var(--dark);
  font-size:30pt;font-weight:700;text-align:center;line-height:1;padding-top:5mm}
.b-no small{display:block;font-size:10pt;line-height:1.4}
.b-fa{font-size:25pt;font-weight:700;line-height:1.5}
.b-de{font-size:15pt;line-height:1.4}
.b-sub{font-size:9.5pt;opacity:.85;margin-top:1mm}
.tiles{display:flex;gap:4mm;margin-bottom:3mm}
.tile{flex:1;background:var(--tint);border:1.5px solid var(--line);border-radius:4mm;padding:2.5mm 3mm;text-align:center}
.tile.rel{border-style:dashed;border-color:var(--c)}
.tn{display:block;font-size:22pt;font-weight:700;color:var(--dark);line-height:1.3}
.tl{display:block;font-size:8.8pt;color:#475569;line-height:1.5}
.split{margin-bottom:4mm}
.split-bar{display:flex;height:4.5mm;border-radius:999px;overflow:hidden;background:#E2E8F0}
.s-les{background:var(--c)}
.s-rel{background:repeating-linear-gradient(45deg,#FDBA74,#FDBA74 1.5mm,#FED7AA 1.5mm,#FED7AA 3mm)}
.split-cap{display:flex;justify-content:space-between;font-size:8.5pt;color:#475569;margin-top:1mm}
.split-cap .r{color:#C2410C}
.split-cap .a{color:var(--c)}
.chart-box{border:1.5px solid var(--line);border-radius:4mm;padding:3mm 5mm 3mm;margin-bottom:4mm;background:#fff}
.chart-box h3{font-size:12.5pt;font-weight:700;color:var(--dark);margin-bottom:1mm}
.chart-svg{width:100%;height:auto;display:block;max-height:66mm}
.donut-wrap{display:flex;align-items:center;gap:8mm}
.donut-svg{width:52mm;height:52mm;flex:none}
.legend-list{list-style:none;margin:0;padding:0;flex:1}
.legend-list li{display:flex;align-items:center;gap:2.2mm;font-size:9.5pt;line-height:1.9;
  border-bottom:1px dotted #CBD5E1}
.legend-list .sw{display:inline-block;width:3.4mm;height:3.4mm;border-radius:1mm;flex:none}
.legend-list .ln{flex:1}
.legend-list b{color:var(--dark)}
.legend-list .pc{color:#64748B;font-size:8.5pt;width:10mm;text-align:left}
.gchips{display:flex;flex-wrap:wrap;gap:2mm;align-items:center}
.gc-t{font-weight:700;color:var(--dark);font-size:10pt}
.gchip{display:inline-flex;align-items:center;gap:1.5mm;background:var(--tint);border:1px solid var(--line);
  border-radius:999px;padding:0 3mm;font-size:9pt;color:var(--dark)}
.gchip b{background:var(--c);color:#fff;border-radius:999px;padding:0 1.8mm;font-size:8pt}

/* groups and cards */
.group{margin-bottom:5mm}
.g-head{display:flex;align-items:center;gap:3.5mm;background:linear-gradient(120deg,var(--tint),#fff);
  border:1.5px solid var(--line);border-inline-start:6px solid var(--c);border-radius:4mm;padding:2mm 4mm;
  margin-bottom:3.5mm;break-after:avoid}
.g-emoji{font-family:"Noto Color Emoji",sans-serif;font-size:24pt;line-height:1.2}
.g-titles{flex:1}
.g-fa{font-size:15pt;font-weight:700;color:var(--dark);line-height:1.5}
.g-de{font-size:10.5pt;color:#334155;line-height:1.4}
.g-en{color:#64748B}
.g-count{background:var(--c);color:#fff;border-radius:999px;padding:0 3.5mm;font-size:9pt;font-weight:700}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.card{break-inside:avoid;background:#fff;border:1.5px solid var(--line,#DDD6FE);border-top:5px solid var(--c,#7C3AED);
  border-radius:3.5mm;padding:2.6mm 3.4mm 2.4mm;box-shadow:0 .6mm 1.6mm rgba(15,23,42,.08);
  display:flex;flex-direction:column;gap:1.1mm}
.card.related{border:1.7px dashed var(--c,#EA580C);border-top:5px dashed var(--c,#EA580C);background:#FFFDF8}
.c-top{display:flex;align-items:center;gap:1mm;justify-content:flex-start}
.cw{display:inline-flex;direction:ltr;align-items:center;gap:2mm}
.cw .art{margin-inline-end:0}
.c-de{font-size:20pt;font-weight:700;line-height:1.35;color:#0F172A;overflow-wrap:anywhere}
.c-de.long{font-size:14.5pt}
.c-forms{font-size:9pt;color:#475569;line-height:1.5}
.c-forms .lbl{display:inline-block;font-size:7.5pt;color:#fff;background:#94A3B8;border-radius:999px;
  padding:0 1.8mm;margin-inline-end:1.5mm}
.c-forms .sep{display:inline-block;width:3mm}
.c-fa{font-size:13pt;font-weight:700;color:var(--dark,#5B21B6);line-height:1.6}
.c-en{font-size:9.5pt;color:#64748B;line-height:1.5}
.entag{display:inline-block;font-size:6.5pt;font-weight:700;color:#64748B;border:1px solid #CBD5E1;
  border-radius:1mm;padding:0 1mm;line-height:1.4;margin-inline-end:1.5mm;vertical-align:middle}
.c-ex{background:var(--tint,#F5F3FF);border-radius:2.5mm;padding:1.6mm 2.6mm;margin-top:.5mm}
.ex-de{font-size:9.5pt;font-weight:600;color:#0F172A;line-height:1.5}
.ex-de .lt{display:block}
.ex-fa{font-size:8.8pt;color:#475569;line-height:1.6}
.c-foot{display:flex;align-items:center;gap:2mm;flex-wrap:wrap;margin-top:.5mm;
  border-top:1px dotted #CBD5E1;padding-top:1.4mm}
.lvbox{flex:none}
.relbadge{background:#FEF3C7;color:#92400E;border:1px dashed #D97706;border-radius:999px;font-size:7.8pt;
  font-weight:700;padding:0 2.2mm;line-height:1.6;white-space:nowrap;margin-inline-start:auto}
.c-foot .posbadge{margin-inline-start:auto}
.c-foot .relbadge+*{}
.card.related .c-foot .posbadge{margin-inline-start:0}

/* visuals */
.sec-h{font-size:16pt;font-weight:700;color:var(--dark);margin:2mm 0 3mm;padding-bottom:1.5mm;
  border-bottom:2px solid var(--line);break-after:avoid}
.sec-h small{font-size:10pt;color:#64748B}
.visuals{margin-top:6mm}
.fig{break-inside:avoid;margin:0 0 5mm;border:1.5px solid var(--line);border-radius:4mm;padding:3mm 4mm;background:#fff}
.fig figcaption{margin-bottom:2mm}
.v-fa{font-size:12.5pt;font-weight:700;color:var(--dark);display:block;line-height:1.5}
.v-de{font-size:9.5pt;color:#475569;display:block}
.fig-svg{text-align:center;direction:ltr}
.fig-svg svg{width:100%;height:auto;max-height:200mm;direction:ltr}

/* review table */
.review{break-before:page}
p.rv-note{font-size:8.8pt;color:#64748B;margin-bottom:2.5mm}
table.rv{width:100%;border-collapse:separate;border-spacing:0;border:1.5px solid var(--line);
  border-radius:3mm;overflow:hidden;font-size:9.8pt}
table.rv thead{display:table-header-group}
table.rv th{background:var(--c);color:#fff;font-weight:700;padding:1.8mm 3mm;text-align:right}
table.rv td{padding:1.3mm 3mm;border-top:1px solid var(--line);background:#fff;vertical-align:middle;line-height:1.5}
table.rv tr{break-inside:avoid}
table.rv tbody tr:nth-child(even) td{background:var(--tint)}
table.rv tr.rel td.t-de{border-inline-start:0}
table.rv tr.rel td:first-child{box-shadow:inset -3px 0 0 #F59E0B}
td.t-fa{font-weight:700;color:var(--dark);width:34%}
td.t-de{font-weight:700;width:28%}
td.t-en{color:#475569;width:24%}
td.t-lv{width:14%}
"""


def main(argv):
    if len(argv) < 4:
        print("usage: build_wortschatz.py OUT_PDF FONT_DIR WORDS_JSON [WORDS_JSON ...]", file=sys.stderr)
        return 1
    out_pdf = Path(argv[1]).absolute()
    font_dir = argv[2]
    try:
        lessons = [load_lesson(p) for p in argv[3:]]
        font_css = font_face_css(font_dir, ("400", "700"))
        document_html = build_document(lessons, font_css)
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        render_pdf(document_html, out_pdf)
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # rendering or I/O failure
        print(f"error: build failed: {exc}", file=sys.stderr)
        return 1
    print(f"built {out_pdf}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
