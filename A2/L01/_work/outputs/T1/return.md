TASK: T1
STATUS: DONE
SUMMARY: Built the 10-page A4 Persian (RTL) review booklet Deutsch-A2-L01-Review.pdf for Lektion 1 of Starten wir! A2 (cover with content map, 4 colour-coded grammar pages, 3 vocabulary pages with 68 entries, 20-question quiz, answers with explanations and exam checklist). All source files (booklet.html, words.json, questions.json, build_review.py) are written and the validation passes.
VALIDATION: cd /home/claude/starten_wir && python3 A2/L01/_work/source/build_review.py && python3 A2/L01/_work/source/check_l01.py A2/L01/_work ; echo "exit=$?"  -> exit=0
  PASS source HTML present, no external resources
  SUMMARY PASS (0 failing)
CHECKS:
 - VALIDATION exits 0 (10 pages, Vazirmatn embedded, 67/67 required words in PDF text, no placeholders, 20 questions, 4 topics, 15 mixed, words.json 68 entries, no external resources): pass - check_l01.py printed all PASS.
 - every grammar topic has its required diagram, examples with Persian translation, mistakes box and memory tip: pass - Dativ: pronoun table with colour per person + sentence-chip diagram; Perfekt: sentence-frame diagram, an|ge|ruf|en visual, haben/sein decision chart; seit: timeline + gender table einem/einer/-n; weil: two-sentences-to-one SVG with verb arrow. Mistakes boxes use CSS icons, no emoji.
 - Persian RTL, German/English in separate LTR spans: pass - html dir=rtl lang=fa; every German/English piece is its own span dir=ltr lang=de|en (generated Persian fields are auto-wrapped by wrap_latin); the build also checked visually via page images.
 - no content cut across pages or overlapping: pass - build_review.py fails (exit 1) if any fixed page or headword cell overflows; vocabulary rows use break-inside:avoid; page images inspected.
 - German grammar, spelling and Persian translations correct: pass by my own review; a native check of the Persian wording is still advisable.
FLAGS:
 F1 | Decision: weekdays | Chose: seven separate entries in group "Wann?" | Other options: one combined entry | If wrong: merge in words.json (rows are short)
 F2 | Decision: extra words outside the lesson list | Chose: 3 words (verheiratet, die Hochzeit, die Reise), group "andere", outside=true, tagged «خارج از درس» | Other options: none or more | If wrong: delete the 3 entries; the PDF text check does not need them
 F3 | Decision: answer explanations (Persian) must not add keys to questions.json (INTERFACES) | Chose: stored in booklet.html inside <template id="expl">, merged by build_review.py | Other options: extra "explanation" key | If wrong: move them into questions.json and adjust render_answers
 F4 | Decision: page numbers on the cover map and "pages 6-8" are static text | Chose: written in booklet.html | Other options: computed | If wrong: edit the cover SVG if vocabulary page count changes
 F5 | Decision: Q5 answer "Ihr" capitalised (sentence start); Q3, Q13, Q15 list two accepted answers with " / " | Chose: as written | Other options: lower case | If wrong: edit questions.json
 F6 | Decision: build_review.py sets viewport width 718 px and print media so the overflow check matches the printed layout | Chose: yes | Other options: default viewport | If wrong: remove the two lines in render()
 F7 | Decision: "interessieren" example uses Akkusativ (Fußball interessiert mich nicht) which is correct but differs from the Dativ topic | Chose: kept as correct German | Other options: different example | If wrong: change in words.json
 F8 | Decision: footer shows "Deutsch A2 - Lektion 1" and page x / y in Latin text only (footer template cannot use the embedded font) | Chose: yes | Other options: no footer text | If wrong: change FOOTER in build_review.py
 F9 | Decision: no arrow, emoji or other glyphs outside the Vazirmatn ranges used; arrows drawn with CSS/SVG | Chose: yes | Other options: none | If wrong: none expected
 F10 | Decision: photo transcription | Chose: confirmed both photos match the brief (wordlist and four grammar topics) | Other options: none | If wrong: none
QUESTIONS: none
SUSPECT: none
FILES:
 A2/L01/_work/source/booklet.html
 A2/L01/_work/source/words.json
 A2/L01/_work/source/questions.json
 A2/L01/_work/source/build_review.py
 A2/L01/Deutsch-A2-L01-Review.pdf
 A2/L01/_work/outputs/T1/return.md
 (preview PNGs and __pycache__ removed; scratch generators were kept in /tmp, outside the repository)
