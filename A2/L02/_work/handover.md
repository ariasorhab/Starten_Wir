# Handover – A2 Lektion 2 review booklet ("Gut aussehen")
Storage: GitHub ariasorhab/Starten_Wir:/A2/L02/_work/
Code: GitHub ariasorhab/Starten_Wir@main:(see latest commit)
Prompt version: Orchestrator v6.14 - Last updated: 2026-11-30 19:05 - Mode: Auto - Path: Direct
## In one minute
Delivered: Downloads/A2/L02/Deutsch-A2-L02.pdf – 11 A4 pages, Persian-first RTL, teal: cover + content map, 4 grammar pages (dieser/dieses/diese, welch-? + dies-, Komparativ/Superlativ, Wortbildung Nationalitäten) with diagrams, mistakes boxes, memory tips; 4 vocabulary pages (99 entries: 87 lesson words + 12 tagged «خارج از درس»); quiz (20 questions); answer key + exam checklist.
## Where we are: Stop – delivery; waiting for the user's review
## Decisions: decisions.md (D60); T1 flags F1-F8 accepted, see task-board.md
## How to rebuild (from repo root; needs python3, playwright chromium, pypdf, poppler-utils)
python3 A2/L02/_work/source/build_review.py        # writes Downloads/A2/L02/Deutsch-A2-L02.pdf
python3 A2/L02/_work/source/check_l02.py A2/L02/_work
Edit content: source/words.json, source/questions.json, source/booklet.html.
## How to resume: new session with Orchestrator skill (v6.14+), attach the repository, say "Resume from the handover."
