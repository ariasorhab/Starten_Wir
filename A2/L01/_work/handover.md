# Handover – A2 Lektion 1 review booklet
Storage: GitHub ariasorhab/Starten_Wir:/A2/L01/_work/
Code: GitHub ariasorhab/Starten_Wir@main:(see latest commit)
Prompt version: Orchestrator v6.14 - Last updated: 2026-11-29 18:45 - Mode: Auto - Path: Direct
## In one minute
Delivered: Downloads/A2/L01/Deutsch-A2-L01.pdf – 10 A4 pages, Persian-first RTL, blue: cover + content map, 4 grammar pages (Dativ pronouns, Perfekt with separable verbs, seit + Dativ, weil clause) with diagrams, mistakes boxes and memory tips; 3 vocabulary pages (68 entries: 65 lesson words + 3 tagged «خارج از درس»); quiz page (20 questions); answer key with Persian explanations + exam checklist.
## Where we are: Stop – delivery; waiting for the user's review
## Decisions: decisions.md (D54-D58); T1 flags F1-F10 (agent-local numbering) accepted, see task-board.md
## Waiting on the user: review of the booklet
## How to rebuild (from repo root; needs python3, playwright chromium, pypdf, poppler-utils)
python3 A2/L01/_work/source/build_review.py        # writes Downloads/A2/L01/Deutsch-A2-L01.pdf
python3 A2/L01/_work/source/check_l01.py A2/L01/_work
Edit content: source/words.json (vocabulary), source/questions.json (quiz + answers), source/booklet.html (grammar pages, answer explanations in <template id="expl">).
## How to resume: new session with Orchestrator skill (v6.14+), attach the repository, say "Resume from the handover."
