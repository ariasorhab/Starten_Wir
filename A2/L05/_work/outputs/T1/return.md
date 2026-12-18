TASK: T1
STATUS: DONE
SUMMARY: Built the 12-page v2 booklet (build_compact_v2.py + compact_v2.css) with a Persian «در یک نگاه» box and 3-5 new diagrams on pages 1-8 and one diagram on each of pages 9-12, and printed it to A4 PDF. The validator passes (186 svg, 34 v2-diagram, 20 fa-explain, all 76 words, 20 prompts, 20 Persian reasons, no overflow) and all 12 previews were checked visually.
VALIDATION: cd /home/claude/starten_wir/A2/L05/_work && python3 -I validate_v2.py source/compact_v2/booklet.html outputs/T1/Deutsch-A2-L05.pdf ; echo exit=$?  -> exit=0. Last 2 lines: "PASS html has 12 .sheet pages (12)" / "PASS no page overflows (pages [])"
CHECKS:
- exactly 12 A4 pages and 12 .sheet: pass - 12 PDF pages, 595x842pt, ids page-1..page-12
- at least 110 svg: pass - 186
- at least 24 v2-diagram, at least 2 on each of pages 2-8: pass - 34 total; p2=4, p3=3, p4=4, p5=3, p6=5, p7=4, p8=4 (p1=3, p9-p12=1 each)
- at least 12 fa-explain, one per page: pass - 20 (every page has «در یک نگاه»; pages 2-8 also have «چرا؟/نکته» boxes)
- all 76 words, 20 prompts, 20 Persian reasons: pass - validator checks
- no page overflows: pass - validator, plus my own measurement in print width (186 mm)
- 12 previews visually checked: pass - outputs/T1/preview/p01.png .. p12.png; overlaps, bidi errors and clipped text found during review were fixed (tip chart, quantity chart, vocabulary tag column, page 2-8 overflow)
FLAGS:
F1 | Decision: vocabulary pages need an "example" column (v1 had none) and 38 rows per page | Chose: full-width 5-column table (German, English, Persian, example, difficulty dots) at the v1 size of 9.25 pt, with tighter row padding (line-height 1.15) and the page's explain box and diagram side by side | Other options: smaller font, drop examples | If wrong: remove the "ex" column in vocab_group()
F2 | Decision: difficulty shown as 5 dots instead of a number chip; the "extra" mark changed from a star to the text tag «خارج از درس» (8 pt, as in the brief) | Chose: tag next to the dots | Other options: keep the star | If wrong: edit vocab_group()
F3 | Decision: quiz page 11 has no blank writing line under each question (v1 had one) to make room for the explain box, group chips and topic chart | Chose: remove the line; the explain box tells the learner to write on paper | Other options: drop chart | If wrong: delete the ".writing-line {display:none}" rule in compact_v2.css (page 11 then overflows by about 10 mm)
F4 | Decision: v2 content is not a copy of v1 on some pages: pages 2-8 were recomposed with new diagrams and some v1 panels were dropped (hätte/könnte scene cards on p2, the packaging-vs-volume board is now my own compare, p5 waste table has a 4th bin "gelbe Tonne / Plastik", p7 uses new example amounts 12,00 + 8,00 = 20,00 € so the tip chart 20 -> 22 € matches) | Chose: consistent numbers on p7 | Other options: reuse v1 amounts 20,20 | If wrong: edit person_order() and tip chart in payment()
F5 | Decision: page 8 title changed to "four film frames" with Danach added (brief asks zuerst/dann/danach/zum Schluss) | Chose: new title and header code "Zuerst · dann · danach · zum Schluss" | Other options: keep v1 title | If wrong: edit recipe()
F6 | Decision: added .sheet{width:186mm} so the HTML measures the same as the print layout (the validator opens HTML at 1280 px) | Chose: fixed width | Other options: none needed | If wrong: remove the last rule in compact_v2.css
F7 | Decision: quiz page 12 answer text sized slightly above v1 (10.2-10.3 pt) because there was spare room; quiz page 11 prompts at about 9.9 pt | Chose: larger | If wrong: edit .p-quiz rules
FILES:
- /home/claude/starten_wir/A2/L05/_work/source/build_compact_v2.py (new)
- /home/claude/starten_wir/A2/L05/_work/source/compact_v2.css (new)
- /home/claude/starten_wir/A2/L05/_work/source/compact_v2/booklet.html (generated)
- /home/claude/starten_wir/A2/L05/_work/outputs/T1/Deutsch-A2-L05.pdf
- /home/claude/starten_wir/A2/L05/_work/outputs/T1/preview/p01.png .. p12.png
- /home/claude/starten_wir/A2/L05/_work/outputs/T1/return.md
- Note: source/__pycache__ already existed before this task; no other temp files left inside outputs/T1 (scratch renders were written to /tmp only). No existing file was modified, nothing committed.
QUESTIONS: none
SUSPECT: none
