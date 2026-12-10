"""Inline SVG drawings for the A2 L04 booklet (all drawn here, no external images).

Every public function returns one <svg> string. SVGS maps slot names (used as
{{SVG:name}} in booklet.html) to builder functions taking a context dict.
"""
import math

PLUM, PLUM_D, PLUM_L = "#7e2a5e", "#4f1639", "#f6e8f0"
INK, MUTED = "#14213d", "#4f6168"
DER, DIE, DAS = "#1d4ed8", "#d6293e", "#1f9d55"
BLUE, BLUE_L = "#1d4ed8", "#e8efff"
TEAL, TEAL_L = "#0f766e", "#dcf5f1"
ORANGE, ORANGE_L = "#c2410c", "#ffedd5"
GREEN, GREEN_L = "#15803d", "#e3f6ea"
ROSE, ROSE_L = "#be123c", "#ffe4ea"
GREY = "#64748b"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, label=""):
    return (f'<svg class="vis" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">{body}</svg>')


def T(x, y, s, size=15, fill=INK, anchor="middle", weight=400, fa=False, extra=""):
    d = "rtl" if fa else "ltr"
    lang = "fa" if fa else "de"
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" direction="{d}" unicode-bidi="isolate" lang="{lang}" {extra}>{s}</text>')


def R(x, y, w, h, fill, stroke="none", rx=6, sw=2, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def C(cx, cy, r, fill, stroke="none", sw=2, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def L(x1, y1, x2, y2, col=GREY, w=2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def P(points, fill, stroke="none", sw=2, extra=""):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def arrow(x1, y1, x2, y2, col=GREY, w=3, head=10):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    px, py = -math.sin(a) * head * 0.55, math.cos(a) * head * 0.55
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{col}"/>')


def badge(x, y, n, col=PLUM, r=12):
    return C(x, y, r, col, "#fff", 2) + T(x, y + 5.5, str(n), 15, "#fff", weight=700)


def art(a):
    return {"der": DER, "die": DIE, "das": DAS}[a]


def chip(x, y, w, h, text, fill, tcol="#fff", size=15, rx=8, stroke="none"):
    return R(x, y, w, h, fill, stroke, rx, 2) + T(x + w / 2, y + h / 2 + size * 0.35, text, size, tcol, weight=700)


# ---------------------------------------------------------------- cube pictograms
def _box(x, y, s=40, dx=10, dy=8, alpha=1.0):
    o = f' fill-opacity="{alpha}"'
    st = 'stroke="#92400e" stroke-width="1.6" stroke-linejoin="round"'
    return (f'<polygon points="{x},{y} {x + dx},{y - dy} {x + dx + s},{y - dy} {x + s},{y}" fill="#fde68a"{o} {st}/>'
            f'<polygon points="{x + s},{y} {x + s + dx},{y - dy} {x + s + dx},{y + s - dy} {x + s},{y + s}" fill="#f59e0b"{o} {st}/>'
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fcd34d"{o} {st}/>')


def _ball(cx, cy, r=8, col="#1e293b"):
    return C(cx, cy, r, col, "#fff", 1.5)


def cube(kind):
    bx, by = 45, 50
    body = ""
    if kind == "in":
        body = _box(bx, by, alpha=0.38) + _ball(bx + 24, by + 22)
    elif kind == "an":
        body = _box(bx, by) + _ball(bx - 9, by + 20)
    elif kind == "auf":
        body = _box(bx, by) + _ball(bx + 25, by - 12)
    elif kind == "über":
        body = _box(bx, by) + _ball(bx + 30, 16) + L(bx + 30, 28, bx + 30, 38, "#64748b", 2, 'stroke-dasharray="3 3"')
    elif kind == "unter":
        body = _box(bx, by - 6) + _ball(bx + 24, by + 52) + L(bx + 24, by + 38, bx + 24, by + 43, "#64748b", 2)
    elif kind == "vor":
        body = _box(bx, by) + _ball(bx + 4, by + 46, 9)
    elif kind == "hinter":
        body = _ball(bx + 48, by - 6, 9) + _box(bx, by)
    elif kind == "neben":
        body = _box(bx - 14, by) + _ball(bx + 66, by + 30) + L(bx + 44, by + 30, bx + 56, by + 30, "#64748b", 2, 'stroke-dasharray="3 3"')
    elif kind == "zwischen":
        body = _box(6, by) + _box(78, by) + _ball(67, by + 22)
    return svg(136, 112, body, "cube " + kind)


# ---------------------------------------------------------------- flowchart Wo? / Wohin?
def flow(ctx):
    b = ""
    b += R(30, 4, 580, 42, PLUM, rx=14)
    b += T(320, 26, "in · an · auf · über · unter · vor · hinter · neben · zwischen", 15, "#fff", weight=700)
    b += T(320, 41, "+ اسم", 12.5, "#f6e8f0", fa=True)
    b += arrow(320, 46, 320, 60, PLUM, 3, 9)
    b += P([(320, 60), (480, 104), (320, 148), (160, 104)], "#fff7e6", "#d97706", 3)
    b += T(320, 98, "آیا حرکتی به سمت یک مقصد هست؟", 14, INK, fa=True, weight=700)
    b += T(320, 118, "(کسی / چیزی جابه‌جا می‌شود؟)", 13, INK, fa=True)
    b += arrow(160, 104, 126, 104, BLUE, 3, 9) + L(126, 104, 126, 104, BLUE, 3)
    b += arrow(126, 104, 126, 160, BLUE, 3, 9)
    b += T(143, 94, "خیر", 15, BLUE, fa=True, weight=700)
    b += R(4, 160, 246, 46, BLUE, rx=14)
    b += T(80, 190, "Wo?", 24, "#fff", weight=700)
    b += T(180, 189, "کجا؟ ← ثابت", 14.5, "#fff", fa=True, weight=700)
    b += R(4, 212, 246, 80, BLUE_L, BLUE, 12, 3)
    b += T(127, 238, "Dativ:  dem · dem · der · den", 15.5, BLUE, weight=700)
    b += T(127, 264, "Die Lampe steht", 14.5, INK)
    b += T(127, 283, "auf dem Tisch.", 14.5, INK, weight=700)
    b += arrow(480, 104, 514, 104, ORANGE, 3, 9)
    b += arrow(514, 104, 514, 160, ORANGE, 3, 9)
    b += T(497, 94, "بله", 15, ORANGE, fa=True, weight=700)
    b += R(390, 160, 246, 46, ORANGE, rx=14)
    b += T(466, 190, "Wohin?", 24, "#fff", weight=700)
    b += T(566, 189, "به کجا؟ ← حرکت", 14.5, "#fff", fa=True, weight=700)
    b += R(390, 212, 246, 80, ORANGE_L, ORANGE, 12, 3)
    b += T(513, 238, "Akkusativ:  den · das · die · die", 15.5, ORANGE, weight=700)
    b += T(513, 264, "Ich stelle die Lampe", 14.5, INK)
    b += T(513, 283, "auf den Tisch.", 14.5, INK, weight=700)
    b += R(264, 160, 112, 132, "#f8fafc", "#cbd5e1", 12, 2)
    b += T(320, 182, "فعل کمک می‌کند", 12.5, MUTED, fa=True, weight=700)
    b += T(320, 208, "sein", 14, BLUE, weight=700) + T(320, 226, "stehen", 14, BLUE, weight=700)
    b += T(320, 244, "liegen", 14, BLUE, weight=700) + T(320, 262, "stellen", 14, ORANGE, weight=700)
    b += T(320, 280, "legen · gehen", 14, ORANGE, weight=700)
    return svg(640, 298, b, "Flowchart Wo oder Wohin")


# ---------------------------------------------------------------- article change chart
def articles(ctx):
    b = ""
    cols = [(10, 150, "Nominativ", "ساده", PLUM), (205, 205, "Wo?  →  Dativ", "حالت ثابت", BLUE), (455, 175, "Wohin?  →  Akkusativ", "حرکت", ORANGE)]
    for x, w, t1, t2, col in cols:
        b += R(x, 4, w, 44, col, rx=10)
        b += T(x + w / 2, 25, t1, 15, "#fff", weight=700)
        b += T(x + w / 2, 41, t2, 12.5, "#fff", fa=True)
    rows = [
        ("der", "maskulin", "der Tisch", "auf dem Tisch", "auf den Tisch", "dem", "den", DER, BLUE_L),
        ("das", "neutral", "das Sofa", "auf dem Sofa", "auf das Sofa", "dem", "das", DAS, GREEN_L),
        ("die", "feminin", "die Küche", "in der Küche", "in die Küche", "der", "die", DIE, ROSE_L),
        ("die", "Plural", "die Stühle", "zwischen den Stühlen", "zwischen die Stühle", "den + n", "die", "#b45309", "#fef3c7"),
    ]
    y = 58
    for a, gname, nom, dat, akk, d_art, a_art, col, lt in rows:
        b += R(10, y, 150, 52, lt, col, 10, 2)
        b += T(85, y + 22, nom, 16, col, weight=700)
        b += T(85, y + 41, gname, 12.5, MUTED)
        b += arrow(162, y + 26, 200, y + 26, col, 2.5, 8)
        b += R(205, y, 205, 52, "#fff", BLUE, 10, 2)
        b += T(307, y + 22, dat, 15, INK, weight=700)
        b += T(307, y + 41, "Artikel:  " + d_art, 13, BLUE, weight=700)
        b += arrow(412, y + 26, 450, y + 26, col, 2.5, 8)
        b += R(455, y, 175, 52, "#fff", ORANGE, 10, 2)
        b += T(542, y + 22, akk, 15, INK, weight=700)
        same = (a_art == a)
        b += T(542, y + 41, "Artikel:  " + a_art + ("  (بدون تغییر)" if same else ""), 13, ORANGE, weight=700)
        y += 60
    b += R(10, 300, 620, 40, PLUM_L, PLUM, 10, 2)
    b += T(150, 326, "dem – dem – der – den", 16, PLUM_D, weight=700)
    b += L(290, 308, 290, 332, PLUM, 2)
    b += T(375, 326, "der → den", 16, PLUM_D, weight=700)
    b += T(530, 326, "فقط مذکر عوض می‌شود:", 14, PLUM_D, fa=True, weight=700)
    return svg(640, 346, b, "Artikel chart Dativ Akkusativ")


# ---------------------------------------------------------------- contractions
def contractions(ctx):
    b = ""
    items = [("in", "dem", "im", "Wo?", BLUE), ("in", "das", "ins", "Wohin?", ORANGE),
             ("an", "dem", "am", "Wo?", BLUE), ("an", "das", "ans", "Wohin?", ORANGE)]
    w = 150
    for i, (p, a, r, wo, col) in enumerate(items):
        x = 8 + i * (w + 8)
        b += R(x, 4, w, 112, "#fff", col, 12, 2.5)
        b += chip(x + 10, 14, 52, 30, p, "#e2e8f0", INK, 16)
        b += T(x + 70, 36, "+", 18, GREY, weight=700)
        b += chip(x + 80, 14, 60, 30, a, "#e2e8f0", INK, 16)
        b += arrow(x + 75, 48, x + 75, 66, col, 3, 8)
        b += chip(x + 30, 68, 90, 36, r, col, "#fff", 22)
    return svg(640, 120, b, "Contractions im ins am ans")


# ---------------------------------------------------------------- room scene
def room(ctx):
    b = ""
    b += R(0, 0, 640, 262, "#f6e8f0")
    b += R(0, 262, 640, 78, "#e0c79a")
    for x in range(0, 640, 64):
        b += L(x, 262, x - 10, 340, "#c9ad78", 1.5)
    b += R(0, 256, 640, 8, "#b08a56", rx=0)
    # window
    b += R(436, 36, 104, 104, "#bfe3ff", "#7a5c3d", 4, 5)
    b += L(488, 36, 488, 140, "#7a5c3d", 4) + L(436, 88, 540, 88, "#7a5c3d", 4)
    b += P([(436, 140), (460, 112), (488, 130), (520, 100), (540, 120), (540, 140)], "#8ed081")
    b += C(520, 60, 10, "#ffd24a")
    # picture over sofa
    b += L(130, 30, 130, 56, "#6b7280", 2) + L(130, 56, 100, 66, "#6b7280", 1.5) + L(130, 56, 160, 66, "#6b7280", 1.5)
    b += R(88, 66, 84, 62, "#a16207", "#6b3f08", 3, 4)
    b += R(96, 74, 68, 46, "#cfe8ff")
    b += P([(96, 120), (116, 96), (132, 112), (146, 92), (164, 120)], "#6aa84f")
    b += C(150, 86, 6, "#ffd24a")
    # sofa
    b += R(34, 168, 194, 62, "#5b7fc7", "#2f4a8a", 14, 3)
    b += R(34, 204, 194, 46, "#7b9be0", "#2f4a8a", 10, 3)
    b += R(22, 188, 30, 66, "#4a6bb5", "#2f4a8a", 12, 3)
    b += R(210, 188, 30, 66, "#4a6bb5", "#2f4a8a", 12, 3)
    b += R(40, 250, 12, 10, "#5b3a1e", rx=2) + R(200, 250, 12, 10, "#5b3a1e", rx=2)
    # plant
    b += P([(252, 234), (284, 234), (279, 258), (257, 258)], "#c2603a", "#8a3d1f", 2)
    for ang, ln in ((-35, 30), (0, 38), (35, 30), (-65, 22), (65, 22)):
        a = math.radians(ang - 90)
        b += f'<ellipse cx="{268 + math.cos(a) * ln * 0.6:.1f}" cy="{232 + math.sin(a) * ln:.1f}" rx="9" ry="16" fill="#2f9e5a" transform="rotate({ang} {268 + math.cos(a) * ln * 0.6:.1f} {232 + math.sin(a) * ln:.1f})"/>'
    # rug
    b += R(292, 258, 190, 18, "#d9824b", "#a3501f", 8, 2)
    for x in range(306, 480, 24):
        b += L(x, 260, x, 274, "#f3b68a", 3)
    # table
    b += R(312, 196, 152, 12, "#8b5a2b", "#5b3a1e", 3, 2)
    b += R(322, 208, 10, 52, "#8b5a2b", "#5b3a1e", 2, 2) + R(444, 208, 10, 52, "#8b5a2b", "#5b3a1e", 2, 2)
    # bottle + cup on table
    b += R(336, 168, 20, 28, "#2f9e5a", "#1d6b3b", 5, 2) + R(341, 154, 10, 16, "#2f9e5a", "#1d6b3b", 3, 2)
    b += P([(412, 178), (440, 178), (436, 196), (416, 196)], "#fff", "#7c3aed", 2)
    # hanging lamp
    b += L(388, 0, 388, 96, "#4b5563", 3)
    b += P([(362, 128), (414, 128), (402, 98), (374, 98)], "#ffd24a", "#b8860b", 2.5)
    b += C(388, 136, 7, "#fff3b0", "#b8860b", 1.5)
    # ball under table
    b += C(425, 244, 15, "#d6293e", "#7f1d1d", 2.5)
    b += P([(411, 244), (439, 244)], "none", "#fff", 2)
    # chair
    b += R(488, 222, 46, 10, "#a16207", "#6b3f08", 3, 2)
    b += R(522, 176, 12, 56, "#a16207", "#6b3f08", 3, 2)
    b += R(490, 232, 8, 28, "#a16207", "#6b3f08", 2, 2) + R(524, 232, 8, 28, "#a16207", "#6b3f08", 2, 2)
    # cabinet
    b += R(556, 76, 78, 184, "#b9854f", "#6b4423", 6, 3)
    b += L(595, 80, 595, 258, "#6b4423", 3)
    b += R(586, 150, 6, 22, "#3d2810", rx=2) + R(598, 150, 6, 22, "#3d2810", rx=2)
    b += R(566, 90, 20, 28, "#f4d58d", rx=2) + R(604, 90, 20, 28, "#f4d58d", rx=2)
    # labels (article colour + noun) on white pills
    def lab(cx, cy, a, noun, w):
        return (R(cx - w / 2, cy - 11, w, 22, "#fff", art(a), 6, 2) +
                f'<text x="{cx}" y="{cy + 5}" font-size="13" font-weight="700" text-anchor="middle" direction="ltr" lang="de">'
                f'<tspan fill="{art(a)}">{a}</tspan><tspan fill="{INK}"> {noun}</tspan></text>')
    for cx, cy, a, noun, w in ((130, 232, "das", "Sofa", 84), (130, 146, "das", "Bild", 80), (268, 300, "die", "Pflanze", 104),
                               (366, 222, "der", "Tisch", 76), (300, 118, "die", "Lampe", 88), (284, 142, "die", "Flasche", 96),
                               (400, 300, "der", "Ball", 70), (509, 156, "der", "Stuhl", 82), (590, 205, "der", "Schrank", 92),
                               (500, 300, "der", "Teppich", 100), (488, 90, "das", "Fenster", 96)):
        b += lab(cx, cy, a, noun, w)
    b += L(500, 289, 470, 272, "#a3501f", 2)
    b += L(425, 289, 425, 262, "#7f1d1d", 2)
    b += L(268, 289, 268, 262, "#8a3d1f", 2)
    return svg(640, 340, b, "Room scene")


# ---------------------------------------------------------------- verb pairs
def pair_stellen(ctx):
    return _pair("stellen", "stehen", "Ich stelle die Flasche", "auf den Tisch.", "Die Flasche steht", "auf dem Tisch.",
                 "گذاشتنِ ایستاده", "ایستاده بودن", BLUE, BLUE_L, "bottle")


def pair_legen(ctx):
    return _pair("legen", "liegen", "Ich lege das Buch", "auf den Tisch.", "Das Buch liegt", "auf dem Tisch.",
                 "گذاشتنِ خوابیده", "خوابیده بودن", TEAL, TEAL_L, "book")


def pair_haengen(ctx):
    return _pair("hängen", "hängen", "Ich hänge das Bild", "an die Wand.", "Das Bild hängt", "an der Wand.",
                 "آویزان کردن", "آویزان بودن", ORANGE, ORANGE_L, "pic")


def _obj(kind, x, y, moving):
    if kind == "pic":
        g = R(x + 78, y - 2, 16, 70, "#d9ccb8", "#8a7a62", 3, 2)
        if moving:
            g += R(x + 6, y + 14, 56, 40, "#a16207", "#6b3f08", 3, 3) + R(x + 12, y + 20, 44, 28, "#cfe8ff")
            g += P([(x + 12, y + 48), (x + 26, y + 32), (x + 36, y + 42), (x + 46, y + 28), (x + 56, y + 48)], "#6aa84f")
            g += arrow(x + 64, y + 34, x + 76, y + 34, GREY, 3, 8)
        else:
            g += R(x + 14, y + 14, 56, 40, "#a16207", "#6b3f08", 3, 3) + R(x + 20, y + 20, 44, 28, "#cfe8ff")
            g += P([(x + 20, y + 48), (x + 34, y + 32), (x + 44, y + 42), (x + 54, y + 28), (x + 64, y + 48)], "#6aa84f")
            g += L(x + 42, y + 14, x + 79, y + 20, "#4b5563", 1.5) + C(x + 79, y + 20, 3.5, "#374151")
        return g
    g = R(x, y + 58, 96, 9, "#8b5a2b", "#5b3a1e", 2, 1.5)
    if kind == "bottle":
        if moving:
            g += R(x + 34, y + 6, 22, 30, "#2f9e5a", "#1d6b3b", 5, 2) + R(x + 40, y - 8, 10, 16, "#2f9e5a", "#1d6b3b", 3, 2)
            g += arrow(x + 45, y + 40, x + 45, y + 55, GREY, 3, 8)
        else:
            g += R(x + 34, y + 24, 22, 32, "#2f9e5a", "#1d6b3b", 5, 2) + R(x + 40, y + 10, 10, 16, "#2f9e5a", "#1d6b3b", 3, 2)
    else:
        if moving:
            g += P([(x + 22, y + 14), (x + 70, y + 8), (x + 74, y + 28), (x + 26, y + 34)], "#7c3aed", "#4c1d95", 2)
            g += arrow(x + 48, y + 36, x + 48, y + 54, GREY, 3, 8)
        else:
            g += R(x + 18, y + 40, 62, 16, "#7c3aed", "#4c1d95", 3, 2) + L(x + 22, y + 48, x + 76, y + 48, "#e9d5ff", 2)
    return g


def _pair(v1, v2, s1a, s1b, s2a, s2b, fa1, fa2, col, lt, kind):
    b = ""
    # left panel: action
    b += R(4, 4, 292, 196, lt, col, 14, 3)
    b += R(14, 12, 130, 26, col, rx=13) + T(79, 31, "کار (Aktion)", 14.5, "#fff", fa=True, weight=700)
    b += _obj(kind, 14, 48, True)
    b += T(212, 62, v1, 26, col, weight=700)
    b += T(212, 84, "Wohin? → Akkusativ", 13, col, weight=700)
    b += T(212, 104, fa1, 14, MUTED, fa=True)
    b += R(14, 128, 272, 62, "#fff", col, 8, 1.5)
    b += T(150, 152, s1a, 15, INK, weight=700) + T(150, 175, s1b, 15, INK, weight=700)
    # arrow
    b += arrow(300, 100, 340, 100, PLUM, 5, 14)
    b += T(320, 84, "می‌شود", 13, PLUM, fa=True, weight=700)
    # right panel: result
    b += R(344, 4, 292, 196, "#fff", col, 14, 3)
    b += R(354, 12, 140, 26, PLUM, rx=13) + T(424, 31, "نتیجه (Zustand)", 14.5, "#fff", fa=True, weight=700)
    b += _obj(kind, 354, 48, False)
    b += T(552, 62, v2, 26, col, weight=700)
    b += T(552, 84, "Wo? → Dativ", 13, col, weight=700)
    b += T(552, 104, fa2, 14, MUTED, fa=True)
    b += R(354, 128, 272, 62, lt, col, 8, 1.5)
    b += T(490, 152, s2a, 15, INK, weight=700) + T(490, 175, s2b, 15, INK, weight=700)
    return svg(640, 206, b, f"pair {v1} {v2}")


def weakstrong(ctx):
    b = ""
    b += R(4, 4, 308, 128, ORANGE_L, ORANGE, 12, 3)
    b += T(158, 32, "Wohin?-Verben", 19, ORANGE, weight=700)
    b += T(158, 52, "منظم (ضعیف)", 14, MUTED, fa=True)
    b += T(158, 78, "stellen · legen · hängen · verstecken", 15, INK, weight=700)
    b += T(158, 100, "stellte → hat gestellt", 15, ORANGE, weight=700)
    b += T(158, 122, "legte → hat gelegt", 15, ORANGE, weight=700)
    b += R(328, 4, 308, 128, BLUE_L, BLUE, 12, 3)
    b += T(482, 32, "Wo?-Verben", 19, BLUE, weight=700)
    b += T(482, 52, "بی‌قاعده (قوی)", 14, MUTED, fa=True)
    b += T(482, 78, "stehen · liegen · hängen (hing)", 15, INK, weight=700)
    b += T(482, 100, "stand → hat gestanden", 15, BLUE, weight=700)
    b += T(482, 122, "lag → hat gelegen", 15, BLUE, weight=700)
    return svg(640, 136, b, "weak and strong verbs")


def fad(n):
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


# ---------------------------------------------------------------- possessives
def family(ctx):
    cards = [("ich", "من", "mein", "مالِ من", False), ("du", "تو", "dein", "مالِ تو", False),
             ("er / es", "او (م) / آن", "sein", "مالِ او / آن", False), ("sie", "او (مؤنث)", "ihr", "مالِ او", False),
             ("wir", "ما", "unser", "مالِ ما", True), ("ihr", "شما (جمع)", "euer", "مالِ شما", True),
             ("sie", "آن‌ها", "ihr", "مالِ آن‌ها", False), ("Sie", "شما (رسمی)", "Ihr", "مالِ شما (رسمی)", False)]
    b = ""
    for i, (pr, fa, poss, fa2, hot) in enumerate(cards):
        x = 4 + (i % 4) * 158
        y = 4 + (i // 4) * 150
        col = ORANGE if hot else PLUM
        b += R(x, y, 150, 140, ORANGE_L if hot else PLUM_L, col, 12, 3 if hot else 2)
        b += T(x + 75, y + 30, pr, 21, col, weight=700)
        b += T(x + 75, y + 50, fa, 13, MUTED, fa=True)
        b += arrow(x + 75, y + 58, x + 75, y + 80, col, 3, 9)
        b += R(x + 12, y + 84, 126, 34, col, rx=10)
        b += T(x + 75, y + 108, poss, 21, "#fff", weight=700)
        b += T(x + 75, y + 134, fa2, 12.5, MUTED, fa=True)
    return svg(640, 296, b, "family of possessives")


def edrop(ctx):
    b = ""
    rows = [("euer", "e", "eure", True, "حرف e قبل از r می‌افتد"),
            ("euer", "en", "euren", True, "برای مذکر در حالت مفعولی"),
            ("unser", "e", "unsere", False, "در unser چیزی نمی‌افتد")]
    for i, (w, end, res, drop, note) in enumerate(rows):
        y = 6 + i * 62
        b += R(6, y, 132, 50, "#fff", ORANGE, 10, 2.5)
        if drop:
            b += T(72, y + 34, 'eu<tspan fill="#d6293e" text-decoration="line-through">e</tspan>r', 26, INK, weight=700)
        else:
            b += T(72, y + 34, w, 26, INK, weight=700)
        b += T(158, y + 34, "+", 24, GREY, weight=700)
        b += chip(176, y + 6, 70 if len(end) > 1 else 54, 38, "-" + end, ORANGE, "#fff", 22, 10)
        b += arrow(260, y + 25, 300, y + 25, ORANGE, 4, 12)
        b += R(310, y, 150, 50, ORANGE, rx=10)
        b += T(385, y + 35, res, 27, "#fff", weight=700)
        b += T(634, y + 31, note, 14, MUTED, anchor="start", fa=True)
    return svg(640, 192, b, "e-drop in euer")


# ---------------------------------------------------------------- compass
def compass(ctx):
    cx, cy = 320, 180
    b = ""
    b += C(cx, cy, 108, "#f1f8f3", "#b7dcc3", 3)
    star = [(cx, cy - 98), (cx + 20, cy - 20), (cx + 98, cy), (cx + 20, cy + 20), (cx, cy + 98), (cx - 20, cy + 20), (cx - 98, cy), (cx - 20, cy - 20)]
    b += P(star, GREEN, "#0f5a2b", 2.5)
    b += P([(cx, cy - 98), (cx + 20, cy - 20), (cx, cy), (cx - 20, cy - 20)], "#22c55e")
    b += C(cx, cy, 38, PLUM, "#fff", 4)
    b += T(cx, cy - 2, "in der", 14.5, "#fff", weight=700) + T(cx, cy + 16, "Mitte", 14.5, "#fff", weight=700)
    for (lx, ly, l) in ((cx, cy - 112, "N"), (cx + 112, cy, "O"), (cx, cy + 112, "S"), (cx - 112, cy, "W")):
        b += C(lx, ly, 15, "#fff", GREEN, 3) + T(lx, ly + 6, l, 17, GREEN, weight=700)
    for (x, y, de_, fa) in ((cx - 64, 4, "im Norden", "شمال"), (cx - 64, 308, "im Süden", "جنوب"),
                            (500, cy - 24, "im Osten", "شرق"), (14, cy - 24, "im Westen", "غرب")):
        b += R(x, y, 128, 48, "#fff", GREEN, 12, 2.5)
        b += T(x + 64, y + 22, de_, 17, GREEN, weight=700)
        b += T(x + 64, y + 40, fa, 13.5, MUTED, fa=True)
    b += R(14, 30, 150, 50, PLUM_L, PLUM, 10, 2)
    b += T(89, 51, "in der Mitte", 15, PLUM_D, weight=700) + T(89, 70, "در مرکز", 13.5, MUTED, fa=True)
    b += arrow(164, 62, cx - 40, cy - 22, PLUM, 2.5, 9)
    return svg(640, 362, b, "Compass rose")


# ---------------------------------------------------------------- town map
def townmap(ctx):
    b = R(0, 0, 640, 400, "#c4c4cc", rx=10)
    xs = [(10, 134), (156, 305), (335, 489), (511, 630)]
    ys = [(10, 190), (220, 314), (336, 390)]
    for xi, (x0, x1) in enumerate(xs):
        for yi, (y0, y1) in enumerate(ys):
            fill = "#fdf3b8"
            if xi == 2 and yi == 2:
                fill = "#9fd9a0"
            b += R(x0, y0, x1 - x0, y1 - y0, fill, "#e3d58a", 8, 1.5)
    # street names
    b += T(222, 210, "Hauptstraße", 13, "#444", weight=700)
    b += T(420, 328, "Gartenweg", 12, "#444", weight=700)
    b += f'<text x="323" y="90" font-size="13" font-weight="700" fill="#444" text-anchor="middle" transform="rotate(-90 323 90)" direction="ltr">Mühlgasse</text>'
    b += f'<text x="502" y="90" font-size="13" font-weight="700" fill="#444" text-anchor="middle" transform="rotate(-90 502 90)" direction="ltr">Bahnhofstraße</text>'
    b += f'<text x="148" y="90" font-size="12" font-weight="700" fill="#444" text-anchor="middle" transform="rotate(-90 148 90)" direction="ltr">Lindenweg</text>'
    # compass in NW block
    ccx, ccy = 72, 98
    b += C(ccx, ccy, 46, "#fff", "#94a3b8", 2)
    b += P([(ccx, ccy - 38), (ccx + 8, ccy - 8), (ccx + 38, ccy), (ccx + 8, ccy + 8), (ccx, ccy + 38), (ccx - 8, ccy + 8), (ccx - 38, ccy), (ccx - 8, ccy - 8)], GREEN, "#0f5a2b", 1.5)
    for (lx, ly, l) in ((ccx, ccy - 30, "N"), (ccx + 32, ccy + 5, "O"), (ccx, ccy + 40, "S"), (ccx - 32, ccy + 5, "W")):
        b += T(lx, ly, l, 13, "#14213d", weight=700)

    def house(x, y, w, h, wall, roof):
        return (R(x, y + 16, w, h - 16, wall, "#6b4423", 3, 2) + P([(x - 5, y + 18), (x + w / 2, y), (x + w + 5, y + 18)], roof, "#6b4423", 2)
                + R(x + w / 2 - 7, y + h - 24, 14, 24, "#6b4423", rx=2) + R(x + 8, y + 28, 14, 14, "#bfe3ff", "#6b4423", 2, 1.5)
                + R(x + w - 22, y + 28, 14, 14, "#bfe3ff", "#6b4423", 2, 1.5))

    def tag(x, y, w, text, col):
        return R(x, y, w, 24, "#fff", col, 8, 2.5) + T(x + w / 2, y + 17, text, 13.5, col, weight=700)

    # Bäckerei (north)
    b += house(190, 62, 70, 58, "#f4c38a", "#c2603a")
    b += tag(178, 126, 94, "Bäckerei", ORANGE)
    # Gemüsehändler (west)
    b += house(30, 236, 76, 58, "#c7e8b0", "#2f9e5a")
    b += tag(12, 296 - 2, 122, "Gemüsehändler", GREEN)
    # Rathaus-like block NE (decor)
    b += house(538, 64, 70, 58, "#e5d3f0", "#7e2a5e")
    b += tag(540, 126, 64, "Kirche", PLUM)
    # U-Bahn centre
    b += C(320, 205, 19, "#1d4ed8", "#fff", 4) + T(320, 213, "U", 22, "#fff", weight=700)
    b += tag(344, 228, 134, "U-Bahn-Station", BLUE)
    # S-Bahn east
    b += C(574, 205, 19, "#15803d", "#fff", 4) + T(574, 213, "S", 22, "#fff", weight=700)
    b += tag(508, 228, 126, "S-Bahn-Station", GREEN)
    # park
    for (tx, ty) in ((365, 362), (405, 352), (445, 366), (470, 350)):
        b += C(tx, ty, 11, "#2f9e5a", "#1d6b3b", 2) + R(tx - 2, ty + 10, 4, 7, "#6b4423", rx=1)
    b += T(412, 384, "Park", 13, "#14532d", weight=700)
    return svg(640, 400, b, "Invented town map Lindental")


# ---------------------------------------------------------------- opinion scale
def _face(cx, cy, mood, r=19):
    g = C(cx, cy, r, "#fff", INK, 2.5)
    g += C(cx - 7, cy - 5, 2.4, INK) + C(cx + 7, cy - 5, 2.4, INK)
    if mood == -2:
        g += f'<path d="M{cx - 9} {cy + 12} Q{cx} {cy + 3} {cx + 9} {cy + 12}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
        g += L(cx - 11, cy - 12, cx - 3, cy - 9, INK, 2.5) + L(cx + 11, cy - 12, cx + 3, cy - 9, INK, 2.5)
    elif mood == -1:
        g += f'<path d="M{cx - 8} {cy + 11} Q{cx} {cy + 5} {cx + 8} {cy + 11}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    elif mood == 0:
        g += L(cx - 8, cy + 9, cx + 8, cy + 9, INK, 2.5)
    elif mood == 1:
        g += f'<path d="M{cx - 8} {cy + 6} Q{cx} {cy + 13} {cx + 8} {cy + 6}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    else:
        g += f'<path d="M{cx - 10} {cy + 4} Q{cx} {cy + 17} {cx + 10} {cy + 4} Z" fill="{INK}"/>'
    return g


def scale(ctx):
    b = '<defs><linearGradient id="sgrad" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#d6293e"/><stop offset=".5" stop-color="#f5b82e"/><stop offset="1" stop-color="#1f9d55"/></linearGradient></defs>'
    b += R(30, 128, 580, 20, "url(#sgrad)", "none", 10)
    pts = [90, 205, 320, 435, 550]
    moods = [-2, -1, 0, 1, 2]
    for x, m in zip(pts, moods):
        b += _face(x, 138, m)
    # 1
    b += R(6, 18, 170, 78, "#fde2e4", "#d6293e", 12, 2.5) + T(91, 46, "doof!", 19, "#9b1c2c", weight=700) + T(91, 68, "verrückt!", 19, "#9b1c2c", weight=700) + T(91, 88, "احمقانه! / دیوانه‌وار!", 12.5, MUTED, fa=True)
    b += arrow(90, 96, 90, 116, "#d6293e", 2.5, 8)
    # 2
    b += R(100, 180, 210, 70, "#ffe9d6", "#ea580c", 12, 2.5) + T(205, 206, "Das ist doch gefährlich!", 15, "#9a3412", weight=700) + T(205, 230, "این که خطرناک است!", 13, MUTED, fa=True)
    b += arrow(205, 180, 205, 160, "#ea580c", 2.5, 8)
    # 3
    b += R(220, 18, 200, 78, "#fff4cc", "#d99a00", 12, 2.5) + T(320, 44, "Ich glaube, …", 16, "#7a5600", weight=700) + T(320, 66, "Also, ich denke, …", 16, "#7a5600", weight=700) + T(320, 86, "فکر می‌کنم … (ملایم)", 12.5, MUTED, fa=True)
    b += arrow(320, 96, 320, 116, "#d99a00", 2.5, 8)
    # 4
    b += R(330, 180, 210, 70, "#e1f5e7", "#1f9d55", 12, 2.5) + T(435, 206, "Ich finde die Idee gut / toll.", 14.5, "#0f6a3c", weight=700) + T(435, 230, "فکرِ خوبی است", 13, MUTED, fa=True)
    b += arrow(435, 180, 435, 160, "#1f9d55", 2.5, 8)
    # 5
    b += R(434, 18, 200, 78, "#c8efd6", "#15803d", 12, 2.5) + T(534, 44, "Das würde ich", 15, "#0f5a2b", weight=700) + T(534, 64, "gerne machen!", 15, "#0f5a2b", weight=700) + T(534, 86, "دوست دارم انجامش بدهم!", 12.5, MUTED, fa=True)
    b += arrow(550, 96, 550, 116, "#15803d", 2.5, 8)
    b += T(34, 172, "خیلی منفی", 14, "#d6293e", anchor="end", fa=True, weight=700)
    b += T(606, 172, "خیلی مثبت", 14, "#15803d", anchor="start", fa=True, weight=700)
    return svg(640, 262, b, "Opinion scale")


# ---------------------------------------------------------------- phone call flow
def phone(ctx):
    b = ""

    def bub(x, y, w, h, de_lines, fa, fill, stroke, tcol, n=None):
        s = R(x, y, w, h, fill, stroke, 12, 2.5)
        k = len(de_lines)
        top = y + (h - (k * 18 + 17)) / 2 + 14
        for i, ln in enumerate(de_lines):
            s += T(x + w / 2 + (8 if n else 0), top + i * 18, ln, 15, tcol, weight=700)
        s += T(x + w / 2 + (8 if n else 0), top + k * 18 - 1, fa, 12.5, MUTED, fa=True)
        if n:
            s += badge(x + 17, y + h / 2, n, stroke, 11)
        return s

    P1, P2 = ("#f3e1ec", PLUM, PLUM_D), ("#ffe4ea", ROSE, "#881337")
    b += bub(2, 2, 380, 50, ["Guten Tag! Ich rufe wegen der Anzeige an."], "سلام! بابت آگهی تماس می‌گیرم.", *P1, n=1)
    b += arrow(192, 52, 192, 62, PLUM, 3, 8)
    b += P([(192, 62), (352, 100), (192, 138), (32, 100)], "#fff7e6", "#d97706", 3)
    b += T(192, 92, "Ist die Wohnung noch frei?", 14.5, INK, weight=700) + T(192, 112, "آپارتمان هنوز خالی است؟", 12.5, MUTED, fa=True)
    b += badge(72, 100, 2, "#d97706", 11)
    b += arrow(352, 100, 398, 100, ROSE, 3, 9) + T(375, 90, "Nein", 12.5, ROSE, weight=700)
    b += bub(400, 78, 238, 44, ["Nein, tut mir leid."], "نه، متأسفم.", *P2)
    b += arrow(519, 122, 519, 134, ROSE, 3, 8)
    b += R(439, 134, 160, 28, "#e2e8f0", GREY, 14, 2) + T(519, 153, "Auf Wiederhören.", 14.5, INK, weight=700)
    b += arrow(192, 138, 192, 164, GREEN, 3, 9) + T(214, 156, "Ja", 12.5, GREEN, weight=700)
    b += bub(2, 164, 380, 50, ["Wie hoch ist die Miete?"], "اجاره چقدر است؟", *P1, n=3)
    b += arrow(382, 189, 400, 189, GREY, 3, 8)
    b += bub(400, 164, 238, 50, ["550 Euro plus Kosten,", "55 Quadratmeter."], "اجاره ۵۵۰ یورو + هزینه؛ ۵۵ متر.", *P2)
    b += arrow(192, 214, 192, 232, PLUM, 3, 8)
    b += bub(2, 232, 380, 50, ["Danke, ich möchte sie ansehen."], "ممنون، می‌خواهم ببینمش.", *P1, n=4)
    b += arrow(382, 257, 400, 257, GREY, 3, 8)
    b += R(400, 243, 238, 28, "#e2e8f0", GREY, 14, 2) + T(519, 262, "Auf Wiederhören.", 14.5, INK, weight=700)
    return svg(640, 286, b, "Phone call flow")


# ---------------------------------------------------------------- house cross-section
def house(ctx):
    b = ""
    b += R(0, 0, 420, 300, "#e8f4ff", rx=12)
    b += R(0, 214, 420, 86, "#a9835a", rx=0)
    b += R(0, 214, 420, 8, "#4e9a3a", rx=0)
    # keller
    b += R(40, 222, 210, 48, "#7b5a3a", "#3e2a16", 2, 3)
    b += R(62, 232, 40, 30, "#d1d5db", "#4b5563", 5, 2) + C(82, 247, 8, "#ef4444", "#7f1d1d", 2)  # Heizung/boiler
    b += R(130, 240, 28, 22, "#b08a56", "#6b4423", 2, 2) + R(166, 240, 28, 22, "#b08a56", "#6b4423", 2, 2)
    # floors
    for i, (y, cl) in enumerate(((70, "#f9dcb1"), (118, "#f6d3a0"), (166, "#f2c98f"))):
        b += R(40, y, 210, 48, cl, "#6b4423", 2, 3)
        b += R(60, y + 10, 30, 26, "#bfe3ff", "#6b4423", 2, 2) + R(110, y + 10, 30, 26, "#bfe3ff", "#6b4423", 2, 2)
    b += R(186, 178, 26, 36, "#8b5a2b", "#4b2e12", 3, 2) + C(205, 197, 2.5, "#ffd24a")  # door
    # lift shaft
    b += R(224, 72, 22, 142, "#e2e8f0", "#475569", 3, 2)
    b += f'<text x="238" y="143" font-size="13" font-weight="700" fill="#334155" text-anchor="middle" transform="rotate(-90 238 143)" direction="ltr">der Aufzug</text>'
    # roof
    b += P([(28, 72), (145, 8), (262, 72)], "#c2603a", "#7c2d12", 3)
    b += R(210, 14, 16, 32, "#9a3412", "#7c2d12", 2, 2)
    # labels
    labs = [(40, "das Dach", "das", "سقف"), (94, "der Stock (2.)", "der", "طبقه‌ی دوم"), (142, "der Stock (1.)", "der", "طبقه‌ی اول"),
            (190, "das Erdgeschoss", "das", "همکف"), (246, "der Keller", "der", "زیرزمین")]
    for y, de_, a, fa in labs:
        col = art(a)
        b += L(262 if y < 200 else 252, y, 286, y, col, 2.5)
        b += C(286, y, 4, col)
        b += T(296, y + 2, de_, 15.5, col, anchor="start", weight=700)
        b += T(296, y + 21, fa, 13.5, MUTED, anchor="end", fa=True)
    return svg(420, 300, b, "House cross-section")


# ---------------------------------------------------------------- charts of the word list
def counts(ctx):
    groups = ctx["groups"]      # [(persian label, count, colour)]
    levels = ctx["levels"]      # [n1..n5]
    b = ""
    mx = max(c for _, c, _ in groups)
    n = len(groups)
    row = 14
    b += T(170, 16, "تعداد واژه در هر گروه", 14.5, PLUM_D, fa=True, weight=700)
    for i, (fa, cnt, col) in enumerate(groups):
        y = 26 + i * row
        b += T(112, y + 12, fa, 12, INK, anchor="start", fa=True)
        w = 170 * cnt / mx
        b += R(120, y + 1, w, 11.5, col, rx=3)
        b += T(120 + w + 5, y + 12, str(cnt), 12, col, anchor="start", weight=700)
    y0 = 26 + n * row + 10
    b += T(170, y0 + 8, "تعداد واژه در هر سطح سختی (۱ تا ۵)", 14.5, PLUM_D, fa=True, weight=700)
    lmx = max(levels)
    base = y0 + 90
    for i, c in enumerate(levels):
        x = 50 + i * 54
        h = 36 * c / lmx
        b += R(x, base - 20 - h, 38, h, PLUM, rx=5, extra=f'fill-opacity="{0.35 + 0.13 * i:.2f}"')
        b += T(x + 19, base - 24 - h, str(c), 12.5, PLUM_D, weight=700)
        b += T(x + 19, base - 4, str(i + 1), 13, INK, weight=700)
    b += L(40, base - 20, 300, base - 20, "#cbd5e1", 2)
    return svg(340, base + 6, b, "Word counts chart")


# ---------------------------------------------------------------- furniture icons
def _f_bed(x, y):
    return (R(x + 4, y + 8, 6, 44, "#8b5a2b", rx=2) + R(x + 4, y + 30, 52, 16, "#cbd5e1", "#475569", 4, 2) +
            R(x + 10, y + 22, 18, 10, "#fff", "#475569", 4, 1.5) + R(x + 32, y + 22, 18, 10, "#fff", "#475569", 4, 1.5) +
            R(x + 4, y + 44, 52, 7, "#8b5a2b", rx=2) + R(x + 50, y + 22, 6, 30, "#8b5a2b", rx=2))


def _f_schlaf(x, y):
    return (R(x + 2, y + 18, 56, 12, "#8e6bbf", "#4c1d95", 5, 2) + R(x + 2, y + 30, 56, 14, "#a78bda", "#4c1d95", 4, 2) +
            R(x - 2, y + 26, 10, 20, "#7a56b0", "#4c1d95", 4, 2) + R(x + 52, y + 26, 10, 20, "#7a56b0", "#4c1d95", 4, 2) +
            P([(x + 10, y + 48), (x + 58, y + 48), (x + 64, y + 54), (x + 16, y + 54)], "#c4b5fd", "#4c1d95", 1.5))


def _f_matratze(x, y):
    return (R(x + 2, y + 24, 56, 20, "#f1f5f9", "#475569", 7, 2.5) + L(x + 12, y + 34, x + 50, y + 34, "#94a3b8", 2, 'stroke-dasharray="4 4"')
            + C(x + 12, y + 29, 1.8, "#94a3b8") + C(x + 30, y + 29, 1.8, "#94a3b8") + C(x + 48, y + 29, 1.8, "#94a3b8"))


def _f_heizung(x, y):
    g = R(x + 4, y + 14, 52, 5, "#94a3b8", rx=2) + R(x + 4, y + 46, 52, 5, "#94a3b8", rx=2)
    for i in range(6):
        g += R(x + 6 + i * 8, y + 16, 6, 32, "#e2e8f0", "#64748b", 3, 1.8)
    return g + C(x + 58, y + 24, 3, "#ef4444")


def _f_wasch(x, y):
    return (R(x + 6, y + 6, 48, 50, "#f1f5f9", "#475569", 5, 2.5) + C(x + 30, y + 34, 15, "#bfe3ff", "#475569", 3) + C(x + 30, y + 34, 8, "#e8f4ff", "#94a3b8", 1.5) +
            R(x + 11, y + 11, 12, 6, "#94a3b8", rx=2) + C(x + 44, y + 14, 3, "#ef4444"))


def _f_sofa(x, y):
    return (R(x + 6, y + 12, 50, 22, "#5b7fc7", "#2f4a8a", 8, 2) + R(x + 6, y + 30, 50, 16, "#7b9be0", "#2f4a8a", 5, 2) +
            R(x, y + 24, 12, 26, "#4a6bb5", "#2f4a8a", 5, 2) + R(x + 50, y + 24, 12, 26, "#4a6bb5", "#2f4a8a", 5, 2) +
            R(x + 8, y + 50, 6, 6, "#5b3a1e", rx=1) + R(x + 48, y + 50, 6, 6, "#5b3a1e", rx=1))


def _f_teppich(x, y):
    g = P([(x + 12, y + 20), (x + 62, y + 20), (x + 50, y + 46), (x + 0, y + 46)], "#d9824b", "#a3501f", 2.5)
    for i in range(4):
        g += L(x + 14 + i * 11 - i * 1, y + 24, x + 4 + i * 11, y + 42, "#f3b68a", 3)
    return g


def _f_pflanze(x, y):
    g = P([(x + 18, y + 38), (x + 42, y + 38), (x + 38, y + 56), (x + 22, y + 56)], "#c2603a", "#8a3d1f", 2)
    for ang in (-50, -20, 10, 40):
        g += f'<ellipse cx="{x + 30 + ang * 0.35:.1f}" cy="{y + 22 - abs(ang) * 0.1:.1f}" rx="6" ry="15" fill="#2f9e5a" stroke="#1d6b3b" stroke-width="1.5" transform="rotate({ang} {x + 30 + ang * 0.35:.1f} {y + 22 - abs(ang) * 0.1:.1f})"/>'
    return g


def _label_cells(items, widths, y, size=12):
    b, x = "", 0
    for (a, noun), w in zip(items, widths):
        cx = x + w / 2
        b += T(cx, y, a, size, art(a), weight=700) + T(cx, y + 15, noun, size, INK, weight=700)
        x += w
    return b


def furn(ctx):
    widths = [84, 84, 76, 72, 100, 70, 76, 78]
    icons = [_f_schlaf, _f_bed, _f_matratze, _f_heizung, _f_wasch, _f_sofa, _f_teppich, _f_pflanze]
    items = [("das", "Schlafsofa"), ("das", "Doppelbett"), ("die", "Matratze"), ("die", "Heizung"),
             ("die", "Waschmaschine"), ("das", "Sofa"), ("der", "Teppich"), ("die", "Pflanze")]
    b = R(0, 0, 640, 112, "#f6e8f0", rx=12)
    x = 0
    for f, w in zip(icons, widths):
        b += f(x + (w - 62) / 2, 6)
        x += w
    b += _label_cells(items, widths, 82)
    return svg(640, 112, b, "Furniture icons")


# ---------------------------------------------------------------- kitchen icons
def _k_loeffel(x, y):
    return f'<ellipse cx="{x + 14}" cy="{y + 12}" rx="9" ry="12" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>' + R(x + 12, y + 22, 4, 36, "#94a3b8", "#475569", 2, 1.5)


def _k_gabel(x, y):
    g = R(x + 12, y + 22, 4, 36, "#94a3b8", "#475569", 2, 1.5) + R(x + 5, y + 14, 18, 10, "#cbd5e1", "#475569", 3, 1.5)
    for i in range(4):
        g += R(x + 5 + i * 5, y + 0, 3, 18, "#cbd5e1", "#475569", 1, 1.2)
    return g


def _k_messer(x, y):
    return (P([(x + 12, y), (x + 22, y + 8), (x + 20, y + 40), (x + 12, y + 40)], "#cbd5e1", "#475569", 2) + R(x + 11, y + 40, 8, 18, "#5b3a1e", "#2b1a0a", 2, 1.5))


def _k_tasse(x, y):
    return (R(x + 2, y + 14, 30, 30, "#9bb7e0", "#2f4a8a", 6, 2.5) + f'<path d="M{x + 32} {y + 20} q11 0 11 9 q0 9 -11 9" fill="none" stroke="#2f4a8a" stroke-width="3"/>' + R(x + 4, y + 17, 26, 5, "#d6e4fa", rx=2))


def _k_teller(x, y):
    return f'<ellipse cx="{x + 24}" cy="{y + 36}" rx="26" ry="11" fill="#f1f5f9" stroke="#475569" stroke-width="2.5"/><ellipse cx="{x + 24}" cy="{y + 36}" rx="15" ry="5.5" fill="#fff" stroke="#94a3b8" stroke-width="1.5"/>'


def _k_dose(x, y):
    return (R(x + 4, y + 20, 38, 26, "#7c8aa5", "#334155", 5, 2.5) + f'<ellipse cx="{x + 23}" cy="{y + 20}" rx="19" ry="5" fill="#a5b2c8" stroke="#334155" stroke-width="2"/>')


def _k_geschirr(x, y):
    return (f'<ellipse cx="{x + 28}" cy="{y + 50}" rx="28" ry="7" fill="#f1f5f9" stroke="#475569" stroke-width="2"/><ellipse cx="{x + 28}" cy="{y + 40}" rx="24" ry="6" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>'
            f'<ellipse cx="{x + 28}" cy="{y + 30}" rx="20" ry="5" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>' + R(x + 12, y + 8, 14, 18, "#9bb7e0", "#2f4a8a", 4, 2) + L(x + 38, y + 4, x + 38, y + 28, "#94a3b8", 3))


def _k_schrank(x, y):
    return (R(x + 4, y + 2, 52, 56, "#c79a62", "#6b4423", 4, 2.5) + L(x + 30, y + 4, x + 30, y + 56, "#6b4423", 2.5) +
            R(x + 24, y + 26, 4, 12, "#3d2810", rx=1) + R(x + 32, y + 26, 4, 12, "#3d2810", rx=1))


def _k_spuel(x, y):
    return (R(x + 4, y + 2, 52, 56, "#e2e8f0", "#475569", 5, 2.5) + R(x + 8, y + 7, 44, 8, "#94a3b8", rx=2) + R(x + 10, y + 22, 40, 30, "#f8fafc", "#475569", 3, 2) +
            C(x + 46, y + 11, 2.5, "#ef4444") + L(x + 14, y + 36, x + 46, y + 36, "#94a3b8", 2))


def kitchen(ctx):
    widths = [60, 56, 60, 66, 64, 64, 76, 94, 100]
    icons = [_k_loeffel, _k_gabel, _k_messer, _k_tasse, _k_teller, _k_dose, _k_geschirr, _k_schrank, _k_spuel]
    labels = [("der", ["Löffel"]), ("die", ["Gabel"]), ("das", ["Messer"]), ("die", ["Tasse"]), ("der", ["Teller"]),
              ("die", ["Dose"]), ("das", ["Geschirr"]), ("der", ["Küchen-", "schrank"]), ("die", ["Spül-", "maschine"])]
    b = R(0, 0, 640, 124, "#f6e8f0", rx=12)
    x = 0
    for f, w, (a, ns) in zip(icons, widths, labels):
        b += f(x + (w - 56) / 2, 6)
        cx = x + w / 2
        b += T(cx, 82, a, 12, art(a), weight=700)
        for i, n in enumerate(ns):
            b += T(cx, 97 + i * 15, n, 12, INK, weight=700)
        x += w
    return svg(640, 124, b, "Kitchen items")


# ---------------------------------------------------------------- cheat sheet
def cheat(ctx):
    b = ""

    def panel(x, y, w, h, col, lt, title_de, title_fa):
        s = R(x, y, w, h, lt, col, 12, 2.5) + R(x, y, w, 34, col, rx=12) + R(x, y + 20, w, 14, col, rx=0)
        s += T(x + 14, y + 23, title_de, 15.5, "#fff", anchor="start", weight=700)
        s += T(x + w - 14, y + 23, title_fa, 13.5, "#fff", anchor="start", fa=True, weight=700)
        return s
    W = 312
    # 1 wechsel
    b += panel(4, 4, W, 158, BLUE, BLUE_L, "9 Wechselpräp.", "حروف اضافه‌ی دوحالته")
    b += T(160, 56, "in an auf über unter vor hinter neben zwischen", 12.6, BLUE, weight=700)
    b += chip(14, 66, 138, 30, "Wo? → Dativ", BLUE, "#fff", 15)
    b += chip(164, 66, 144, 30, "Wohin? → Akk.", ORANGE, "#fff", 15)
    b += T(83, 118, "dem · dem · der · den", 13.5, BLUE, weight=700) + T(236, 118, "den · das · die · die", 13.5, ORANGE, weight=700)
    b += T(160, 144, "im = in dem   ·   ins = in das", 14, PLUM_D, weight=700)
    # 2 verben
    b += panel(324, 4, W, 158, TEAL, TEAL_L, "Verbpaare", "فعل‌های جفتی")
    b += T(480, 60, "stellen → stehen", 15, TEAL, weight=700) + T(480, 82, "legen → liegen", 15, TEAL, weight=700) + T(480, 104, "hängen → hängen", 15, TEAL, weight=700)
    b += T(480, 128, "Wohin: -te / gestellt", 13.5, ORANGE, weight=700) + T(480, 148, "Wo: stand · lag · hing", 13.5, BLUE, weight=700)
    # 3 possessiv
    b += panel(4, 170, W, 158, ORANGE, ORANGE_L, "unser · euer", "مالکیت")
    b += T(160, 220, "unser: unser · unsere · unseren", 13.8, INK, weight=700)
    b += T(160, 244, "euer: euer · eure · euren", 13.8, INK, weight=700)
    b += T(160, 272, "eu(e)r + e = eure", 17, ORANGE, weight=700)
    b += T(160, 296, "e می‌افتد", 13.5, MUTED, fa=True)
    b += T(160, 318, "Akk. maskulin → -en", 12.6, ORANGE, weight=700)
    # 4 orientierung
    b += panel(324, 170, W, 158, GREEN, GREEN_L, "Orientierung", "جهت‌ها")
    b += T(480, 222, "im Norden · im Süden", 14.5, GREEN, weight=700) + T(480, 244, "im Osten · im Westen", 14.5, GREEN, weight=700)
    b += T(480, 268, "in der Mitte", 14.5, GREEN, weight=700)
    b += T(480, 296, "liegen – lag – hat gelegen", 14, INK, weight=700)
    b += T(480, 318, "Wo liegt …?", 14, GREEN, weight=700)
    # 5 komm
    b += panel(4, 336, W, 158, ROSE, ROSE_L, "Meinung & Telefon", "نظر و تلفن")
    b += T(160, 394, "Ich finde die Idee gut.", 14, "#0f6a3c", weight=700)
    b += T(160, 416, "Das ist doch gefährlich!", 14, "#9a3412", weight=700)
    b += T(160, 440, "Wie hoch ist die Miete?", 14, ROSE, weight=700)
    b += T(160, 462, "Nein, tut mir leid.", 14, ROSE, weight=700)
    b += T(160, 484, "Auf Wiederhören.", 14, ROSE, weight=700)
    # 6 wortschatz
    b += panel(324, 336, W, 158, PLUM, PLUM_L, "Wortschatz", "واژه‌های مهم")
    b += T(480, 394, "das Dach · der Stock · der Keller", 13, INK, weight=700)
    b += T(480, 416, "das Erdgeschoss · der Aufzug", 13, INK, weight=700)
    b += T(480, 440, "die Anzeige · die Kosten · frei", 13, INK, weight=700)
    b += T(480, 462, "der Löffel · die Gabel · das Messer", 13, INK, weight=700)
    b += T(480, 484, "die Tür · der Schlüssel · das Sofa", 13, INK, weight=700)
    return svg(640, 498, b, "Cheat sheet")


# ---------------------------------------------------------------- content map (cover)
def contentmap(ctx):
    pg = ctx["pages"]
    b = ""
    nodes = [
        ("wechsel", 6, 8, BLUE, BLUE_L, "حروف اضافه‌ی دوحالته", "Wechselpräpositionen"),
        ("verben", 438, 8, TEAL, TEAL_L, "فعل‌های جفتی", "stellen · legen · hängen"),
        ("possessiv", 444, 112, ORANGE, ORANGE_L, "مالکیت: unser / euer", "euer · eure · euren"),
        ("orient", 444, 216, GREEN, GREEN_L, "جهت‌ها و نقشه", "Orientierung · liegen"),
        ("komm", 6, 216, ROSE, ROSE_L, "نظر دادن و تلفن", "Meinung · Wohnung mieten"),
        ("wort", 0, 112, PLUM, PLUM_L, "واژه‌ها", "Lernwortschatz S. 65–66"),
        ("fragen", 222, 276, "#475569", "#eef1f6", "۲۰ پرسش و پاسخ", "Fragen · Lösungen"),
        ("cheat", 222, 8, "#b45309", "#fef3c7", "برگه‌ی تقلب", "Spickzettel"),
    ]
    cx, cy = 320, 170
    for key, x, y, col, lt, fa, de_ in nodes:
        w = 196
        tx = x + w / 2
        ty = y + 29
        b += L(cx, cy, tx, ty, col, 3.5, 'stroke-dasharray="1 7"')
    b += C(cx, cy, 64, PLUM, "#fff", 6)
    b += T(cx, cy - 12, "درس ۴", 22, "#fff", fa=True, weight=700)
    b += T(cx, cy + 10, "Lektion 4", 15, "#f6e8f0", weight=700)
    b += T(cx, cy + 30, "Die Ferienwohnung", 12.2, "#f6e8f0")
    for key, x, y, col, lt, fa, de_ in nodes:
        w, h = 196, 58
        if key == "wort":
            x = 6
        b += R(x, y, w, h, lt, col, 14, 3)
        b += T(x + w / 2, y + 22, fa, 15.5, col, fa=True, weight=700)
        b += T(x + w / 2, y + 40, de_, 12.8, INK, weight=700)
        b += R(x + w - 52, y - 9, 50, 20, col, rx=10)
        b += T(x + w - 27, y + 6, pg[key], 12, "#fff", fa=True, weight=700)
    return svg(640, 342, b, "Content map")


def coverart(ctx):
    b = ""
    b += C(130, 100, 92, "#fff", extra='fill-opacity="0.12"')
    b += R(46, 82, 124, 84, "#f9dcb1", "#4f1639", 4, 4)
    b += P([(32, 86), (108, 30), (184, 86)], "#c2603a", "#4f1639", 4)
    b += R(94, 120, 28, 46, "#8b5a2b", "#4f1639", 4, 3) + C(115, 144, 3, "#ffd24a")
    b += R(58, 98, 28, 24, "#bfe3ff", "#4f1639", 3, 3) + R(130, 98, 28, 24, "#bfe3ff", "#4f1639", 3, 3)
    b += R(150, 38, 14, 26, "#9a3412", "#4f1639", 2, 3)
    # key
    b += C(196, 150, 15, "none", "#ffd24a", 7) + L(206, 160, 236, 190, "#ffd24a", 7) + L(222, 176, 232, 166, "#ffd24a", 6) + L(230, 184, 240, 174, "#ffd24a", 6)
    return svg(250, 200, b, "House and key")


SVGS = {
    "map": contentmap, "coverart": coverart,
    "flow": flow, "articles": articles, "contractions": contractions, "room": room,
    "pair_stellen": pair_stellen, "pair_legen": pair_legen, "pair_haengen": pair_haengen, "weakstrong": weakstrong,
    "family": family, "edrop": edrop, "compass": compass, "townmap": townmap, "scale": scale, "phone": phone,
    "house": house, "counts": counts, "furn": furn, "kitchen": kitchen, "cheat": cheat,
}
for _k in ("in", "an", "auf", "über", "unter", "vor", "hinter", "neben", "zwischen"):
    SVGS["cube_" + _k] = (lambda k: (lambda ctx: cube(k)))(_k)


# ---------------------------------------------------------------- small icons (not counted as visuals)
def icon(name):
    paths = {
        "star": '<circle cx="16" cy="16" r="15" fill="#f5b82e" stroke="#b7791f" stroke-width="2"/>'
                '<polygon points="16,5 19.5,12.5 27.5,13.4 21.6,19 23.2,27 16,23 8.8,27 10.4,19 4.5,13.4 12.5,12.5" fill="#fff"/>',
        "warn": '<circle cx="16" cy="16" r="15" fill="#d6293e" stroke="#9b1c2c" stroke-width="2"/>'
                '<path d="M10 10 L22 22 M22 10 L10 22" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>',
        "ok": '<circle cx="16" cy="16" r="15" fill="#1f9d55" stroke="#0f6a3c" stroke-width="2"/>'
              '<path d="M9 16.5 L14 21.5 L23 11" fill="none" stroke="#fff" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>',
        "pen": '<circle cx="16" cy="16" r="15" fill="#7e2a5e" stroke="#4f1639" stroke-width="2"/>'
               '<path d="M9 23 L10 18 L20 8 L24 12 L14 22 Z" fill="#fff"/>',
        "bulb": '<circle cx="16" cy="16" r="15" fill="#0f766e" stroke="#0b4f4a" stroke-width="2"/>'
                '<circle cx="16" cy="14" r="6.5" fill="#fff"/><rect x="12.5" y="21" width="7" height="4" rx="1.5" fill="#fff"/>',
    }
    return f'<svg class="ico" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" aria-hidden="true">{paths[name]}</svg>'
