---
tags: [video, lecture-02, explainer, provenance]
date: 2026-12-21
slug: aula-02-nash-equilibrium
---

# Provenance — Lecture 2: Static games II, Nash equilibrium and mixed strategies

**Thesis.** A Nash equilibrium is where the best responses cross: every player is right about
what the others do, so nobody gains by moving alone. When no pure crossing exists, the crossing
is a mix, and each player's mix is set by the other player's payoffs.

## Sources, by beat

| Beat(s) | Claim or object | Source | Status |
|---|---|---|---|
| `BeatOpen`, `BeatWorkShirk` | Itaú, September 2025: remote employees dismissed after clock-in records did not match monitored computer activity; the union estimated about 1,000 dismissals | `Aula/Lecture02.pdf`, slide 53, which cites g1 (2025), *"Itaú demite funcionários após avaliar produtividade no home office"* | from the slide; **not re-checked against g1** |
| `BeatOpen` | Lecture 1 bridge: the cube with two peaks, GM unable to copy Toyota piece by piece | `Videos/aula-01-does-organization-matter/plan.md` (closing image) | project's own video |
| `BeatRecap` | normal form, strict dominance, PD payoffs (−2,−2), (−5,−1), (−1,−5), (−4,−4), Pareto, epistemic IESDS, pharmacy (4,4) in three rounds | `Aula/Lecture02.pdf`, slides 2–7; Tadelis (2013) Ch. 3–4 | slides read |
| `BeatBoS`, `BeatBestResponse` | Battle of the Sexes payoffs; best response, BR correspondence, never-a-best-response, rationalizability; proposition linking IESDS and best responses | slides 9–12; Tadelis §4.3, pp. 69–76 | slides read |
| `BeatNashDef`, `BeatNashIESDS`, `BeatTwoGames` | NE definition and its three readings; Props. 1–2 with proofs; weak-dominance caveat; road game; PD | slides 14–18; Tadelis Def. 5.1 and Prop. 5.1 | slides read; focal points from `Notas/L02/L02-02-nash-equilibrium.md` (taught layer) |
| `BeatSynergies` | Tadelis exercise 5.10 "Synergies", payoff $v_i=(a+e_j)e_i-e_i^2$ | Tadelis (2013), printed p. 97 (PDF p. 116) | **verified in the PDF**; solution is this video's own; $a=2$ is a constructed calibration, labelled on screen |
| `BeatCournot*`, `BeatCartel`, `BeatNFirms` | $P=100-Q$, $c=10$; $q^m=45$, $q^{cp}=90$; BR, NE 30, IESDS sequence; cartel 22.5 and deviation 33.75; $n$ firms | slides 20–27; Tadelis §5.2.3 | slides read. The 2×2 cartel/Cournot table (22.5 vs 30) is computed here, not the slide's matrix: the slide's (Deviate, Deviate) cell shows the Nash payoff 900 rather than the payoff at 33.75 each (`Notas/L02/L02-11-pitfalls.md`, 12c) |
| `BeatBertrand*`, `BeatCournotOrBertrand` | Bertrand model, best-response cases, (c,c) unique in two steps, the paradox and its assumptions, Cournot or Bertrand | slides 29–40; Tadelis §5.2.4 | slides read; calibrated to the Cournot market ($Q=100-p$, $c=10$, $p^m=55$) |
| `BeatMixed*`, `BeatAlexBR`, `BeatIndifference`, `BeatAllEquilibria`, `BeatExistence` | mixed strategies, expected payoffs, principle of indifference (iff, proof), BoS mixed $(\tfrac23,\tfrac13)$, interpretations, Nash (1950) | slides 42–51; Tadelis Ch. 6 | slides read |
| `BeatWorkShirk`, `BeatMonitorSolve`, `BeatPolicy` | mini case "work or shirk?", $w=10,g=2,v=20,h=1$; parts (a)–(e) | slides 54–55 | slides read; solution matches the study guide's recorded answer ($p^*=h/w=0.1$, $q^*=g/w=0.2$) |

## Exercises cited (number and printed page)

| Exercise | Page | Checked against the PDF |
|---|---|---|
| Tadelis 5.2, 5.3 | p. 95 (5.3(b) runs onto p. 96) | page header seen in the `.md`; PDF p. 114 = printed 95 confirmed |
| Tadelis 5.8 | pp. 96–97 | PDF p. 116 = printed 97 (end of 5.8) confirmed |
| Tadelis 5.10 | p. 97 | **confirmed** |
| Tadelis 6.1 | p. 123 | **confirmed** (PDF p. 142) |
| Tadelis 6.4 | pp. 123–124 | **confirmed** (PDF pp. 142–143) |
| Gibbons 1.3, 1.5 | p. 49 | **confirmed** (PDF p. 57) |
| Gibbons 1.7 | pp. 49–50 | **confirmed** |

Tadelis offset: printed + 19 = PDF page (registry offset 18, 0-based). Gibbons Ch. 1: printed + 8.

## Stylized numbers

Every computed number on screen or in the narration is asserted in `check_numbers.py`
(`python -I check_numbers.py` → "all assertions pass"). Constructed: the Synergies calibration
$a=2$; the Bertrand calibration (the slides keep $a,b,c$ general).

## Production: the first draft (superseded by the picture rebuild below)

| Item | Value |
|---|---|
| Voice / model | `george` / `simba-3.2` (Speechify), synthesised 2026-12-21 under the shared workspace lock |
| Characters billed | 50,271 (one run, 26 beats, nothing re-synthesised) |
| Narration | 3,269.4 s measured (54.5 min): 9,048 words + 42 `[pause]` silences of 1.2 s; **about 169 wpm**, not the 195 wpm the budget assumed, so the video runs 7.3 min longer than the 47.2 min estimate |
| Manim / kit / ffmpeg | Manim CE 0.21.0; `video_explainer` 0.3.0 (editable, `../Video explainer`); ffmpeg 8.1.1 |
| Render | `-ql` (854×480, 15 fps), `--disable_caching`, all 26 beats |
| Draft | `aula-02-nash-equilibrium-480p.mp4`: 3,269.3 s, 93.94 MB, SHA-256 `e584e0f6b51ca30f3314c98d29e7f5c7765d399893b4aeb35cad6824b2418007` (gitignored) |
| Subtitles | `aula-02-nash-equilibrium-480p.srt`, 845 cues, written by `explainer-compile` |
| Drift | **29.4 ms** (`explainer-compile`, tolerance 40 ms); one beat (`BeatClose`) frozen on its last frame for 38 ms |
| Gates | `check_numbers.py` passes; `beatcheck . --rendered` all 26 pass (408 steps, 8.0 s per step); `layoutcheck .` 26/26 scenes clean |
| Review | 14 contact sheets read twice; 3 cue spot-checks (CournotNash "So q equals thirty", WorkShirk "If the manager does not monitor...", Policy "When h falls") show the named object appearing |

Per-beat narration (s) and characters:

| Beat | s | chars |
|---|---|---|
| `BeatOpen` | 115.9 | 1797 |
| `BeatRecap` | 147.9 | 2360 |
| `BeatBoS` | 115.9 | 1870 |
| `BeatBestResponse` | 148.5 | 2262 |
| `BeatNashDef` | 154.5 | 2413 |
| `BeatNashIESDS` | 141.7 | 2210 |
| `BeatTwoGames` | 131.4 | 1999 |
| `BeatSynergies` | 131.0 | 2004 |
| `BeatCournotSetup` | 106.6 | 1629 |
| `BeatCournotBR` | 117.0 | 1715 |
| `BeatCournotNash` | 120.7 | 1880 |
| `BeatCartel` | 108.0 | 1776 |
| `BeatNFirms` | 105.4 | 1520 |
| `BeatBertrandSetup` | 117.7 | 1858 |
| `BeatBertrandBR` | 123.3 | 1919 |
| `BeatBertrandUnique` | 172.9 | 2727 |
| `BeatCournotOrBertrand` | 123.6 | 1958 |
| `BeatMixedDef` | 106.2 | 1663 |
| `BeatAlexBR` | 107.3 | 1627 |
| `BeatIndifference` | 128.4 | 1994 |
| `BeatAllEquilibria` | 122.0 | 1885 |
| `BeatExistence` | 76.7 | 1188 |
| `BeatWorkShirk` | 135.8 | 2148 |
| `BeatMonitorSolve` | 133.8 | 1927 |
| `BeatPolicy` | 143.4 | 2269 |
| `BeatClose` | 132.5 | 2036 |

## Picture rebuild (2026-12-22)

The narration is unchanged: the same clips, no new synthesis, no characters billed. Every beat was redrawn so that the picture shows what the voice is naming at that moment: line drawings and pictograms, charts that build, photographs with their credit, and 3D models. The first draft described above is superseded by this file.

| Item | Value |
|---|---|
| Kit | `video_explainer` 0.4.8, editable from `../Video explainer`; Manim Community Edition 0.21.0 |
| Render | `-qm`, 1280×720, 30 fps, all 26 beats, one process per beat |
| File | `aula-02-nash-equilibrium-720p.mp4`: h264 1280×720 + aac; **3,268.721 s (54.5 min)**, 168.86 MB |
| SHA-256 | `0731ae71ca3a50fa395856cb6b95b600e15543b8c477e734e74561868c4b79f8` |
| Drift | **1.4 ms** (`explainer-compile`, tolerance 40 ms) |
| Subtitles | `aula-02-nash-equilibrium-720p.srt`, written by `explainer-compile` from the word marks |
| Walk | `layoutcheck . --min-text 20 --min-math 28`: 26/26 scenes pass the walk |
| Step gate | `beatcheck . --rendered`: all pass; 26/26 beats written, 1211 steps, 2.7 s per step average |
| Picture gate | `stillcheck .`: all pass; 54.5 min measured; frozen 41% of the time; longest still 6.2 s; 0 stills over 6.5 s; empty picture 0.2 min (0%) |
| Scene code | `scenes_common.py` + `scenes_g*.py` (1211 `b.step` calls), merged by `build_scenes.py` into the generated `scenes.py` |

### Before and after

Both files measured the same way, with `stillcheck` (4 frames a second, picture area only, title and caption rows excluded).

| Measure | First draft (`aula-02-nash-equilibrium-480p.mp4`) | Rebuild (`aula-02-nash-equilibrium-720p.mp4`) |
|---|---|---|
| Frozen (stills of 2 s or more) | 96% | 41% |
| Longest still | 77.8 s | 6.0 s |
| Stills over 6.5 s | 143 | 0 |
| Picture area empty | 9.0 min | 0.2 min |
| Picture area in use (median) | 37% | 53% |

### What the pictures are made of

- **Pictograms:** 53 different Tabler outline icons (MIT licence), bundled with the kit.
- **Photographs**, all from Wikimedia Commons; the credit line is drawn under each one on screen:

| File | Commons title | Author | Licence | Retrieved |
|---|---|---|---|---|
| `assets/cournot.jpg` | [File:Antoine Augustin Cournot.jpg](https://commons.wikimedia.org/wiki/File:Antoine_Augustin_Cournot.jpg) | Unknown author | Public domain | 2026-12-21 |
| `assets/bertrand.jpg` | [File:Bertrand.jpg](https://commons.wikimedia.org/wiki/File:Bertrand.jpg) | Unknown author | Public domain | 2026-12-21 |
| `assets/john-nash.jpg` | [File:John Forbes Nash (1928-2015) portrait.jpg](https://commons.wikimedia.org/wiki/File:John_Forbes_Nash_(1928-2015)_portrait.jpg) | Anonymous Unknown author | Public domain | 2026-12-21 |

- **3D models**, written as Sculta-Pipe scripts in `models/` and rendered to frames with `explainer-art model models --into . --frames 180` (Sculta 0.4.7, `sculta-3d` on npm, GPL-3.0-or-later; the frames live in the ignored `build/models/`):

| Script | Frames | Used as |
|---|---|---|
| `models/cournot-response.sculta` | 180 | a clip played on its cue |
| `models/two-peaks.sculta` | 180 | a turntable |

### Per beat

| Beat | Narration (s) | Render (s) | Frozen | Longest still (s) | Area in use |
|---|---|---|---|---|---|
| `BeatOpen` | 115.872 | 115.898 | 0% | 1.8 | 60% |
| `BeatRecap` | 147.936 | 147.967 | 36% | 6.2 | 61% |
| `BeatBoS` | 115.872 | 115.900 | 48% | 5.5 | 60% |
| `BeatBestResponse` | 148.536 | 148.566 | 51% | 5.0 | 53% |
| `BeatNashDef` | 154.536 | 154.567 | 53% | 5.0 | 50% |
| `BeatNashIESDS` | 141.696 | 141.700 | 47% | 5.0 | 49% |
| `BeatTwoGames` | 131.352 | 131.366 | 44% | 4.0 | 61% |
| `BeatSynergies` | 130.992 | 131.000 | 51% | 5.8 | 46% |
| `BeatCournotSetup` | 106.632 | 106.599 | 22% | 4.2 | 45% |
| `BeatCournotBR` | 116.952 | 116.960 | 16% | 3.2 | 57% |
| `BeatCournotNash` | 120.696 | 120.700 | 35% | 4.5 | 48% |
| `BeatCartel` | 108.048 | 108.067 | 45% | 5.0 | 44% |
| `BeatNFirms` | 105.408 | 105.433 | 46% | 5.8 | 45% |
| `BeatBertrandSetup` | 117.720 | 117.733 | 43% | 5.2 | 48% |
| `BeatBertrandBR` | 123.288 | 123.300 | 46% | 5.2 | 46% |
| `BeatBertrandUnique` | 172.920 | 172.933 | 48% | 4.5 | 47% |
| `BeatCournotOrBertrand` | 123.624 | 123.633 | 58% | 5.5 | 49% |
| `BeatMixedDef` | 106.224 | 106.233 | 39% | 4.8 | 53% |
| `BeatAlexBR` | 107.280 | 107.300 | 6% | 2.5 | 64% |
| `BeatIndifference` | 128.448 | 128.467 | 48% | 5.8 | 50% |
| `BeatAllEquilibria` | 121.992 | 122.000 | 33% | 5.2 | 55% |
| `BeatExistence` | 76.680 | 76.700 | 41% | 4.5 | 58% |
| `BeatWorkShirk` | 135.840 | 135.867 | 50% | 5.8 | 55% |
| `BeatMonitorSolve` | 133.800 | 133.833 | 51% | 3.8 | 61% |
| `BeatPolicy` | 143.424 | 143.433 | 46% | 5.2 | 44% |
| `BeatClose` | 132.504 | 132.533 | 41% | 6.0 | 59% |
| **TOTAL** | 3268.719 | 3268.721 | | | |

### Fixed after the first 720p compile (2026-12-22)

The first 720p compile passed every gate and still had defects the gates could not see. They
were found by reading contact sheets and storyboards, turned into checks in the kit
(`video_explainer` 0.4.5 to 0.4.8), and the beats concerned were rendered again.

- **Content that never appeared (10 beats).** Two animations on one drawing in the same step:
  Manim keeps only the last. A tick on the number line of `BeatCournotNash`, a bar and a line
  of text in `BeatExistence` and the employee's second bar in `BeatPolicy` were never drawn,
  and actors named by the voice stayed grey. The kit now plays such animations in turn.
  Re-rendered: `BeatTwoGames`, `BeatCournotNash`, `BeatNFirms`, `BeatBertrandUnique`,
  `BeatCournotOrBertrand`, `BeatMixedDef`, `BeatAlexBR`, `BeatAllEquilibria`, `BeatExistence`,
  `BeatPolicy`.
- **A beat frozen 61 per cent of the time.** `BeatMonitorSolve` failed the picture gate once
  the gate compared colour instead of grey level (limit 60). Six cued pointers were added, each
  on the thing the voice names.
- **Text on drawings and box edges (6 beats).** `BeatCournotOrBertrand`: the tag "55 monopoly
  or cartel" was narrower than its words, the ring round the cartel cell touched its numbers,
  and a pulse repainted the two portraits. `BeatMixedDef`: the four probability tags crossed
  the board's lines and were under the legible size. `BeatCournotNash`, `BeatCartel`: the
  quantity labels lay under the moving crates. `BeatNashIESDS`: a set label crossed its box.
  `BeatIndifference`: the names of the two reference lines overlapped.

### What was checked, and what was not

- The gates in the table above, on the final file. `check_numbers.py` passes.
- Every beat walked with `layoutcheck` after the last change; the walk now also fails on a
  formula over a formula, text on a pictogram and text across a box edge.
- Contact sheets (one frame every 15 s) of the first 720p compile read in full. The beats
  edited by hand after that were looked at on their storyboards, and each new compile was
  compared with the one before it at two frames a second (`tools/compare_renders.py`): the
  twelve to sixteen most different moments side by side, which is not every changed beat.
- **Not done:** nobody has watched the video from start to end with the sound on. That each
  step starts on its words is enforced by the kit (a cue that is not in the narration, or is
  out of order, raises), not judged by ear.

### Known imperfections

- A change of picture cross-fades: for about a second the old picture is still leaving while
  the new one draws over it.
- Several pictures use well under half of the frame (a board or a price ladder alone on the
  left for ten to fifteen seconds); the beat passes on its median, not at every moment.
- The checks do not see an arrow drawn through a name, only pictograms and boxes.

The API key lives in the gitignored `.env` and is never recorded here.
