"""Render the A4 handout with WeasyPrint 70 and installed Noto/DejaVu fonts.

Install WeasyPrint with pip, with its Pango system dependency available,
then run `python build.py` from any directory.
"""
from pathlib import Path
from re import sub

from weasyprint import HTML

ROOT = Path(__file__).resolve().parent

CUP_COLOR = "#a84170"
MINT = "#a6c7a8"
LIGHT_MINT = "#dceadb"

POSITIONS = [
    ("in", "داخل", "in der Kiste"),
    ("an", "چسبیده به", "an der Wand"),
    ("auf", "روی", "auf der Kiste"),
    ("über", "بالای", "über der Kiste"),
    ("unter", "زیر", "unter dem Tisch"),
    ("vor", "جلوی", "vor der Kiste"),
    ("hinter", "پشت", "hinter der Kiste"),
    ("neben", "کنار", "neben der Kiste"),
    ("zwischen", "بین", "zwischen den Kisten"),
]


def read(filename):
    return (ROOT / filename).read_text(encoding="utf-8")


def svg(contents, width, height):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"'
        f' role="img">{contents}</svg>'
    )


def cup(x, y, muted=False):
    color = "#bc92ac" if muted else CUP_COLOR
    return (
        f'<g transform="translate({x} {y})" stroke="{color}" stroke-width="2.6">'
        '<path d="M20 4h3a4 4 0 0 1 0 8h-5" fill="none"/>'
        f'<path d="M1 2h20l-2 13a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4z" fill="{color}"/>'
        '<path d="M4 3h13" fill="none" stroke="#f8d9e9" stroke-width="1.5"/>'
        "</g>"
    )


def box(x, y, width=59, lid=True, item=""):
    top = LIGHT_MINT if lid else "#86a789"
    return (
        f'<g transform="translate({x} {y})">'
        f'<path d="M0 10 9 0h{width}l-9 10z" fill="{top}"/>'
        f'{item}<rect y="10" width="{width}" height="25" rx="2" fill="{MINT}"/>'
        f'<path d="M{width} 10l9-10v25l-9 10z" fill="#8db392"/>'
        '</g>'
    )


def position_picture(name):
    shapes = {
        "in": box(51, 42, lid=False, item=cup(16, -8)),
        "an": '<path fill="#d4e4d7" d="M86 12h39v76H86z"/><path stroke="#a6c7a8" stroke-width="2" d="M86 12v76M98 12v76"/>' + cup(60, 41),
        "auf": box(51, 42) + cup(70, 28),
        "über": box(51, 48) + cup(70, 15),
        "unter": '<path d="M45 29h78v9H45zM52 38h8v43h-8zm54 0h8v43h-8z" fill="#a6c7a8"/>' + cup(70, 60),
        "vor": box(51, 36) + cup(70, 64),
        "hinter": cup(77, 28, muted=True) + box(51, 41),
        "neben": box(41, 42) + cup(111, 57),
        "zwischen": box(19, 42, 41) + box(111, 42, 41) + cup(78, 58),
    }
    floor = '<path d="M13 88h154" stroke="#e4d8e3" stroke-width="1.5"/>'
    return svg(floor + shapes[name], 180, 98)


def positions():
    cards = []
    for name, persian, example in POSITIONS:
        explanation = f"<b>{persian}</b>"
        cards.append(
            f'<article class="picto">{position_picture(name)}'
            f'<div class="de"><b>{name}</b> · {example}</div>'
            f'<div class="fa">{explanation}</div></article>'
        )
    return "".join(cards)


def compare_picture(moving):
    wood = '<path d="M67 43h118v8H67zM75 51h7v31h-7zm94 0h7v31h-7z" fill="#789f83"/>'
    floor = '<line x1="33" y1="83" x2="218" y2="83" stroke="#b4c6b7" stroke-width="1.5"/>'
    if moving:
        arrow = '<path d="M54 55q19-44 61-37m-12-6 12 6-10 8" fill="none" stroke="#963d67" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        return svg(floor + wood + cup(29, 54, muted=True) + arrow + cup(121, 22), 250, 88)
    return svg(floor + wood + cup(121, 22), 250, 88)


def map_picture():
    return svg(
        """
        <path fill="#e1efe2" d="M21 15h276v70H21zM386 15h258v70H386zM21 144h276v116H21zM386 144h258v116H386z"/>
        <path fill="#f7fbf7" stroke="#bfcebf" stroke-width="1" d="M0 91h304V0h75v91h286v47H379v137h-75V138H0z"/>
        <path stroke="#c7c0c9" stroke-width="2" stroke-dasharray="5 7" d="M0 115h665M341 0v275"/>
        <path fill="#dfbad0" d="M42 33h145v47H42z"/>
        <path fill="#d7dfc4" d="M450 29h126v46H450z"/>
        <path fill="#f0d2a9" d="M151 166h140v48H151z"/>
        <path fill="#ccb8d4" d="M391 220h125v40H391z"/>
        <g fill="#372b38" font-family="DejaVu Sans" font-size="12" font-weight="bold">
          <text x="114" y="62" text-anchor="middle">Ferienwohnung</text>
          <text x="513" y="57" text-anchor="middle">Park</text>
          <text x="220" y="195" text-anchor="middle">Supermarkt</text>
          <text x="454" y="245" text-anchor="middle">Apotheke</text>
        </g>
        <g fill="#635467" font-family="DejaVu Sans" font-size="11">
          <text x="61" y="130">Gartenstraße</text>
          <text x="355" y="65" transform="rotate(-90 355 65)">Marktstraße</text>
        </g>
        <path fill="none" stroke="#963d67" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" d="M135 99h190a16 16 0 0 1 16 16v106a18 18 0 0 0 18 18h37"/>
        <path fill="none" stroke="#963d67" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" d="m386 229 10 10-10 10"/>
        <g fill="#4b2047">
          <circle cx="135" cy="99" r="13"/><circle cx="341" cy="109" r="13"/><circle cx="341" cy="187" r="13"/>
        </g>
        <g fill="white" font-family="DejaVu Sans" font-size="12" font-weight="bold" text-anchor="middle">
          <text x="135" y="103">1</text><text x="341" y="113">2</text><text x="341" y="191">3</text>
        </g>
        """,
        665,
        275,
    )


def render():
    lesson = read("lesson.html")
    vocabulary = read("vocab.html").replace('<section class="vocab"', '<section id="vocabulary" class="vocab"', 1)
    parts = {
        "cover": read("cover.svg"),
        "vocabulary": vocabulary,
        "positions": positions(),
        "state": compare_picture(moving=False),
        "movement": compare_picture(moving=True),
        "map": map_picture(),
        "practice": read("practice.html"),
    }
    lesson = sub(r"\{\{(\w+)\}\}", lambda match: parts[match.group(1)], lesson)
    document = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>Die Ferienwohnung - Deutsch A2 · Lektion 04</title>
  <meta name="description" content="جزوهٔ فارسی درس چهار آلمانی سطح A2">
  <style>{read("lesson.css")}</style>
</head>
<body>{lesson}</body>
</html>"""
    pdf = HTML(string=document, base_url=ROOT.as_uri()).render()
    expected = lesson.count("<section ")
    if len(pdf.pages) != expected:
        raise RuntimeError(f"Expected {expected} lesson pages, rendered {len(pdf.pages)}.")
    pdf.write_pdf(ROOT / "Deutsch-A2-L04.pdf")


if __name__ == "__main__":
    render()
