"""Render the separate twelve-page edition of Starten Wir A2 Lesson 5."""

import re
from pathlib import Path

import build_l05 as book
from guide_content import GUIDE_BOARDS, GUIDE_PAGES


ROOT = Path(__file__).resolve().parent
WORK = ROOT / "compact"
HTML = WORK / "booklet.html"


def compact_page(number, title, german, body, tone="leaf", layout=""):
    return book.page(
        number, "درس ۵ · مرور تصویری", title, german, body, tone, f"compact-page {layout}",
    )


def note(title, body):
    return (
        f'<div class="guide-rule"><b>{book.fa(title)}</b>'
        f'<p>{book.guide_fa(body)}</p></div>'
    )


def line(german, persian):
    return (
        '<div class="compact-line">'
        f'<p>{book.fa(persian)}</p>{book.de(german, "div", "de")}</div>'
    )


def guide_scene(data):
    return book.guide_scene_cards(data["scene"], data.get("flow", False))


def cover():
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
    return (
        '<article class="sheet cover cover-visual compact-cover" id="page-1">'
        '<div class="hero">'
        f'<div class="kicker">{book.de("Starten wir! A2 · Lektion 5")}</div>'
        '<h1 lang="de">Guten Appetit!</h1>'
        '<p class="fa-title">نوش جان!</p>'
        '<p class="intro">مرور تصویری درس ۵ در ۱۲ صفحه. از تصویر شروع کن، جمله را بساز و بعد جواب را ببین.</p>'
        f'{book.HERO}</div>'
        + book.panel("نقشهٔ درس", book.grid(cards, "four", "compact-map"), "topic-map")
        + book.panel("سه لحظه از همین درس", journey)
        + book.foot(1)
        + "</article>"
    )


def polite():
    order, request = GUIDE_PAGES[:2]
    people = ("ich", "du", "er / sie / es", "wir", "ihr", "sie / Sie")
    have = ("hätte", "hättest", "hätte", "hätten", "hättet", "hätten")
    can = ("könnte", "könntest", "könnte", "könnten", "könntet", "könnten")
    head = "<tr><th>Person</th>" + "".join(f"<th>{book.esc(value)}</th>" for value in people) + "</tr>"
    rows = []
    for label, values, tone in (("haben", have, "haben"), ("können", can, "konnen")):
        rows.append(f'<tr><td class="{tone}"><b>{label}</b></td>'
                    + "".join(f"<td>{book.esc(value)}</td>" for value in values) + "</tr>")
    forms = f'<table class="compact-forms" lang="de"><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table>'
    body = (
        book.panel(
            "سفارش غذا یا نوشیدنی با hätte gern",
            guide_scene(order) + book.guide_formula(order["build"]),
            "tint",
        )
        + note("فقط آخر را عوض کن", "برای سفارشِ خودت Ich hätte gern را یک‌تکه به خاطر بسپار. بعد نام چیزی را که می‌خواهی بگو. برای چند نفر بگو Wir hätten gern.")
        + book.panel(
            "پرسش مؤدبانه با könnte",
            guide_scene(request) + book.guide_formula(request["build"]),
        )
        + note("چه کسی کار را می‌کند؟", "اگر خودت می‌خواهی کاری انجام دهی، Könnte ich بگو. اگر از پیشخدمت می‌خواهی کاری بکند، Könnten Sie بگو. کار اصلی را به شکل مصدر در پایان بگذار.")
        + book.panel(
            "فاعل را عوض کن، شکل فعل را هم عوض کن",
            forms + '<p class="compact-caption">'
            + book.guide_fa("در جملهٔ فرضی هم می‌بینی: ⟦Wenn ich Zeit hätte, würde ich kochen.⟧ اگر وقت داشتم، آشپزی می‌کردم.")
            + "</p>",
        )
        + book.guide_quiz(("از پیشخدمت یک لیوان آب بخواه.", "Könnten Sie mir ein Glas Wasser bringen?", "Sie کسی است که آب را می‌آورد. bringen آخر می‌آید."))
    )
    return compact_page(2, "مؤدبانه سفارش بده، مؤدبانه بپرس", "hätte gern · könnte", body, "rose")


def pronouns():
    case, words = GUIDE_PAGES[2:4]
    body = (
        book.panel("یک قاشق؛ دو نقش", guide_scene(case), "tint")
        + note("اول نقشِ جواب", "Einer liegt hier یعنی «یکی اینجاست». خودِ یکی فاعل است. در Ich nehme einen، من کار را انجام می‌دهم و قاشق چیزی است که برمی‌دارم.")
        + book.panel("بعد جنس یا جمع بودن اسم", guide_scene(words))
        + book.panel(
            "جدول انتخاب ضمیر",
            book.form_table(3, show_syntax=False)
            + '<p class="compact-caption">در این جدول فقط اسمِ مذکر با تغییر نقش، شکلش عوض می‌شود. در جمعِ نامعین از <bdi lang="de" dir="ltr">welche</bdi> استفاده کن.</p>',
            "tint",
        )
        + book.panel(
            "اگر اسم معلوم است، دوباره تکرارش نکن",
            line("Hast du ein Glas? Ja, ich habe eins.", "لیوان داری؟ بله، یکی دارم. اینجا به جای تکرار لیوان، eins آمد.")
            + line("Haben wir Birnen? Ja, wir haben welche.", "گلابی داریم؟ بله، چندتا داریم. Welche Birnen? یعنی «کدام گلابی‌ها؟»"),
        )
        + book.guide_quiz(("به‌جای einen Löffel در Ich nehme einen Löffel ضمیر مناسب را بگذار.", "Ich nehme einen.", "Löffel مذکر و در این جمله مفعول است."))
    )
    return compact_page(3, "فاعل، مفعول و ضمیر با تصویر", "einer · einen · eine · eins · welche", body, "plum")


def packaging():
    data = GUIDE_PAGES[4]
    body = (
        book.panel(data["scene_title"], guide_scene(data), "tint")
        + note("ظرف یا واحد؟", data["rule"])
        + book.panel(data["build_title"], book.guide_formula(data["build"]))
        + book.panel(
            "از روی ظرف، عبارت را بخوان",
            book.visual_cards([
                ("jar", "ein Glas Honig", "یک شیشه عسل"),
                ("bag", "eine Tüte Nudeln", "یک بسته ماکارونی"),
                ("packet", "ein Päckchen Salz", "یک بسته کوچک نمک"),
                ("cake", "ein Stück Kuchen", "یک تکه کیک"),
            ]),
            "tint",
        )
        + book.guide_board(GUIDE_BOARDS[4])
        + book.grid([
            book.example("Ein Kilo sind 1.000 Gramm.", "کیلو و گرم برای وزن‌اند."),
            book.example("Zwei Flaschen Saft.", "در عبارت مقدار، اسم خوراکی بدون حرف اضافه بعد از ظرف می‌آید."),
        ])
        + book.guide_quiz(data["quiz"])
    )
    return compact_page(4, "فهرست خرید را با ظرف و عدد بساز", "Verpackungen · Mengen", body, "gold")


def shopping_waste():
    shopping, waste = GUIDE_PAGES[5:7]
    frequency = '<div class="scale">' + "".join(
        f'<div>{book.de(word, "div")}<small dir="rtl">{book.fa(gloss)}</small></div>'
        for word, gloss in (("nie", "هرگز"), ("manchmal", "گاهی"), ("oft", "اغلب"), ("immer", "همیشه"))
    ) + "</div>"
    body = (
        book.panel("برای جشن چه کم داریم؟", guide_scene(shopping), "tint")
        + book.guide_board(GUIDE_BOARDS[5])
        + line("Ich habe oft Käse im Kühlschrank.", "وقتی از موجودی عادی حرف می‌زنی، می‌توانی بگویی اغلب پنیر در یخچال دارم.")
        + book.panel("قیدهای تکرار", frequency)
        + book.panel("پسماند را اول از روی جنس تشخیص بده", guide_scene(waste), "tint")
        + book.guide_formula(waste["build"])
        + note("تابلو را بخوان", "Papier، Altglas و Biomüll نام چند گروه رایج‌اند. قوانین محل را از راهنمای همان‌جا بخوان. اگر روی بطری Pfand است، روش پس‌دادنش را بررسی کن.")
        + line("Ich finde Mehrweg gut, weil es Müll spart.", "می‌توانی نظرت را با یک دلیل بگویی: به نظرم استفادهٔ دوباره خوب است چون زباله را کم می‌کند.")
    )
    return compact_page(5, "خرید برای جشن و تفکیک پسماند", "Einkaufen · Müll sortieren", body, "leaf")


def restaurant():
    data = GUIDE_PAGES[7]
    turns = [
        ("مهمان", "Hätten Sie einen Tisch für zwei?", "میزی برای دو نفر دارید؟"),
        ("پیشخدمت", "Ja, hier ist die Speisekarte.", "بله، این هم منو."),
        ("مهمان", "Ich hätte gern die Suppe ohne Sahne.", "لطفاً سوپ بدون خامه می‌خواهم."),
    ]
    dialogue = '<div class="compact-turns">' + "".join(
        f'<div class="turn"><b class="role">{book.fa(role)}</b><div>{book.de(german, "div")}'
        f'<p class="fa">{book.fa(persian)}</p></div></div>' for role, german, persian in turns
    ) + "</div>"
    body = (
        book.panel("اول دعوت کن", line("Möchtest du am Freitag mit mir essen gehen?", "دوست داری جمعه با هم غذا بخوریم؟ برای تاریخ یا روز am و برای ساعت um به کار می‌رود."))
        + book.panel("از ورود تا پرداخت", guide_scene(data), "tint")
        + book.panel("آماده‌ای سفارش بدهی؟", book.route("Möchten Sie bestellen?", [
            ("بله", "اسم غذا را بگو.", "Ja, die Suppe, bitte."),
            ("هنوز نه", "کمی وقت بخواه.", "Einen Moment, bitte."),
        ], question_language="de"))
        + book.panel("یک گفت‌وگوی کوتاه", dialogue)
        + book.guide_board(GUIDE_BOARDS[7])
        + note("دو کلمهٔ کوچک", "mit یعنی «با» و ohne یعنی «بدون». اگر پیشنهاد می‌خواهی، بپرس ⟦Was empfehlen Sie?⟧")
    )
    return compact_page(6, "از دعوت تا سفارش غذا", "Einladen · im Restaurant", body, "rose")


def payment():
    data = GUIDE_PAGES[8]
    body = (
        book.panel("دو سفارش و یک صورت‌حساب", guide_scene(data), "tint")
        + book.panel(
            "یکجا یا جداگانه؟",
            book.route("Zusammen oder getrennt?", [
                ("یکجا", "یک نفر پولِ هر دو سفارش را می‌دهد.", "Zusammen, bitte."),
                ("جداگانه", "هر نفر پولِ سفارش خودش را می‌دهد.", "Getrennt, bitte."),
            ], question_language="de"),
        )
        + book.panel(data["build_title"], book.guide_formula(data["build"]), "tint")
        + book.guide_board(GUIDE_BOARDS[8])
        + note("انعام اختیاری", "اگر می‌خواهی مبلغ را به ۲۲ یورو برسانی، بگو ⟦Machen Sie 22 Euro, bitte.⟧ اگر نقد داده‌ای و می‌خواهی بقیه را نگه دارند، بگو ⟦Stimmt so.⟧")
        + book.panel("نوع پرداخت", book.guide_scene_cards(data["compare"]))
        + book.guide_quiz(data["quiz"])
    )
    return compact_page(7, "صورت‌حساب، پرداخت و انعام", "Die Rechnung · Trinkgeld", body, "blue")


def recipe():
    return book.walkthrough_page(8, GUIDE_PAGES[9], GUIDE_BOARDS[9])


def vocabulary_table(group, title, subtitle, tone, entries):
    rows = []
    for item in entries:
        match = re.match(r"^(der|die|das) (.+)$", item["de"])
        if match:
            article, rest = match.groups()
            german = f'<b class="art-{article}">{article}</b> {book.esc(rest)}'
        else:
            german = book.esc(item["de"])
        extra = '<span class="extra" aria-label="واژهٔ تکمیلی">★</span> ' if item["extra"] else ""
        rank = (
            f'<span class="rank-chip rank-{item["level"]}">'
            f'{book.fa(str(item["level"]))}</span>'
        )
        rows.append(
            f'<tr><td lang="de"><b>{german}</b></td><td lang="en">{book.esc(item["en"])}</td>'
            f'<td class="fa has-rank" lang="fa">{rank}{extra}{book.fa(item["fa"])}</td></tr>'
        )
    return (
        f'<section class="compact-vocab-section tone-{tone}"><h2>{book.fa(title)}{book.de(subtitle, "span")}</h2>'
        '<table class="vocab"><colgroup><col style="width:38%"><col style="width:25%"><col style="width:37%"></colgroup>'
        '<thead><tr><th lang="de">Deutsch</th><th lang="en">English</th><th class="fa" lang="fa">فارسی</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>{book.vocab_pictures(group)}</section>'
    )


def vocabulary_page(number, description, groups, words):
    left_and_right = []
    for group, topic, german, tone in groups:
        entries = [item for item in words if item["group"] == group]
        assert len(entries) == 19
        left_and_right.append(vocabulary_table(group, topic, german, tone, entries))
    body = (
        '<p class="compact-vocab-note">اسم را با آرتیکلش تکرار کن. '
        'ستاره یعنی واژهٔ تکمیلی و عدد رنگی درجهٔ دشواری از ۱ تا ۵ است.</p>'
        f'<div class="compact-vocab-grid">{"".join(left_and_right)}</div>'
    )
    return compact_page(number, description, "Wortschatz · Deutsch, Englisch, Persisch", body, "leaf", "compact-vocab-page")


def quiz_column(items, answers):
    first, last = items[0]["id"], items[-1]["id"]
    cards = []
    for item in items:
        label = f'<span class="num">{book.fa(str(item["id"]))}</span>'
        if answers:
            cards.append(
                f'<div class="answer" id="a-{item["id"]}">{label}<div>'
                f'{book.de(item["answer"], "div", "de solution")}<p class="reason">{book.fa(item["why"])}</p></div></div>'
            )
        else:
            cards.append(
                f'<div class="question" id="q-{item["id"]}">{label}<div>'
                f'<p class="instruction">{book.fa(item["instruction"])}</p>'
                f'{book.de(item["prompt"], "div", "de prompt")}<div class="writing-line"></div></div></div>'
            )
    heading = "پاسخ‌های" if answers else "سؤال‌های"
    return f'<div class="compact-quiz-col"><h2>{book.fa(f"{heading} {first} تا {last}")}</h2>{"".join(cards)}</div>'


def quiz_page(number, items, answers=False):
    suffix = "برای هر پاسخ، دلیل فارسی‌اش را بخوان." if answers else "ابتدا جواب‌ها را روی کاغذ بنویس. پاسخ تشریحی در صفحهٔ بعد است."
    body = (
        book.lead(suffix)
        + f'<div class="compact-quiz-grid">{quiz_column(items[:10], answers)}{quiz_column(items[10:], answers)}</div>'
    )
    if answers:
        body += (
            '<p class="compact-source">منبعِ سرفصل‌ها: '
            '<a href="https://legacy.hueber.de/media/36/978-3-19-046000-7_Inhalt.pdf#page=2">فهرست رسمی کتاب</a>'
            ' · <a href="https://www.hueber.de/media/36/Starten_wir_A2_Unterrichtsplan_L5.pdf">برنامهٔ آموزشی درس ۵</a></p>'
        )
    title = "پاسخ‌ها با دلیل فارسی" if answers else "۲۰ سؤال تمرینی درس ۵"
    german = "Lösungen 1–20" if answers else "Übungen 1–20"
    return compact_page(number, title, german, body, "plum", "compact-quiz-page")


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
    css = (ROOT / "style.css").read_text(encoding="utf-8") + (ROOT / "compact.css").read_text(encoding="utf-8")
    WORK.mkdir(exist_ok=True)
    HTML.write_text(
        '<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8">'
        '<title>Starten wir! A2 · Lektion 5 · Guten Appetit! · Kurzfassung</title>'
        f'<style>{book.fonts()}{css}</style><body>{"".join(pages)}</body></html>',
        encoding="utf-8",
    )
    print("Built twelve pages with 76 vocabulary entries and 20 questions and answers.")


if __name__ == "__main__":
    main()
