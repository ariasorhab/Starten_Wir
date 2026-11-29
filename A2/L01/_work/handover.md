# Handover – A2 Lektion 1 review booklet
Storage: GitHub ariasorhab/Starten_Wir:/A2/L01/_work/
Code: GitHub ariasorhab/Starten_Wir@main:(see latest commit)
Prompt version: Orchestrator v6.14 - Last updated: 2026-11-29 18:35 - Mode: Auto - Path: Direct
## In one minute
Goal: one colourful Persian-first review booklet (~10 A4 pages) for Starten wir! A2 Lektion 1 from the two lesson photos in inputs/.
Now: T1 (whole booklet) dispatched to one sub-agent at Sonnet Medium; brief in briefs/launch1.md.
## Where we are: Sprint 1 (Direct) – T1 running
## Decisions: decisions.md (D54-D56, F10)
## Waiting on the user: F10 file name
## How to rebuild (from repo root; needs python3, playwright chromium, pypdf, poppler-utils)
python3 A2/L01/_work/source/build_review.py
python3 A2/L01/_work/source/check_l01.py A2/L01/_work
## How to resume: new session with Orchestrator skill (v6.14+), attach the repository, say "Resume from the handover." If T1 shows Dispatched with no output, re-dispatch from briefs/launch1.md.
