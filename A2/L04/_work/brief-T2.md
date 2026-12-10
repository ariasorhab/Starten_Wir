# Brief T2 – Rebuild A2 Lektion 4 booklet (v2, from the lesson photos)
Level: Sonnet · Medium (R2 S1 C1 V2 I0 = 5; V=2). Policy: Flag-and-continue.

## Key rules (read first)
- Audience: Persian-speaking German learners, level A2. MAIN LANGUAGE IS PERSIAN (RTL). Every German or English run goes in its own LTR span (`dir="ltr" lang="de"`).
- User request (verbatim): "same deal, this time A2 L04, make more diagrams and shapes and charts. And add more Persian explanations. Make it super easy to learn and read."
- So, compared with the approved L03 booklet: MORE diagrams/shapes/charts (aim: at least one visual on every content page, ≥18 SVG visuals in total), MORE Persian explanation (every grammar box gets a plain-Persian "چرا؟ / چطور؟" explanation, step-by-step, plus a "نکته‌ی طلایی" tip and a "اشتباه رایج" common-mistake box), large readable type (body ≥ 11.5pt), generous spacing.
- Theme colour: plum (#7e2a5e family) leads; each grammar topic gets its own accent colour so pages stay colourful.
- Write ALL example sentences and exercises yourself. Do not copy textbook exercise sentences from the photos (copyright). Word lists (headwords) are fine.
- No external resources (no http links, no web fonts); all images are inline SVG you draw yourself. No photos of people.
- Do not create scheduled tasks, reminders or background jobs. Do not touch anything outside the write scope.

## Inputs
- Photos (look at them with the Read tool):
  - A2/L04/_work/inputs/photo1-lernwortschatz-s65.jpg – Lernwortschatz p.65 (Haus und Wohnung tauschen; Wo liegt …?; Stadtplan; seine Meinung sagen; Was gibt es in der Wohnung?; Teile vom Haus)
  - A2/L04/_work/inputs/photo2-lernwortschatz-s66.jpg – Lernwortschatz p.66 (eine Wohnung mieten; Natur/Wagen/iPad; in der Küche; Wo oder wohin?)
  - A2/L04/_work/inputs/photo3-grammatik-xpress.jpg – Grammatik Xpress (rotated 90°): Wechselpräpositionen Wo? (Dativ) / Wohin? (Akkusativ) with stehen/stellen, liegen/legen, hängen/hängen; im = in+dem, ins = in+das; euer/eure (possessive, Nominativ + Akkusativ table incl. unser/unsere)
- Approved template to copy and adapt: A2/L03/_work/source/ (build_review.py, booklet.html, words.json, questions.json, check_l03.py). Same pipeline: Playwright Chromium (fallback path /opt/pw-browsers), Vazirmatn fonts embedded from A2/L04/_work/inputs/fonts/.
- A2/L04/_work/source/v2/required_words.txt – 85 words/phrases that MUST appear in the PDF text.
- The old v1 L04 source (A2/L04/_work/source/*.html, build.py) may be read for ideas only.

## Output (write scope)
- New files only under A2/L04/_work/source/v2/: build_review.py, booklet.html, words.json, questions.json, check_l04.py (and any helper you need).
- MAY MODIFY: Downloads/A2/L04/Deutsch-A2-L04.pdf (replace with the new booklet; old version stays in git history). Nothing else.

## Content required
1. Cover + content map (visual map of the lesson: topics as coloured nodes) + "how to use this booklet" in Persian.
2. Grammar (each with Persian explanation, diagrams, tip, common mistake, mini-check with answers on the answer pages):
   a. Wechselpräpositionen: 9 prepositions shown as cube/box position pictograms (in, an, auf, über, unter, vor, hinter, neben, zwischen); a decision flowchart "Wo? → ثابت/مکان → Dativ" vs "Wohin? → حرکت/جهت → Akkusativ"; a room scene (SVG) with labelled objects; article-change chart der→dem/den, das→dem/das, die→der/die, Pl.→den(+n)/die; contractions im/ins/am/ans box.
   b. Verb pairs stellen/stehen, legen/liegen, hängen(stellen-type)/hängen(hing, gehangen): pair diagram (action arrow → result state), table with Perfekt forms, Persian meaning; also verstecken.
   c. Possessive euer/eure (and unser): full chart Nominativ/Akkusativ × m/n/f/Pl, a "family of possessives" diagram ich→mein … ihr→euer (note e-drop: euer → eure, euren), comparison.
   d. Orientation: compass rose (im Norden/Süden/Osten/Westen, in der Mitte) + a simple invented town map (your own drawing, invented street names are fine) with Bäckerei, Gemüsehändler, U-Bahn-Station, S-Bahn-Station; liegen/lag/hat gelegen.
   e. Communication: "seine Meinung sagen" as an opinion scale chart (negative ↔ positive), and a phone-call model for renting a flat (Wie hoch ist die Miete? … Nein, tut mir leid. Auf Wiederhören.) as a dialogue flow diagram.
3. Vocabulary: all words on photos p.65 + p.66 (every row), grouped as on the photos, each entry: German (article colour-coded der blue / die red / das green, plural), English, Persian, German example + Persian translation, difficulty 1–5 (shown as dots or bar). Include picture-diagrams: house cross-section (Dach, Stock, Erdgeschoss, Keller), kitchen items row (Löffel, Gabel, Messer, Tasse, Teller, Dose …), flat furniture icons. A small chart of word counts per group or per difficulty. Any word not on the photos is tagged «خارج از درس».
4. 20 questions (mixed: gap fill, choose, short answer, picture-based using the room/map SVGs), at least 12 combining grammar + lesson vocabulary, all 5 topics covered. Answer key with a short Persian explanation for EVERY answer.
5. Final page: exam checklist + summary "one-page cheat sheet" diagram.
Target 14–20 A4 pages, no layout overflow, no clipped text.

## VALIDATION (must pass before you report DONE)
python3 A2/L04/_work/source/v2/build_review.py && python3 A2/L04/_work/source/v2/check_l04.py A2/L04/_work
check_l04.py (adapt check_l03.py) must check: PDF exists; 14–20 pages; Vazirmatn embedded; all required_words.txt entries in pdftotext output; no placeholders; questions.json = 20 complete items with topics, all 5 topics {wechsel, verben, possessiv, orientierung, kommunikation} covered, ≥12 mixed with wortschatz; words.json complete with level 1–5; no external resources; SVG count in booklet ≥ 18.
Then render every page to PNG (pdftoppm -r 60) and LOOK at each page yourself: fix any overflow, overlapping, wrong RTL/LTR order, or empty space. Run from repo root /home/claude/starten_wir.

## YOU MAY DECIDE ALONE
Layout, colours within the plum theme, icon designs, example sentences, invented town-map names, question wording, page order.

## Return (write to A2/L04/_work/return-T2.md, reply in 3 lines)
Keys: TASK, STATUS (DONE|BLOCKED), OUTPUTS, VALIDATION (command + last 15 lines of output), PAGES (count + one line per page), FLAGS (any choice made on an ambiguity), QUESTIONS, SUSPECT (anything odd in inputs), NOTES.
