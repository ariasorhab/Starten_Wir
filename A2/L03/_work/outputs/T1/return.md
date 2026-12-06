TASK: T1
STATUS: DONE
SUMMARY: Built the 11-page orange-themed A4 review booklet for Lektion 3 (Familie und Freunde) with words.json (60 entries), questions.json (20 items), booklet.html and build_review.py; the PDF is at Downloads/A2/L03/Deutsch-A2-L03.pdf. The coordinator addition (bright accent per grammar topic, extra diagrams) was applied: Präteritum violet, sollen blue, reziprok green, un- pink, with extra diagrams (ending-colour key, sein/haben spotlight card, advice card for sollte, timeline).
VALIDATION: cd /home/claude/starten_wir && python3 A2/L03/_work/source/build_review.py && python3 A2/L03/_work/source/check_l03.py A2/L03/_work ; echo "exit=$?"  -> exit=0
  last 2 lines: "SUMMARY PASS (0 failing)" / "exit=0"
CHECKS:
 - VALIDATION exits 0 (11 pages, Vazirmatn embedded, all 76 required strings found, 20 valid questions, 13 mixed, words.json complete, no external resources): pass
 - every grammar topic has its diagram(s), 4-5 examples with Persian, mistakes box, memory tip; Stammbaum SVG present at start of vocabulary: pass
 - Persian RTL, German/English in separate dir="ltr" lang spans (checked by script over the built HTML, one plain "im" found and fixed); chips and SVG text carry lang: pass
 - orange lesson colour on cover/headers, no overflow (build_review.py overflow check passes, all 11 pages viewed as PNG): pass
 - German grammar/spelling and Persian translations reviewed by me, not by a second reader: pass (self-checked)
FLAGS:
 F1 | Decision: word-list groups "andere (Bekannte)" and the final "andere" | Chose: merged into one group "andere" (as the words.json schema lists one "andere") | Other options: two separate tables | If wrong: split group name in words.json and GROUPS
 F2 | Decision: extra words outside the lesson | Chose: only "die Großeltern (Pl.)" and "die Eltern (Pl.)" (needed for the Stammbaum), tagged «خارج از درس»; euch, un- note, Perfekt/Präteritum note and the words in the un- chips are tagged too | Other options: none/more | If wrong: set outside=false/remove
 F3 | Decision: "auswählen" headword | Chose: "auswählen" with the prefix shown in the English and Persian column (aus + wählen) | Other options: "aus|wählen" | If wrong: edit words.json
 F4 | Decision: page count | Chose: 11 pages (vocabulary takes 3 pages) | Other options: more padding | If wrong: n/a, within 9-13
 F5 | Decision: build_review.py breaks two long phrase headwords with fixed line breaks (BREAKS dict) | Chose: yes, so required phrases stay on one text line | Other options: auto wrap | If wrong: remove BREAKS
 F6 | Decision: booklet.html was produced by a throwaway generator script kept in /tmp (not delivered) | Chose: deliver only the generated HTML as source | Other options: hand-written HTML | If wrong: edit booklet.html directly (it is complete)
 F7 | Decision: optional fourth un- pair (bequem/unbequem) | Chose: dropped it to avoid overflow | Other options: keep | If wrong: add row if space is found
 F8 | Decision: quiz numbers/answers coloured per grammar topic via build_review.py (topic_colour) | Chose: yes (coordinator addition) | Other options: single colour | If wrong: remove style attribute
SUSPECT: none
QUESTIONS: none
FILES: A2/L03/_work/source/booklet.html; A2/L03/_work/source/words.json; A2/L03/_work/source/questions.json; A2/L03/_work/source/build_review.py; Downloads/A2/L03/Deutsch-A2-L03.pdf; A2/L03/_work/outputs/T1/return.md. Preview PNGs deleted; __pycache__ removed; no files KEPT.
