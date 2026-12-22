---
description: Install and drive the shared Manim kit in any project — Beat for pacing, Stage for layout, line drawings, flows, photographs, payoff boards, real tables and axes panels — so a new explainer video costs a short declarative scene file instead of a thousand lines of hand-rolled animation. Owns the reusable drawing layer only; /explainer owns the plan, the narration and the compile.
argument-hint: <target-project-or-video-dir> [--install] [--check] [--lib <dir>] [--with-narration] [--audit] [--scene <BeatId>]
allowed-tools: Read Grep Glob Bash PowerShell Write Edit AskUserQuestion
---

Install the shared Manim kit into the project or video directory given in `$ARGUMENTS`, and
write scenes against it instead of against raw Manim.

The kit is **one installed package**, `video_explainer`. That is the whole economic argument:
the plumbing of a narrated explainer — timing against measured audio, keeping two labels off
the same pixels, drawing a firm, a flow of money or a payoff board in one line — is written
once and imported. A new video then costs a **short declarative scene file** instead of a
re-implementation. Tokens spent re-deriving animation plumbing are tokens not spent on the
subject.

This command owns the **drawing layer**. It does not plan a video, write narration, synthesise
speech or mux anything — that is `/explainer`, which imports this kit for its Step 5.

## Why the kit exists — five failures, all observed in production

Not hypothetical risks. Each was measured in a finished video, and each is now structurally
prevented rather than merely discouraged.

| Failure | What was measured | What the kit does about it |
|---|---|---|
| **Glacial pacing** | The first cut averaged **15.2 seconds per animation** against an idiom of **0.5 to 3 seconds**. A 147.9-second beat had been spread across 7 `self.play()` calls, so every gesture crawled. | `Beat.step(anims, t=…)`: `t` is the motion's **own** duration, near one second, and `t > 3.0` raises. Long beats get **more steps, never slower ones.** |
| **A slide show on black** | Three fifty-minute videos were **frozen 94–96 per cent of the time**, with stills of 60 to 108 seconds and an empty picture area for nine to ten minutes each. Their beats were a title, captions and a small table. | Drawings in one line (`icon`, `actor`, `flow`, `stream`, `photo`, `bars`, `PayoffMatrix`). `Beat.run()` raises on a picture unchanged for more than 6 s or a beat that opens on an empty screen, quoting the words spoken meanwhile; a caption swap does not count as a change. `layoutcheck` walks a beat in seconds and writes its storyboard; `stillcheck` measures the render. |
| **Overlapping text** | A screenshot showed *"lend, and deposits rise"* written across *"excess reserves, earning nothing"*. Two free labels placed with `.next_to` had collided; the render had reported success. | `Stage` names seven screen regions and allows **one occupant each**; `check_ink` compares every piece of text on screen after every step. |
| **Fake tables** | Three labels stacked inside one rounded rectangle, presented as a balance sheet. No cells, no rules, no alignment. | `table()` and `balance_sheet()` draw a real grid: one cell per value, ruled columns, a heavier rule under the header. |
| **A highlight that never showed** | In **103 steps** of three videos, two animations touched the same drawing in one step. An icon drawn and recoloured at once ended as a few dots; an actor recoloured and pulsed at once stayed grey; a bar grown and pulsed at once was gone. Manim starts every animation of a `play` from the same state and keeps only the last, and every render had reported success. | `Beat` plays such animations **in turn** inside the step's own time: appear, move, recolour, pulse, leave. Several ways in at once still blend, and a token still fades in while it travels. |

A sixth, quieter failure the kit also removes: **hard-coded seconds**. Durations come from
`beats.json`, which holds the **measured** length of each narration clip. A scene that contains
a literal `run_time=4.5` is already out of sync with the voice.

## What a project holds

```
<project>/
└── Videos/<slug>/
    ├── beats.json              ← the timing contract (written by /explainer Step 4)
    ├── scenes.py               ← yours: one Scene per beat, declarative
    ├── assets/                 ← photographs and credits.json (explainer-art)
    ├── models/                 ← Sculta-Pipe scripts for 3D models (explainer-art model)
    ├── build/storyboard/       ← one image per beat, written by layoutcheck
    └── media/                  ← Manim's render tree (gitignored)
```

No copy of the kit. `pip install -e "<Video explainer>"` (run by `install.py`) points the
interpreter at the repository, so `from video_explainer import ...` resolves from any
directory and a fix made there is live everywhere.

The kit depends on **Manim CE, numpy, Pillow and requests**; the drawings and their licence
are bundled inside the package. 3D models need **Node.js 18 or later**: `explainer-art model`
installs the pinned Sculta package (`sculta-3d`, GPL-3.0-or-later) into
`~/.cache/video-explainer/sculta/` the first time it runs, and never bundles it.

## Verified toolchain — measured on this machine, 2026-09-12

| Component | State |
|---|---|
| Manim Community Edition | **0.21.0**, rendering |
| ffmpeg / ffprobe | 8.1.1, on PATH |
| LaTeX | MiKTeX — `latex`, `pdflatex`, `dvisvgm` present, so `MathTex` renders |
| Missing | ImageMagick and `sox` are **not** installed — never depend on them |

`MathTex` needs LaTeX and costs render time; `Text` does not. The kit's `eq()` is LaTeX; its
`title()`, `note()`, `bullets()` and every table cell are not.

## The API — complete, so a scene author never opens the source

```python
from video_explainer import (Beat, Stage, Halt, PayoffMatrix,
                             text, title, note, eq, bullets, table, cell, balance_sheet,
                             icon, icon_names, actor, flow, stream, photo, drift, bars, model, Run,
                             axes_panel, series, scatter, sawtooth, ols, read_csv, mpl_figure,
                             LABEL, BODY, HEAD, NUMBER, FAST, NORMAL, SLOW, palette)
from video_explainer.manim_kit import Later
```

### Drawings — what the picture is made of

| Call | Draws |
|---|---|
| `icon(name, size=2.0, colour=WHITE, weight=1.75)` | A line drawing by name, from 5,303 bundled pictograms: `icon("building-factory-2")`, `icon("coins")`, `icon("man")`. Built from strokes, so `Create(icon)` draws it by hand. Find names with `explainer-art icons <words>` or `icon_names("bank")`. Set the size here; scaling later does not rescale the stroke. |
| `actor(name, label, size=2.0, colour=WHITE)` | A drawing with its name under it. `.pic` and `.cap` animate separately: `Create(a.pic)`, `FadeIn(a.cap)`, `Indicate(a.pic)`. |
| `flow(a, b, label=None, colour=WHITE, side=UP, arc=0.0)` | An arrow between two things (an actor is joined at its drawing) or two points, with what flows written beside it. `.arrow` and `.cap`. Reveal with `GrowArrow(f.arrow)`. |
| `stream(path, n=3, colour=YELLOW, period=2.5, token=None, phase=0.0)` | Tokens that keep travelling along an arrow, a line or any curve while it is on screen. `token=icon("car", 0.85)` sends drawings instead of dots; `phase` interleaves two streams on one path. Create it **after** `st.place` has positioned its path, and register it with `st.add_to(slot, tokens)` so it leaves with the drawing. |
| `Halt(tokens)` | An animation that stops a stream where it stands: the line stops. |
| `photo(name, width=6.0)` | An image from `assets/`, framed, with its credit line under it, read from `assets/credits.json` (written by `explainer-art get`). Raises if the image has no record. `.image`, `.frame`, `.credit`. A pulse or a recolour (`Indicate(p)`, `FadeToColor(p, …)`) moves its size, its frame and its credit line and never repaints the pixels; the same holds for a `model()`. |
| `drift(mob, zoom=1.12, seconds=12)` | A slow push-in on a photograph. Leave room around it. |
| `model(name, width=3.2, period=12, loop=True)` | A 3D object built with **Sculta**: the frames in `build/models/<name>/`, rendered once by `explainer-art model models/<name>.sculta --into .`. A script that turns its parts with `spin` gives a turntable, which loops once every `period` seconds and counts as alive. A script that moves its parts with `time` gives a clip: pass `loop=False` and play it with `Run`. An image, so `FadeIn(m)`. |
| `Run(model, start=0.0, end=1.0)` | An animation that plays a model's clip, or the stretch of it between two positions (0 to 1), over the length of its step: `b.step([Run(line, 0, 0.36)], t=2.4, cue="carried along a line")`. `Run(m, 1, 0)` plays backwards. |
| `bars(values, labels, colours=None, height=3.2, shown=None)` | Upright bars for a few numbers. `.bar[i]`, `.value[i]`, `.label[i]`, `.base`: `GrowFromEdge(c.bar[0], DOWN)`. `shown=[eq("F_0"), eq("F_L")]` labels a comparison between symbols. |
| `PayoffMatrix(rows, cols, payoffs, row_player, col_player)` | A normal-form game as a board: one large cell per profile, the row player's payoffs in one colour and the column player's in another. `.mark(r, c, who)` underlines a best response, `.ring(r, c)` frames an equilibrium, `.cells`, `.pay`, `.row_labels`, `.col_labels`. Call `mark` and `ring` after the board is placed. |
| `text(words, size=BODY, colour=WHITE)` | Any label. **Use this, never a bare `Text()`**: it lays the words out large and scales them down, which is what keeps word spaces at small sizes. |

Sizes: `LABEL` 26, `BODY` 32, `HEAD` 38, `NUMBER` 72. Nothing a viewer must read goes below
`LABEL`.

### Timing

| Call | Contract |
|---|---|
| `Beat(scene, beat_id, beats=None)` | Reads the **measured** narration length for `beat_id` from `beats.json` in the working directory. |
| `.step(anims, t=NORMAL, hold=1.0, cue=None)` | One visual event. `anims` is a **list** of Animations (or `None` for a pause of length `t`). `t` is the motion's own duration. `cue` is a phrase from the beat's narration: the step **starts when the voice says it**. `hold` is a relative weight that shares the time between cues among uncued steps. Returns `self`. |
| `.run()` | Plays every step. Total length equals the narration length **exactly**. |
| `cue_times(beat_id, phrases)` | The seconds at which the narration starts each phrase, in order. |
| `FAST, NORMAL, SLOW` | `0.6`, `1.0`, `1.8`. `MAX_RUN_TIME` is `3.0`. |
| `Later(lambda: [...])` | Animations built when their step plays. Needed for anything constructed from an object's current state that an earlier step changes: `Later(lambda: [TransformMatchingTex(a, b)])`. `.animate` and `Stage`'s fade-outs are handled for you. |

`run()` raises, on purpose, when the beat sheet is wrong rather than the code:

- `t` above `3.0` → *"Long beats get MORE steps, not slower ones."*
- a `cue` that is not in the narration, or comes before the previous cue → the screen is
  about to show something the voice is not saying.
- a step given less time than its motion needs (the next cue arrives first) → shorten it or
  move a cue.
- **the picture unchanged for more than 6 s** (12 s while a stream or a push-in runs), with
  the words spoken meanwhile → draw what those words name. A step that only changes the title
  or the caption does not count as a change.
- **the first drawing later than 2 s** → open on the drawing.
- in the walk only (`layoutcheck`): the picture area empty for more than 3 s, or under 40 per
  cent of it in use at the median.

`MAX_HOLD = None` and `MAX_OPEN = None` on `video_explainer.manim_kit` switch the picture
guards off, for re-rendering a video made before they existed. Do not use them on new work.

### Layout

| Call | Contract |
|---|---|
| `Stage(scene)` | Screen regions with one occupant each. |
| `.place(slot, mob)` | Gives the slot to `mob` **without** animating it in: fits it, positions it, and returns only the fade-outs of what it evicts. For a drawing built piece by piece: place the whole thing once, then reveal its parts on their cues. |
| `.show(slot, mob, fit=True, anim=FadeIn)` | Returns the animations that replace the slot's occupant with `mob`. `anim=Create` (or `Write`, `GrowFromCenter`) draws it instead of fading it in. |
| `.add_to(slot, mob, anim=FadeIn)` | Adds to a slot without clearing it, and registers `mob` with it. For a stream on a drawing already there, a dot layer on its own axes. |
| `.clear(*slots)` | Returns the fade-outs. No argument clears every occupied slot. |
| `Stage.fit(mob, slot)` | Static; scales into the slot's box and moves to its centre. |

Slots: `"title"` (top strip), **`"full"`** (the whole frame under the title: where a drawing
normally goes), `"main"` (the centre, leaving room for a caption), `"left"` and `"right"`
(half of `main` each), `"aside"` (upper right, small), `"note"` (bottom strip).

Everything `Stage` returns is **a list to hand to `.step()`**, never to a raw `self.play`:
its fade-outs are decided when the step plays (whatever of the old occupant is on screen
then), and only `Beat` knows how to resolve them. Lists concatenate: `st.place("full", pic) +
st.show("title", title("By 1987")) + [Create(part)]`.

### Words and charts

| Call | Draws |
|---|---|
| `title(words, colour=GREY_B, size=HEAD)` | A heading for the `"title"` slot. |
| `note(words, colour=GREY_A, size=28)` | One line for the `"note"` slot. |
| `eq(tex, size=48, colour=WHITE)` | `MathTex`. For a line whose terms will move, write `MathTex` yourself with one argument per term. |
| `bullets(items, size=BODY)` | A left-aligned `VGroup` of `text`. Rarely the right picture. |
| `table(columns, rows, col_widths=None, row_height=0.72, font_size=LABEL, cell_colours=None)` | A real grid. `rows` is a list of tuples, `""` for an empty cell. `cell_colours` is `{(data_row, col): COLOR}`, data rows from 0, header excluded. A long entry shrinks to its cell. |
| `balance_sheet(assets, liabilities, width=9.0)` | A T-account built on `table()`. Each side is a list of `(label, colour_or_None)`. |
| `cell(panel, label)` | The `Text` of one labelled cell, to `Indicate` a single entry. Matches the label as written. |
| `axes_panel(x_range, y_range, x_label=None, y_label=None, width=8.6, height=4.3, coords=False)` | Returns **`(ax, group)`** — the `Axes` for coordinates, and the `VGroup` (axes plus labels) to place. |
| `series(ax, points, colour=BLUE)`, `scatter(ax, points)`, `sawtooth(ax, n)` | A polyline, a dot cloud, an inventory path, in the axes' coordinates. |
| `ols(points)` | `(slope, intercept, correlation)` — for a line you intend to **show**. |
| `mpl_figure(draw, name)` | A matplotlib figure as an image, for dense data. |
| `read_csv(path)` | `list[dict]`. Scenes read the project's `data/` cache; they never fetch. |
| `palette()` | The colour roles, below. |

### Colour roles, fixed for the whole video

| Key | Colour | Means |
|---|---|---|
| `demand` | `BLUE` | money demand and anything derived from it |
| `focus` | `YELLOW` | the object of attention right now |
| `broken` | `RED` | what breaks; the wrong guess |
| `survives` | `GREEN` | the result that survives |
| `muted` | `GREY` | background; closed channels; dropped observations |

One meaning per colour for a whole video. A colour that means two things means nothing.

### A beat lands on its narration, and the kit guarantees it

`Beat.run()` steers by `renderer.time`, not by the sum of the durations you declared, because
Manim floors every `play()` and `wait()` to a whole frame and ~40 such calls per beat lose
most of a second. The closing hold rounds up to a frame boundary, so a beat is never short.

**Do not "fix" a negative gap by padding `hold` weights.** Those are relative weights, not
seconds; the shortfall is quantisation, and inflating a hold moves the problem instead of
removing it. If `beatcheck --rendered` reports a negative gap, the kit's timing is what to
look at, not the scene.

### Five traps the API cannot prevent

1. **Build chart furniture and streams *after* the drawing is placed.** `place()` and `show()`
   scale and move the group, so `ax.c2p` returns different points before and after, and a
   `stream` created earlier would fade in where its path used to be. Either add the dots,
   curves and labels to the group before placing it (they move with it), or create them on the
   lines after the `st.place(...)` call.
2. **`Transform`, not `ReplacementTransform`, on slot contents.** `Transform(old, new)` keeps
   the mobject the slot is tracking, so the record stays valid. For algebra use
   `TransformMatchingTex(a, b)` with both lines in the placed group: the slot then fades
   whichever of them is on screen.
3. **Never look a cell up by `m.text`.** Manim normalises whitespace out of that attribute:
   `Text("net worth").text` is `"networth"`. Use `cell(panel, label)`.
4. **`show()` and `place()` return animations; they do not animate.** A bare `st.show(...)`
   whose result is never passed to `.step()` changes nothing on screen and fails silently.
5. **Steps are declared first and played later.** Never mutate an object between `.step()`
   calls (growing a group, recolouring by assignment): the first step would already see the
   final state. Build it whole, then reveal and recolour with animations.

## Never position a label by eye. Binding.

A label goes where the thing it annotates actually is, measured at run time:

```python
blab = label_near(brace, note("1.5 points", P["focus"], 21), RIGHT)   # measures
blab = note("1.5 points", P["focus"], 21).move_to(ax.c2p(5.1, 1.25))  # guesses
```

`move_to(ax.c2p(x, y))` puts a label at a coordinate someone estimated from the plot. It
knows nothing about how wide the anchor is or how wide the label is, so it survives exactly
until a font size, a data range or a phrase changes. In beat 1 of aula-07 the brace reached
past the guessed point and covered the leading `1` of `1.5 points`: the caption on screen
read `.5 points`. **That is a wrong number, not an ugly frame** -- and nothing in the render
complained.

`label_near(anchor, mob, direction, buff=0.22)` calls `next_to`, which measures both boxes.

| Use | Not |
|---|---|
| `label_near(brace, note("1.5 points"), RIGHT)` | `note(...).move_to(ax.c2p(5.1, 1.25))` |
| `lab.next_to(ax.c2p(1, 1), RIGHT, buff=0.15)` (anchored to a data point, offset measured) | `lab.move_to(ax.c2p(1.3, 1.05))` (offset guessed) |

Anchoring to a data point with `next_to` is fine -- the offset is still measured. What is
banned is a coordinate chosen so the label "looks about right" next to something else.

## The collision checks, and what each one sees

| | Sees | Cost |
|---|---|---|
| `Stage` | One slot's box against another's. Blind to anything inside a single slot. | free |
| `check_ink` (inside `Beat.run`) | Every piece of text, every formula and every brace on screen, pairwise, after each step. Visibility is read from what is drawn: until 0.4.8 it read an attribute that is empty on every `MathTex`, so two derivation lines sat on each other in a finished video. | free, but only during a render or a walk |
| `crowded` (inside the walk) | Text lying on a pictogram, and text running across the edge of a box drawn round it: a caption wider than the gap between two drawings, a tag too small for its words, a ring touching the numbers it frames. | free, during a walk |
| `layoutcheck <project>` | The same check over every scene, plus the picture guards (frozen, empty, sparse), with no frames encoded; writes a storyboard per beat. | 2–7 s per beat |
| `stillcheck <project>` | The rendered frames themselves: frozen share, longest still, empty seconds, frame use. | ~1 min per 50-minute video |

`Stage` could never have caught the brace: the brace and its label were in the same slot, in
the same `VGroup`. Slot-level checking is necessary and nowhere near sufficient.

`check_ink` deliberately ignores axes, curves and dots -- a label may sit on a chart's
furniture, never on another glyph. `crowded` covers the two cases that left open and that
showed up in finished videos: words on a pictogram (`icon`, `actor`) and words across a box's
edge. Neither sees an **arrow drawn through a name**: join a vertical arrow below the upper
actor's caption (`flow(a.cap.get_bottom() + DOWN * 0.05, b)`), and look at the storyboard. If a
scene genuinely needs one label over another, set `STRICT_INK = False` and say why in a
comment; nothing in this course does.

**Run `layoutcheck` after every edit, and open the storyboard it writes.** It is the cheap
version of everything the render would reveal, and finding a frozen minute after an hour of
rendering is how an hour gets wasted twice.

## Pacing rules, binding

- **A step every 3 to 4 seconds**: 25 to 40 `.step()` calls in a two-minute beat. Most are one
  line. The kit refuses a hold over 6 s (12 s with a stream or a push-in running).
- **`t` between 0.5 and 2.0** for almost everything; never above 3.0 (the kit enforces the cap).
- **Cue every step the voice names** (`cue="the steady state"`). Cues are how a picture stays
  on its sentence; `hold` weights only share the gap between two cues.
- **The first step draws, with no cue**, so the beat opens on its picture at second 0.
- **Steps are declared first and played later.** `run()` plays them only after every
  `.step()` call, so an animation sees its mobject as it is at the end of the declarations.
  Never mutate an object between steps; build it whole and reveal its parts.
- **Reveal progressively: one element per step.** A chart is axes, then curve, then label, then
  the point, then the region. A scene of four actors is four steps and four arrows.
- **Animate transformation, not replacement.** Morph an equation into its rearrangement
  (`TransformMatchingTex`). Do not `FadeOut` then `FadeIn` two versions of the same object.
- **A caption is not a step.** Title and note changes are words; they never satisfy the
  6-second rule, and a beat made of them is a slide.

## Layout rules, binding

- **A drawing goes in `full`** unless a caption must sit under it, and it uses the frame:
  figures 2 to 3 units tall, the group spanning most of the slot.
- **Every piece of text goes through `Stage` or belongs to a placed drawing.** Never position
  free text with `.next_to` onto a region that already holds something.
- Anything attached to a drawing — an actor's name, an arrow's label, an axis label, a brace
  — is part of that group and moves with it. Two such labels must never share space.
- **A second picture in the same region replaces the first** via `st.place` or `st.show`. It
  does not join it.
- `"note"` is one short line, not a sentence the voice is already saying.

## The shared layer is imported, never copied

Everything under `video_explainer` lives in **one** repository: `../Video explainer`, in
`src/video_explainer/`. A project that uses it holds **none of that code**.

```bash
python "<video-explainer>/install.py" --into "<project>"
```

That runs `pip install -e`, so the interpreter points straight at the repo. A fix made there
is live in every project immediately, with no copying step to forget.

| In a scene or a script | Not this |
|---|---|
| `from video_explainer import Beat, Stage, table, mpl_figure` | `from manim_kit import ...` beside a vendored file |
| `beatcheck Videos/<slug> --rendered` | `python tools/beatcheck.py ...` from a local copy |
| `speechify-tts --check` | `python .claude/speechify_tts.py --check` |
| `explainer-compile Videos/<slug>` | `python .claude/explainer_compile.py ...` |

**Any fix to pacing, layout, tables, narration or compilation is made in `Video explainer`
and nowhere else.** If you find yourself editing a copy inside a study project, stop: that
copy should not exist. Delete it and reinstall.

This is not housekeeping. Four copies of `manim_kit.py` once existed across two repositories,
and every fix had to be hand-propagated to all four — which is exactly how the collision guard
reached one copy and not the others. The `.md` command files are the one thing still copied,
because a project is expected to edit its own.

**One consequence to respect when changing the library:** it is installed, so it must never
resolve paths relative to its own source. The narration client originally looked for `.env`
beside its own file, which was right when it was vendored and wrong the moment it became a
package — it searched the library's repository instead of the project's. Anything
project-specific — `.env`, `beats.json`, `figures/`, `data/` — resolves from the **current
working directory**, never from `__file__`.

## Instructions

### Step 1: Resolve the target and check the toolchain — report, never install silently

1. Resolve `$ARGUMENTS` to a **video directory** (the default: the directory that holds, or will
   hold, `scenes.py`) or to a project root with `--lib`.
2. Probe, and print a table of what is present and what is missing:
   ```bash
   python -c "import manim; print('manim', manim.__version__)"
   python -c "import numpy; print('numpy', numpy.__version__)"
   ffmpeg -version  | head -1
   ffprobe -version | head -1
   latex --version  | head -1
   ```
3. **Report what is missing and stop there.** Do not `pip install`, do not invoke a package
   manager, do not fetch a LaTeX distribution. Say what is absent, what it blocks, and the one
   command the user would run — the user decides whether their machine changes.
4. Name the consequences precisely: no LaTeX means no `eq()` (everything else still renders); no
   ffmpeg means Manim cannot write a video file at all; no Manim means nothing works.

### Step 2: Install the kit

```bash
python "<video-explainer>/install.py" --into "<project>"      # pip install -e + the commands
```

- **Never copy the package's code into a project.** A local improvement belongs in
  `Video explainer/src/video_explainer/`, where every project inherits it at once.
- With `--with-narration`, set up `.env` / `.env.example` exactly as `/explainer` requires.
  Without narration the kit still works: the timing contract is then `beats.json` with
  word-count estimates.
- Verify the import and the console scripts from the directory the renders will run in:
  ```bash
  python -c "from video_explainer import Beat, Stage, actor, flow, photo; print('kit ok')"
  layoutcheck --help | head -3 && stillcheck --help | head -3 && explainer-art icons factory
  ```
- Add the render artefacts to `.gitignore` (`media*/` — any `--media_dir` name, `audio/`,
  `build/`, `**/*.mp4` recursively, `*.log` under the video dir). `scenes.py`, `beats.json`,
  `assets/` and its `credits.json` are versioned; renders and every generated `.mp4` are not.

### Step 3: Take the timing from `beats.json`, never from a guess

The kit reads `{id: seconds}`. Those seconds are **measured with `ffprobe` on real audio** by
`/explainer` Step 4, or, before synthesis, estimated by `speechify-tts --from-script` at the
voice's measured rate (`george`: ~170 words per minute, re-measured per run) plus every `[pause]`. A scene
file that contains a bare number of seconds has broken the contract.

```bash
python -c "import json;d=json.load(open('beats.json',encoding='utf-8'));print(len(d['beats']),'beats,',round(d['total_seconds']/60,1),'min')"
```

### Step 4: Write the scene file — declarative, one Scene per beat, picture first

Each beat is a few pictures; each picture is a group placed once and revealed part by part,
every part on the words that name it. No layout arithmetic, no `run_time` bookkeeping.

**The model to copy.** The first picture and the third of a real beat (Econ Org, Lecture 1,
`BeatOpen`; the whole beat is 38 steps and five pictures in 82 seconds). Its narration begins:
*"Fremont, California. A car plant on the east side of San Francisco Bay. In 1982, General
Motors closed it. It was one of the worst plants GM had. Cars with defects kept moving down
the line, on the understanding that somebody would fix them later. And on some mornings so
many workers stayed home that the line could not even be started. ... By 1987, a comparable GM
plant needed thirty-one hours of assembly work to build a car. NUMMI needed nineteen."*

```python
"""Scenes for <slug>. One Scene per beat; the kit owns pacing and layout.

Walk:    layoutcheck . --scene BeatOpen          (then open build/storyboard/BeatOpen.png)
Render:  python -m manim render -ql --media_dir media --disable_caching scenes.py BeatOpen
"""
from manim import *
from video_explainer import (BODY, LABEL, NUMBER, Beat, Halt, Stage, actor, bars, drift,
                             icon, photo, stream, text, title)

FOCUS, MUTED, BROKEN, KEEP, OBJ = YELLOW, GREY_B, RED, GREEN, BLUE     # one meaning each


class BeatOpen(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")

        # ---- 1. the plant in 1982, and its line
        plant = drift(photo("fremont-plant", width=10.6), zoom=1.05, seconds=20)
        year = text("1982", NUMBER, BROKEN)
        lock = icon("lock", 1.2, BROKEN)
        line = Line(ORIGIN, RIGHT * 6.4, color=MUTED, stroke_width=6)
        crew = VGroup(*[icon("man", 0.95) for _ in range(8)]).arrange(RIGHT, buff=0.3)
        crew.next_to(line, DOWN, buff=0.5)
        fix = actor("tool", "fix it later", 0.95, MUTED).next_to(line, RIGHT, buff=0.35)
        floor = VGroup(VGroup(year, lock).arrange(RIGHT, buff=0.25),
                       VGroup(line, crew, fix)).arrange(RIGHT, buff=0.8)
        opening = st.place("full", Group(plant, floor).arrange(DOWN, buff=0.45))
        good = stream(line, n=3, period=7, token=icon("car", 0.85, OBJ))       # after placing
        bad = stream(line, n=3, period=7, token=icon("car", 0.85, BROKEN), phase=1 / 6)

        b.step(opening + [FadeIn(plant)], t=1.0)                               # second 0
        b.step(st.show("title", title("Fremont, California")), t=0.6, cue="A car plant")
        b.step([FadeIn(year, shift=UP * 0.2)], t=0.6, cue="In 1982")
        b.step([Create(lock)], t=0.7, cue="closed it")
        b.step([Create(line), Create(crew, lag_ratio=0.15)], t=1.2, cue="one of the worst")
        b.step(st.add_to("full", good) + st.add_to("full", bad), t=0.6, cue="Cars with defects")
        b.step([Create(fix.pic), FadeIn(fix.cap)], t=0.8, cue="somebody would fix")
        b.step([FadeToColor(VGroup(*crew[1:3], *crew[4:7]), GREY_E)], t=0.8, cue="stayed home")
        b.step([Halt(good), Halt(bad), FadeToColor(line, BROKEN)], t=0.6,
               cue="could not even be started")

        # ---- 3. 1987: the two plants, measured
        tones, names = [MUTED, KEEP], ["a comparable\nGM plant", "NUMMI"]
        hours = bars([31, 19], names, tones, height=2.9)
        defects = bars([135, 45], names, tones, height=2.9)
        heads = [text("assembly hours per car", BODY).next_to(hours, UP, buff=0.45),
                 text("defects per 100 cars", BODY).next_to(defects, UP, buff=0.45)]
        measured = st.place("full", VGroup(VGroup(hours, heads[0]), VGroup(defects, heads[1]))
                            .arrange(RIGHT, buff=1.5, aligned_edge=DOWN))

        def rise(chart, i):
            return [GrowFromEdge(chart.bar[i], DOWN), FadeIn(chart.value[i]),
                    FadeIn(chart.label[i])]

        b.step(measured + st.show("title", title("By 1987"))
               + [Create(hours.base), Create(defects.base), FadeIn(heads[0]), FadeIn(heads[1])],
               t=1.0, cue="By 1987")
        b.step(rise(hours, 0), t=1.0, cue="thirty-one hours")
        b.step(rise(hours, 1), t=1.0, cue="needed nineteen")
        b.step(rise(defects, 0), t=1.0, cue="a hundred and thirty-five")
        b.step(rise(defects, 1), t=1.0, cue="forty-five")
        b.run()
```

Read it for what is **absent**: no caption repeating the voice, no table, no `run_time`
fractions, no coordinate arithmetic, and no second without something to look at. And for the
pattern, which every beat repeats:

1. build the picture's parts and arrange them into one group;
2. `st.place("full", group)` once, which evicts the previous picture;
3. reveal each part on the phrase that names it;
4. keep it alive honestly (`stream`, `drift`) while the voice stays on it;
5. replace it when the narration moves on.

### Step 5: Walk, look, render, measure

```bash
cd "<video-dir>"
layoutcheck . --scene BeatOpen                    # 2-7 s; fix every problem it prints
# open build/storyboard/BeatOpen.png and read it
python -m manim render -ql --media_dir media --disable_caching scenes.py BeatOpen
stillcheck . --scene BeatOpen --list 4            # the rendered frames; must say ok
```

The walk prints, for each failure, the time span and the narration spoken in it:

```
BeatScale: 2 picture problem(s)
  - the picture does not change for 6.9s (1:23.7-1:30.6, before step 28; limit 6s) while the
    voice says: "about eleven labour hours per chassis. Suppose, purely for illustration, that
    the line's extra fixed cost is". Draw what those words name, cued to them.
  - the picture area is empty for 5.0s (0:00.0-0:05.0; limit 3s) while the voice says: "Two
    ways of building chassis. The old way, standing still, and the line."
```

Both were fixed by drawing what the quote says: an arrow marking the saving between the two
curves on "labour hours per chassis", and both ways of building a chassis on screen from
second 0. That is always the fix. A wiggle, a pulse or a new caption is not.

Gates, all of them, before the final pass: `beatcheck --rendered`, `layoutcheck`,
`stillcheck`. Reference numbers for a beat written this way: frozen about 30 per cent of the
time, longest still 4 to 6 seconds, frame use 45 to 55 per cent.

### Step 6: Port it to a project that is not this course

Run the checklist in the next section. The short version: **the palette's meanings, the
citations and the scope guard are local; the timing contract, the Stage discipline and the table
rules are not.**

### Step 7: Report

| Item | Report |
|---|---|
| Kit | the installed version (`python -c "import video_explainer as v; print(v.__version__)"`) |
| Toolchain | Manim, numpy, ffmpeg, LaTeX — version or **missing**, and what each absence blocks |
| Smoke test | the scene rendered, its path, its duration |
| Walk and picture gate | `layoutcheck` and `stillcheck` output: per beat, frozen share, longest still, empty seconds, frame use |
| Layout | the slots each beat uses, so a reviewer can see no region is double-booked |
| Not done | anything that could not be verified on this machine |

## Porting checklist

**Change these for the new project — every one of them is local:**

| What | How to settle it |
|---|---|
| **Colour roles** | Keep five roles and one meaning each, but re-map the meanings to that subject. `demand` is meaningless outside a money video; the role it plays ("the object the argument is about") is not. Write the mapping into the video's `plan.md` and into the scene file's docstring. |
| **Source citations** | Every claim, number and calibration names its chapter, section and **printed page** in *that* project's bibliography, using *that* project's page offsets. Never carry a Kurlat page into another course. |
| **Scope guard** | Read the target project's own `CLAUDE.md` and course-programme rule file and obey their exclusions. Each project's list is different and equally binding (Macro's, for example, forbids Kurlat ch. 8 and chs. 12–15, Bellman equations and stochastic DSGE). A beautiful animation of an out-of-scope model is still out of scope. |
| **Data** | The cache path and the provenance registry belong to the target project (`/lab-data`). A scene file never fetches; it reads a CSV that something else vouched for. |
| **Slot geometry** | Only if the target renders at a different aspect ratio. Edit `SLOTS` in the copied kit, re-run the smoke test, and push the change back to the template if it is general. |
| **Language** | On-screen labels follow the narration language. This project narrates in English per the global rule, even though the course runs in Portuguese. |

**Never change these — they are why the kit exists:**

| What | Why it is fixed |
|---|---|
| **The timing contract** | Durations and word timings come from measured audio in `beats.json`; steps start on their `cue` words and the beat ends exactly on the narration. Hard-coded seconds desynchronise silently, which is the one defect a render cannot report. |
| **`MAX_RUN_TIME = 3.0`** | The cap is the anti-glacial mechanism. Raising it re-creates the 15.2-second average it was written to kill. |
| **One occupant per slot** | The overlap failure was invisible to the renderer and obvious to the viewer. Remove the discipline and it comes straight back. |
| **Real cells for tabular data** | `table()` and `balance_sheet()` or no table. Labels in a box are a drawing of a table, and a drawing of a table explains nothing. |
| **One element per step** | Progressive reveal is the explanation. A step that adds four things is a slide. |
| **The picture guards** (`MAX_HOLD`, `MAX_OPEN`, the walk's empty and fill checks) | They are what stands between a narrated drawing and a narrated slide. Three videos frozen 96 per cent of the time passed every gate that existed before them. |
| **One meaning per colour, for a whole video** | Colour is the only channel carrying semantics at no narration cost. Overload it and it carries none. |
| **No network, no state, no side effects in a scene file** | Scenes are re-rendered dozens of times while pacing is tuned. Anything a scene fetches gets fetched dozens of times and can change between renders. |

## Important

- **Import the kit, never copy or re-implement it.** If a scene file starts growing helper
  functions for layout, timing or drawing, they belong in `Video explainer`, where the next
  video inherits them.
- **Report a missing dependency; never install one.** Manim, ffmpeg and LaTeX are the user's
  machine, not this command's business.
- **Never hard-code a duration in a scene file.** `beats.json` or nothing.
- **The gates are gates**, not suggestions: no hold over 6 s, a drawing at second 0, the
  picture area never empty for 3 s, 40 per cent of the frame in use. Fix the scene by drawing
  what the narration names, never by decorating.
- **Words are not a picture.** A beat of titles, captions and a table is a slide, whatever
  its step count.
- **A beat whose render fails is a blocker.** Do not compile a partial video and report success.
- **Draft at `-ql`, finish once at `-qh`.** Rendering is the expensive half of the pipeline;
  `-qm` is 1280×720/30 and `-qk` is 4K/60 if something in between is needed.
- **MiKTeX installs missing packages on first use**, which hangs an unattended render. Run one
  `eq()` beat interactively before batching twenty.
- **Never reproduce a textbook exercise statement** on screen — cite it by number and page, the
  rule `/exercise-plan`, `/speechify` and `/explainer` all follow.
- **Render artefacts stay out of git**: `media/`, `audio/`, `build/`. `scenes.py`,
  `beats.json`, `assets/` (with `credits.json`) and the companion are versioned.

## Ecosystem

- `/explainer` → owns the video: the plan, the beat sheet, the narration script, the measured
  `beats.json`, the render order and the frame-accurate compile. It imports this kit for its
  scene step. **This command is the drawing layer only** — running it alone gets you a kit and a
  smoke test, not a video.
- `/companion` → the interactive page for the same model, on request. It inherits this kit's
  axis ranges, calibration and colour roles, so the page is the video's figure in the viewer's
  hands.
- `/lab-data` → every real series a scene plots, with provenance and a checksum. Scenes read the
  cache; they never fetch.
- `/lab` → the simulation behind a calibrated example, verified independently before it becomes
  an animation.
- `/setup-study` → its Step 6.5 copies the video tooling into a new project; this command is the
  drawing half of that setup.

## Sources

- **Manim Community Edition** docs — <https://docs.manim.community/en/stable/>
- The kit itself, `Video explainer/src/video_explainer/manim_kit.py`, carries the same
  rationale in its module docstring; the file is the authority on behaviour.
- **Tabler Icons** (MIT), the bundled line drawings — <https://tabler.io/icons>; the licence
  text ships as `ICONS-LICENSE.txt` inside the package.
- The picture measurements quoted here — 94–96 per cent frozen, stills of 60 to 108 s, the
  pilot beat at 28 per cent — were taken with `stillcheck` on 2026-12-21.
- The measurements quoted here — 15.2 seconds per animation in the first cut, the overlapping
  `"note"` frame, the 147.9-second beat with 7 steps, Manim 0.21.0 and ffmpeg 8.1.1 — were taken
  on this machine on 2026-09-12 while producing `Videos/aula-07-money-and-inflation/`.
