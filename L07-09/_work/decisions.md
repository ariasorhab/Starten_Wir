# Decisions
D1 Mode Auto, path Lite, how far: D Everything (user, 2026-11-13)
D2 All questions typed (user: "سوال ها همه تشریحی باشند"); types gap / write
D3 Explanations in Persian AND German (user)
D4 10 questions per lesson per exam, no repeats (user 3A)
D5 App offline, no timer, score + review, best score saved, shuffled order (user 4A)
D6 APK name "Deutsch L7-9 Exams", Deutsch-L7-9-Exams-1.0.0.apk, minSdk 24, debug-signed (user 5A)
D7 User: "use as many agents as possible" -> T02 split into 6 parallel Sonnet tasks (lesson x exam half), separate launches; overrides one-launch-per-level cost rule
D8 T01 (extraction) dropped: grammar summary written into briefs from photos; agents also get the photo
D9 Root folder for saved data on user PC: E:\#Sources\Mahboob (user, 18:45)
D10 T03 file limit: questions.js sample placed by orchestrator; CSS/JS inline. T04: placeholder page in inputs/, APK built to /tmp in validation
## Flags (defaults, to confirm at checkpoint)
F6 Grading: case-insensitive, ignores final punctuation, ae/oe/ue/ss = ä/ö/ü/ß; wrong answers get "Meine Antwort war richtig" override
F7 UI labels in German (Prüfen, Weiter, ...); umlaut buttons under the input
D11 Grader will also ignore commas (from T02-L8B F1); apply as minor fix to grade.js after T03
D12 Minor fix T02-L7A: removed 2 unnatural answer variants with time after place ("Ali war in Wien gestern", "Ihr wart in Hamburg gestern"); rejects L7A F1 in part
D13 Minor fix T02-L9A: 3 "Schreiben Sie mit X" prompts reworded to "Subjekt: X" (was ambiguous: "mit Anna" reads as "with Anna")
D14 Minor fix: removed 2 cross-file duplicate prompts (E07-L7-09 -> "Wann ___ du geboren, Jonas?", E06-L8-08 -> adds "nächste")
D15 F6 grading rules and F7 German UI labels confirmed by user (2A); stray "unused" reminder deleted with user approval (1A)
D16-D17 PDFs: Fragen (32 p) + Loesungen (51 p), Vazirmatn font; delivered
D18 PDFs redesigned in colour (user request 19:07): lesson colours L7 blue, L8 teal, L9 orange; Fragen 41 p, Loesungen 67 p
D19 Grammar booklet as PDF (user said 'also make', following the two PDFs), Persian explanations + German forms/examples, file Deutsch-L7-9-Grammatik.pdf; 3 content agents + 1 design agent in parallel
D20 User 19:18: add diagrams and charts. Contract v2 (inputs/booklet_interface.md 'Version 2 additions'): slots, flow, compare, chart, timeline, compass, case chips. Revision 1 for T07-L7/L8/L9 and T07-B.
D21 Grammar booklet delivered: Deutsch-L7-9-Grammatik.pdf, 38 pages, 34 diagrams
