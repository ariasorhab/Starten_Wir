# Handover – Starten wir! A2 Lektion 6 "Trends & mehr"
Storage: GitHub ariasorhab/Starten_Wir:/A2/L06/_work/
Code: GitHub ariasorhab/Starten_Wir@main (current branch head)
Prompt version: Orchestrator v6.14 · Last updated: 2026-12-18 · Mode: Auto · Path: Direct

## Status
- T1 content ACCEPTED (79 words, 5 grammar topics, 20 questions; D-L6-8).
- T2 booklet ACCEPTED by orchestrator review 2026-12-18 (D-L6-9). Draft PDF: outputs/T2/Deutsch-A2-L06.pdf (not committed; rebuildable). WAITING for the user's approval, then move to Downloads/A2/L06/Deutsch-A2-L06.pdf and add the link to Downloads/README.md; add "A2 L06 raspberry" to R-COLOUR in the root handover.
- Flags for the user (outputs/T2/return.md): F1 vocab split p10 feelings+travel / p11 trends+film+poetry; F2 shortened glosses on vocab cards; F3 fewer repeated tables on p3/5/7/8; F4 text 9-10.6 pt; T1 F1 extra words (verboten, sich langweilen, sich verlieben, der Fahrplan, die Übernachtung, die Untertitel, das Popcorn, der Applaus).

## Rebuild (from A2/L06/_work)
python3 source/build_l06.py   # writes source/booklet/booklet.html
python3 source/print_pdf.py   # prints outputs/T2/Deutsch-A2-L06.pdf + previews
python3 -I validate_l06.py booklet source/booklet/booklet.html outputs/T2/Deutsch-A2-L06.pdf
