# Handover - Deutsch L10-12 PDFs
Prompt version: Orchestrator v6.8 - Last updated: 2026-11-16 20:30 - Mode: Auto - Path: Lite
## Latest: Wortschatz PDF (2026-11-16 22:45)
Delivered Starten Wir/L10-12/Deutsch-L10-12-Wortschatz.pdf (66 p, 280 words, Persian-first RTL, difficulty 1-5, "related" tag). First-try pass 4/4, sub-agent tokens ~505k.
Rebuild: python3 source/wortschatz/build_wortschatz.py OUT.pdf inputs/fonts source/wortschatz/words_L10.json source/wortschatz/words_L11.json source/wortschatz/words_L12.json  (needs playwright chromium + Noto Color Emoji font)
Edit words: change words_L1x.json, check with: python3 source/wortschatz/validate_words.py words_L10.json 10 <lesson source text>
Still open: F8 only. (2026-11-16 22:31: folder reorganized - PDFs in L10-12/, state + inputs + source in L10-12/_work/; run rebuild commands from _work/. F9 superseded, _preview deleted.)
## In one minute
Last time: 7 agents in parallel + 3 revisions (more diagrams, user 20:00); all accepted with small logged fixes.
Now: Deutsch-L10-12-Fragen.pdf (13 p), -Loesungen.pdf (22 p), -Grammatik.pdf (39 p) delivered.
Next: user reviews; changes -> edit source/questions_L10-12.json or source/booklet/lektionNN.html and rebuild.
## Goal
Same 3 PDFs as L7-9 for Lektion 10-12; 3 exams x 30 questions (10 per lesson); same colours (L10 blue, L11 teal, L12 orange).
## Where we are: Stop: delivery
## Decisions: decisions.md D22-D32, F8 (L10 title "Ab in den Urlaub"), F9 superseded by D48 (root folder Starten Wir)
## Waiting on the user: confirm F8
## Metrics: launches 7 + 3 revisions; first-try pass 7/7; escalations 0; sub-agent tokens ~1.1M
## How to rebuild (needs python3, playwright chromium, pypdf, Vazirmatn woff2 in inputs/fonts next to source/)
python3 source/build_exam_pdfs.py source/questions_L10-12.json source/lessons_L10-12.json Fragen.pdf Loesungen.pdf
python3 source/build_booklet.py Grammatik.pdf source/booklet/lektion10.html source/booklet/lektion11.html source/booklet/lektion12.html
## How to resume: new session with Orchestrator skill (v6.8+), attach handover + state files, say "Resume from the handover."
