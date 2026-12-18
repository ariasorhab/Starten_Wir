TASK: T1
STATUS: DONE
SUMMARY: Wrote words.json (79 words, 17 reflexive, 8 extra), grammar.json (5 topics) and quiz.json (20 questions, 3-5 per topic) in A2/L06/_work/source. Content validation passes.
VALIDATION: cd /home/claude/starten_wir/A2/L06/_work && python3 -I validate_l06.py content ; echo exit=$? -> exit=0; last 2 lines: "PASS quiz covers all 5 grammar topics (...)" / "exit=0"
CHECKS:
 validation exits 0 - pass
 German correct A2, Persian simple - pass (self-checked; own sentences, no textbook text)
FLAGS:
 F1 | Decision: which words count as outside the lesson scope | Chose: verboten, sich langweilen, sich verlieben, der Fahrplan, die Übernachtung, die Untertitel, das Popcorn, der Applaus (8) | Other options: other useful words | If wrong: flip "extra" in words.json
 F2 | Decision: topic ids in quiz.json are the grammar ids (reflexive, prep_acc ...) | Chose: ids, not Persian names | Other options: Persian topic names (as in L05) | If wrong: map ids in the builder
 F3 | Decision: headword spelling for plurals/phrases | Chose: "der Rucksack, ¨-e", "per Anhalter fahren", "die Untertitel (Pl.)" | Other options: plain forms | If wrong: edit words.json
 F4 | Decision: dies_dat quiz uses mit/bei/in (Dativ), time_prep uses Genitiv with während as in the brief | Chose: as brief | Other options: während + Dativ | If wrong: edit quiz 16
QUESTIONS: none
SUSPECT: none
FILES: A2/L06/_work/source/words.json, grammar.json, quiz.json, outputs/T1/return.md (generator script was kept outside the repo in /tmp/t1)
