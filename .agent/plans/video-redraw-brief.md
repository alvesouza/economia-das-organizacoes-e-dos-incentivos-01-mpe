# Brief: redraw one stretch of a narrated explainer video

You are rebuilding the PICTURES of some beats of a finished, narrated explainer video. The
narration (script, audio, word timings) is done and must not change. Only the Manim scenes
are rewritten, so that the screen shows the things the voice is talking about.

## Why this job exists

Three 50-minute videos were delivered and the user's verdict was: *"the video remains a black
screen for too long, and statics as well. Manim should be used to make high quality videos"*,
with the instruction to *"create drawings to reference the text or get images from net"*,
to *"include Sculta"* (a 3D modelling tool for agents) and to *"include a workflow for
animation using the 3d models from sculta"*.

Measured on the rendered frames, the old videos were frozen 94-96% of the time, with stills
of 60 to 108 seconds, and showed the first drawing of a typical beat 11 to 17 seconds in.
Their scenes were a grey title, a caption that changed every eight seconds, and a small table
or a stack of equations. That is what you are replacing. The old scenes are kept in
`scenes_old.py` ONLY as a source of facts, numbers and chart geometry. Never copy their style.

## Read these first, in this order (they are binding)

1. `D:/Documents/Git/Github/Video explainer/commands/explainer.md`: the section
   **"The picture rule"** in full (it includes "Photographs and drawings from the net",
   "3D models, with Sculta" and "Animating a 3D model"), then **Step 5** through **Step 6b**.
2. `D:/Documents/Git/Github/Video explainer/commands/manim-kit.md`: **"The API"**, the traps,
   and **Step 4-5** (the model beat and the walk).
3. The three reference beats, which set the quality bar and the style to follow:
   `D:/Documents/Git/Github/economia-das-organizacoes-e-dos-incentivos-01-mpe/Videos/aula-01-does-organization-matter/scenes_g1.py`
   (`BeatOpen`, `BeatFordFacts`, `BeatScale`). LOOK at their storyboards in that folder's
   `build/storyboard/` (`BeatOpen.png`, `BeatFordFacts.png`, `BeatScale.png`), and read
   `models/assembly-line.sculta` there, an animated Sculta model.
4. In YOUR project folder: `scenes_common.py` (imports and colour roles: use these names),
   `plan.md` (thesis and what each beat is for), `check_numbers.py` (the numbers the video may
   state), and `scenes_old.py` (facts and geometry only).

## Hard rules

- **Never touch** `script.md`, `beats.json`, `audio/`. **No text-to-speech calls of any kind**
  (no `speechify-tts --script`); the audio is final and re-synthesis costs money.
  Never read `.env` or any credential file.
- **Do not edit the kit** (`D:/Documents/Git/Github/Video explainer`). If the kit blocks you or
  misbehaves, work around it inside your own file and report it precisely at the end.
- **Edit only your own group file** (and files you create under `models/` and `assets/`).
  Do not edit `scenes_common.py` or another group's file. A helper you need goes in your own
  file with your group's prefix (`g2_...`), because the group files are concatenated into one
  module later and names must not clash.
- **No new facts.** Every number, name, date and claim on screen must come from the beat's
  narration, `check_numbers.py` or `scenes_old.py`. A short label that paraphrases the voice is
  fine; an invented figure, an invented quote or an invented source is not. Illustrative charts
  keep the geometry of the old scene and carry no made-up tick numbers.
- **English only** on screen.
- **No company logos or trademarks.** Name companies in text.
- **Photographs only through `explainer-art get`** (Wikimedia Commons; it refuses anything that
  is not public domain, CC0, CC BY or CC BY-SA, and records the credit). Only of the ACTUAL
  subject: the person, the place, the object the voice names. If Commons has no such picture,
  draw it. Check `assets/credits.json` first: another group may already have fetched it.
  Fetch one image at a time; Commons throttles (the tool retries; if it still fails, choose
  another file or draw).
- **Do not commit, do not push.** Render only at `-ql` (480p15).
- Work to completion without asking questions. Where something is ambiguous, choose what
  serves the viewer and say what you chose in your report.

## The file you write

It starts exactly like this (the sentinel line is required by `build_scenes.py`):

```python
"""<Lecture>, group N: <what these beats cover>."""
from scenes_common import *

# ---- scenes ----


class BeatName(Scene):
    """One line: what this beat shows. N pictures, S seconds."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatName")
        ...
        b.run()
```

One `Scene` per beat, named exactly as the beat id, in beat order.

## Procedure, for every beat

1. Print the narration with its word timings (run from your project folder):

   ```bash
   python -c "import json,sys; b=next(x for x in json.load(open('beats.json',encoding='utf-8'))['beats'] if x['id']==sys.argv[1]); print(b['seconds'],'s'); print(' '.join(f'[{s:.1f}]{w}' if i%7==0 else w for i,(s,e,w) in enumerate(b['words'])))" BeatName
   ```
2. Plan before coding. List what the narration NAMES (people, firms, places, objects,
   quantities) and what HAPPENS (who does what to whom, what rises, what stops). Split the
   beat into 3 to 6 pictures of 20-40 s each. For each picture decide: the drawing at its
   first second, what is revealed on which words, what keeps moving.
3. Write the scene. One picture = one group built whole, placed once with
   `st.place("full", group)`, then revealed part by part, each part on the words that name it.
4. Walk it: `layoutcheck . --file scenes_gN.py --scene BeatName`. It prints every frozen
   stretch, empty stretch and collision with the words spoken meanwhile. Fix by DRAWING what
   those words name. Repeat until it prints `ok`.
5. **Open `build/storyboard/BeatName.png` and read it.** Fix what only an eye catches: a
   drawing crowded into a corner or too small, a label under an icon or an arrow, text too
   small, a colour that is wrong, a picture that does not match its words, a first state that
   is nearly empty. Re-walk.
6. Render: `python -m manim render -ql --media_dir media --disable_caching -v WARNING --progress_bar none scenes_gN.py BeatName`
7. Measure: `stillcheck . --scene BeatName --quality 480p15` must end with `ok`.
8. Pull two or three real frames and look at them:
   `ffmpeg -v error -y -ss 40 -i media/videos/scenes_gN/480p15/BeatName.mp4 -frames:v 1 build/check_BeatName_40.png`

Do the beats in order. Finish each one completely (walk, storyboard read, render, stillcheck)
before starting the next: a half-done stretch is worth less than fewer finished beats.

## What good looks like

- The reference beats measure: frozen 28-49% of the time, longest still 4-6 s, first drawing at
  0.2 s, frame use 45-59%. Aim there. The gates' limits (60% frozen, 6.5 s, 40% fill) are the
  floor, not the target.
- A beat of two minutes has 30 to 45 steps and three to six pictures.
- Drawings are LARGE: actors 2 to 3 units, the group spanning most of the `full` slot, labels
  at `LABEL` (26) or bigger, the number that matters at `NUMBER` (72).
- The vocabulary, richest first: an animated or turning 3D model (`model`, `Run`), a
  photograph of the real thing (`photo`, `drift`), actors with flows and streams, bars for a
  comparison, a `PayoffMatrix` for a game, axes with curves being drawn and regions shading,
  algebra that rearranges itself (`TransformMatchingTex` inside `Later`) BESIDE its picture.
- When the voice names something already on screen, the picture points at it on that word:
  `Indicate`, `Circumscribe`, `FadeToColor`, `Flash`.
- When a new picture starts, bring ALL its actors at once in grey and light each one up as it
  is named. Never open a picture with one small icon alone.

## What is NOT acceptable

- A beat that is a title, captions and a table. Rows of phrases are a slide.
- A derivation alone on a black screen. Put the chart, the board or the actors it is about
  beside it, and make each line answer on that picture.
- Passing the gates with decoration: a wiggle, a pulse or a new caption in place of the drawing
  the narration is asking for. The walk quotes the words; draw those.
- A photograph of something that is not the subject, or any image not fetched by
  `explainer-art get`.

## 3D with Sculta (required: at least one model in your stretch)

Build one or two Sculta models where an object or a motion is central to a beat, and prefer an
animated clip when the narration describes something happening. Procedure:

```bash
npx -y sculta-3d spec                                  # the language; read it once
# write models/<name>.sculta  (see the reference model; `time` 0..1 animates, `spin` turns)
explainer-art model models/<name>.sculta --into .      # frames + build/models/<name>/sheet.png
# LOOK at the sheet; fix the script; re-run (it takes about 15 s)
```
```python
thing = model("<name>", width=9.0, loop=False)         # a clip; or model("<name>", period=10)
b.step(st.place("full", thing) + [FadeIn(thing)], t=1.0)
b.step([Run(thing, 0.0, 0.5)], t=2.2, cue="words that describe the motion")
```

Sculta-Pipe facts learned the hard way: no `if`, no nested comprehension (`for a ... for b`),
no list of lists (join a body and a head with `| add(...)`); every named part needs
`| mat("name", color=(r, g, b))` with a LIGHT colour or it vanishes on black; helpers are
prefixed `_`; build the model centred on the Z axis; a clip's parts all exist for the whole
clip, so park a part where it reads as waiting and bring it in with a clamped ramp of `time`.
Numbers a model shows (heights, counts, shares) must be the script's numbers.

## Kit facts that save time

- A `cue` is an exact run of words from the beat's narration (punctuation and case ignored),
  and cues must come in the order they are spoken. If the next cue arrives before a step's
  motion ends, the kit says which step: shorten `t` or move the cue.
- The first drawing step of a beat has no cue, so it starts at second 0.
- Create a `stream(...)` AFTER `st.place(...)` has positioned its arrow, and register it with
  `st.add_to("full", tokens)` so it leaves with the picture. `Halt(tokens)` stops it.
- `st.place` / `st.show` / `st.clear` return lists for `b.step(...)`; concatenate them with
  `+`: `b.step(st.place("full", pic) + st.show("title", title("By 1987")) + [Create(part)])`.
- Two-line labels: `text("first line\nsecond line", LABEL, line_spacing=0.8)`.
- Math whose terms will move: `MathTex("a", "+", "b", font_size=50)`, one argument per term.
- `check_ink` only catches text over text. A label on top of an icon or an arrow is yours to
  catch in the storyboard.
- `explainer-art icons <word>` finds drawing names (5,303 of them): try `factory`, `bank`,
  `contract`, `scale`, `handshake`, `coin`, `user`, `eye`, `lock`.
- Shell: Git Bash on Windows. Quote paths with spaces. Run everything from your project folder.
- A beat with streams renders in 20-40 s at `-ql`. If a render seems to hang on a `MathTex`
  beat for minutes, it is MiKTeX asking to install a package: stop, and report it.

## Your final report (this is all that comes back, so make it complete and factual)

1. A table, one row per beat: steps, pictures, and the `stillcheck` line for it verbatim
   (frozen share, longest still, empty, first, fill, status).
2. Assets fetched: stem, Commons file title, licence, which beat uses it.
3. Sculta models built: name, still / turntable / clip, which beat uses it, and what it shows.
4. Anything NOT done, not verified, or done differently from this brief, and why.
5. Kit problems: the exact error text and what you did about it.
6. Any fact on screen you were unsure about.

Do not describe work you did not do. If a beat does not pass `stillcheck`, say so and quote
the line.
