TASK: T2
STATUS: DONE
SUMMARY: Built the 14-page Persian A4 booklet (raspberry theme, 229 inline svg, 53 v2-diagram blocks) from T1 JSON with build_l06.py and l06.css, printed it to PDF with Chromium, and looked at all 14 preview PNGs. Page overflows were fixed by trimming duplicate tables and examples, rebalancing vocabulary across pages 10-11 and tightening cards.
VALIDATION: cd /home/claude/starten_wir/A2/L06/_work && python3 -I validate_l06.py booklet source/booklet/booklet.html outputs/T2/Deutsch-A2-L06.pdf ; echo exit=$? -> exit=0; last 2 lines: "PASS at least 36 v2-diagram blocks (53)" / "exit=0"
CHECKS:
 validation exits 0 (14 pages, A4, 150+ svg, 36+ diagrams, 2+ per page 2-13, fa-explain each page, all words/prompts/reasons, no overflow) - pass
 14 preview PNGs saved and visually checked - pass (p01-p14; p01/p02 viewed before final spacing tweaks, layout unchanged except gaps)
FLAGS:
 F1 | Decision: vocabulary page split | Chose: p10 = feelings + travel, p11 = trends + film + poetry (balances 79 cards on two pages) | Other options: order trends, feelings / travel, film, poetry (did not fit) | If wrong: change vgroup calls in p10/p11
 F2 | Decision: vocabulary cards show shortened English/Persian glosses (first meaning, parentheses removed) to keep two lines per card | Chose: shortened display | Other options: full glosses (needs more pages) | If wrong: edit vocab_entries()
 F3 | Decision: pages 3, 5, 7, 8 dropped some repeated tables/examples (e.g. p3 reflexive chip list, p8 verb-noun table, p7 shows 2 examples) | Chose: keep 14 pages | Other options: more pages | If wrong: re-add in build_l06.py
 F4 | Decision: text size | Chose: body 9.2-10.6 pt; some SVG chart labels and chart captions near 9 pt; p13 reasons 9.4 pt | Other options: none | If wrong: enlarge
 F5 | Decision: helper render/measure scripts kept in /tmp (not in repo) | Chose: PDF printed with Playwright at /usr/bin/google-chrome, previews via pypdfium2 | Other options: add script to repo | If wrong: copy /tmp/t2/render.py
QUESTIONS: none
SUSPECT: none
FILES: A2/L06/_work/source/build_l06.py, l06.css, booklet/booklet.html, outputs/T2/Deutsch-A2-L06.pdf, outputs/T2/preview/p01.png-p14.png, outputs/T2/return.md (no build folders left; nothing committed)
