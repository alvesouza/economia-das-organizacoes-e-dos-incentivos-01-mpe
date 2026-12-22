---
description: Plan, animate and compile a 3blue1brown-style explainer video about a course topic — beat sheet and narration script, Manim CE scenes timed to synthesised speech, compiled into one video file with subtitles. Asks purpose, length, whether to derive the math on screen, and examples before writing anything. Use /companion separately for an interactive page.
argument-hint: <topic-or-lecture-or-exercise> [--lang <code>] [--quality l|m|h] [--no-voice] [--plan-only]
allowed-tools: Read Grep Glob Bash PowerShell Write Edit NotebookEdit AskUserQuestion Artifact
---

Produce a narrated, animated explainer video for the topic given in `$ARGUMENTS`, in the
idiom of 3blue1brown: one visual object per beat, built on screen while a voice explains it,
compiled into a single video file.

The output is **not** a recorded slide deck. A slide deck shows a finished figure and talks
about it; this shows the figure being constructed, and the construction *is* the argument.

**The screen shows the thing, not words about it.** The voice already says the words. What
the picture owes the viewer is what a sentence cannot give: the factory and the line running
through it, who pays whom, which cell of the game, the curve bending, the photograph of the
place. Read *The picture rule* below before planning a single beat; it exists because three
finished videos were narrated slides on a black screen.

## What gets produced

One directory per video, `Videos/<slug>/`:

```
Videos/<slug>/
├── plan.md              ← thesis, beat sheet, scope, what is deliberately left out
├── script.md            ← the narration, beat by beat, human-readable
├── check_numbers.py     ← asserts every number the narration or the screen states
├── beats.json           ← the timing contract: beat id, text, audio, measured duration, word timings
├── scenes.py            ← one Manim Scene class per beat, run_time read from beats.json
├── assets/              ← photographs fetched by explainer-art, and credits.json (versioned)
├── models/              ← Sculta-Pipe scripts, one per 3D model (versioned)
├── audio/               ← one synthesised clip per beat, plus the padded WAVs
├── build/storyboard/    ← one image per beat from layoutcheck: the picture after every step
├── build/models/        ← turntable frames rendered from models/ by explainer-art (not versioned)
├── media/               ← Manim's render tree (gitignored)
├── companion.html       ← only if /companion was asked for; never auto-built
├── <slug>.mp4           ← THE DELIVERABLE: one file, video + narration (gitignored)
├── <slug>.srt           ← subtitles, written by explainer-compile: short word-timed cues
└── provenance.md        ← sources cited, voice used, versions, render settings, checksums
```

## Verified toolchain — measured on this machine, 2026-09-12

Do not re-derive these; do re-check them if a render fails.

| Component | State |
|---|---|
| Manim Community Edition | **0.21.0**, installed and rendering |
| ffmpeg / ffprobe | 8.1.1, on PATH |
| LaTeX | MiKTeX (`latex`, `pdflatex`, `dvisvgm` present) — `MathTex` renders correctly |
| Narration | `speechify-tts` (from `video_explainer`) — **verified live**: auth OK, 125 English voices |
| Compile | `explainer-compile` (from `video_explainer`) — **verified**: 0.0 ms drift on 20 beats |
| Scene kit | `video_explainer` 0.4 — timing, screen slots, drawings (`icon`, `actor`, `flow`, `stream`, `photo`, `bars`, `PayoffMatrix`), real tables, collision guard. **Imported, never vendored**; installed by `/manim-kit` |
| Walk | `layoutcheck` — every beat in 2–7 s, no frames encoded: collisions, frozen picture, empty screen, and a storyboard image per beat (2026-12-21) |
| Picture gate | `stillcheck` — measures the RENDERED frames: how long the picture is frozen, how long it is empty, how much of the frame it uses (2026-12-21) |
| Art | `explainer-art` — 5,303 bundled line drawings by name or tag; Wikimedia Commons search and download with the licence recorded (2026-12-21) |
| 3D models | **Sculta** 0.4.7 (`sculta-3d` on npm, GPL-3.0-or-later; Node 24 present) — a headless 3D modelling engine for agents. `explainer-art model` renders a Sculta-Pipe script as a turntable of transparent frames; `model()` plays it (2026-12-21) |
| Speechify API | `https://api.speechify.ai`, `Authorization: Bearer $SPEECHIFY_API_KEY` from `.env` |
| Missing | ImageMagick and `sox` are **not** installed — never depend on them |

Speechify facts that constrain the script, all verified live:

- `POST /v1/audio/speech` returns **JSON with base64 `audio_data`**, not binary, and caps
  `input` at **2000 characters** (2001 → HTTP 400). The client chunks on sentence boundaries.
- `speech_marks` are **word level, in milliseconds**. The client flattens them into each beat's
  `words` (`[start_s, end_s, word]` on the finished clip's timeline, chunks and pauses offset),
  which is what `Beat.step(..., cue=...)` and the subtitles read. They under-report length
  (1750 ms of marks vs 1800 ms of file), so clip duration always comes from `ffprobe`.
- **Speaking rate: `george` on `simba-3.2` runs at 168–169 words per minute** (three videos,
  December 2026). The same voice and model ran at 192–197 in September, so the rate drifts with
  the service: **re-measure it from the first synthesised beat** (words ÷ minutes) and pass it
  as `--wpm` before trusting a budget. At the stale 195, Lecture 2 of Econ Org came out at 54.5
  minutes against a 47-minute plan.
- **Speechify ignores ellipses and blank lines**, so a pause cannot be written into the text.
  `[pause]` markers are cut out by the client and replaced with real silence (1.2 s default,
  `[pause 2]` for two seconds) spliced into the clip.
- Models are at `/v1/audio/models`: **`simba-3.0`** (default, multilingual, includes `pt-BR`)
  and **`simba-3.2`** (recommended, English only). Use 3.0 when `--lang pt-BR`.
- Default voice `george` (en-US, warm, e-learning + audiobook tagged). `--list-voices` shows
  the other 124 English options; every voice carries a `preview_audio` URL, so audition costs
  nothing. `loudness_normalization` is on, which keeps levels equal across separate beats.

Render command that works, with the repo path containing spaces:

```bash
cd "Videos/<slug>" && python -m manim render -ql --media_dir "media" scenes.py BeatOne
```

## The method — Sanderson's own stated criteria

Not an imitation of the channel's surface. These are the criteria **he** publishes for judging
exposition, quoted verbatim, and what each one demands of a beat sheet.

| Criterion | His words | What it obliges you to do |
|---|---|---|
| **Clarity** | *"Jargon should be explained, the goals of the lesson should be understandable with minimal background, and the submission should generally display empathy for people unfamiliar with the topic."* | Every symbol named out loud when it first appears. For a *review* video the baseline is the lecture's notation, not zero — but state which |
| **Motivation** | *"It should be clear to the reader/viewer within the first 30 seconds why they should care."* | The cold open is a **hard requirement with a deadline**, not decoration. If the plan's first beat does not answer "why care" inside 30 seconds, the plan is wrong |
| **Novelty** | *"It doesn't necessarily have to be an original idea or original topic, but it should offer someone an experience they might otherwise not have by searching around online."* | The value is the *treatment*, not the topic. A video that restates the slides adds nothing — find the angle the slides could not show |
| **Memorable** | *"Something should make the piece easy to remember even several months later. Maybe it's the beauty of the presentation, the enthusiasm of the presenter, or the mind-blowingness of an aha moment."* | This is what the **closing image** is for: one frame the viewer can redraw from memory in December |

He adds, for longer pieces: *"the substance of your work should be clearly visible with a 5-10
minute view."* A 20-minute video whose point only lands at minute 18 has failed this.

**Four structural rules**, also in his own words:

1. **"Concrete before abstract."** Examples before frameworks — and he is explicit that this is
   the reverse of how someone who already understands the topic would organise it.
2. **"Never start with definitions."** A definition is *"an ending point"*, because *"the best
   pedagogical order of ideas is often very different from the correct logical order."*
3. **"Every movement on the screen should be deliberate, with an identifiable purpose."** This
   is the line that separates animation from motion. If you cannot say what a movement is
   *for*, delete it.
4. Ask of every topic: **"what picture or visual you could use to elucidate a topic."** The
   picture is the unit of explanation, not the paragraph.

His MIT colloquium names the three pillars as *"the role of visualization, narrative, and the
interplay between concreteness and abstraction."*

**What this means in practice** (examples from the Macro course; translate them to yours):

- *Concrete before abstract* → open Lista 6 Q2 on the arithmetic (a 2% target, 3% growth, and a
  central bank that misses by 1.5 points) and arrive at $\pi=\mu-\eta g$ as the explanation of
  what went wrong. Do not open on the formula and then substitute numbers.
- *Never start with definitions* → a money video must **not** open on "money is a store of
  value, a unit of account and a medium of exchange". Open on a barter failure, or on the
  question of why anyone holds an asset that pays no interest; the three functions arrive as the
  answer.
- *Every movement deliberate* → the curve shifts because a parameter changed, and the narration
  says which. No drifting, no decorative easing, no pan that carries no information.
- *Memorable* → the closing frame of a Solow video is the consumption hump with the competitive
  steady state marked strictly left of the peak, both conditions written underneath. That single
  image is the whole lecture.

> **Where a project already encodes this.** `NotebookLM/video/*.md` prompts, where they exist,
> were written against the same discipline: one visual object per video, a stated thesis, an
> explicit scope line naming what belongs to the *other* videos, every beat adding one element
> and nothing else, and a closing image the student should be able to redraw from memory. Read
> one before planning.

## The picture rule — the screen shows the thing, not words about it

Three fifty-minute videos passed every gate this command had and were watched as *"a black
screen for too long, and static as well"*. Measured on their rendered frames (2026-12-21,
picture area only, captions not counted):

| Video | Frozen | Longest still | Stills over 6 s | Picture area empty | First drawing of a typical beat |
|---|---|---|---|---|---|
| Econ Org, Lecture 1 | 96% | 60 s | 143 | 10.2 min | at 16.5 s |
| Econ Org, Lecture 2 | 96% | 108 s | 151 | 9.0 min | at 16.2 s |
| Finanças II, Topic 1 | 94% | 84 s | 181 | 9.1 min | at 10.8 s |

The narration was sound. The screen showed a grey title, a caption that changed every eight
seconds, and now and then a small table. Two causes, both in this command, both removed:

1. **The pacing gate capped motion at 30 per cent of a beat**, so it guaranteed a picture
   frozen for the other 70; and it counted a caption swap as a step. Nothing measured the
   pixels.
2. **Nothing made a drawing cheaper than a table**, and the model beat everybody copied was a
   title, an equation, a caption and a table.

The opening beat of Lecture 1, redrawn on the same narration with the rules below: frozen
**98% → 28%**, longest still **40.8 s → 4.0 s**, first drawing at **41.2 s → 0.2 s**.

### What goes on the screen

Before writing a beat's scene, read its narration and list **what it names** and **what
happens**. Each thing named gets a drawing; each thing that happens gets a motion.

| The voice says | The screen shows | Kit |
|---|---|---|
| a firm, a bank, a worker, a regulator, a buyer | a line drawing with its name under it | `actor("building-bank", "a bank")` |
| "the bank lends to the firm", "pays", "monitors", "reports to" | an arrow from one to the other, drawn as the verb is spoken | `flow(bank, firm, "a loan")` |
| a flow that goes on: cash, cars down a line, orders | tokens that keep travelling along the arrow | `stream(loan, token=icon("coin", 0.5))` |
| "the line stops", "the money dries up" | the tokens stop where they are | `Halt(tokens)` |
| a place, a person, a machine, an event that existed | its photograph, with a slow push-in | `drift(photo("ford-line"))` |
| an object whose shape is the point: a pie cut in slices, a die, a stack of coins | a 3D model built with Sculta, turning on its plate | `model("coins", width=4.5)` |
| a thing DOING something: a chassis travelling down the line and picking up its wheels, a press coming down, a pie carved two ways | a 3D model animated in Sculta, played on the words that describe the motion | `Run(model("line", loop=False), 0, 0.4)` |
| "thirty-one hours against nineteen" | two bars growing to those heights | `bars([31, 19], ["GM", "NUMMI"])` |
| a share: "eighty-five per cent of the workforce" | a crowd of twenty figures, seventeen coloured | a grid of `icon("user")` |
| a year, a price, a threshold: one number that matters | that number, large | `text("1982", NUMBER)` |
| a game: players, strategies, payoffs | a board with one large cell per profile | `PayoffMatrix(...)`, `.mark()`, `.ring()` |
| a function, a threshold, a comparative static | axes with the curve drawn, the point moving, the region shaded | `axes_panel`, `ax.plot`, `MoveAlongPath` |
| algebra | the line rearranging itself beside the picture it describes | `TransformMatchingTex` in a `Later` |
| a loop, a hierarchy, a sequence | the nodes placed first, then lit one by one as each is named | `actor` + `flow`, `FadeToColor` |

Find a drawing with `explainer-art icons <words>` (names and tags: `factory`, `handshake`,
`scale`, `contract`). Find a photograph with `explainer-art search "<words>"`.

### The rules, all enforced

1. **A beat opens on its drawing.** The first step draws something and has no cue, so it
   starts at second 0. A title may arrive with it or after it, never instead of it. The kit
   raises if the first drawing comes later than 2 s.
2. **Something in the picture changes at least every 6 seconds**; every 12 with a stream or a
   push-in running. In practice that is a step every 3 to 4 seconds: 25 to 40 steps in a
   two-minute beat, most of them one line. The kit raises on a longer hold and quotes the
   words spoken during it, which are the list of what to draw.
3. **Words are not a picture.** A step that only swaps the title or the caption does not
   reset that clock. Use at most one short caption at a time, for something that must be
   READ: a number with its unit, a quoted phrase, a source. Never caption the sentence the
   voice is saying.
4. **The picture area is never empty for more than 3 seconds.** One small drawing alone on
   black is empty. When a new picture replaces the old one, its first step brings enough of
   it to fill the frame: all the actors in grey, say, to be lit as each is named.
5. **The drawing uses the frame.** Place it in the `full` slot (the whole frame under the
   title) unless a caption is needed; build figures 2 to 3 units tall, labels at `LABEL` (26)
   or larger, numbers at `NUMBER` (72). The walk fails a beat that uses less than 40 per cent
   of the picture area at the median.
6. **A table is for a thing that is a table**: a payoff matrix, a balance sheet, a schedule of
   numbers the voice reads across. Rows of phrases are a slide: draw what the phrases describe.
   At most one table in any stretch of two minutes.
7. **An equation never sits alone.** A derivation shares the frame with the picture it is
   about (the curves, the board, the actors), and each line that lands is echoed on that
   picture: the point it found, the region it bounds, the term it compares.
8. **Motion means something.** A stream runs where something in the story really flows, a
   push-in sits on a photograph being discussed, a highlight lands on the word that names its
   object. Nothing pulses to pass a gate; Sanderson's line still rules: *every movement on
   the screen should be deliberate, with an identifiable purpose.*
9. **One picture carries about 20 to 40 seconds.** A two-minute beat is three to five
   pictures, each built up step by step and then replaced. Do not rebuild the same frame five
   times, and do not hold one frame for two minutes.

### Photographs and drawings from the net

- **Only through `explainer-art`**, which uses Wikimedia Commons because every file there has
  a machine-readable licence. `explainer-art get "File:..." --into Videos/<slug> --name <stem>`
  refuses anything that is not public domain, CC0, CC BY or CC BY-SA, saves the image under
  `assets/` and records author, licence and source page in `assets/credits.json`.
- **`photo("<stem>")` shows the credit under the picture**, read from that record. An image
  without a record raises. Do not crop the credit out and do not shrink it below size 16.
- **Use a photograph for what existed**: the plant, the assembly line, the person whose
  result this is, the object. Give it 6 to 11 units of width and a `drift()`, and keep
  drawing beside or under it. A photograph is one picture of a beat, not its wallpaper.
- **A photograph must be of the thing.** A generic factory is not Highland Park, and a
  stock portrait is not the author. If Commons has no picture of the actual subject, draw it
  with `icon()` and say nothing false.
- **No company logos and no trademarks.** The bundled set leaves brand marks out on purpose.
  Name the company in text.
- **Never fetch inside a scene file.** Scenes are rendered dozens of times; assets are
  fetched once, by hand, and committed with their credits.

### 3D models, with Sculta

[Sculta](https://github.com/wrong-nebula/sculta) is a headless 3D modelling engine written
for agents: a short script in its pipe language becomes a watertight solid in milliseconds,
with no Blender and no GPU. Here it supplies the objects a flat pictogram cannot: the thing
is seen from every side while the voice talks about it.

```bash
npx -y sculta-3d spec                         # the language, about 500 tokens: read it first
npx -y sculta-3d render --scene --view iso --out build/models/try.png models/chassis.sculta
explainer-art model models/chassis.sculta --into "Videos/<slug>"     # 120 turntable frames
explainer-art model models --into "Videos/<slug>"                    # every script in models/
```
```python
chassis = model("chassis", width=4.5, period=12)       # an image: FadeIn(chassis), place it
```

A script is a list of named parts. One that renders well on a black screen:

```
# models/coins.sculta — Z is up; `spin` (degrees) is set by the renderer for each frame
def coin(z) = cyl(0.5, 0.08, segs=48, z0=z) | bevel(top_rim, 0.012) | bevel(bottom_rim, 0.012)
stack = [coin(0.085 * i) for i in range(6)]
  | mat("gold", color=(0.95, 0.76, 0.22), metallic=0.9, roughness=0.3) | rot(0, 0, spin)
```

- **Every named part ends with `| rot(0, 0, spin)`.** That is what makes it a turntable; a
  script that never mentions `spin` is rendered once, as a still.
- **Centre the model on the Z axis.** The renderer puts a dark plate under it, wide enough
  for the farthest corner, so the camera does not zoom as the model turns; a model built off
  to one side sits small on a large plate.
- **Give every part a material with a light, saturated colour** (`mat("name", color=(r,g,b))`).
  Unpainted grey and dark colours vanish on black. Helpers are prefixed `_` so they stay out
  of the scene.
- **Look before you render the turntable.** `sculta render --view iso` writes one preview in
  under two seconds: read it, fix the script, repeat. Sculta refuses a non-watertight solid
  (exit code 3) and says which part; overlap joined solids slightly and make cutters longer
  than what they cut.
- **Scripts are versioned in `models/`; frames are not.** They land in `build/models/<name>/`
  (120 PNGs, a few megabytes) and are rebuilt with the second command above.
- **A script that needs special rendering says so in a comment**, which the tool obeys, so
  that rebuilding every model at once cannot give one the wrong camera:
  `# explainer-art: --no-base --view front` (also `--frames N`, `--size N`). A model that
  draws its own floor is rendered `--no-base`.
- **Use it for an object, not for an idea.** A chassis on the line, a pie carved into debt and
  equity, a die for a mixed strategy, a vault, a gear train: yes. "Governance", "incentives",
  "equilibrium": no, those are actors, flows and boards. Two or three models carry a video;
  ten make it a catalogue.
- **A model is a picture like any other**: it appears on the words that name it, something
  is drawn beside it, and it leaves when the narration moves on. While it turns it counts as
  alive (the 12-second limit), which is honest only while the voice is still on that object.
- Sculta is GPL-3.0-or-later and is **run, not bundled**: `explainer-art` installs the pinned
  npm package into `~/.cache/video-explainer/sculta/` on first use. The models are this
  project's own work and need no credit line. Its MCP server
  (`npx -y -p sculta-3d sculta-mcp`) is an alternative for building a model interactively;
  the scripts it produces go through the same `explainer-art model`.

### Animating a 3D model

A turntable shows an object. A **clip** shows it doing something, and that is where a 3D model
earns its place: in Lecture 1 of Econ Org the chassis travels down the line past three
standing workers and picks up its wheels, its engine and its body, while the voice says
exactly that. The workflow, in order:

1. **Take the motion from the narration.** Mark the phrase where the motion starts, the
   phrase where each stage lands, and the phrase where it ends. If no sentence describes a
   motion, the model is a turntable or a still, not a clip.
2. **Write the script around `time`.** The renderer evaluates the whole script once per
   frame with `time` running from 0 to 1 (and `spin` from 0 to 360). Whatever moves is an
   expression of `time`:

   ```
   x = -2.6 + 5.2 * time                                        # the chassis travels
   def mounted(at) = clamp((time - (at - 0.07)) / 0.14, 0, 1)   # 0 waiting, 1 on the chassis
   k = mounted(0.5)                                             # the engine joins half-way
   engine = box(0.36, 0.34, 0.26, z0=0) | mat("engine", color=(0.98, 0.55, 0.25))
     | move((1 - k) * 0.0 + k * (x + 0.38), (1 - k) * -1.15, 0.08 + k * 0.28)
   ```

   | Motion | Idiom |
   |---|---|
   | travel | a coordinate linear in `time`: `move(-2.6 + 5.2 * time, 0, 0)` |
   | a part that joins at a moment | blend its waiting place and its mounted place with a clamped ramp, as above |
   | turning | `rot(0, 0, 360 * turns * time)`, with whole `turns` if the clip loops |
   | growing, filling, opening | a dimension or an angle that is a function of `time` |
   | two stages | two ramps: `a = clamp(time / 0.5, 0, 1)` and `b = clamp((time - 0.5) / 0.5, 0, 1)` |

   Every part exists for the whole clip, so a part cannot appear from nothing: park it where
   it reads as waiting (on a bench beside the line) and bring it in. The language has no
   `if`, no nested comprehension and no list of lists: use `clamp`, `min`, `max`, write the
   four wheels out, and join a figure's body and head with `add()`.
3. **Render, and read the sheet.** `explainer-art model models/<name>.sculta --into .` writes
   120 frames and `build/models/<name>/sheet.png`, eight of them from first to last. Check
   that every stage is visible, nothing jumps, and the model is centred and large. A syntax
   error names the script line; a solid that fails Sculta's watertight check names the part
   and the frame it failed on. The camera is held fixed for the whole clip by a plate sized
   to the farthest reach of any frame, so keep the action near the Z axis.
4. **Play it on its words.**

   ```python
   line = model("assembly-line", width=11.0, loop=False)       # waits on its first frame
   b.step(st.place("full", line) + [FadeIn(line)], t=1.0, cue="First small parts")
   b.step([Run(line, 0.0, 0.36)], t=2.4, cue="carried along a line")
   b.step([Run(line, 0.36, 0.64)], t=1.8, cue="each doing one small task")
   b.step([Run(line, 0.64, 1.0)], t=2.2, cue="as it went by")
   ```

   `Run(model, start, end)` plays that stretch of the clip over the step, at constant speed.
   A step is at most 3 seconds, so a long motion is cut into stretches on successive
   phrases; between them the model holds, which is right: the voice is describing what just
   happened. `Run(m, 1.0, 0.0)` plays backwards.
5. **A motion that repeats** (meshing gears, a conveyor that never stops) is written so that
   `time = 1` shows what `time = 0` shows, and is left on `model(name, period=6)`: it loops
   while it is on screen and counts as alive.
6. **Then the usual gates.** A `Run` is a change of picture like any other step, so the walk,
   the storyboard and `stillcheck` treat it as one. For a 1080p60 master render the clip with
   `--frames 240`, or the motion steps where the draft was smooth.

## Instructions

### Step 0: Ask the user — one round, always, before writing anything

**Never start planning without asking**, even when `$ARGUMENTS` names the topic precisely.
A 12-minute video is hours of render and TTS; the wrong cut is all of it wasted. Use one
`AskUserQuestion` round (never a second), pre-filling the recommended option from
`$ARGUMENTS` and from what the project already holds, so the user can accept in one click.

Ask exactly these four:

1. **Purpose** — what is this video for?
   - *Review* — the student has seen the lecture and the lista; compress, go fast, lead with
     the result, spend the time on the step that is actually hard. Assumes notation.
   - *First exposure* — builds from zero, motivates the question before naming the model,
     introduces every symbol when it first earns its place.
   - *One stuck point* — surgical. A single confusion (why $\sigma$ flips the sign, why the
     steady state sits left of the Golden Rule) and nothing else.
   - *Lista walkthrough* — the actual exercise items, in order, animated.
2. **Length** — runtime target. Say what each buys:
   - *3–5 min*, one visual object, one mechanism. The highest-value format for review.
   - *8–12 min*, three to five beats, one model start to finish. **Recommended default.**
   - *15–25 min*, full 3blue1brown scale: motivation, construction, a wrong first attempt,
     the fix, the consequence. Expensive — be sure the topic carries it.
   - *Full lecture, 40–50 min* — the whole class as one file. This is what most videos so far
     have been (6.5–9.5 thousand words each), so it gets its own rules: it is built as **acts of
     8–12 minutes**, each with its own question in its first 30 seconds and a one-sentence
     recap at its end, and the thesis must be visible by minute 10 (Sanderson's "5–10 minute
     view"). If an act cannot state its own question, merge it into its neighbour.
   - *A series of shorts* — several 3-minute videos, one mechanism each, sharing a palette.
3. **Math demonstrations** — does the video derive anything on screen, and how far? Ask it
   as its own question; never infer it from the purpose. A review video can want every step,
   and a first-exposure video can want none.
   - *None* — results only. Each equation arrives finished, is named, and is used; no
     intermediate line ever appears. Right when the derivation is the lecture's job and this
     video exists to make the result mean something.
   - *Intuition first* — the picture carries the argument; at most one equation on screen at
     a time, and every symbol named out loud when it appears.
   - *Balanced* — the derivation is shown and narrated step by step, but algebra that does
     not change the picture is skipped with "which rearranges to". **Recommended default.**
   - *Textbook derivation* — **every line written out on screen**, the way a book sets a
     result it expects you to follow with a pencil: first line stated, each manipulation
     appearing under the last, nothing skipped, no "which rearranges to". Nothing is off
     limits to this — an algebraic slog is a legitimate video if the student has to be able
     to reproduce it. Right for a lista walkthrough, a first-order condition the exam will
     ask for, or any result whose *steps* are the point rather than its picture.

   The answer binds every beat. Under *None*, a beat that needs an intermediate line is the
   wrong beat — cut it, or hand the derivation to `/companion`. Under *Textbook derivation*,
   budget **one step per line** and read *Derivations are written out, line by line* in
   Step 5 before planning the beats: a twelve-line derivation is a beat and a half on its
   own, and the 3–5 minute length will not hold one.
4. **Examples** — what anchors the abstraction? (multi-select)
   - *A calibrated numerical case* — real numbers through the model, arithmetic on screen.
   - *A real-data example* — a series from the course's context (IPCA, Selic, B3 data…). Needs
     `/lab-data`; say so.
   - *The course's own exercise* — the book item or lista question, by number and page.
   - *No example* — pure mechanism. Defensible for a "one stuck point" video; rarely else.

Everything else is settled by rule, not by asking:

- **Narration language: English**, per the global rule in `~/.claude/CLAUDE.md`, even though
  the course runs in pt-BR. `--lang pt-BR` overrides for one run. On-screen labels match the
  narration language. If the output is not English, accents are mandatory — unaccented
  Portuguese breaks TTS at the level of meaning.
- **Voice**: from `SPEECHIFY_API_KEY` in `.env`. `--no-voice` renders silent with subtitles
  and leaves each beat's gap intact so the user can record over it.
- **Companion page**: never built by this command; offered in one line at Step 8.
- If an answer implies an uneven split (four beats across a 3-minute budget), **state the
  allocation and proceed** — do not open a second round.

### Step 1: Read the project before planning

Never plan a video about a topic you have not read in this session.

1. `CLAUDE.md` — scope, notation, the code language, and the scope guard ("do not
   extrapolate").
2. The topic's `rules/*.md` file — formulas, the signed comparative statics, and the
   pitfalls list ("Armadilhas frequentes", "Common pitfalls"). That list is the richest source
   of beats there is: every trap is a moment where a competent viewer goes wrong, which is
   exactly what a video beat should dramatise.
3. `Map/` (books index, study guide) — the main book's section and **printed page** for every
   claim, with the PDF offset the project records. Never carry one course's offsets into another.
4. The topics index and any reading map for the lecture — prerequisites and what the topic
   connects to, so the video can say what it assumes and what it sets up.
5. The lecture's own material in `Aula/` (including any `Aula/advanced/` companion deck) and the
   lista in `Listas/`. Slide PDFs converted by markitdown scramble two-column algebra — **read
   the PDF for any derivation you will animate.**
6. Existing figure code (`Resolucao/**/*_figuras.py`, notebooks, deck check scripts) — **reuse
   its geometry, calibration and axis ranges**; do not re-derive a curve that was already verified.
7. `NotebookLM/video/*.md`, if present — the house beat discipline, already written down. Inherit it:
   > one visual object per video · every beat adds one element and nothing else · a stated
   > thesis the whole video serves · an explicit scope line naming what belongs to other
   > videos · a **closing image the student should be able to redraw from memory**

### Step 2: Plan, and show the plan before building

Write `Videos/<slug>/plan.md` and **show it to the user before rendering anything**. Text is
cheap to change; a rendered and narrated beat is not.

The plan contains:

- **Thesis** — one sentence the entire video serves. Not a topic label. "Signing the
  derivative is the whole answer, and $\sigma$ is the arbiter" is a thesis; "consumption and
  interest rates" is a label.
- **The cold open, with its clock** — what is on screen in the first 30 seconds and why the
  viewer should care, against Sanderson's **Motivation** criterion. Open on a concrete question
  or a picture that does not yet make sense — **never** on a definition or an outline ("never
  start with definitions"). Write the hook out and check it against the 30-second deadline.
- **Beat sheet** — a table: beat id, the narration's job, the seconds budgeted, the book page
  it is anchored to, and **the pictures**: for each 20 to 40 seconds of the beat, what is
  drawn (which actors, which chart, which photograph), what is on screen at second 0, and
  what moves. A beat whose picture column reads "title + table" or "equation" is not planned
  yet. Budget from the length answer at the voice's measured rate (**about 170 words per
  minute for `george`**, re-measured), plus each pause.
- **Assets** — the photographs the video needs (the place, the person, the object), each
  with the Commons file it will come from, checked with `explainer-art search` while
  planning. A photograph that does not exist is found out here, not at render time. And the
  **3D models**: the two or three objects worth seeing in the round, each named with the
  beat that shows it.
- **The wrong first attempt**, where the topic has one. Showing a plausible approach failing,
  then fixing it, is the channel's most characteristic move and the hardest to fake. For a
  Solow video: assume the saving rate maximises consumption, discover it does not. For money:
  treat $MV=PY$ as a theory, discover it is an identity.
- **Scope line** — what is deliberately left out and where it belongs instead.
- **Closing image** — the single frame to hold at the end, and the sentence saying why *this*
  frame is the one worth remembering months later (the **Memorable** criterion).
- **The novelty line** — one sentence on what this video gives that reading the slides does not.
  If you cannot write it, the video should not be made; say so instead of making it.

Beat-count discipline, from the length answer:

| Runtime | Beats | Seconds per beat |
|---|---|---|
| 3–5 min | 3–4 | 45–90 |
| 8–12 min | 4–6 | 90–150 |
| 15–25 min | 6–9 | 120–180 |
| 40–50 min | 20–30, in acts of 4–6 | 80–150 |

A derivation beat is the one exception to the sub-point cap: its lines are one argument, not
a list, so twelve of them are still one beat — budget it in lines and split only when the
runtime says so. Everywhere else, if a beat needs more than three sub-points, it is two
beats. Amplitude expels depth — the
same failure `rules/10_notebooklm_prompts.md` documents for audio prompts.

### Step 3: Write the narration script

Write `Videos/<slug>/script.md`: one block per beat, with the beat id as its heading.

- **Spoken math, never read-aloud symbols.** "m over p equals the square root of F Y over
  two i" — never "M, slash, P, equals, backslash sqrt". The rules in `/speechify` Step 3
  apply in full; this command is that command's spoken register applied to animation.
- **The voice says what the screen is doing.** At every beat, narration and image refer to the
  same object at the same instant. If the narration is ahead of the drawing, the beat is wrong.
- **Silence is a tool, now a real one.** After a result lands, write `[pause]` (1.2 s) or
  `[pause 2]`; the client splices true silence into the audio there, and the picture holds on
  the result while it plays. Use it after results, not between every paragraph: aula-01 of
  Finanças II carried 106 pauses.
- **Write a cue for every step.** Each thing that appears on screen is named by a phrase the
  voice says at that moment — "draw a concave utility function", "now the chord". The scene
  passes that phrase as `cue=`, so the step starts on the word. A step no sentence names is
  either decoration (delete it) or a sentence missing from the script.
- **Write sentences the screen can draw.** "The bank lends to the firm, and the firm pays
  interest back" is two arrows. "Financial intermediation matters" is nothing. When a
  paragraph names no thing and no action for six seconds, the picture will freeze there:
  rewrite it around who does what, or cut it.
- **Write for the ear.** Sentences under about 25 words; no parenthetical asides (TTS reads
  them at the same pitch, so they lose their brackets); spell out abbreviations ("for example",
  not "e.g."); say "minus" and "over", never a symbol.
- **Signpost the structure.** Each act opens on its question and closes on a one-sentence
  answer; the last beat restates the thesis over the closing image.
- **Numbers are spoken only when they carry a conclusion.** "Two percent target, three percent
  growth, so money grows at three and a half" earns its place; a five-step conversion read
  aloud does not.
- **Every number traces to a source** — `rules/`, the lista, or a `/lab-data` series. Never
  round or improve a figure while re-voicing it. Every **computed** number (a threshold, a
  present value, a rent) is asserted in `check_numbers.py`, run before synthesis.
- Keep each beat's text inside its budget, and check it with the shipped tool rather than a
  copy written for this video (five videos each carried their own `build_beats.py`):

  ```bash
  speechify-tts --from-script "Videos/<slug>/script.md"   # writes beats.json, prints the budget
  ```

  Headings are `## BeatId — 90 s`. It flags any beat over 112 % or under 80 % of its budget,
  keeps every measured field of a beat whose text did not change, and never calls the API.

### Step 4: Synthesise the narration and measure it

The narration's **measured** duration drives the animation, not the other way round. Never
guess a duration.

```bash
speechify-tts --check                                      # key + ffprobe reachable
speechify-tts --list-voices                                # pick the narration voice
speechify-tts --script "Videos/<slug>/beats.json"
```

`beats.json` is the contract between narration and animation. One entry per beat:

```json
{
  "voice": "<voice id actually used>",
  "total_seconds": 0.0,
  "beats": [
    {"id": "BeatOne", "text": "...", "audio": "audio/BeatOne.mp3", "seconds": 0.0}
  ]
}
```

Rules:

- `seconds` is measured with `ffprobe`, never taken from the API's estimate.
- `--no-voice`: still write `beats.json` (`--from-script` estimates `seconds` at 170 wpm plus
  pauses), and keep `"voice": null` so the compile step knows to skip the audio track.
- Each beat comes back with `words`, its word timings, which the scenes' cues read. Pauses
  are real silence inside the clip, so a beat's `seconds` already includes them; never add
  pause time to `seconds` by hand.
- The key is read from `.env` by the client. **Never inline the key into a scene file, a
  notebook, a command line that gets logged, or `provenance.md`.**
- TTS is billable. Do not re-synthesise a beat whose text has not changed — the client skips
  a beat when the cached audio matches the text hash. The hash covers the pause markers too,
  so settle the pauses before synthesising.

#### Why a manifest instead of the manim-voiceover plugin

`manim-voiceover` (v0.3.7, a Manim Community project) does exist and **would** accept Speechify
as a custom service: you subclass `SpeechService`, implement

```python
def generate_from_text(self, text: str, cache_dir: str = None, path: str = None) -> dict:
```

returning at least `original_audio` (the file path) and `input_text`, optionally
`word_boundaries` — which Speechify's word-level speech marks map onto directly. A scene then
calls `self.set_speech_service(...)` and wraps animations in
`with self.voiceover(text=...) as tracker:`, timing them with `tracker.duration`.

This pipeline deliberately does **not** use it, for two reasons:

1. **Synthesis inside the render loop means re-rendering can re-bill TTS.** Separating them
   makes the audio a cached artefact with a text hash: you can re-render a beat twenty times
   while tuning the animation and pay for the narration once.
2. The manifest approach is **verified end to end on this machine**; the plugin path is not.

If you do adopt the plugin later, keep `beats.json` as the source of truth for the script so
the subtitles and the compile step keep working unchanged. Its interface is recorded above so
the decision can be revisited without re-researching it.

### Step 5: Write the Manim scenes

`Videos/<slug>/scenes.py`: one `Scene` subclass per beat, named exactly as the beat id, with
`run_time` taken from `beats.json`.

**Use the kit.** The `video_explainer` package (installed by `/manim-kit`, never vendored) exists so
that four measured failures cannot recur. Import it rather than hand-rolling plumbing:

```python
"""Scenes for <slug>. One Scene per beat; durations come from beats.json."""
from manim import *
from video_explainer import LABEL, Beat, Stage, actor, flow, icon, stream, title

class BeatOne(Scene):
    """Narration: "A firm needs money today. Savers have it. A bank stands between them:
    savers hand it deposits, and the bank lends to the firm. ..."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOne")
        firm = actor("building-factory-2", "the firm", 2.6, BLUE)
        bank = actor("building-bank", "a bank", 2.6, TEAL)
        savers = actor("users", "savers", 2.6)
        row = VGroup(savers, bank, firm).arrange(RIGHT, buff=2.2)
        deposits, loan = flow(savers, bank, "deposits"), flow(bank, firm, "a loan", YELLOW)
        scene_ = st.place("full", VGroup(row, deposits, loan))      # positioned once, whole
        coins = stream(loan, token=icon("coin", 0.5, YELLOW))       # after placing: final spot

        b.step(scene_ + [Create(firm.pic), FadeIn(firm.cap)], t=1.0)             # second 0
        b.step([Create(savers.pic), FadeIn(savers.cap)], t=0.9, cue="Savers have it")
        b.step([Create(bank.pic), FadeIn(bank.cap)], t=0.9, cue="A bank stands")
        b.step([GrowArrow(deposits.arrow), FadeIn(deposits.cap)], t=0.8, cue="hand it deposits")
        b.step([GrowArrow(loan.arrow), FadeIn(loan.cap)], t=0.8, cue="lends to the firm")
        b.step(st.add_to("full", coins), t=0.5)            # the loan is now seen flowing
        b.step(st.show("title", title("Finance moves money across time")), t=0.6,
               cue="what finance is")                      # words: allowed, never counted
        b.run()                                            # ends exactly on the narration
```

A complete beat written this way (38 steps, five pictures, a photograph, two streams) is
`BeatOpen` in `Videos/aula-01-does-organization-matter/scenes.py` of the Econ Org project.

### The pacing rule — fast gestures, and a picture that keeps changing

**Animations run at their own natural speed, and there are enough of them that the picture
is never left frozen.** Two failures bracket this rule, and both were shipped:

- *Crawling.* The first cut of the Aula 7 video spread each beat across seven or eight
  animations and averaged **15.2 seconds per animation**. Every movement crawled.
- *Frozen.* The fix made the gestures quick and spent the rest of the narration on a held
  still frame: three videos frozen for **94 to 96 per cent** of their length.

So:

- `t` (the motion) stays between **0.5 and 2.0 seconds**. The kit raises `ValueError` above 3.
  A long beat gets MORE steps, never slower ones.
- **No hold longer than 6 seconds**, or 12 while a `stream` or a `drift` is running. `Beat`
  raises on a longer one and prints the words spoken during it. That is not an obstacle to
  route around: those words are what the screen should be showing.
- **Budget one step every 3 to 4 seconds**: 25 to 40 in a two-minute beat. Most are one line:
  a part of the drawing appearing, an arrow growing, a bar rising, a highlight on the thing
  just named (`Indicate`, `Circumscribe`, `FadeToColor`).
- **Two animations of one drawing in a step play in turn**, in this order: appear, move,
  recolour, pulse, leave. `[Create(icon), FadeToColor(icon, FOCUS)]` draws the icon and then
  lights it; `[FadeToColor(a, FOCUS), Indicate(a)]` lights it and then pulses it. The kit
  does the ordering, inside the step's `t`, because Manim alone would start both from the
  same state and keep only the last. A token still fades in *while* it travels
  (`FadeIn(dot)` with `MoveAlongPath(dot, path)`), and a model while its clip runs.
- **Steps start on their words.** Pass `cue="..."` for every step the narration names;
  `hold` weights only share the time *between* cues. The kit raises if a cue is not in the
  narration or is out of order, or if a step is given less time than its motion needs.
- **Reveal progressively**: axes, then curve, then label, then the point, then the region.
  Place the whole drawing once with `st.place`, then reveal its parts, each on its cue.
- **A caption swap is not a step.** `Stage` marks title and note changes as words, and
  `Beat` does not count them towards the 6 seconds.

### The layout rule — nothing is drawn over anything

Free-floating labels placed with `next_to` collide, and the result is unreadable. A frame from
the first cut had *"lend, and deposits rise"* written straight across *"excess reserves,
earning nothing"*.

- **All text goes through `Stage`.** Slots are `title`, `full`, `main`, `left`, `right`,
  `aside`, `note`, and each holds **one occupant**: `st.show("note", x)` removes what was
  there. `full` is the whole frame under the title and is where a drawing normally goes;
  `main` leaves room for a caption in `note`.
- **Set every label with `text()`**, never a bare `Text()`: Pango eats word spaces at small
  sizes ("hours per car" was rendered as "hoursper car" in three videos), and `text()` lays
  the label out large and scales it down.
- A second idea in the same region **replaces** the first. It does not join it.
- Labels bound to a chart are fine, because they belong to that mobject group — but two such
  labels must never share space either.

### Tables have cells, and are rare

Three labels stacked inside one rectangle is not a table; it is three labels and a box, and it
reads as a mistake. Use `table()` or `balance_sheet()` from the kit: real rules, one cell per
value, one row per line item. A balance sheet with reserves, bonds and loans has **three rows**
on the asset side, each in its own cell.

And ask first whether it should be a table at all. Two numbers compared are `bars()`. A game
is a `PayoffMatrix`. "Ford: one model, dedicated machines, narrow jobs" is three drawings in
a row under the word Ford, not three cells of text. A table earns its place only when the
viewer must read ACROSS it: several numbers in rows and columns that the voice walks through.

### Derivations are written out, line by line

Only under the *Textbook derivation* answer from Step 0 — the other three settings forbid
this. Here the algebra is the argument, and the beat is the page of a book being written
**next to the picture it is about**: a derivation alone on a black screen is the failure the
picture rule exists to end.

- **One line per step, and a second step on the picture.** A line appears on its cue; then,
  while the voice says what it means, the picture answers it. A page of a dozen lines is
  therefore twenty-five to thirty steps, which is what a two-minute beat needs anyway.
- **Build the whole stack first, then reveal it line by line.** `Beat` collects every step
  before it plays any, so an animation is built against the object as it stands at the END of
  the declarations. Growing a `VGroup` step by step and handing it to `FadeIn` showed every
  line at the first step (14 beats of Econ Org aula-01). Instead: build all lines up front in
  one `VGroup`, hand it to `st.place(...)` with the picture, and reveal line *k* at step *k*
  (`Write(lines[k])`); recolour with `FadeToColor`, not by mutating colours between
  declarations. The same holds for any object an earlier step animates: never mutate it
  between `.step()` calls.
- **The live line is `focus`; every line above it goes `muted`.** The viewer must know, at a
  glance, which line the voice is on. Recolour the previous line in the step that introduces
  the next one.
- **Animate the manipulation, never the retype.** A term crossing the inequality sign is the
  line morphing into its successor; it is the one moment where the animation outperforms the
  book. Write each line as a `MathTex` with its terms as separate arguments, put the successor
  at the same place, and morph with `TransformMatchingTex`, built when the step plays:

  ```python
  ineq2.move_to(ineq1)
  b.step([Later(lambda: [TransformMatchingTex(ineq1, ineq2)])], t=1.4, cue="Move the costs")
  ```

  (`from video_explainer.manim_kit import Later`.) Use a fresh line for a genuinely new
  statement: substituting a second equation, imposing a condition.
- **The derivation shares the frame with its picture.** Curves on the left, algebra on the
  right; when a line lands, the picture answers: the crossing point flashes, the threshold
  drops to the axis, the region where the inequality holds fills in.
- **Number the lines you refer back to** — `(1)`, `(2)`, in `muted` at the right margin,
  exactly as a book does — and say the number out loud when you use it later.
- **Say what was done, not what is written.** "Divide both sides by $P$" while the division
  happens; never read the resulting line aloud symbol by symbol. The screen already has it.
- **Collapse before moving on.** When the derivation ends, clear the stack and re-show the
  result alone. Carrying fourteen `muted` lines into the next beat buries it.
- **At most one derivation of this depth per video** unless the answer to *Purpose* was
  *lista walkthrough*. Two back to back is a lecture recording with better fonts.

Other scene rules:

- **One new element per step.** If a step introduces axes, a curve, a label and a shift, it is
  four steps wearing one coat.
- **Animate the transformation, not the replacement.** `Transform` an equation into its
  rearrangement so the viewer sees which term moved; do not `FadeOut`/`FadeIn` between two
  states. Watching the term move is the explanation.
- **`MathTex` needs LaTeX** and therefore costs render time; `Text` does not. Use `MathTex`
  for mathematics and `Text` for prose labels.
- **Manim is not the only way to make a picture, and for dense data it is the wrong way.**
  Manim is excellent at *construction* — a curve being built, a term moving to the other side of
  an equation. It is poor at a scatter of a hundred and fifty points or a twenty-six-year time
  series. Use `mpl_figure()` from the kit for those: it draws with matplotlib on a transparent
  ground, caches the PNG under `figures/`, and returns an `ImageMobject` you place in a Stage
  slot like anything else. `svg_asset()` and `image_asset()` bring in vector art and stills.
- **Colour carries meaning, consistently, for the whole video.** Pick one role per colour and
  write the mapping into `plan.md` — e.g. `BLUE` the function, `YELLOW` the object of
  attention, `RED` the thing that breaks, `GREY` what is background. A colour that means two
  things means nothing. Use Manim's named constants, not raw hex, so the palette stays coherent.
- **Notation follows the course's main book.** Where the lecture slides diverge from the book,
  say which you are using in the first beat, exactly as a solution would.
- **Scope guard.** The forbidden list comes from the project's `CLAUDE.md` and its
  course-programme rule file. Read it there; never carry another course's list over.
- **Text is legible on a phone.** Nothing a viewer must read below `LABEL` (26); body text
  at `BODY` (32); the number that matters at `NUMBER` (72). Prose labels in `WHITE`, `GREY_A`
  or the colour of the thing they name, never mid-grey on black; axes carry their labels and
  units. The only smaller text is a photograph's credit.
- **`.animate` and fade-outs see the scene as it is when the step plays.** `Beat` collects
  every step before playing any; the kit rebuilds each `.animate` target at play time and
  fades out of a slot only what is on screen then. Anything else you construct from an
  object's current state (a `Transform` to a copy, a `TransformMatchingTex`) goes in a
  `Later(lambda: [...])` if an earlier step changes that object.
- A beat is several pictures; give each its own block of the scene with a one-line comment
  naming it. A two-minute beat runs 90 to 140 lines. That is the price of a picture that
  keeps up with the voice, and most of the lines are single steps.

### Step 5b: Visual assets that did not come from Manim

A video made only of Manim primitives looks like a video made only of Manim primitives. Widen
the palette — within one hard constraint.

**What you may bring in**

- **Line drawings**, via `icon()` and `actor()`: 5,303 outline pictograms bundled with the
  kit (Tabler Icons, MIT), drawn as strokes so `Create()` draws them by hand.
  `explainer-art icons bank` lists the names matching a word.
- **3D models built with Sculta**, via `explainer-art model` and `model()`: see *3D models,
  with Sculta* above.
- **Photographs and scans from Wikimedia Commons**, via `explainer-art get` and `photo()`:

  ```bash
  explainer-art search "Ford assembly line 1913"            # titles, licences, sizes
  explainer-art get "File:Ford assembly line - 1913.jpg" --into "Videos/<slug>" --name ford-line
  ```
  ```python
  line = drift(photo("ford-line", width=6.2))               # credit line drawn under it
  ```
- **matplotlib figures**, via `mpl_figure()`. The right tool for scatters, long time series,
  histograms, heatmaps, anything with many marks. The kit styles axes for a dark canvas and
  caches the PNG, so re-rendering a beat does not redraw the chart.
- **Original vector art** you draw as SVG, via `svg_asset()`.
- **Other public-domain and openly licensed material**: the Internet Archive's public-domain
  collections, NASA, and the statistical agencies and central banks whose charts and
  photographs are public records (FRED, BLS, IBGE, BCB). Save it under `assets/`, add its
  entry to `assets/credits.json` by hand in the same shape, and `photo()` will show it.

**What you may not**

Do not download video or stills from YouTube, TikTok, or any other platform to cut into the
piece. That material is somebody's copyrighted work, taking it breaks those platforms' terms,
and "it is for a course" does not change either fact. The same goes for stock imagery behind a
licence the project does not hold, and for frames lifted from a film or a broadcast.

If a specific clip genuinely is the only way to make a point — a famous press conference, a
particular news segment — the honest options are to **link** to it beside the video, to
**describe** it, or to **reconstruct** the relevant object yourself: a chart of what was said,
a schematic of what happened, a quotation on screen with its source.

**Provenance is part of the deliverable.** Every asset that did not originate in this project
is in `assets/credits.json` with its author, licence, source page and the date it was
retrieved, and `provenance.md` lists them — the same discipline the data series already
follow. `photo()` refuses an image with no record, deliberately, and prints the credit on
screen: a CC BY photograph whose attribution is only in a file nobody opens is not attributed.

### Step 5c: Walk every beat, and LOOK at it, before spending a render

```bash
layoutcheck "Videos/<slug>" --min-text 20 --min-math 28        # every scene, 2-20 s a beat
layoutcheck "Videos/<slug>" --scene BeatOne --min-text 20 --min-math 28   # one beat
```

It runs each scene with Manim's own fast-forward and fails a beat when:

- text is drawn over other text or over a brace (a covered glyph is a **wrong caption**:
  beat 1 of aula-07 once read `.5 points` because a brace sat on the `1`);
- the picture does not change for more than 6 s (12 s with a stream running);
- the beat opens on an empty screen, or the picture area is empty for more than 3 s;
- the drawing uses less than 40 per cent of the picture area at the median;
- with `--min-text 20 --min-math 28`: a label or a formula is DRAWN smaller than that after
  the picture was fitted to the frame. `Stage.place` shrinks a group that is too wide or too
  tall, text included, and a dozen beats that passed every other gate had formulas nobody
  could read. Always pass both flags. The fix is the layout (a wide formula under its
  drawing, a line broken in two, the picture split in two), never a bigger font size, which
  only makes the group shrink further.

For every timing failure it quotes the narration spoken meanwhile:

```
BeatOpen: opens on an empty screen for 40.6s while the voice says: "Fremont, California. A
car plant on the east side ... the very people GM had laid off."
```

Those words are the work order: draw the plant, the people, the lay-off.

**Then open `build/storyboard/<Beat>.png`.** It is the picture after every step, stamped
with the step number, the time and the share of the frame in use. A beat can pass every
number and still be wrong in ways only an eye catches: a drawing crowded into one corner, a
label too small, a colour that reverted, an arrow through a caption, a picture that does not
match what the voice is saying at that second. Read every storyboard before rendering;
the walk is cheap precisely so that this happens once per edit, not once per video.

**A checker that flags everything is broken, not thorough.** The first version of this probe
imitated Manim's staging instead of using it, re-added every faded-out mobject, and reported
a collision in all twenty beats. What exposed it was pulling the flagged frame out of the
rendered video with `ffmpeg -ss <t> -frames:v 1` and looking: the frame was clean. Before
reporting collisions to the user, check one flagged frame against the actual video. Before
trusting a clean result, break something on purpose and confirm the checker says so.

### Step 6: Render the beats

```bash
cd "Videos/<slug>"
for S in BeatOne BeatTwo ...; do python -m manim render -ql --media_dir "media" scenes.py $S; done
```

- **Render at `-ql` (854×480, 15 fps) first — always, for every beat.** This is not a
  throwaway: the 480p pass gets compiled into a complete, watchable video, because the only
  reliable way to judge twenty minutes of pacing and composition is to watch twenty minutes of
  it. Stills lie. A two-minute beat with streams running renders in 20 to 40 seconds at `-ql`
  (measured 2026-12-21), so re-rendering after an edit is not a cost worth avoiding.
- **Motion at 15 fps is coarse.** Streams and push-ins that look smooth at `-qm` (30 fps)
  step visibly at `-ql`. Judge composition and timing on the draft, smoothness at `-qm`.
- **Then stop and ask** before rendering at `-qh`. See Step 7b.
- `-qm` is 1280×720/30 for a quick look; `-qk` is 4K/60, worth it only when the source material
  genuinely resolves beyond 1080p.
- Higher fps also means finer timing granularity, which shrinks the per-beat rounding the
  compile step has to absorb.
- Renders land in `media/videos/scenes/<resolution>/<SceneName>.mp4`.
- **MiKTeX will try to install a missing package on first use, which hangs an unattended
  render.** If a `MathTex` beat stalls, run that beat once interactively to let MiKTeX fetch
  the package, or set MiKTeX to install missing packages automatically, then re-run.
- A beat whose render fails is a blocker — never compile a partial video and report success.
- **Re-render an edited beat with `--disable_caching`.** Manim's partial-movie cache can reuse
  stale segments: a re-rendered BeatBanksVsMarkets (Finanças II, aula-01) came out 0.1 s short
  and the compile failed at 32 ms drift; the uncached render was exact.
- **One beat per process, one after the other, and able to carry on.** Eight render processes
  at once, then two, were stopped by the machine's memory guard three times in one night
  (2026-12-21, 16 GB machine); one short process per beat finished. A render that was made
  after the code it came from is not made again. The repo's `tools/finalize.py` does the
  whole of Steps 5c to 7 this way for a video kept as `scenes_common.py` + `scenes_g*.py`:

  ```bash
  python "<Video explainer>/tools/finalize.py" Videos/<slug>                       # merge, models, walk, render, gates, compile, contact sheets
  python "<Video explainer>/tools/finalize.py" Videos/<slug> --missing-only        # carry on after a stop
  python "<Video explainer>/tools/finalize.py" Videos/<slug> --only BeatA,BeatB    # two beats were edited
  ```
- **After a re-render, look at what changed.** `tools/compare_renders.py old.mp4 new.mp4
  build/compile.log out.png` samples both files at two frames a second, lists per beat how
  long and how much they differ, and writes the most different moments side by side. Three
  videos that passed every gate were missing bars, ticks and whole pictograms; this is how
  it showed.

### Nothing may share pixels — not text, and not a chart with a table

Two collisions were shipped before this rule existed, and they had different causes.

**Text over text.** `Stage` fixed it: six named slots, one occupant each, and showing
something new in a slot removes what was there.

**A chart under a table.** `Stage` did *not* fix that one, because the two objects were in
different slots and every check passed. Two mechanisms, both now closed:

1. **`main` geometrically intersects `left`, `right` and `aside`.** Filling one of those now
   clears the others (`CONFLICTS` in the kit), and `show()` asserts that no two visible
   occupants' bounding boxes overlap — the scene raises at render time rather than producing
   the frame.
2. **`fit=False` used to skip positioning as well as scaling**, so a matplotlib figure was
   never moved into its slot at all: it stayed centred, and the table landed on top of it.
   `fit=False` now means "do not rescale"; the move into the slot always happens.

**To place a chart and a table together, use `side_by_side(chart, table)` and put the result
in `main`.** It scales each into its own column and guarantees a gutter. Never show a chart in
`main` and a table in `right`.

And route everything through the kit: a raw `self.play(...)` bypasses both `Beat`'s timing and
`Stage`'s collision guard, so a collision placed that way is invisible to every check.
`beatcheck Videos/<slug>` fails the build on raw plays for exactly this reason.

### Step 6b: Gate the pacing mechanically, before you compile

Judging pacing by eye is how a 20-beat video shipped at **15.2 seconds per animation**. Run
the gate instead:

```bash
beatcheck "Videos/<slug>"                              # static: steps, max t, cues, routing
beatcheck "Videos/<slug>" --rendered                   # also ffprobe every beat
stillcheck "Videos/<slug>"                             # the rendered frames: frozen, empty, fill
stillcheck "Videos/<slug>" --scene BeatOne --list 4    # one beat, with every still over 4 s
```

`beatcheck` fails the build when a beat has too few steps for its length, when any single
animation runs over 2 seconds, when a beat has fewer than one `cue=` per 30 seconds, when a
scene never touches a `Stage` slot, or when a render's length disagrees with its narration by
more than about half a second.

`stillcheck` is the gate that reads pixels. It samples each rendered beat four times a second,
looks only at the picture area (the title row and the caption row are words), and fails a
beat when the picture is unchanged for more than 6.5 s, frozen for more than 60 per cent of
the beat, empty for more than 3 s, without a first drawing by 2 s, or using less than 40 per
cent of the frame at the median. The walk predicts all of this from the scene; `stillcheck`
measures it on what was actually rendered, and it is what is reported to the user.

Exit code 2 means fix the scene, not the gate. In particular, do not answer a frozen stretch
with a pulse, a wiggle or a new caption: answer it with the drawing the narration is asking
for in that stretch.

**A tool a step names must exist and must run.** A plan that cites a gate like `beatcheck` before
anyone has written it is not a plan, it is a wish — and the first sign of it is a bare
`ls: cannot access 'tools/'`. Before citing a command anywhere: run it, see it exit 0, and fix
it if it does not. When the gate itself was first written it had two bugs — it read a stale
render directory and had the sign of the duration comparison backwards, so it failed all
twenty beats that were in fact correct. **Verify the verifier.**

These are console scripts from the installed package, so they run from any directory.

### Step 7: Compile into one video — the exact pipeline, measured

**Use the shipped script. Do not hand-roll this in shell.**

```bash
explainer-compile "Videos/<slug>" --name "<slug>"
explainer-compile "Videos/<slug>" --no-audio                # silent + subtitles
```

It exists because three failure modes were measured on this machine, and a shell one-liner
walks into all three:

1. **Manim quantises to whole frames, and rounds per `self.play()` call.** A beat can render
   *shorter* than its narration even when the fractions sum to 1.0 — measured: a beat whose
   narration is **16.656 s** rendered as **16.600 s**. Padding the audio to the video length
   would have cut 56 ms of speech off mid-word. So each beat's slot is **`max(video, audio)`**:
   the audio is padded with silence *and* the video's last frame is frozen, whichever is short.
2. **Concatenating AAC clips accumulates per-clip padding** — 10.1 ms over two clips, which
   becomes visible lip-flap on equations over twenty. Audio is concatenated as lossless PCM
   and encoded to AAC exactly **once**, at the mux.
3. **ffmpeg cannot open Git Bash's `$PWD`.** A POSIX `/tmp/claude/...` path handed to the
   native Windows ffmpeg fails with "No such file or directory". Concat entries resolve
   relative to the list file, so the script writes **relative** paths and the problem vanishes.

The script reports a per-beat table and the measured drift, and **exits non-zero if drift
exceeds one frame** (default tolerance 40 ms). Measured on the reference two-beat project:
27.467 s out, **10.7 ms drift**, video frozen on the one beat that needed it.

Never paper over drift with `-shortest` — it hides the problem by truncating whichever stream
is longer, which is exactly the speech you wrote.

The compile also writes `<slug>.srt`: cues of at most two 42-character lines and 6 seconds,
timed from each beat's measured words and placed on the **real slot starts** (a slot is
`max(video, audio)`, so summing narration lengths would drift). The old one-cue-per-beat file
put about 300 words on screen for two minutes; do not write subtitles by hand.

### Step 7b: Compile the draft, hand it over, and ask before going high

**The 480p compile is a deliverable, not a throwaway.** Run the full compile on the draft
renders and give the user the file:

```bash
explainer-compile "Videos/<slug>" --name "<slug>-480p"
```

**Measure it and look at it before handing it over.**

```bash
stillcheck "Videos/<slug>"                       # must print "all pass"
ffmpeg -v error -i "Videos/<slug>/<slug>-480p.mp4" -vf "fps=1/20,scale=427:-1,tile=4x3" \
       "Videos/<slug>/build/sheet_%02d.png"
```

Read every contact sheet. Fix before reporting: a tile that is mostly black, the same tile
three times in a row, a frame that is a table or a block of text, text too small or too dim
to read, axes without labels, anything drawn over anything, a picture that does not show what
its beat is about. Then spot-check three cues: extract the frame half a second after each cue
time (`cue_times`) and confirm the named object is on screen.

Report its duration, size and measured drift, **and the picture numbers from `stillcheck`**:
the share of the video that is frozen, the longest still, and the minutes of empty picture.
Say plainly what the file is: the whole video at 854x480 — correct in content and timing,
low in resolution. If nobody has watched it end to end, say that too.

**Then ask, and wait.** Never start the high-quality render on your own initiative:

> "Draft compiled: N min, <size>, <drift> ms drift. Render the 1080p60 master now?
> That is roughly <estimate> of render time for N minutes of animation."
> - **Yes, render 1080p60 now**
> - **Not yet - I want to watch the draft first**
> - **Fix something first** (name it; a re-render at 480p is cheap)

Why this is a rule and not a preference: a 1080p60 pass over ~40 minutes of animation runs
well over an hour, and every fault found by watching - a slow beat, a collision, a label that
reads wrong - invalidates all of it. Watching costs minutes; re-rendering costs hours. The
draft exists so that the expensive pass happens exactly once.

**On a yes**, re-render every beat at `-qh`, compile again under the final name, and re-run
the gate at the new quality:

```bash
beatcheck "Videos/<slug>" --rendered --quality 1080p60
explainer-compile "Videos/<slug>" --name "<slug>"
```

### Step 8: Offer a companion — do not build one

**An interactive companion is not part of this command's output.** Building one unasked
produces a thin page nobody requested, and the useful version needs decisions this command has
no business guessing: which variables become controls, their ranges and units, what is plotted
against what, which quantities are read out live.

So: **offer** it, in one line, and stop. If the user wants one, `/companion` builds it — it
asks in detail first, and it supports several controls rather than the single slider this
command used to emit.

### Step 9: Report

`provenance.md` records: the topic and thesis, every source cited with chapter/section/printed
page, the voice id used (never the key), Manim and ffmpeg versions, the render quality, the
per-beat and total durations, the measured drift, and the companion's URL.

Then report to the user:

| Beat | On screen | Narration (s) | Render (s) | Drift |
|---|---|---|---|---|
| BeatOne | axes + curve + label | 2.50 | 2.53 | +0.03 |
| … | | | | |
| **Total** | | **6.52** | **6.53** | **0.01** |

Plus: the final file path and its duration, resolution and size; the companion link; what was
deliberately left out and where it belongs; and anything that could not be verified.

## Important

- **Ask first, always.** Purpose, length, math demonstrations and examples change every beat. One
  round, before planning — and show `plan.md` before rendering.
- **Never compile a video whose beats did not all render.** Report the failure instead.
- **The narration is measured, never estimated.** Every duration in `beats.json` comes from
  `ffprobe` on real audio.
- **Never print or commit the API key.** It lives in the gitignored `.env`; the client reads
  it from the environment. `provenance.md` records the voice, not the credential.
- **One idea per beat, one meaning per colour, one thesis per video.** These three are what
  separate an explainer from an animated slide deck.
- **The screen shows the thing.** Every beat opens on a drawing at second 0; every named
  actor is drawn, every action moves, every comparison is bars, every place and person that
  existed is a photograph with its credit. A title, a caption and a table are not a picture.
- **Motion is fast and the picture keeps changing.** Each step under 3 seconds, a step every
  3 to 4 seconds, no hold over 6. The two measured failures were 15.2 seconds per animation
  and a picture frozen 96 per cent of the time; do not repeat either.
- **Walk, look, render, measure.** `layoutcheck` and its storyboards before a render;
  `stillcheck` on the render; contact sheets before handing over.
- **Steps start on their words.** Every step the narration names carries `cue=`; pauses are
  real silence in the audio, never extra frames bolted onto the beat.
- **Nothing is ever drawn over anything.** Every piece of text goes through a `Stage` slot,
  one occupant each.
- **Tables have cells.** One row per line item, real rules. Never labels stacked in a box.
- **Compile at 480p first, then ask.** The draft is a watchable deliverable, not a
  throwaway. Never spend an hour of 1080p render on a cut nobody has watched.
- **Every borrowed asset carries its licence.** See the assets rule below; if you cannot name
  the source and the licence, it does not go in the video.
- **Do not build a companion unasked.** Offer it; `/companion` builds it.
- **Scope guard holds inside animations too.** A pretty visualisation of an out-of-scope model
  is still out of scope.
- **Exercise statements on screen:** in a *lista walkthrough*, show the course's own lista item
  with its source line and every given the solution uses (numbers, conditions, the table it
  reads). For a textbook exercise, show the source line (book, chapter, number, printed page)
  and the givens, not a full page of the book's prose.
- **Every generated `.mp4` stays out of git — the final `<slug>.mp4` included.** It is
  rebuilt from versioned sources, so `.gitignore` must carry `Videos/*/media*/` (any
  `--media_dir` variant, e.g. `media_nocache/`), `Videos/*/audio/`, `Videos/*/build/`,
  `Videos/**/*.mp4` (recursive: every mp4 at any depth) and `Videos/*/*.log`; add any that
  are missing before the first render. After compiling, run
  `git check-ignore -v "Videos/<slug>/<slug>.mp4"` and fix the ignore if it prints nothing.
  Version `plan.md`, `script.md`, `beats.json`, `scenes.py`, `<slug>.srt`, `companion.html`
  and `provenance.md` (which records the mp4's checksum).
- **TTS and rendering both cost.** Re-synthesise only changed beats; draft at `-ql` and go to
  `-qh` once.

## Ecosystem

- `/speechify` → the same spoken-math discipline, for listening to a whole chapter. This
  command is that register applied to animation: `/speechify` is hours of audio, `/explainer`
  is minutes of audio married to a picture.
- `/notebooklm` → its `NotebookLM/video/*.md` prompts are the beat discipline this command
  inherits, and are the cheap way to get a video-shaped explanation without rendering one.
  Use `/notebooklm` to explore a cut, `/explainer` to produce it.
- `/manim-kit` → the reusable drawing layer this command's scenes import, and how to install
  it in another project so a new video costs a short scene file instead of a thousand lines.
- `/companion` → the interactive page, built only when asked, with several controls.
- `/lab-data` → any real data series a beat plots, with provenance; `/lab` for the simulation
  behind a calibrated example. Never fetch data inside a scene file.
- `/intake` → the front door that decides a topic deserves a video in the first place.
- Existing figure code in the project (`Resolucao/**/*_figuras.py`, notebooks) → verified geometry. Reuse it.
- `/setup-study` copies this command into new study projects.

## Sources

The quoted criteria and structural rules are Grant Sanderson's own published wording, not a
paraphrase of the channel's style:

- **The four criteria** (clarity · motivation · novelty · memorable) and the "5-10 minute view"
  remark — <https://www.3blue1brown.com/blog/some1>
- **"Concrete before abstract"**, **"never start with definitions"**, *"a definition is an
  ending point"*, *"the best pedagogical order of ideas is often very different from the correct
  logical order"*, *"every movement on the screen should be deliberate, with an identifiable
  purpose"*, and *"what picture or visual you could use to elucidate a topic"* —
  <https://www.3blue1brown.com/about>
- **The three pillars** (*"the role of visualization, narrative, and the interplay between
  concreteness and abstraction"*) — abstract of "Communicating math online", MIT Applied Math
  Colloquium, 2 December 2019, <https://math.mit.edu/amc/2020ay/sanderson.pdf>
- **Manim Community Edition** docs — <https://docs.manim.community/en/stable/>
- **manim-voiceover** `SpeechService` contract —
  <https://voiceover.manim.community/en/stable/services.html> and
  <https://voiceover.manim.community/en/stable/_modules/manim_voiceover/services/base.html>
- **Speechify API** — behaviour recorded in the "Verified toolchain" table above was established
  by probing `https://api.speechify.ai` live on 2026-09-12 with the project's own key, not from
  documentation alone.

Toolchain measurements in this file (Manim 0.21.0 frame quantisation, the AAC concat drift, the
`max(video, audio)` slot rule, the 10.7 ms end-to-end result) were measured on this machine on
2026-09-12 and are reproducible with `explainer-compile` from the `video_explainer` package.
