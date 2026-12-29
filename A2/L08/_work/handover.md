# Handover – Starten wir! A2 Lektion 8: Glück und Gesundheit
Storage: GitHub ariasorhab/Starten_Wir:/A2/L08/_work/
Code: GitHub ariasorhab/Starten_Wir@main
Last updated: 2026-12-29

## Status
- Detailed edition v2 built 2026-12-29 (user: "the data in each page was not enough" — denser pages, not just more pages), awaiting user review. [Download](../../../Downloads/A2/L08/Deutsch-A2-L08.pdf).
- 19 dense A4 pages, 108 vocabulary entries in 5 theme groups, 36 rows/page (DE/EN/FA + example + difficulty 1–5, extras tagged «خارج از درس»), 24 guided exercises + dialogue/translation tasks with answer key, 20 quiz questions with explained answers, 3 full dialogues (doctor, pharmacy, happiness/stress) with Persian translation and Redemittel. Examples and exercises are original.
- Scope: Konjunktiv II of sein (wäre); temporal prepositions bis, von … bis, seit, ab; comparative/superlative with genauso … wie and als; adjective declension after indefinite article in the nominative (accusative as marked extra); common-mistakes tables and mini-practice on every grammar page; body, doctor's visit, illness, happiness, character traits, nationalities, work.
- Layout follows the approved Lesson 3 / Lesson 6 style: Persian-first RTL, «در یک نگاه» box on every page, «چرا؟» boxes, diagrams/charts/shapes on the grammar and speaking pages (wish cards, timeline, comparison scale, adjective-ending chart, body diagram, thermometer, happiness meter), gender-coded vocabulary, cheat sheet.
- Theme colour: violet (#6D28D9 family) – new, unused by earlier lessons; topic accents teal, rose, amber, green, blue.
- Persian font: B Nazanin (user's stated preference for Persian documents), Latin in Liberation Sans. Note: earlier booklets used Vazirmatn.
- Source scope: Hueber table of contents, chapter 8 "Glück und Gesundheit" (A Fragen Sie Ihren Arzt …, B Glücklich und zufrieden, C Ein glücklicher Mensch). No textbook text copied; no photos used.
- PDF note: the PDF is a binary file. If it is missing from Downloads/A2/L08/ in the repo, it still needs the user's own commit/upload; the source below rebuilds it.

## Rebuild
Needs Python 3, WeasyPrint, and B Nazanin fonts (B-Nazanin.ttf, B-Nazanin-Bold.ttf):

```sh
cd A2/L08/_work/source && FONT_DIR=/path/to/fonts PYTHONPATH=/path/to/weasyprint-libs python3 build_l08_detailed.py
```

build_l08_detailed.py imports the v1 data/CSS base from build_l08.py in the same folder and writes booklet.html + Deutsch-A2-L08.pdf next to itself. Move the PDF to Downloads/A2/L08/.
