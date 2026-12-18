# Handover – Starten wir! A2 Lektion 5

Storage: GitHub ariasorhab/Starten_Wir:/A2/L05/_work/
Code: GitHub ariasorhab/Starten_Wir@main (current branch head)
Prompt version: Orchestrator-GPT v1.0.1 · Last updated: 2026-12-12 · Mode: Auto

## Status

The user approved the compact edition of **Guten Appetit!** on 2026-12-12 and asked to publish both editions.

| Edition | Pages | File |
|---|---:|---|
| Main review booklet | 12 | [Deutsch-A2-L05.pdf](../../../Downloads/A2/L05/Deutsch-A2-L05.pdf) |
| Long version | 61 | [Deutsch-A2-L05_Long.pdf](../../../Downloads/A2/L05/Deutsch-A2-L05_Long.pdf) |

Both PDFs were published from the supplied files. Page counts and extracted text were checked against the reviewed drafts. The approval applies to the 12-page edition. The long edition is the supplementary reference.

## Content

Lesson 5 teaches polite requests with *hätte* and *könnte*, indefinite pronouns, shopping quantities, packaging and sorting waste, and restaurant dialogue through payment. Both editions contain 76 selected German–English–Persian vocabulary entries and 20 questions with Persian answer explanations.

The compact edition includes the core charts and practical scenarios. The long edition includes 10 illustrated walkthroughs and three visuals for each of 60 indexed subtopics. Its clickable index is on page 41. The theme is forest green with distinct accents for grammar, shopping, and restaurant situations. The publisher's course outline and teaching plan guided the scope. The vocabulary is a curated study list.

## How to rebuild

Run these commands from `A2/L05/_work/source` with Python 3.12 or later:

```text
python build_compact.py
python build_l05.py
```

The first command writes `compact/booklet.html` for the main edition. The second writes `booklet.html` for the long edition. Fonts are embedded from the shared Lesson 4 font files. Open each local HTML file in Chromium or Chrome and print to PDF with A4 paper, background graphics enabled, and browser headers and footers disabled. The HTML defines margins and page breaks.

Check that the main PDF has 12 pages, the long PDF has 61 pages, and the chapter links navigate correctly before replacing either published file.

## v2 rebuild (started 2026-12-18, Orchestrator v6.14, Direct path, Auto)

- D-v2-1 (user 2026-12-18 10:32): rebuild the 12-page L05 booklet as v2 with more diagrams, shapes and charts and more Persian explanation ("super easy to learn and read"). Length about 12 pages (user answer). Same content: 76 words, 20 questions with reasons.
- D-v2-2: one task (T1), not split, although check_dispatch counts 7 changed files: they are one booklet plus generated HTML and preview images.
- T1 "Build L05 v2 booklet": R2 S1 C1 V2 I0 = 6, Sonnet Medium, Flag-and-continue. Brief: `brief-T1.md`. Check: `python3 -I validate_v2.py source/compact_v2/booklet.html outputs/T1/Deutsch-A2-L05.pdf`. Sources: `source/build_compact_v2.py`, `source/compact_v2.css`.
- The published v1 file is replaced only after the user approves the v2 draft (v1 stays in git history).
- T1 result 2026-12-18: ACCEPTED by orchestrator review (validator exit 0: 186 svg, 34 v2-diagram, 20 fa-explain, 76 words, 20 questions + reasons, no overflow; all 12 pages viewed). Sub-agent flags F1-F7 in `outputs/T1/return.md` (e.g. F3 no writing line on quiz page, F4 new example amounts on p7 and a 4th bin gelbe Tonne).
- Draft not committed (rebuildable): run `python3 build_compact_v2.py` in source/, then print `source/compact_v2/booklet.html` to A4 PDF (Playwright, backgrounds on).
- APPROVED by the user 2026-12-18 10:52 ("Put it"), flags F1-F7 accepted. v2 published as `Downloads/A2/L05/Deutsch-A2-L05.pdf` (v1 in git history). Long edition unchanged. Rebuild v2 with `build_compact_v2.py` (not build_compact.py).

## Next

A2 Lektion 6. Review the root handover for the standing layout and colour rules.
