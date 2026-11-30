TASK: T1
STATUS: DONE
SUMMARY: Built the 11-page teal Lektion 2 review booklet (cover, 4 grammar pages, 4 vocabulary pages with 99 entries, quiz, answers plus exam checklist) from the L01 code and the photo transcription. The photos were checked (photo 3 and photo 1 viewed; matched the transcription); build_review.py renders the PDF with Playwright and all checks pass.
VALIDATION: cd /home/claude/starten_wir && python3 A2/L02/_work/source/build_review.py && python3 A2/L02/_work/source/check_l02.py A2/L02/_work ; echo "exit=$?"  -> exit=0
  last 2 lines: "SUMMARY PASS (0 failing)" / "exit=0"
CHECKS:
- VALIDATION exits 0 (PDF 11 pages, Vazirmatn embedded, 88/88 required words, no placeholders, 20 questions, 19 mixed, words.json 99 entries, no external resources): pass
- Every grammar topic has required diagram, examples with Persian translation, mistakes box, memory tip: pass (dieser gender table + der/den link chips; welch- question/answer pair diagram Nom+Akk; Komparativ staircase SVG + regular table; Nationalitäten transformation lanes)
- Persian RTL, German/English in separate dir="ltr" lang="de|en" spans: pass (scripted check: no Latin text outside lang spans, no Persian inside them)
- Lesson colour teal, no cut or overlapping content: pass (builder overflow check on every .page passes; all 11 pages viewed as PNG; table rows not split)
- German grammar, spelling, Persian translations: pass (self-reviewed)
FLAGS:
F1 | Decision: vocabulary pages are a flowing section (not .page) as in L01, 4 pages (6-9) | Chose: same as L01 | Other options: fixed pages | If wrong: change booklet.html
F2 | Decision: 12 extra words tagged «خارج از درس» (T-Shirt, Jacke, Schuh, kosten, Kühlschrank, gefallen, Österreicher/-in, Schweizer/-in, schön, groß, teuer, gern(e), gut, viel) | Chose: add them, all tagged | Other options: none added | If wrong: delete rows in words.json
F3 | Decision: als-comparison note added on the Komparativ page, tagged «خارج از درس» | Chose: include | Other options: omit | If wrong: remove the .ext block
F4 | Decision: fictional book names Kim Fischer / Robbie Dolde kept in one example (from book) | Chose: keep | Other options: replace names | If wrong: edit the example
F5 | Decision: long headwords get a forced line break (before "(" or after last comma) so required strings like "steht Ihnen wirklich" stay on one line | Chose: renderer-side break in build_review.py split_long | Other options: wider column | If wrong: change split_long
F6 | Decision: words.json quirks: "dies- (dieser, dieses, diese)" one entry; "Deutscher, Deutsche" and "Deutsche, -" two entries; "Es passt mir nicht!" etc. group "über Kleidung sprechen" | Chose: as brief | Other options: n/a | If wrong: edit words.json
F7 | Decision: quiz split 10 gap / 10 short; 19 of 20 carry wortschatz | Chose: as stated | Other options: n/a | If wrong: edit questions.json
F8 | Decision: check_l02.py already existed in source/ (provided with the brief, not in OUTPUT list); used as is, not modified | Chose: leave | Other options: n/a | If wrong: n/a
QUESTIONS: none
SUSPECT: none
FILES:
- A2/L02/_work/source/booklet.html
- A2/L02/_work/source/words.json
- A2/L02/_work/source/questions.json
- A2/L02/_work/source/build_review.py
- Downloads/A2/L02/Deutsch-A2-L02.pdf
- A2/L02/_work/outputs/T1/return.md
(Temporary generator scripts lived in /tmp/gen, outside the repo; preview PNGs deleted.)
