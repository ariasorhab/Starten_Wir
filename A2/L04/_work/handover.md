# Handover – A2 Lektion 4 review booklet ("Die Ferienwohnung")
Storage: GitHub ariasorhab/Starten_Wir:/A2/L04/_work/
Code: GitHub ariasorhab/Starten_Wir@main:(see latest commit)
Prompt version: Orchestrator v6.14 - Last updated: 2026-12-11 - Mode: Auto - Path: Direct

## In one minute
v2 delivered 2026-12-11: Downloads/A2/L04/Deutsch-A2-L04.pdf – 20 A4 pages, plum theme with topic accents, built from the user's photos (Lernwortschatz pp.65–66, Grammatik Xpress). User asked: more diagrams/shapes/charts, more Persian explanation, super easy to read.
Content: cover + lesson map; Wechselpräpositionen (cube pictograms, Wo?/Wohin? flowchart, article chart, room scene, im/ins/am/ans); verb pairs stellen/stehen, legen/liegen, hängen/hängen + verstecken (forms table); euer/eure/unser (possessive family, full chart); orientation (compass, invented town map "Lindental"); opinion scale + phone-call flow; 4 vocabulary pages (77 entries, house cross-section, furniture and kitchen icons, word-count charts); 20 questions; 2 answer pages with Persian explanations; cheat sheet + exam checklist. 32 drawn visuals.
v1 (2026-12-10, 16 pages, built without photos) is replaced; it remains in git history (commit 9bfe317). v1 sources stay in source/ for reference; v2 sources in source/v2/.

## Where we are
Delivered; flags F1–F4 confirmed (keep as is). Waiting only for the user's overall approval of the booklet.

## Flags (T2) – all confirmed by the user 2026-12-11 (D70: keep as is)
- F1 Vocabulary and answer tables use 9–11 pt text (smaller than the 11.5 pt body) to keep the booklet at 20 pages.
- F2 8 extra room words (e.g. das Bild, die Lampe) tagged «خارج از درس» on page 4.
- F3 verstecken shown with Dativ ("im Küchenschrank verstecken") – normal usage.
- F4 Town map names invented ("Lindental").

## Rebuild (repo root; needs python3, playwright chromium, pypdf, poppler-utils)
python3 A2/L04/_work/source/v2/build_review.py
python3 A2/L04/_work/source/v2/check_l04.py A2/L04/_work
Edit content: source/v2/words.json, questions.json, booklet.html, svgs.py.

## How to resume
New session with the Orchestrator skill (v6.14+), attach the repository, say "Resume from the handover."
