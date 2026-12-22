# Plan: rebuild the pictures of the Lecture 1 and Lecture 2 videos

Written 2026-12-21, after the two 480p drafts were watched and judged "a black screen for too
long, and static as well".

## What was measured (stillcheck, on the rendered frames, picture area only)

| Video | Frozen | Longest still | Stills over 6 s | Picture area empty |
|---|---|---|---|---|
| aula-01-does-organization-matter | 96% | 59.8 s | 143 | 10.2 min (20%) |
| aula-02-nash-equilibrium | 96% | 107.5 s | 151 | 9.0 min (16%) |

The typical beat showed its first drawing 16 s in. The scenes are titles, captions and small
tables: almost nothing in either lecture is drawn.

## Goal

Same narration, same `beats.json`, same audio (no Speechify calls, no credits). New
`scenes.py` in which every beat shows the THING the voice is talking about: factories, lines,
workers, firms, players, payoff boards, charts, photographs of the people and places, with
something in the picture changing at least every 6 s.

## Constraints

- `script.md`, `beats.json` and `audio/` are not touched. Cues come from the existing words.
- Kit: `video_explainer` 0.4.2 (`icon`, `actor`, `flow`, `stream`, `photo`, `drift`, `bars`,
  `model`, `Run`, `PayoffMatrix`, `text`; `Stage.place`, `Stage.show(..., anim=)`).
- Images from the net: Wikimedia Commons only, through `explainer-art get`, which records
  author and licence in `assets/credits.json`. No company logos.
- 3D models, still or animated: Sculta, through `explainer-art model`; scripts in `models/`.
- Facts and numbers on screen stay exactly those of the script and `check_numbers.py`.

## Method, per beat

1. Read the beat's narration with its word timings. List what it names (who, what, where) and
   what happens (who does what to whom). Each named thing gets a drawing; each action a motion.
2. Write the scene picture-first: the opening drawing at second 0, then one step per named
   thing, cued to its words. Captions only where a number or a quoted phrase must be read.
3. `layoutcheck . --scene <Beat>`: fix every reported hold, empty stretch and collision, then
   LOOK at `build/storyboard/<Beat>.png`.
4. Render at `-ql --disable_caching`; `stillcheck . --scene <Beat>` must pass.

## Gates (all must pass before compiling)

`check_numbers.py`, `beatcheck --rendered`, `layoutcheck`, `stillcheck`, `explainer-compile`
(drift under 40 ms), then a contact-sheet read of the whole video.

## Order

1. Pilot: BeatOpen, BeatFordFacts and BeatScale of Lecture 1 (done: frozen 28%, 49% and
   36%; longest stills 4.0, 5.5 and 6.2 s), which proved the kit and fixed the model beat.
2. Each lecture in three groups in parallel (`scenes_g1.py`, `scenes_g2.py`, `scenes_g3.py`).
3. `build_scenes.py`, full render, compile, measure, contact sheets, commit and push.

## Status (2026-12-22): done

All 51 beats redrawn, rendered at 720p30 and compiled; every gate passes on the final
files of both lectures. Numbers, sources of the pictures and what was and was not checked are in each
video's `provenance.md`, section *Picture rebuild*.

What the plan did not foresee, and what was done about it:

- The first 720p compile passed every gate and still had defects: highlights that never
  showed (two animations on one drawing in a step), a pulse that repainted a photograph,
  formulas the collision check could not see, text lying on pictograms and across box edges.
  Each became a fix or a check in the kit (`video_explainer` 0.4.5 to 0.4.8) and the beats
  concerned were rendered again. The walk (`layoutcheck`) now fails on all of them.
- The picture gate compared grey levels and so called a grey-to-colour highlight a still.
  It compares colour now; the first drafts were re-measured the same way.
- Renders run one process per beat: several at once were stopped by the machine's memory
  guard.
- Not done: nobody has watched either video from start to end with the sound on.
