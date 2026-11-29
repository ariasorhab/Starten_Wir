# Decisions (continues L7-9 numbering)
D22 Mode Auto, path Lite, how far D (user asked for the finished PDFs); max parallel agents (user 19:49) -> 7 parallel launches
D23 Exams: 3 x 30, 10 questions per lesson per exam (same split as D4)
D24 Colours by position: L10 blue, L11 teal, L12 orange (= L7/L8/L9 colours)
D25 Old Fragen/Loesungen builder was not saved; rebuilt from screenshots of the old PDFs (task B-PDF)
## Flags
F8 Lektion 10 title "Ab in den Urlaub" (photo shows no title; content = Urlaub). L11 "Bist du fit?", L12 "Beruf und Leben" from the photo headers.
F9 Output folder: E:\#Sources\Mahboob\Deutsch-L7-9-Exams\L10-12 (access to the Mahboob folder was denied by the system)
D26 Minor fixes: E01-L12-02 removed wrong variant "Thomas Frau"; E01-L11-04 + "Stehe auf"; E03-L11-10 + "zu dem Rathaus"
D27 Q-L10/11/12 accepted; Q-L12 agent left build/gen12.py outside its folder (harmless helper, kept)
D28 Grammatik PDF built with adapted build_booklet.py (l10-l12 keys, same colours): 32 pages
D29 User 20:00: "Use as many diagrams and shapes as possible" in Grammatik -> Revision 1 for G-L10/11/12 (briefs/G-revision1.md): >=3 visuals per topic, inline SVG allowed; builder gets .fig class, image/foreignObject forbidden
D30 B-PDF accepted with minor fix: Latin-run regex in Persian text no longer swallows ( ) and final punctuation (parentheses were mirrored wrong); FONT_DIR path adjusted. Fragen 13 p, Loesungen 22 p
D31 Revision 1 accepted: L10 38 visuals (11 svg), L11 34 (8 svg), L12 27 (8 svg). Minor fix in builder: svg text unicode-bidi:plaintext (German labels in SVGs had '?' and '.' flipped to the wrong side). Grammatik 39 pages
D32 Delivered to E:\#Sources\Mahboob\Deutsch-L7-9-Exams\L10-12 (F9)
## Wortschatz PDF (user 2026-11-16 22:12)
D33 New deliverable Deutsch-L10-12-Wortschatz.pdf; Lite path, 4 parallel Sonnet Medium launches (V-L10, V-L11, V-L12, B-WORT), parallel as user asked earlier (19:49)
D34 Source: L10-12 booklet + question text (photos not saved, user answer 1C); extra topic words tagged "related" (badge «خارج از درس · verwandt»), max 35%
D35 All learnable words of the lesson (user answer 2C); no grammar terms or names
D36 Difficulty 1-5 per word (user 22:14), rubric from a Persian speaker's view
D37 Examples: German + Persian translation; English only for the word meaning
D38-D41 A4; related badge + dashed border; difficulty dots green->red; der blue/die red/das green
D42 Main language of the PDF is Persian, RTL (user 22:18)
D43 V-L10 accepted + minor fix (3 Persian strings: Januar example, warm, Pizza example); 93 words (71 lesson, 22 related), 3 visuals
D44 V-L11 accepted as is; 102 words (82 lesson, 20 related), 3 visuals
D45 V-L12 accepted + minor fix (sollen example: «باید ...»); 85 words (65 lesson, 20 related), 2 visuals
D46 B-WORT accepted (flags F1-F12 are layout details; emojis need the Noto Color Emoji font on the build machine). Final PDF 66 pages, all 280 words found in PDF text
D47 Delivered: L10-12/Deutsch-L10-12-Wortschatz.pdf; source in L10-12/source/wortschatz/
D48 2026-11-16 22:31 user approved: root folder E:\#Sources\Mahboob\Starten Wir; per lesson block a folder (L07-09, L10-12) with deliverables on top and state/source in _work/; _preview deleted; root README.md + handover.md added
D49 2026-11-29 GitHub ariasorhab/Starten_Wir is the base of operation, public (user: "I want everyone to use it")
D50 PDFs/APK not committed; published as Release assets
D51 Layout kept (root README + handover, notes in _work)
D52 PDFs/APK committed in lesson folders (Release not allowed, HTTP 403; user 18:10)
D53 Old 3-lesson PDFs not split; future material lesson by lesson, one folder per lesson
