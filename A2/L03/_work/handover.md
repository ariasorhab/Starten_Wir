# Handover – A2 Lektion 3 review booklet ("Familie und Freunde")
Storage: GitHub ariasorhab/Starten_Wir:/A2/L03/_work/
Code: GitHub ariasorhab/Starten_Wir@main:(see latest commit)
Prompt version: Orchestrator v6.14 - Last updated: 2026-12-06 - Mode: Auto - Path: Direct
## In one minute
Delivered: Downloads/A2/L03/Deutsch-A2-L03.pdf – 11 A4 pages, Persian-first RTL, orange theme with colourful topic accents: cover + content map; Präteritum (2 pages: conjugation table, two-roads diagram, sein/haben card, Perfekt/Präteritum timeline, Partizip table); Konjunktiv II sollen (sentence bracket, advice card); reziproke Verben (arrow diagram, pronoun table); Wortbildung un- (opposite-pairs chart); 3 vocabulary pages (60 entries incl. Stammbaum diagram); quiz (20); answers + exam checklist.
## Where we are: Closed – approved by the user 2026-12-06 22:40 ("everything is good"). Next: A2 Lektion 4 (root handover).
## Decisions: decisions.md (D61-D67); T1 flags F1-F8 accepted, see task-board.md
## How to rebuild (from repo root; needs python3, playwright chromium, pypdf, poppler-utils)
python3 A2/L03/_work/source/build_review.py        # writes Downloads/A2/L03/Deutsch-A2-L03.pdf
python3 A2/L03/_work/source/check_l03.py A2/L03/_work
Edit content: source/words.json, source/questions.json, source/booklet.html.
## How to resume: new session with Orchestrator skill (v6.14+), attach the repository, say "Resume from the handover."
