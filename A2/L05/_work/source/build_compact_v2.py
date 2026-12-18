"""Render the richer twelve-page v2 edition of Starten Wir A2 Lesson 5.

v2 keeps the scope of the approved v1 booklet and adds, on every page, a Persian
"at a glance" box (class fa-explain) and several diagrams (class v2-diagram).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import build_l05 as book  # noqa: E402
from guide_content import GUIDE_BOARDS, GUIDE_PAGES  # noqa: E402

WORK = ROOT / "compact_v2"
HTML = WORK / "booklet.html"

T = book.guide_fa
icon = book.icon


def D(text, tag="span", css="de"):
    return book.de(text, tag, css)


# ---------------------------------------------------------------- building blocks
def arr(kind="l"):
    shapes = {
        "l": ('0 0 22 12', "M20 6H3m6-5L3 6l6 5"),
        "r": ('0 0 22 12', "M2 6h17m-6-5 6 5-6 5"),
        "d": ('0 0 12 22', "M6 2v17m-5-6 5 6 5-6"),
    }
    box, path = shapes[kind]
    return (
        f'<svg class="v2-arr v2-arr-{kind}" viewBox="{box}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="{path}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def heart(on=True):
    fill = "#d2556a" if on else "#f1d8dc"
    return (
        '<svg class="v2-heart" viewBox="0 0 16 14" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M8 13 1.6 6.6A3.8 3.8 0 0 1 8 2.5a3.8 3.8 0 0 1 6.4 4.1z" fill="{fill}" stroke="#8d3b51" stroke-width="1"/></svg>'
    )


def check_svg(color="#33714f"):
    return (
        '<svg class="v2-check" viewBox="0 0 28 28" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        f'<circle cx="14" cy="14" r="12" fill="#e2f1da" stroke="{color}" stroke-width="2"/>'
        f'<path d="m8 14.5 4 4 8-9" fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def sign_svg(plus=True):
    color = "#33714f" if plus else "#a9353e"
    mark = "M8 14h12m-6-6v12" if plus else "M8 14h12"
    return (
        '<svg class="v2-sign" viewBox="0 0 28 28" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        f'<circle cx="14" cy="14" r="12" fill="#fff" stroke="{color}" stroke-width="2"/>'
        f'<path d="{mark}" fill="none" stroke="{color}" stroke-width="2.8" stroke-linecap="round"/></svg>'
    )


def calendar_svg():
    return (
        '<svg class="v2-pict" viewBox="0 0 40 40" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="5" y="8" width="30" height="27" rx="4" fill="#fff4d6" stroke="#42694e" stroke-width="2"/>'
        '<path d="M5 16h30" stroke="#42694e" stroke-width="2"/><rect x="5" y="8" width="30" height="8" rx="4" fill="#e9a8b2" stroke="#42694e" stroke-width="2"/>'
        '<path d="M12 4v7m16-7v7" stroke="#42694e" stroke-width="2.4" stroke-linecap="round"/>'
        '<circle cx="14" cy="24" r="2" fill="#42694e"/><circle cx="21" cy="24" r="2" fill="#d2556a"/><circle cx="28" cy="24" r="2" fill="#42694e"/>'
        '<circle cx="14" cy="30" r="2" fill="#42694e"/><circle cx="21" cy="30" r="2" fill="#42694e"/></svg>'
    )


def clock_svg():
    return (
        '<svg class="v2-pict" viewBox="0 0 40 40" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<circle cx="20" cy="20" r="15" fill="#fff4d6" stroke="#42694e" stroke-width="2"/>'
        '<path d="M20 10v10l7 4" fill="none" stroke="#42694e" stroke-width="2.6" stroke-linecap="round"/>'
        '<circle cx="20" cy="20" r="1.8" fill="#d2556a"/></svg>'
    )


def bin_svg(kind, color, lid):
    if kind == "glass":
        body = (
            f'<path d="M7 44h26l-2-26H9z" fill="{color}" stroke="#2d4a39" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M5 19q15-17 30 0z" fill="{lid}" stroke="#2d4a39" stroke-width="2" stroke-linejoin="round"/>'
            '<circle cx="20" cy="10" r="3" fill="#2d4a39"/><path d="M13 28h14m-14 6h14" stroke="#fff" stroke-width="2" opacity=".6"/>'
        )
    else:
        body = (
            f'<path d="M8 17h24l-2 27H10z" fill="{color}" stroke="#2d4a39" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="5" y="10" width="30" height="8" rx="2.5" fill="{lid}" stroke="#2d4a39" stroke-width="2"/>'
            '<path d="M16 6h8" stroke="#2d4a39" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M15 24v14m5-14v14m5-14v14" stroke="#fff" stroke-width="1.8" opacity=".55" stroke-linecap="round"/>'
        )
    return f'<svg class="v2-bin" viewBox="0 0 40 48" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def explain(points):
    items = "".join(f"<li>{T(point)}</li>" for point in points)
    return (
        '<aside class="fa-explain">'
        f'<div class="fe-tag">{icon("eye")}<b>در یک نگاه</b></div><ul>{items}</ul></aside>'
    )


def why(title, text, css=""):
    return f'<aside class="fa-explain why {css}"><b>{T(title)}</b><p>{T(text)}</p></aside>'


def dia(title, body, css=""):
    return f'<section class="v2-diagram {css}"><h3>{T(title)}</h3>{body}</section>'


def page(number, title, german, body, tone, layout=""):
    return book.page(number, "درس ۵ · مرور تصویری", title, german, body, tone, f"compact-page v2-page {layout}")


def slotrow(label, slots, extra=""):
    """slots: (german, role, persian, position)"""
    cells = []
    for german, role, persian, position in slots:
        pos = f'<i class="pos">{position}</i>' if position else ""
        cells.append(
            f'<div class="slot s-{role}">{pos}<b class="de" dir="ltr" lang="de">{book.esc(german)}</b>'
            f'<small>{T(persian)}</small></div>'
        )
    return (
        f'<div class="slotrow {extra}"><div class="slot-label">{T(label)}</div>'
        f'<div class="slots">{"".join(cells)}</div></div>'
    )


def hl(parts):
    """German sentence with highlighted parts: [(text, css)]."""
    out = "".join(
        f'<mark class="{css}">{book.esc(text)}</mark>' if css else book.esc(text) for text, css in parts
    )
    return f'<span class="de" dir="ltr" lang="de">{out}</span>'


# ---------------------------------------------------------------- page 1
def cover():
    steps = [
        ("eye", "شکل را ببین", "اول فقط تصویر و رنگ‌ها را نگاه کن."),
        ("person", "جمله را بخوان", "جملهٔ آلمانی را بلند بگو."),
        ("note", "واژه‌ها را تکرار کن", "صفحه‌های ۹ و ۱۰ را بخوان."),
        ("check", "تمرین کن", "۲۰ سؤال را حل کن و جواب را ببین."),
    ]
    chain = []
    for index, (name, title, text) in enumerate(steps, 1):
        picture = check_svg() if name == "check" else icon(name)
        chain.append(
            f'<div class="path-step"><span class="path-num">{book.fa(str(index))}</span>'
            f'<div class="path-pic">{picture}</div><b>{book.fa(title)}</b><small>{book.fa(text)}</small></div>'
        )
    path = arr("l").join(chain)
    path = f'<div class="path-chain">{path}</div>'

    tiles_data = [
        (1, "جلد", "leaf"), (2, "مؤدبانه", "rose"), (3, "ضمیر", "plum"), (4, "مقدار", "gold"),
        (5, "جشن", "leaf"), (6, "رستوران", "rose"), (7, "پرداخت", "blue"), (8, "دستور", "gold"),
        (9, "واژه ۱", "leaf"), (10, "واژه ۲", "blue"), (11, "سؤال", "plum"), (12, "پاسخ", "plum"),
    ]
    tiles = "".join(
        f'<a class="tile tone-{tone}" href="#page-{n}"><b>{book.fa(str(n))}</b><small>{book.fa(label)}</small></a>'
        for n, label, tone in tiles_data
    )
    strip = f'<div class="page-strip">{tiles}</div>'

    sections = [
        ("گرامر با شکل", "درخواست مؤدبانه و ضمیرها", 2, 3),
        ("موقعیت‌های روزمره", "خرید، رستوران و دستور غذا", 4, 8),
        ("واژه‌ها", "۷۶ واژه، آلمانی · انگلیسی · فارسی", 9, 10),
        ("تمرین و پاسخ", "۲۰ سؤال با دلیلِ هر پاسخ", 11, 12),
    ]
    cards = [
        f'<a class="map-card" href="#page-{first}"><strong>{book.fa(title)}</strong>'
        f'<small>{book.fa(description)}</small><b>{book.fa(f"صفحهٔ {first} تا {last}")}</b></a>'
        for title, description, first, last in sections
    ]
    journey = book.guide_scene_cards(
        [
            ("cart", "خرید", "Wir brauchen noch Eier.", "هنوز تخم‌مرغ لازم داریم."),
            ("bowl", "سفارش", "Ich hätte gern die Suppe.", "لطفاً سوپ می‌خواهم."),
            ("receipt", "پرداخت", "Die Rechnung, bitte.", "لطفاً صورت‌حساب."),
        ],
        flow=True,
    )
    body = (
        '<article class="sheet cover cover-visual compact-cover v2-cover" id="page-1">'
        '<div class="hero">'
        f'<div class="kicker">{book.de("Starten wir! A2 · Lektion 5")}</div>'
        '<h1 lang="de">Guten Appetit!</h1>'
        '<p class="fa-title">نوش جان!</p>'
        f'{book.HERO}</div>'
        + explain([
            "این جزوه درس ۵ را در ۱۲ صفحه مرور می‌کند: خرید، رستوران، پرداخت و دستور غذا.",
            "هر صفحه اول یک شکل ساده و یک قانون کوتاه دارد، بعد جمله‌های آلمانی.",
            "قانون ساده: اول شکل را ببین، بعد جمله را بلند بخوان، آخر تمرین کن.",
        ])
        + dia("چهار قدم برای استفاده از این جزوه", path, "d-path")
        + dia("نقشهٔ ۱۲ صفحه؛ روی هر خانه بزن", strip + book.grid(cards, "four", "compact-map"), "d-map")
        + dia("سه لحظه از همین درس", journey, "d-journey")
        + book.foot(1)
        + "</article>"
    )
    return body


# ---------------------------------------------------------------- page 2
def polite():
    order, request = GUIDE_PAGES[:2]
    ladder_items = [
        (1, "Ich will ein Wasser.", "من آب می‌خواهم!", "خیلی مستقیم؛ مثل دستور"),
        (2, "Ich möchte ein Wasser.", "من آب می‌خواهم.", "خوب و معمولی"),
        (3, "Ich hätte gern ein Wasser.", "لطفاً یک آب می‌خواهم.", "مؤدبانه برای سفارش"),
        (4, "Könnten Sie mir ein Wasser bringen?", "ممکن است یک آب برایم بیاورید؟", "مؤدبانه‌ترین پرسش"),
    ]
    rungs = []
    for level, german, persian, tag in ladder_items:
        hearts = "".join(heart(i < level) for i in range(4))
        rungs.append(
            f'<div class="rung r{level}"><div class="hearts">{hearts}</div>'
            f'{D(german, "div", "de rung-de")}<p>{book.fa(persian)}</p><em>{book.fa(tag)}</em></div>'
        )
    ladder = (
        '<div class="ladder">' + "".join(rungs) + "</div>"
        f'<div class="ladder-axis"><span>{book.fa("مستقیم")}</span>{arr("l")}<span>{book.fa("مؤدب‌تر")}</span></div>'
    )

    builder = (
        slotrow("سفارش", [
            ("Ich", "who", "چه کسی؟", "1"),
            ("hätte", "verb", "فعل: جای دوم", "2"),
            ("gern", "plain", "با میل", "3"),
            ("eine Suppe.", "obj", "چه چیزی؟", "4"),
        ])
        + slotrow("پرسش", [
            ("Könnten", "verb", "فعل: اول جمله", "1"),
            ("Sie", "who", "چه کسی؟", "2"),
            ("mir die Karte", "obj", "برای من، منو", "3"),
            ("bringen?", "end", "فعل اصلی: آخر", "4"),
        ])
        + '<p class="slot-legend">'
        + f'<span class="s-verb">{book.fa("فعل مؤدبانه")}</span><span class="s-who">{book.fa("چه کسی")}</span>'
        + f'<span class="s-obj">{book.fa("چیز مورد نظر")}</span><span class="s-end">{book.fa("کار اصلی در پایان")}</span></p>'
    )

    people = [("ich", "person"), ("du", "person"), ("er / sie / es", "person"), ("wir", "friends"), ("ihr", "friends"), ("sie / Sie", "friends")]
    have = ("hätte", "hättest", "hätte", "hätten", "hättet", "hätten")
    can = ("könnte", "könntest", "könnte", "könnten", "könntet", "könnten")
    head = "".join(f'<div class="cj-head">{icon(sym)}<span class="de" dir="ltr">{book.esc(p)}</span></div>' for p, sym in people)
    row_a = "".join(f'<div class="cj cj-have">{book.esc(v)}</div>' for v in have)
    row_b = "".join(f'<div class="cj cj-can">{book.esc(v)}</div>' for v in can)
    conj = (
        '<div class="conj" dir="ltr" lang="de">'
        f'<div class="cj-label"></div>{head}'
        f'<div class="cj-label cj-have">haben</div>{row_a}'
        f'<div class="cj-label cj-can">können</div>{row_b}</div>'
    )

    body = (
        explain([
            "این صفحه یاد می‌دهد چطور مؤدبانه چیزی بخواهی.",
            "قانون اول: برای سفارش بگو Ich hätte gern …؛ از Ich will مؤدبانه‌تر است.",
            "قانون دوم: در پرسش با Könnten Sie، فعل اصلی آخر جمله می‌رود.",
        ])
        + dia("نردبان مؤدب بودن: از مستقیم تا مؤدبانه", ladder, "d-ladder")
        + dia("جمله‌ساز: هر کلمه کجا می‌نشیند؟", builder, "d-slots")
        + why("چرا hätte مؤدبانه است؟", "hätte مثل «اگر ممکن باشد…» است و سفارش را نرم می‌کند. Ich will مثل یک دستور شنیده می‌شود. پس برای رستوران، hätte gern بگو.")
        + dia("فعل با چه کسی عوض می‌شود", conj, "d-conj")
        + dia("خبری یا پرسشی؟ جای فعل را ببین", book.guide_board(GUIDE_BOARDS[1]), "d-swap")
        + book.guide_quiz(("از پیشخدمت یک لیوان آب بخواه.", "Könnten Sie mir ein Glas Wasser bringen?", "Sie کسی است که آب را می‌آورد. bringen آخر می‌آید."))
    )
    return page(2, "مؤدبانه سفارش بده، مؤدبانه بپرس", "hätte gern · könnte", body, "rose", "p-polite")


# ---------------------------------------------------------------- page 3
def pronouns():
    branches = [
        ("der", "der Löffel", "spoon", "مذکر", "Einer liegt hier.", "Ich nehme einen.", "einer", "einen"),
        ("die", "die Flasche", "bottle", "مؤنث", "Eine steht hier.", "Ich nehme eine.", "eine", "eine"),
        ("das", "das Glas", "jar", "خنثی", "Eins steht hier.", "Ich nehme eins.", "eins", "eins"),
        ("pl", "die Birnen", "pear", "جمع", "Welche liegen hier.", "Ich nehme welche.", "welche", "welche"),
    ]
    cols = []
    for css, noun, symbol, label, nom_s, akk_s, nom, akk in branches:
        cols.append(
            f'<div class="tr-col g-{css}">'
            f'<div class="tr-node tr-noun">{icon(symbol)}{D(noun, "b")}<small>{book.fa(label)}</small></div>'
            f'{arr("d")}'
            f'<div class="tr-node tr-nom"><span class="tr-pron de" dir="ltr">{nom}</span>{D(nom_s, "div", "de tr-sent")}</div>'
            f'{arr("d")}'
            f'<div class="tr-node tr-akk"><span class="tr-pron de" dir="ltr">{akk}</span>{D(akk_s, "div", "de tr-sent")}</div>'
            "</div>"
        )
    tree = (
        '<div class="tree">'
        '<div class="tr-labels">'
        f'<div class="tr-lab l1"><b>{book.fa("۱) جنس اسم")}</b><small>{book.fa("اول به آرتیکل نگاه کن")}</small></div>'
        f'<div class="tr-lab l2"><b>{book.fa("۲) فاعل")}</b><small>{book.fa("کار را انجام می‌دهد")}</small></div>'
        f'<div class="tr-lab l3"><b>{book.fa("۳) مفعول")}</b><small>{book.fa("کار روی آن انجام می‌شود")}</small></div>'
        "</div>"
        f'<div class="tr-grid">{"".join(cols)}</div></div>'
    )
    root = (
        f'<div class="tr-root"><span>{book.fa("اسم معلوم است؛ کدام ضمیر؟")}</span></div>'
        '<svg class="tr-fan" viewBox="0 0 400 18" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M200 0v8M50 18V8h300v10" fill="none" stroke="#6a477f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )

    roles = (
        '<div class="role-pair">'
        '<div class="role-card r-nom">'
        f'{icon("spoon")}<b>{book.fa("فاعل = Nominativ")}</b>'
        f'<p>{book.fa("چه کسی یا چه چیزی کار می‌کند؟")}</p>'
        + hl([("Einer", "m-nom"), (" liegt hier.", "")])
        + f'<small>{book.fa("یکی اینجاست. خودِ یکی فاعل است.")}</small></div>'
        f'<div class="role-mid">{arr("r")}<span>{book.fa("یا")}</span></div>'
        '<div class="role-card r-akk">'
        f'{icon("lift")}<b>{book.fa("مفعول = Akkusativ")}</b>'
        f'<p>{book.fa("کار روی چه چیزی انجام می‌شود؟")}</p>'
        + hl([("Ich nehme ", ""), ("einen", "m-akk"), (".", "")])
        + f'<small>{book.fa("من یکی را برمی‌دارم. من فاعل‌ام.")}</small></div>'
        "</div>"
    )

    short = (
        '<div class="short-row">'
        f'<div class="short-q">{D("Hast du ein Glas?", "div")}<small>{book.fa("لیوان داری؟")}</small></div>{arr("l")}'
        f'<div class="short-a">{hl([("Ja, ich habe ", ""), ("eins", "m-nom"), (".", "")])}<small>{book.fa("بله، یکی دارم.")}</small></div>'
        "</div>"
        '<div class="short-row">'
        f'<div class="short-q">{D("Haben wir Birnen?", "div")}<small>{book.fa("گلابی داریم؟")}</small></div>{arr("l")}'
        f'<div class="short-a">{hl([("Ja, wir haben ", ""), ("welche", "m-akk"), (".", "")])}<small>{book.fa("بله، چندتا داریم.")}</small></div>'
        "</div>"
        '<p class="compact-caption">' + T("در جمع نامعین از ⟦welche⟧ استفاده کن. ⟦Welche Birnen?⟧ یعنی «کدام گلابی‌ها؟»") + "</p>"
    )

    body = (
        explain([
            "این صفحه یاد می‌دهد اسم را تکرار نکنی و فقط یک ضمیر کوتاه بگذاری.",
            "اول جنس اسم را ببین: der، die، das یا جمع.",
            "بعد بپرس: این چیز کار می‌کند (فاعل) یا کار روی آن انجام می‌شود (مفعول)؟",
            "قانون: فقط برای اسم مذکر فرق هست: einer ← einen.",
        ])
        + dia("درخت انتخاب ضمیر", root + tree, "d-tree")
        + dia("نقش را با یک سؤال پیدا کن", roles, "d-roles")
        + why("چرا فقط یکی عوض می‌شود؟", "در آلمانی فقط اسمِ مذکر در مفعول شکل دیگری می‌گیرد: der → den، پس einer → einen. اسم‌های die، das و جمع در هر دو نقش همان شکل را دارند.")
        + dia("اسم معلوم است؟ کوتاه بگو", short, "d-short")
        + book.guide_quiz(("به‌جای einen Löffel در Ich nehme einen Löffel ضمیر مناسب را بگذار.", "Ich nehme einen.", "Löffel مذکر و در این جمله مفعول است."))
    )
    return page(3, "فاعل، مفعول و ضمیر با تصویر", "einer · einen · eine · eins · welche", body, "plum", "p-pron")


# ---------------------------------------------------------------- page 4
def packaging():
    containers = [
        ("bottle", "eine Flasche Saft", "یک بطری آب‌میوه"),
        ("can", "eine Dose Tomaten", "یک قوطی گوجه"),
        ("jar", "ein Glas Honig", "یک شیشه عسل"),
        ("bag", "eine Tüte Nudeln", "یک کیسه ماکارونی"),
        ("packet", "ein Päckchen Salz", "یک بستهٔ نمک"),
        ("cake", "ein Stück Kuchen", "یک تکه کیک"),
        ("scale", "ein Kilo Äpfel", "یک کیلو سیب"),
        ("water", "ein Liter Milch", "یک لیتر شیر"),
    ]
    grid_cells = "".join(
        f'<figure class="cont c{i % 4}">{icon(sym)}{D(g, "div", "de cont-de")}<figcaption>{book.fa(p)}</figcaption></figure>'
        for i, (sym, g, p) in enumerate(containers)
    )
    cont_grid = f'<div class="cont-grid">{grid_cells}</div>'

    # scaled bar chart: heights proportional to weight (1000 g = full height)
    bars = [(100, "100 g", "100 Gramm Käse", "۱۰۰ گرم"), (250, "250 g", "250 Gramm Butter", "۲۵۰ گرم، یک‌چهارم کیلو"),
            (500, "500 g", "500 Gramm Nudeln", "۵۰۰ گرم، نیم کیلو"), (1000, "1000 g", "ein Kilo Äpfel", "۱۰۰۰ گرم، یک کیلو")]
    svg_bars = []
    palette = ["#c9dd9b", "#f2cf7a", "#eba26d", "#c9566f"]
    width, column = 78, 135
    for index, (grams, label, _german, _fa) in enumerate(bars):
        height = 66 * grams / 1000
        x = index * column + (column - width) / 2
        y = 100 - height
        svg_bars.append(
            f'<rect x="{x}" y="{y:.1f}" width="{width}" height="{height:.1f}" rx="5" fill="{palette[index]}" stroke="#7a5a1a" stroke-width="1.8"/>'
            f'<text x="{x + width / 2}" y="{y - 4:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="#5a3d0a">{label}</text>'
        )
    chart = (
        '<svg class="qty-chart" viewBox="0 0 540 106" role="img" aria-label="Gewicht" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M2 100h536" stroke="#7a5a1a" stroke-width="2.4"/>'
        '<path d="M2 34h536" stroke="#7a5a1a" stroke-width="1" stroke-dasharray="4 5" opacity=".5"/>'
        '<text x="538" y="30" text-anchor="end" font-size="13" fill="#7a5a1a">1 Kilo</text>'
        + "".join(svg_bars) + "</svg>"
    )
    labels = "".join(
        f'<div>{D(g, "b")}<small>{book.fa(p)}</small></div>' for _grams, _l, g, p in bars
    )
    qty = (
        f'<div class="qty-wrap"><div class="qty-side">{icon("scale")}'
        f'<p class="de" dir="ltr">1000 g = 1 Kilo</p><p class="de" dir="ltr">1000 ml = 1 Liter</p></div>'
        f'<div class="qty-main">{chart}<div class="qty-labels">{labels}</div></div></div>'
    )

    formula = (
        slotrow("الگو", [
            ("zwei", "num", "عدد", ""),
            ("Flaschen", "cont", "ظرف: جمع", ""),
            ("Saft", "food", "محتوا", ""),
        ])
        + '<div class="plural-line">'
        + f'{D("eine Flasche", "span")}{arr("r")}{D("zwei Flaschen", "span")}'
        + f'<span class="plural-note">{book.fa("ظرف جمع می‌شود")}</span></div>'
        + '<div class="plural-line pl-kilo">'
        + f'{D("ein Kilo", "span")}{arr("r")}{D("zwei Kilo Äpfel", "span")}'
        + f'<span class="plural-note">{book.fa("کیلو و گرم همان می‌ماند")}</span></div>'
    )

    compare = (
        '<div class="cmp-pair">'
        f'<div class="cmp c-a">{icon("bottle")}{icon("bottle")}<div>{D("zwei Flaschen Wasser", "b")}<small>{book.fa("دو ظرف؛ هر بطری ممکن است اندازهٔ دیگری باشد.")}</small></div></div>'
        f'<div class="cmp c-b">{icon("water")}{icon("water")}<div>{D("zwei Liter Wasser", "b")}<small>{book.fa("دو لیتر؛ حجمِ آب را می‌گوییم.")}</small></div></div>'
        "</div>"
    )
    body = (
        explain([
            "این صفحه یاد می‌دهد مقدار و بسته‌بندی را بگویی.",
            "ظرف را بشمار و جمع ببند: eine Flasche، zwei Flaschen.",
            "وزن و حجم را با عدد بگو: ein Kilo، ⟦500 Gramm⟧، ein Liter.",
            "بعد از ظرف حرف اضافه نمی‌آید: eine Flasche Saft.",
        ])
        + dia("هر ظرف، یک عبارت", cont_grid, "d-containers")
        + dia("نمودار وزن: از ۱۰۰ گرم تا یک کیلو", qty, "d-qty")
        + dia("الگوی عبارت مقدار", formula, "d-formula")
        + why("چرا Flasche و Liter فرق دارند؟", "Flasche یک چیز قابل شمارش است، پس جمع می‌شود. Kilo و Liter واحد اندازه‌اند و بعد از عدد معمولاً همان می‌مانند: zwei Kilo، drei Liter.")
        + dia("عدد دربارهٔ ظرف است یا حجم؟", compare, "d-compare")
        + book.guide_quiz(GUIDE_PAGES[4]["quiz"])
    )
    return page(4, "فهرست خرید را با ظرف و عدد بساز", "Verpackungen · Mengen", body, "gold", "p-pack")


# ---------------------------------------------------------------- page 5
def shopping_waste():
    freq = [
        ("immer", 100, "همیشه", "#33714f", "Ich habe immer Wasser da."),
        ("oft", 75, "اغلب", "#7aa24b", "Ich habe oft Käse im Kühlschrank."),
        ("manchmal", 40, "گاهی", "#e0a63c", "Ich koche manchmal Suppe."),
        ("nie", 0, "هرگز", "#b9b2c9", "Ich trinke nie Cola."),
    ]
    rows = []
    for word, percent, persian, color, sample in freq:
        bar = (
            '<svg class="fq-bar" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="100" height="10" rx="3" fill="#e9efe6"/>'
            f'<rect width="{max(percent, 1.5)}" height="10" rx="3" fill="{color}"/></svg>'
        )
        rows.append(
            f'<div class="fq-row">{D(word, "b", "de fq-word")}{bar}<span class="fq-pct">{percent}%</span>'
            f'<span class="fq-fa">{book.fa(persian)}</span>{D(sample, "span", "de fq-sample")}</div>'
        )
    chart = (
        '<div class="fq-chart" dir="ltr"><div class="fq-axis"><span></span><span class="fq-ticks"><i>0 %</i><i>50 %</i><i>100 %</i></span><span></span><span></span><span></span></div>'
        + "".join(rows) + "</div>"
    )

    bins = [
        ("paper", "eine Zeitung", "روزنامه", "Papier", "کاغذ", "blaue Tonne", "سطل آبی", ("tonne", "#5b94d6", "#3d6fae")),
        ("jar", "ein leeres Glas", "شیشهٔ خالی", "Altglas", "شیشهٔ دورریختنی", "Glascontainer", "کانتینر شیشه", ("glass", "#6fb27c", "#4a8d5a")),
        ("apple", "eine Apfelschale", "پوست سیب", "Biomüll", "پسماند آلی", "braune Tonne", "سطل قهوه‌ای", ("tonne", "#a07352", "#7a5237")),
        ("packet", "eine Verpackung", "بسته‌بندی", "Plastik", "پلاستیک و بسته‌بندی", "gelbe Tonne", "سطل زرد", ("tonne", "#f3d04a", "#d1a91f")),
    ]
    lanes = []
    for sym, item, item_fa, material, material_fa, target, target_fa, (kind, color, lid) in bins:
        lanes.append(
            '<div class="sort-row">'
            f'<div class="sort-item">{icon(sym)}{D(item, "b")}<small>{book.fa(item_fa)}</small></div>{arr("l")}'
            f'<div class="sort-mat">{D(material, "b")}<small>{book.fa(material_fa)}</small></div>{arr("l")}'
            f'<div class="sort-bin">{bin_svg(kind, color, lid)}<div>{D(target, "b")}<small>{book.fa(target_fa)}</small></div></div></div>'
        )
    sorting = '<div class="sort">' + "".join(lanes) + "</div>"

    equation = (
        '<div class="eq-row" dir="ltr">'
        f'<div class="eq"><span>{D("brauchen", "b")}<small>{book.fa("لازم")}</small></span><b>6</b></div><i>−</i>'
        f'<div class="eq"><span>{D("haben", "b")}<small>{book.fa("داریم")}</small></span><b>4</b></div><i>=</i>'
        f'<div class="eq eq-need"><span>{D("fehlen", "b")}<small>{book.fa("کم است")}</small></span><b>2</b></div>'
        "</div>"
    )

    body = (
        explain([
            "این صفحه دو چیز یاد می‌دهد: ۱) برای مهمانی چه بخریم، ۲) زباله را در کدام سطل بیندازیم.",
            "قید تکرار می‌گوید چند وقت یک بار: immer همیشه، nie هرگز.",
            "برای زباله اول جنس را بگو: Papier، Glas، Biomüll.",
        ])
        + dia("نمودار قیدهای تکرار", chart, "d-freq")
        + why("نکته", "قید تکرار معمولاً بعد از فعل می‌آید: Ich habe oft Käse. هرچه نوار پرتر باشد، کار بیشتر تکرار می‌شود.")
        + dia("برای جشن چه کم داریم؟", book.guide_board(GUIDE_BOARDS[5]) + equation, "d-count")
        + dia("زباله را تفکیک کن: چیز ← جنس ← سطل", sorting, "d-sort")
        + why("رنگ سطل‌ها", "رنگ و قانون سطل‌ها در هر شهر کمی فرق می‌کند. تابلو یا راهنمای همان‌جا را بخوان. اگر روی بطری Pfand است، پس‌دادنش پول برمی‌گرداند.")
        + book.example("Ich finde Mehrweg gut, weil es Müll spart.", "به نظرم استفادهٔ دوباره خوب است چون زباله را کم می‌کند.")
    )
    return page(5, "خرید برای جشن و تفکیک پسماند", "Einkaufen · Müll sortieren", body, "leaf", "p-waste")


# ---------------------------------------------------------------- page 6
def restaurant():
    stations = [
        ("note", "رزرو کردن", "reservieren", "Ich möchte einen Tisch reservieren.", "می‌خواهم یک میز رزرو کنم."),
        ("table", "رسیدن", "ankommen", "Hätten Sie einen Tisch für zwei?", "میزی برای دو نفر دارید؟"),
        ("menu", "سفارش دادن", "bestellen", "Ich hätte gern die Suppe.", "لطفاً سوپ می‌خواهم."),
        ("bowl", "غذا خوردن", "essen", "Guten Appetit!", "نوش جان!"),
        ("receipt", "پرداخت کردن", "bezahlen", "Die Rechnung, bitte.", "لطفاً صورت‌حساب."),
    ]
    cards = []
    for index, (sym, title, verb, german, persian) in enumerate(stations, 1):
        cards.append(
            f'<div class="st st{index}"><span class="st-num">{book.fa(str(index))}</span>{icon(sym)}'
            f'<b>{book.fa(title)}</b>{D(verb, "small", "de st-verb")}'
            f'{D(german, "div", "de st-de")}<p>{book.fa(persian)}</p></div>'
        )
    timeline = '<div class="timeline">' + arr("l").join(cards) + "</div>"

    turns = [
        ("guest", "person", "مهمان", "Hätten Sie einen Tisch für zwei?", "میزی برای دو نفر دارید؟"),
        ("waiter", "waiter", "پیشخدمت", "Ja, hier ist die Speisekarte.", "بله، این هم منو."),
        ("guest", "person", "مهمان", "Ich hätte gern die Suppe ohne Sahne.", "لطفاً سوپ بدون خامه می‌خواهم."),
    ]
    chat = "".join(
        f'<div class="bubble-row b-{who}"><div class="b-who">{icon(sym)}<small>{book.fa(label)}</small></div>'
        f'<div class="bubble">{D(german, "div")}<p>{book.fa(persian)}</p></div></div>'
        for who, sym, label, german, persian in turns
    )

    invite = (
        '<div class="inv-grid">'
        f'<div class="inv-main">{D("Möchtest du am Freitag mit mir essen gehen?", "div", "de inv-de")}'
        f'<p>{book.fa("دوست داری جمعه با من غذا بخوریم؟")}</p></div>'
        f'<div class="inv-tag">{calendar_svg()}{D("am Freitag", "b")}<small>{book.fa("برای روز: am")}</small></div>'
        f'<div class="inv-tag">{clock_svg()}{D("um 19 Uhr", "b")}<small>{book.fa("برای ساعت: um")}</small></div>'
        "</div>"
    )
    mitohne = (
        '<div class="mo-grid">'
        f'<div class="mo mo-with">{sign_svg(True)}<div>{D("mit Reis", "b")}<small>{book.fa("با برنج")}</small></div></div>'
        f'<div class="mo mo-without">{sign_svg(False)}<div>{D("ohne Sahne", "b")}<small>{book.fa("بدون خامه")}</small></div></div>'
        f'<div class="mo mo-ask">{icon("menu")}<div>{D("Was empfehlen Sie?", "b")}<small>{book.fa("چه چیزی پیشنهاد می‌کنید؟")}</small></div></div>'
        "</div>"
    )
    ready = book.route("Möchten Sie bestellen?", [
        ("بله", "اسم غذا را بگو.", "Ja, die Suppe, bitte."),
        ("هنوز نه", "کمی وقت بخواه.", "Einen Moment, bitte."),
    ], question_language="de")

    body = (
        explain([
            "این صفحه رستوران را قدم‌به‌قدم نشان می‌دهد: رزرو، رسیدن، سفارش، غذا و پرداخت.",
            "برای هر قدم فقط یک جملهٔ آماده لازم داری.",
            "دعوت: Möchtest du …؟ سفارش: Ich hätte gern …",
        ])
        + dia("از رزرو تا پرداخت: پنج قدم", timeline, "d-timeline")
        + dia("یک گفت‌وگوی کوتاه", chat, "d-chat")
        + dia("آماده‌ای سفارش بدهی؟", ready, "d-route")
        + why("چرا Hätten Sie …؟", "با Hätten Sie … مؤدبانه می‌پرسی «آیا دارید؟». این همان hätte صفحهٔ ۲ است.")
        + dia("دعوت: روز با am، ساعت با um", invite, "d-invite")
        + dia("با، بدون و پیشنهاد", mitohne, "d-mitohne")
    )
    return page(6, "از دعوت تا سفارش غذا", "Einladen · im Restaurant", body, "rose", "p-rest")


# ---------------------------------------------------------------- page 7
def payment():
    data = GUIDE_PAGES[8]

    def person_order(label, items, total):
        lines = "".join(f'<div class="ord-line">{D(name, "span")}<i>{D(price, "span")}</i></div>' for name, price in items)
        return (
            f'<div class="ord">{icon("person")}<small>{book.fa(label)}</small>{lines}'
            f'<div class="ord-total">{D(total, "b")}</div></div>'
        )

    a = person_order("مهمان اول", [("Nudeln", "9,50 €"), ("Saft", "2,50 €")], "12,00 €")
    b = person_order("مهمان دوم", [("Suppe", "5,50 €"), ("Tee", "2,50 €")], "8,00 €")
    merge = (
        '<svg class="bill-arrows" viewBox="0 0 200 26" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M45 0v8q0 6 6 6h43q6 0 6 6v4M155 0v8q0 6-6 6h-43q-6 0-6 6v4" fill="none" stroke="#305b88" stroke-width="2.2" stroke-linecap="round"/></svg>'
    )
    split = (
        '<svg class="bill-arrows" viewBox="0 0 200 26" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M100 0v6M100 6q0 6-6 6H57q-6 0-6 6v6M100 6q0 6 6 6h37q6 0 6 6v6" fill="none" stroke="#a33f56" stroke-width="2.2" stroke-linecap="round"/></svg>'
    )
    together = (
        '<div class="bill-col bc-zus">'
        f'<div class="bc-head">{D("zusammen", "b")}<small>{book.fa("یکجا")}</small></div>'
        f'<div class="ord-pair">{a}{b}</div>{merge}'
        f'<div class="bill-big">{icon("receipt")}<div>{D("20,00 €", "b")}<small>{book.fa("یک صورت‌حساب")}</small></div></div>'
        f'{arr("d")}<div class="bill-pay">{icon("person")}<span>{book.fa("یک نفر")} {D("20,00 €", "b")} {book.fa("می‌دهد")}</span></div>'
        f'{D("Zusammen, bitte.", "div", "de bc-say")}</div>'
    )
    apart = (
        '<div class="bill-col bc-get">'
        f'<div class="bc-head">{D("getrennt", "b")}<small>{book.fa("جداگانه")}</small></div>'
        f'<div class="bill-big">{icon("receipt")}<div>{D("20,00 €", "b")}<small>{book.fa("صورت‌حساب تقسیم می‌شود")}</small></div></div>{split}'
        f'<div class="ord-pair">{a}{b}</div>'
        f'{arr("d")}<div class="bill-pay">{icon("friends")}<span>{book.fa("هرکس")} {D("12,00 €", "b")} {book.fa("و")} {D("8,00 €", "b")}</span></div>'
        f'{D("Getrennt, bitte.", "div", "de bc-say")}</div>'
    )
    bill = f'<div class="bill-split">{together}{apart}</div>'

    # tip chart: 20 + 2 = 22
    tip = (
        '<svg class="tip-chart" viewBox="0 0 540 46" role="img" aria-label="Trinkgeld" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="4" y="16" width="400" height="26" rx="6" fill="#396c51"/>'
        '<rect x="404" y="16" width="40" height="26" rx="6" fill="#a33f56"/>'
        '<text x="204" y="35" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">20,00 €</text>'
        '<text x="424" y="12" text-anchor="middle" font-size="13" font-weight="700" fill="#a33f56">2,00 € = 10 %</text>'
        '<text x="454" y="36" font-size="15" font-weight="700" fill="#305b88">= 22,00 €</text></svg>'
    )
    tip_rows = (
        '<div class="tip-steps" dir="ltr">'
        f'<div class="tp"><small>5 %</small><b>1,00 €</b><i>21,00 €</i></div>'
        f'<div class="tp tp-main"><small>10 %</small><b>2,00 €</b><i>22,00 €</i></div>'
        f'<div class="tp"><small>15 %</small><b>3,00 €</b><i>23,00 €</i></div>'
        "</div>"
    )
    tip_block = (
        tip
        + f'<div class="tip-say">{D("Machen Sie 22 Euro, bitte.", "span")}{book.fa("یا")}{D("Stimmt so.", "span")}</div>'
        + tip_rows
    )

    flow_steps = [
        ("receipt", "Die Rechnung, bitte.", "لطفاً صورت‌حساب."),
        ("friends", "Zusammen oder getrennt?", "یکجا یا جدا؟"),
        ("card", "Mit Karte oder bar?", "با کارت یا نقد؟"),
        ("tip", "Stimmt so.", "بقیه برای شما."),
    ]
    flow = arr("l").join(
        f'<div class="pf"><span class="path-num">{book.fa(str(i))}</span>{icon(s)}{D(g, "div", "de pf-de")}<small>{book.fa(p)}</small></div>'
        for i, (s, g, p) in enumerate(flow_steps, 1)
    )

    method = (
        '<div class="cmp-pair">'
        f'<div class="cmp c-a">{icon("card")}<div>{D("Mit Karte, bitte.", "b")}<small>{book.fa("با کارت می‌پردازم.")}</small></div></div>'
        f'<div class="cmp c-b">{icon("coins")}<div>{D("Bar, bitte.", "b")}<small>{book.fa("نقد می‌پردازم؛ mit لازم نیست.")}</small></div></div>'
        "</div>"
    )
    body = (
        explain([
            "این صفحه می‌گوید چطور صورت‌حساب بخواهی و پول بدهی.",
            "پیشخدمت می‌پرسد Zusammen oder getrennt؟ یعنی «یکجا یا جدا؟»",
            "انعام اختیاری است. با Stimmt so بقیهٔ پول را به او می‌بخشی.",
        ])
        + dia("پرداخت از اول تا آخر", f'<div class="pay-flow">{flow}</div>', "d-flow")
        + dia("یکجا یا جدا؟ صورت‌حساب را ببین", bill, "d-bill")
        + dia("نمودار انعام: ۲۰ یورو ← ۲۲ یورو", tip_block, "d-tip")
        + why("چرا Stimmt so؟", "وقتی پول نقد بیشتر از صورت‌حساب می‌دهی و می‌گویی Stimmt so، یعنی «درست است، بقیه را نگه دارید». انعام معمولاً حدود ۵ تا ۱۰ درصد است و اجباری نیست.")
        + dia("با کارت یا نقد؟", method, "d-method")
        + book.guide_quiz(data["quiz"])
    )
    return page(7, "صورت‌حساب، پرداخت و انعام", "Die Rechnung · Trinkgeld", body, "blue", "p-pay")


# ---------------------------------------------------------------- page 8
def recipe():
    steps = [
        ("tomato", "zuerst", "اول", "Zuerst schneide ich die Tomaten.", "اول گوجه‌ها را خرد می‌کنم."),
        ("spoon", "dann", "بعد", "Dann gebe ich das Öl dazu.", "بعد روغن را اضافه می‌کنم."),
        ("bowl", "danach", "بعد از آن", "Danach mische ich alles.", "بعد از آن همه‌چیز را مخلوط می‌کنم."),
        ("table", "zum Schluss", "در پایان", "Zum Schluss serviere ich den Salat.", "در پایان سالاد را سرو می‌کنم."),
    ]
    chain = arr("l").join(
        f'<div class="ch ch{i}"><span class="ch-num">{book.fa(str(i))}</span>{icon(sym)}'
        f'{D(word, "b", "de ch-word")}<small class="ch-fa">{book.fa(fa_word)}</small>'
        f'{D(sent, "div", "de ch-de")}<p>{book.fa(fa_sent)}</p></div>'
        for i, (sym, word, fa_word, sent, fa_sent) in enumerate(steps, 1)
    )

    verbpos = (
        '<div class="vp" dir="ltr" lang="de">'
        '<div class="vp-head"><span class="vp-n">1</span><span class="vp-n vp-n2">2</span><span class="vp-n">3</span><span class="vp-n">4</span><span class="vp-n">5</span></div>'
        '<div class="vp-row"><i class="c-time">Zuerst</i><i class="c-verb">schneide</i><i class="c-who">ich</i><i class="c-obj">die Tomaten.</i><i class="c-gap"></i></div>'
        '<div class="vp-row"><i class="c-time">Dann</i><i class="c-verb">gebe</i><i class="c-who">ich</i><i class="c-obj">das Öl</i><i class="c-end">dazu.</i></div>'
        '<div class="vp-row"><i class="c-time">Danach</i><i class="c-verb">mische</i><i class="c-who">ich</i><i class="c-obj">alles.</i><i class="c-gap"></i></div>'
        '<div class="vp-row"><i class="c-time">Zum Schluss</i><i class="c-verb">serviere</i><i class="c-who">ich</i><i class="c-obj">den Salat.</i><i class="c-gap"></i></div>'
        "</div>"
        '<p class="slot-legend">'
        f'<span class="s-time">{book.fa("کلمهٔ ترتیب: جای ۱")}</span><span class="s-verb">{book.fa("فعل: همیشه جای ۲")}</span>'
        f'<span class="s-who">{book.fa("ich بعد از فعل")}</span><span class="s-end">{book.fa("پیشوند جدا: آخر")}</span></p>'
    )

    convert = (
        '<div class="cv" dir="ltr" lang="de">'
        '<div class="cv-box cv-a"><b class="de">das Öl dazugeben</b><small dir="rtl">' + book.fa("دستور کوتاه (مصدر)") + "</small></div>"
        + arr("r") +
        '<div class="cv-box cv-b"><b class="de"><u>Ich gebe</u> das Öl <u>dazu.</u></b><small dir="rtl">' + book.fa("جملهٔ کامل: دو تکه از فعل") + "</small></div></div>"
    )

    body = (
        explain([
            "این صفحه ترتیب کارها را در دستور غذا یاد می‌دهد.",
            "چهار کلمهٔ ترتیب: zuerst اول، dann بعد، danach بعد از آن، zum Schluss در پایان.",
            "قانون: بعد از این کلمه‌ها، فعل فوراً می‌آید: Zuerst schneide ich …",
        ])
        + dia("چهار قدم دستور غذا", f'<div class="chain">{chain}</div>', "d-chain")
        + dia("فعل همیشه جای دوم است", verbpos, "d-verbpos")
        + why("چرا ich بعد از فعل می‌آید؟", "جای اول را کلمهٔ ترتیب (مثل zuerst) گرفته. فعل باید جای دوم بنشیند، پس ich یک خانه عقب می‌رود: Ich schneide ← Zuerst schneide ich.")
        + dia("از دستور کوتاه به جملهٔ کامل", convert, "d-convert")
        + dia("با یک تصویر یاد بگیر", book.guide_scene_cards(GUIDE_PAGES[9]["compare"]), "d-scenes")
        + book.guide_quiz(GUIDE_PAGES[9]["quiz"])
    )
    return page(8, "دستور غذا را مثل چهار قاب فیلم بخوان", "Zuerst · dann · danach · zum Schluss", body, "gold", "p-recipe")


# ---------------------------------------------------------------- pages 9-10
def dots(level):
    cells = "".join(f'<i class="{"on" if i < level else ""}"></i>' for i in range(5))
    return f'<span class="dots lv{level}" role="img" aria-label="{level} / 5">{cells}</span>'


def vocab_group(group, title, subtitle, tone, entries, symbol):
    rows = []
    for item in entries:
        match = re.match(r"^(der|die|das) (.+)$", item["de"])
        if match:
            article, rest = match.groups()
            german = f'<b class="art-{article}">{article}</b> {book.esc(rest)}'
        else:
            german = book.esc(item["de"])
        tag = f'<span class="extra-tag">{book.fa("خارج از درس")}</span>' if item["extra"] else ""
        klass = ' class="is-extra"' if item["extra"] else ""
        rows.append(
            f'<tr{klass}><td lang="de"><b>{german}</b></td><td lang="en">{book.esc(item["en"])}</td>'
            f'<td class="fa" lang="fa">{book.fa(item["fa"])}</td>'
            f'<td class="ex" lang="de">{book.esc(item["example"])}</td>'
            f'<td class="lv">{dots(item["level"])}{tag}</td></tr>'
        )
    return (
        f'<section class="v-group tone-{tone}"><h2>{icon(symbol)}<span>{book.fa(title)}</span>'
        f'{book.de(subtitle, "span", "de v-sub")}<em>{book.fa("۱۹ واژه")}</em></h2>'
        '<table class="vocab v2-vocab"><colgroup><col style="width:32mm"><col style="width:29mm"><col style="width:33mm">'
        '<col style="width:63mm"><col style="width:29mm"></colgroup>'
        '<thead><tr><th lang="de">Deutsch</th><th lang="en">English</th><th class="fa" lang="fa">فارسی</th>'
        '<th lang="de">Beispiel</th><th class="fa" lang="fa">دشواری</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table></section>'
    )


LEVEL_COLORS = {1: "#9ccf8a", 2: "#7fb6e6", 3: "#b99be0", 4: "#f0b94e", 5: "#e07b92"}


def level_chart(groups_data):
    rows = []
    for title, entries in groups_data:
        counts = {lv: sum(1 for e in entries if e["level"] == lv) for lv in range(1, 6)}
        total = len(entries)
        x = 0
        rects = []
        for lv in range(1, 6):
            width = 300 * counts[lv] / total
            if width:
                rects.append(
                    f'<rect x="{x:.1f}" y="0" width="{width:.1f}" height="12" fill="{LEVEL_COLORS[lv]}" stroke="#fff" stroke-width="1"/>'
                    f'<text x="{x + width / 2:.1f}" y="9.3" text-anchor="middle" font-size="8.5" font-weight="700" fill="#233">{counts[lv]}</text>'
                )
                x += width
        rows.append(
            f'<div class="lc-row"><span class="lc-name">{book.fa(title)}</span>'
            f'<svg viewBox="0 0 300 12" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{"".join(rects)}</svg></div>'
        )
    legend = "".join(
        f'<span class="lc-key"><i style="background:{LEVEL_COLORS[lv]}"></i>{book.fa(f"سطح {lv}")}</span>' for lv in range(1, 5)
    )
    return f'<div class="lc">{"".join(rows)}<div class="lc-legend">{legend}</div></div>'


def learn_steps():
    items = [
        ("eye", "بخوان", "واژه و آرتیکل را با هم بخوان."),
        ("napkin", "بپوشان", "ستون فارسی را بپوشان و حدس بزن."),
        ("note", "بنویس", "واژه را یک بار روی کاغذ بنویس."),
        ("person", "بگو", "با واژه یک جملهٔ کوتاه بساز."),
    ]
    return '<div class="learn">' + arr("l").join(
        f'<div class="ln"><span class="path-num">{book.fa(str(i))}</span>{icon(s)}<div><b>{book.fa(t)}</b><small>{book.fa(d)}</small></div></div>'
        for i, (s, t, d) in enumerate(items, 1)
    ) + "</div>"


GROUP_ICONS = {"food": "tomato", "packaging": "bottle", "shopping": "cart", "restaurant": "menu"}


def vocabulary_page(number, title, groups, words):
    data = []
    sections = []
    for group, topic, german, tone in groups:
        entries = [item for item in words if item["group"] == group]
        assert len(entries) == 19
        data.append((topic, entries))
        sections.append(vocab_group(group, topic, german, tone, entries, GROUP_ICONS[group]))
    first = number == 9
    points = [
        f"این صفحه ۳۸ واژه دارد؛ هر واژه با ترجمه، مثال و درجهٔ دشواری.",
        "اسم را با آرتیکلش یاد بگیر: der آبی، die قرمز، das سبز.",
        "نقطه‌ها دشواری‌اند: یک نقطه آسان، پنج نقطه سخت.",
    ]
    diagram = (
        dia("نمودار دشواری واژه‌ها", level_chart(data), "d-levels")
        if first
        else dia("چهار قدم برای یاد گرفتن واژه‌ها", learn_steps(), "d-learn")
    )
    body = f'<div class="v-top">{explain(points)}{diagram}</div>' + "".join(sections)
    return page(number, title, "Wortschatz · Deutsch, Englisch, Persisch", body, "leaf", "p-vocab")


# ---------------------------------------------------------------- pages 11-12
QUIZ_GROUPS = [
    (1, 5, "ضمیرهای نامعین", "plum", "spoon", 3),
    (6, 10, "درخواست مؤدبانه", "rose", "menu", 2),
    (11, 15, "بسته‌بندی و خرید", "gold", "bottle", 4),
    (16, 20, "رستوران و پرداخت", "blue", "receipt", 6),
]


def group_of(question_id):
    for group in QUIZ_GROUPS:
        if group[0] <= question_id <= group[1]:
            return group
    raise ValueError(question_id)


def group_chip(group, answers):
    first, last, title, tone, symbol, page_no = group
    link = f'<a href="#page-{page_no}">{book.fa(f"صفحهٔ {page_no}")}</a>'
    return (
        f'<div class="q-chip tone-{tone}">{icon(symbol)}<b>{book.fa(title)}</b>'
        f'<span>{book.fa(f"{first} تا {last}")}</span>{link}</div>'
    )


def quiz_column(items, answers, extra=""):
    parts = []
    previous = None
    for item in items:
        group = group_of(item["id"])
        if group is not previous:
            parts.append(group_chip(group, answers))
            previous = group
        label = f'<span class="num">{book.fa(str(item["id"]))}</span>'
        tone = group[3]
        if answers:
            parts.append(
                f'<div class="answer tone-{tone}" id="a-{item["id"]}">{label}<div>'
                f'{book.de(item["answer"], "div", "de solution")}<p class="reason">{book.fa(item["why"])}</p></div></div>'
            )
        else:
            parts.append(
                f'<div class="question tone-{tone}" id="q-{item["id"]}">{label}<div>'
                f'<p class="instruction">{book.fa(item["instruction"])}</p>'
                f'{book.de(item["prompt"], "div", "de prompt")}<div class="writing-line"></div></div></div>'
            )
    first, last = items[0]["id"], items[-1]["id"]
    heading = "پاسخ‌های" if answers else "سؤال‌های"
    return f'<div class="compact-quiz-col"><h2>{book.fa(f"{heading} {first} تا {last}")}</h2>{"".join(parts)}{extra}</div>'


def topic_chart():
    rows = []
    for first, last, title, tone, symbol, page_no in QUIZ_GROUPS:
        squares = "".join(
            f'<a class="sq sq-{tone}" href="#q-{n}">{book.fa(str(n))}</a>' for n in range(first, last + 1)
        )
        rows.append(
            f'<div class="tc-row tone-{tone}">{icon(symbol)}<b>{book.fa(title)}</b>'
            f'<span class="tc-sq">{squares}</span></div>'
        )
    return '<div class="tc">' + "".join(rows) + "</div>"


def check_flow():
    items = [
        ("note", "پاسخ را بخوان", "جواب خودت را با جواب آلمانی مقایسه کن."),
        ("eye", "دلیل فارسی را بخوان", "ببین چرا همین جواب درست است."),
        ("clock", "اگر غلط بود", "به صفحهٔ همان موضوع برگرد و دوباره بخوان."),
    ]
    return '<div class="learn learn3">' + arr("l").join(
        f'<div class="ln"><span class="path-num">{book.fa(str(i))}</span>{icon(s)}<div><b>{book.fa(t)}</b><small>{book.fa(d)}</small></div></div>'
        for i, (s, t, d) in enumerate(items, 1)
    ) + "</div>"


def quiz_page(number, items, answers=False):
    if answers:
        points = [
            "این صفحه جواب ۲۰ سؤال را با دلیلِ فارسی می‌دهد.",
            "اول جواب خودت را با پاسخ آلمانی مقایسه کن.",
            "بعد دلیل فارسی را بخوان؛ یادگیری از اشتباه سریع‌تر است.",
        ]
        diagram = dia("چطور پاسخ را بررسی کنی؟", check_flow(), "d-check")
        title, german = "پاسخ‌ها با دلیل فارسی", "Lösungen 1–20"
    else:
        points = [
            "این صفحه ۲۰ سؤال دارد؛ هر ۵ سؤال یک موضوع است.",
            "اول جواب را روی کاغذ بنویس، بعد به صفحهٔ ۱۲ برو.",
            "اگر جواب را نمی‌دانی، روی شمارهٔ صفحهٔ کنار موضوع بزن و دوباره بخوان.",
        ]
        diagram = dia("چند سؤال از هر موضوع؟", topic_chart(), "d-topics")
        title, german = "۲۰ سؤال تمرینی درس ۵", "Übungen 1–20"
    if answers:
        top, extra = explain(points) + diagram, ""
    else:
        top, extra = explain(points), diagram
    body = (
        top
        + f'<div class="compact-quiz-grid">{quiz_column(items[:10], answers, extra)}{quiz_column(items[10:], answers)}</div>'
    )
    if answers:
        body += (
            '<p class="compact-source">منبعِ سرفصل‌ها: '
            '<a href="https://legacy.hueber.de/media/36/978-3-19-046000-7_Inhalt.pdf#page=2">فهرست رسمی کتاب</a>'
            ' · <a href="https://www.hueber.de/media/36/Starten_wir_A2_Unterrichtsplan_L5.pdf">برنامهٔ آموزشی درس ۵</a></p>'
        )
    return page(number, title, german, body, "plum", "compact-quiz-page p-quiz")


def main():
    words = book.read("vocabulary/words.json")
    questions = book.read("quiz/quiz.json")
    assert len(words) == 76
    assert [item["id"] for item in questions] == list(range(1, 21))
    pages = [
        cover(), polite(), pronouns(), packaging(), shopping_waste(), restaurant(), payment(), recipe(),
        vocabulary_page(9, "واژه‌ها · خوراکی و بسته‌بندی", book.GROUPS[:2], words),
        vocabulary_page(10, "واژه‌ها · خرید و رستوران", book.GROUPS[2:], words),
        quiz_page(11, questions), quiz_page(12, questions, answers=True),
    ]
    assert len(pages) == 12
    css = "".join((ROOT / name).read_text(encoding="utf-8") for name in ("style.css", "compact.css", "compact_v2.css"))
    WORK.mkdir(exist_ok=True)
    HTML.write_text(
        '<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8">'
        '<title>Starten wir! A2 · Lektion 5 · Guten Appetit! · v2</title>'
        f'<style>{book.fonts()}{css}</style><body>{"".join(pages)}</body></html>',
        encoding="utf-8",
    )
    print("Built twelve v2 pages with 76 vocabulary entries and 20 questions and answers.")


if __name__ == "__main__":
    main()
