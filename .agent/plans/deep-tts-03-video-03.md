# Plan — deep TTS for Lecture 3, then video aula-03 (2026-12-25)

Order set by the user: the narrations are finished before any video work. The finance half is planned in
the sibling repo.

## A. Answer key fix — done
`Resolucao/homework-lecture-05-short.tex` (Q5) and a heading in `homework-lecture-05.tex` said that a *softer*
punishment lowers the threshold. It is the opposite. Both corrected, the number asserted (9/32 with a one-period
stick at 37.5 each) in `homework-lecture-05-check.py`, recompiled, `pdffonts` clean.

## B. Deep narration of Lecture 3 (foundational, /speechify Step 4b) — done
`Leituras/lecture-03-deep-narrated.txt` + `Leituras/lecture-03-deep/lecture-03-deep-NN-<slug>.txt`, 16 parts,
43,063 words. Follows the REAL deck `Aula/Lecture03.pdf`: capacity constraints and the appendix equilibrium, mixed
strategies (short: Lecture 2's deep narration goes deep), trees, information sets, complete plans, mixed vs
behavioural strategies, backward induction, subgames, SPE, Examples 1–5, mini case. Emphasis: quantifiers,
arguments by cases, every subgame checked, strategy vs path vs outcome, efficiency as a separate sentence,
severity and credibility of threats, how to answer "explain" and "discuss". Sources, numbers and errata:
`.agent/notes/lecture-03-deep-sources.md`. `lecture-03-notes-narrated.txt` stays.

## C. Video `Videos/aula-03-dynamic-games` — built 2026-12-26 (720p30, all gates pass; `provenance.md`)
Same scoping as aula-02 (first exposure, full lecture in acts, textbook derivation, calibrated +
course examples, English, `george`/`simba-3.2`); aula-02 already covers mixed strategies and the mini
case, so aula-03 starts at capacity constraints and spends its time on dynamic games. Pipeline and
gates of `/explainer`; picture-first from the start (`video-redraw-brief.md`); 720p30.

No commit or push unless asked.
