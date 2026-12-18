# Decisions – A2 L06

## Active
- D-L6-1 Build without photos; scope from Hueber contents list (user 2026-12-18).
- D-L6-2 Theme colour raspberry (#C2185B family) – new, unused (user 2026-12-18).
- D-L6-3 About 14 pages, fixed at exactly 14 for the check (user "about 14"; orchestrator).
- D-L6-4 Path Direct, Auto, storage GitHub (same as L05 v2, "same deal").
- D-L6-5 One launch, two tasks: T1 content JSON (runnable check `validate_l06.py content`), then T2 booklet. Chain allowed because T1 has a runnable check.
- D-L6-6 Word formation shown as two patterns: das + Infinitiv (neuter) and -ung (feminine) – flagged assumption, both are A2 standard.

## Log
(see Active)
- D-L6-7 T2 changes 5 files (builder, CSS, generated HTML, PDF, previews) – one booklet; not split (same as L05 D-v2-2).
- D-L6-8 Review T1 ACCEPTED with minor fix: example for das Tempo changed to "Das Tempo ist mir zu schnell." (old 'im langsamen Tempo' unidiomatic). Flags F1-F4 to checkpoint.
- D-L6-9 Review T2 ACCEPTED 2026-12-18 (validator exit 0: 14 pages, 224 svg, 58 v2-diagram, fa-explain on every page, all 79 words / 20 prompts / 20 reasons, no overflow; all 14 pages viewed). Flags F1-F5 (vocab split p10/p11, shortened glosses on cards, fewer repeated tables on p3/5/7/8, 9-10.6 pt text, print script) go to the user. Print script copied to source/print_pdf.py. Write-scope check: only changes outside scope are the orchestrator's own state files.
