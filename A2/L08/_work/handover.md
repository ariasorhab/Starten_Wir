# Handover – Starten wir! A2 Lektion 8: Glück und Gesundheit
Storage: GitHub ariasorhab/Starten_Wir:/A2/L08/_work/
Code: GitHub ariasorhab/Starten_Wir@main
Last updated: 2026-12-29

## Status
- Review booklet built 2026-12-29, awaiting user review. [Download](../../../Downloads/A2/L08/Deutsch-A2-L08.pdf).
- 13 A4 pages, 72 vocabulary entries (DE/EN/FA + example + difficulty 1–5, 4 outside words tagged «خارج از درس»), 20 exercises with explained answers. Examples and exercises are original.
- Scope: Konjunktiv II of sein (wäre); temporal prepositions bis and von … bis; comparative/superlative with genauso … wie and als; adjective declension after indefinite article in the nominative; body, doctor's visit, illness, happiness, character traits, nationalities, work.
- Layout follows the approved Lesson 3 / Lesson 6 style: Persian-first RTL, «در یک نگاه» box on every page, «چرا؟» boxes, diagrams/charts/shapes on the grammar and speaking pages (wish cards, timeline, comparison scale, adjective-ending chart, body diagram, thermometer, happiness meter), gender-coded vocabulary, cheat sheet.
- Theme colour: violet (#6D28D9 family) – new, unused by earlier lessons; topic accents teal, rose, amber, green, blue.
- Persian font: B Nazanin (user's stated preference for Persian documents), Latin in Liberation Sans. Note: earlier booklets used Vazirmatn.
- Source scope: Hueber table of contents, chapter 8 "Glück und Gesundheit" (A Fragen Sie Ihren Arzt …, B Glücklich und zufrieden, C Ein glücklicher Mensch). No textbook text copied; no photos used.
- PDF note: the PDF is a binary file. If it is missing from Downloads/A2/L08/ in the repo, it still needs the user's own commit/upload; the source below rebuilds it.

## Rebuild
Needs Python 3, WeasyPrint, and B Nazanin fonts (B-Nazanin.ttf, B-Nazanin-Bold.ttf):

```sh
FONT_DIR=/path/to/fonts OUT_DIR=/path/to/output python3 A2/L08/_work/source/build_l08.py
```

This writes booklet.html and Deutsch-A2-L08.pdf to OUT_DIR. Move the PDF to Downloads/A2/L08/.
