---
tags: [video, lecture-03, explainer, provenance]
date: 2026-12-26
slug: aula-03-dynamic-games
---

# Provenance — Lecture 3: Dynamic games, backward induction and subgame perfection

**Thesis.** A strategy must say what you would do everywhere, even in places your own plan never
reaches, because what you would do there is what holds everyone here. And a plan deserves belief
only if, in every one of those places, you would really carry it out.

## Sources, by beat

Slides are cited by the number printed on `Aula/Lecture03.pdf`; book pages are printed pages, read in
the PDFs (Tadelis: printed + 19 = PDF page; Cabral + 12; Gibbons + 7).

| Beat(s) | Claim or object | Source | Status |
|---|---|---|---|
| `BeatOpen`, `BeatMissiles`, `BeatWarStage`, `BeatBrink` | the missile crisis as a game: ignore 0, 0; back down 10, −10; mutual retreat −5, −5; doomsday −100, −100; six pure Nash equilibria, three subgames, two SPE | slide 38; Tadelis §8.3.3, pp. 163–166 | slides and pages read; the six equilibria and the two SPE recomputed in `check_numbers.py`. Tadelis p. 166 calls them "first" and "second" in the reverse order of his cases; the video follows the cases |
| `BeatOpen` | a spy plane photographed half-built sites on 14 October 1962; the quarantine; the withdrawal | the dated photographs below (NARA, White House, U.S. Navy); Tadelis p. 163 | Kennedy's message is paraphrased and said to be ("amounts to this") |
| `BeatPhoneCall`, `BeatTree`, `BeatInfoSets` | the sequential battle of the sexes: Alex ends work at 3:00, Chris at 5:00; root, nodes, terminal nodes; information sets; perfect and imperfect information | slides 19–24; Tadelis pp. 129–136 | slides and pages read. Slide 20 says every node has one predecessor: it is one *immediate* predecessor, and the root has none; the voice says it that way |
| `BeatPlan`, `BeatWhyEverywhere`, `BeatTreeToMatrix` | a pure strategy as a complete plan, 2 × 2 = 4 strategies for Chris, the 2 × 4 matrix and its three Nash equilibria | slides 25–26; Tadelis pp. 137–144 | recomputed |
| `BeatLetterOrCoin` | mixed and behavioural strategies, equivalence under perfect recall (Kuhn 1953), the absent-minded driver | slides 27–28; Tadelis pp. 139–143 | pages read |
| `BeatFootballOrNothing`, `BeatSequential`, `BeatBackward` | a Nash equilibrium held by an incredible promise; sequential rationality; backward induction | slides 29–31; Tadelis pp. 151–153 | slides and pages read |
| `BeatZermelo` | existence and uniqueness; Zermelo (1913) | Tadelis Prop. 8.1 and remark, p. 153 | page read. The book notes that backward induction was not in Zermelo's paper; the voice says only that he *wrote about chess* |
| `BeatZermelo` | the centipede: 69 per cent of chess players stop at once, and all grandmasters do | Tadelis p. 160, reporting Palacios-Huerta and Volij (2009) | page read; **the paper itself was not read, and the result is disputed**: Levitt, List and Sadoff (2011), *AER* 101(2), <https://nber.org/papers/w15610>, do not reproduce it. The video reports the first study only |
| `BeatCut`, `BeatSPE` | proper subgames, subgame-perfect equilibrium; Selten's share of the 1994 Nobel prize | slides 32–36; Tadelis Defs. 8.2–8.3, pp. 153–157 | slides and pages read |
| `BeatVoluntary` | the voluntary battle of the sexes: outside option 1.5, 1.5; SPE (yes, then opera; opera), (no, then football; football) and the mixed one with 2/3 | slide 36; Tadelis pp. 154–159 | all equilibria recomputed |
| `BeatCapacity`, `BeatFourCases` | capacity 60, demand 100 − p, cost 5, efficient rationing; the four cases of the non-existence proof | slides 4–6; Cabral §8.1, pp. 190–193 | recomputed. The deviation 34 at (5, 5) and the rectangle 20 × 15 = 300 are this video's own numbers from the slide's market |
| `BeatPriceDance` | the price cycle down to about 10.10 and back to 22.5; the mixed equilibrium F(p) = 3 − 2/p for a capacity of 60 per cent | slides 45–49 for the model; the cycle computed here | the calibration 0.6 is constructed; F checked against the indifference condition |
| `BeatLeader`, `BeatWriteItWhole`, `BeatWhoGains` | the leader's 45, the follower's 22.5, price 32.5, profits 1,012.5 and 506.25; the follower's strategy is the whole reaction line; consumer surplus 1,800 to 2,278; total 3,600 to 3,797; first best 4,050 | slide 37; Tadelis §8.3.2, pp. 160–163 | recomputed. Tadelis p. 163 prints 40 as the reply to 20; it is 35, and the video does not use the misprint |
| `BeatTwoParts` | severity and credibility as two axes | this video's own drawing, from slides 29 and 38 | constructed |
| `BeatEveryMonth` | the grim-trigger check in both kinds of subgames; one month at 30 each against one month at 37.5 each | Gibbons §2.3, pp. 102–104, for the argument | recomputed: gain 126.56, loss 112.5 a month, 450 for one month at 37.5 each |
| `BeatClose` | next class: the Brexit negotiation, five billion pounds spent on preparing to leave without a deal | `Aula/Lecture04.pdf` | slides read |

## Exercises cited (number and printed page)

| Exercise | Page | Checked against the PDF |
|---|---|---|
| Tadelis 7.2 *Strategies and Equilibrium* | p. 147 | confirmed (PDF p. 166) |
| Tadelis 7.6 *Entering an Industry* | p. 148 | confirmed (PDF p. 167) |
| Tadelis 8.5 *Technology Adoption* | p. 170 | confirmed (PDF p. 189) |
| Tadelis 8.10 *Playing It Safe* | p. 172 | confirmed (PDF p. 191) |

## Stylized numbers

Every computed number spoken or drawn is asserted in `check_numbers.py`
(`python -I check_numbers.py` → "all numbers in script.md check out"). More numbers, and the errata of
the deck and the books, are in `.agent/notes/lecture-03-deep-sources.md`.

## Production

| Item | Value |
|---|---|
| Voice / model | `george` / `simba-3.2` (Speechify) |
| Narration | 2,371.4 s measured (39.5 min): 6,899 words and 32 `[pause]` silences, 175 words per minute with the silences; 37,133 characters |
| File | `aula-03-dynamic-games-720p.mp4`: 2,371.361 s (39.5 min), 136.20 MB (gitignored) |
| SHA-256 | `d6e961a77f3bf9029a8fff19a1f1b4e4bdb7cae28402a36714d958f05ac99900` |
| Drift | **0.4 ms** (`explainer-compile`, tolerance 40 ms) |
| Subtitles | `aula-03-dynamic-games-720p.srt`, 670 cues, written by `explainer-compile` from the word marks |
| Kit / renderer | `video_explainer` 0.4.8 plus the uncommitted changes of 2026-12-25 and 26 (words of one row on one baseline, table rows too; arrows drawn exactly level or upright; each drawing enters once; pulses grow in place; models fade and keep their place), editable from `../Video explainer`; Manim CE 0.21.0; ffmpeg 8.1.1 |
| Render | `-qm`, 1280×720, 30 fps, 27 beats, one process per beat (`tools/finalize.py`) |
| Walk | `layoutcheck . --min-text 20 --min-math 28`: 27/27 scenes pass |
| Step gate | `beatcheck . --rendered`: all pass; 1,073 steps, 2.2 s per step on average |
| Picture gate | `stillcheck .`: all pass; frozen 31% of the time, longest still 6.2 s, 0 stills over 6.5 s, empty picture 0.2 min |
| First cut | failed the picture gate in 4 of 27 beats (`BeatTree`, `BeatCapacity`, `BeatLeader`, `BeatTwoParts`; stills up to 10.5 s, because what changed sat in the caption row). The four were redrawn and rendered again; the gate was not touched |
| Second cut | passed every gate. An enlarged reading of the storyboards then found drawing faults that no gate sees (words touching, labels of one row at different heights, one quantity drawn at two scales, marks over a drawing). They were corrected in more than twenty scenes and in the kit, and all 27 beats were rendered again. The sheets of that file showed two more labels off their line (`BeatPhoneCall`, `BeatSequential`); those two beats were rendered once more |
| Third cut | a check of how long every label stands, and of whether anything that moves crosses a word, led to four more corrections (`BeatPlan`, `BeatLetterOrCoin`, `BeatCut`, `BeatEveryMonth`); those four beats were rendered again on 2026-12-26 and looked at in frames 2.4 to 3 seconds apart |
| Sound | −16.5 LUFS over the whole file, −16.7 to −16.1 from beat to beat; true peak −2.8 dBFS; longest silence 3.4 s, at a `[pause 2]` (`ffmpeg` `ebur128` and `silencedetect`) |
| Narration read back | an offline speech recogniser (whisper.cpp `base.en`, through the `whisper` filter of `ffmpeg`) heard the 27 clips as they are written: no sentence missing or repeated; 24 of the 6,825 compared words differ (21 places): words that sound alike (root / route, node / note) and proper names |
| Scene code | `scenes_common.py` + `scenes_g1.py`, `scenes_g2.py`, `scenes_g3.py`, merged into the generated `scenes.py` |

## What the pictures are made of

- **Pictograms:** 49 different Tabler outline icons (MIT licence), bundled with the kit.
- **Photographs**, all from Wikimedia Commons; the credit line is drawn under each one on screen:

| File | Commons title | Author | Licence | Retrieved |
|---|---|---|---|---|
| `assets/launch-site.jpg` | [File:MRBM Field Launch Site San Cristobal No. 1 14 October 1962 - NARA - 193926.tif](https://commons.wikimedia.org/wiki/File:MRBM_Field_Launch_Site_San_Cristobal_No._1_14_October_1962_-_NARA_-_193926.tif) | Department of Defense. (09/18/1947 - ), Photographer ( NARA record: … | Public domain | 2026-12-25 |
| `assets/excomm.jpg` | [File:EXCOMM meeting, Cuban Missile Crisis, 29 October 1962.jpg](https://commons.wikimedia.org/wiki/File:EXCOMM_meeting,_Cuban_Missile_Crisis,_29_October_1962.jpg) | Cecil Stoughton, White House | Public domain | 2026-12-25 |
| `assets/kennedy-khrushchev.jpg` | [File:Kennedy and Khrushchev at Vienna Meeting - NARA - 193203.jpg](https://commons.wikimedia.org/wiki/File:Kennedy_and_Khrushchev_at_Vienna_Meeting_-_NARA_-_193203.jpg) | Stanley Tretick | Public domain | 2026-12-25 |
| `assets/quarantine.jpg` | [File:P-3A VP-44 over USS Barry (DD-933) and Metallurg Anosov during Cuban Missile Crisis 1962.jpg](https://commons.wikimedia.org/wiki/File:P-3A_VP-44_over_USS_Barry_(DD-933)_and_Metallurg_Anosov_during_Cuban_Missile_Crisis_1962.jpg) | U.S. Navy | Public domain | 2026-12-25 |
| `assets/selten.jpg` | [File:Reinhard Selten.jpg](https://commons.wikimedia.org/wiki/File:Reinhard_Selten.jpg) | Tohma ( talk ) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | 2026-12-25 |
| `assets/edgeworth.jpeg` | [File:Edgeworth.jpeg](https://commons.wikimedia.org/wiki/File:Edgeworth.jpeg) | Unknown author | Public domain | 2026-12-25 |
| `assets/zermelo.jpg` | [File:Ernst Zermelo 1900s.jpg](https://commons.wikimedia.org/wiki/File:Ernst_Zermelo_1900s.jpg) | Unknown (Mondadori Publishers) | Public domain | 2026-12-25 |
| `assets/chess.jpg` | [File:IBM chess tournament 1969 Bestanddeelnr 922-6476.jpg](https://commons.wikimedia.org/wiki/File:IBM_chess_tournament_1969_Bestanddeelnr_922-6476.jpg) | Anefo | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | 2026-12-25 |

- **3D models**, written as Sculta-Pipe scripts in `models/` and rendered to frames with
  `explainer-art model models --into .` (Sculta 0.4.7, `sculta-3d` on npm, GPL-3.0-or-later; the frames
  live in the ignored `build/models/`):

| Script | Frames |
|---|---|
| `models/button.sculta` | 180 |
| `models/coin-toss.sculta` | 180 |
| `models/hat.sculta` | 180 |
| `models/queue.sculta` | 180 |

## Per beat

Picture measures are `stillcheck`'s: four frames a second, picture area only.

| Beat | Narration (s) | Render (s) | Frozen | Longest still (s) | Area in use |
|---|---|---|---|---|---|
| `BeatOpen` | 90.216 | 90.233 | 32% | 4.8 | 52% |
| `BeatPhoneCall` | 90.432 | 90.433 | 22% | 6.0 | 44% |
| `BeatTree` | 93.864 | 93.866 | 32% | 4.0 | 43% |
| `BeatInfoSets` | 96.912 | 96.933 | 28% | 4.5 | 46% |
| `BeatPlan` | 97.848 | 97.866 | 29% | 4.5 | 56% |
| `BeatWhyEverywhere` | 75.696 | 75.700 | 36% | 5.8 | 47% |
| `BeatTreeToMatrix` | 87.168 | 87.200 | 39% | 3.8 | 65% |
| `BeatLetterOrCoin` | 90.936 | 90.966 | 23% | 3.5 | 56% |
| `BeatFootballOrNothing` | 91.320 | 91.333 | 34% | 4.2 | 54% |
| `BeatSequential` | 78.384 | 78.400 | 19% | 3.8 | 66% |
| `BeatBackward` | 85.680 | 85.700 | 27% | 6.0 | 49% |
| `BeatZermelo` | 87.864 | 87.866 | 17% | 3.2 | 48% |
| `BeatCut` | 99.312 | 99.333 | 28% | 4.8 | 53% |
| `BeatSPE` | 75.312 | 75.333 | 23% | 4.5 | 65% |
| `BeatVoluntary` | 124.128 | 124.133 | 7% | 4.0 | 55% |
| `BeatCapacity` | 82.776 | 82.800 | 26% | 3.8 | 47% |
| `BeatFourCases` | 98.016 | 98.033 | 29% | 4.2 | 57% |
| `BeatPriceDance` | 103.704 | 103.733 | 32% | 4.5 | 42% |
| `BeatLeader` | 102.336 | 102.367 | 51% | 5.5 | 47% |
| `BeatWriteItWhole` | 85.512 | 85.533 | 39% | 4.2 | 47% |
| `BeatWhoGains` | 69.432 | 69.433 | 44% | 4.8 | 60% |
| `BeatMissiles` | 80.688 | 80.700 | 31% | 5.0 | 57% |
| `BeatWarStage` | 70.464 | 70.466 | 34% | 3.8 | 55% |
| `BeatBrink` | 100.632 | 100.633 | 39% | 4.2 | 47% |
| `BeatTwoParts` | 48.264 | 48.267 | 46% | 4.5 | 45% |
| `BeatEveryMonth` | 78.264 | 78.267 | 38% | 4.8 | 44% |
| `BeatClose` | 85.824 | 85.833 | 35% | 6.2 | 59% |
| **Total** | 2371.361 | 2371.361 | | | |

## What was checked, and what was not

- **Looked at:** the storyboard of every beat (one image per step); the six contact sheets of the
  compiled file (one frame every 15 seconds); nine frames of the final file taken half a second
  after a cue (`BeatPhoneCall` "the football evening", `BeatSequential` "Always football fails in
  the first", `BeatCut` "Not allowed", `BeatFourCases` "earns two hundred and seventy",
  `BeatMissiles` "Minus five each", `BeatWhoGains` "not a Pareto improvement", `BeatPlan` "The answer
  is", `BeatLetterOrCoin` "Perfect recall", `BeatEveryMonth` "Would you really make thirty"): the named
  object was on screen or arriving each time, and the subtitle of that second matched.
- **Not done:** no person has watched the video from beginning to end or listened to the narration.
  The speech recogniser shows that the words are the right ones; it says nothing about tone, pauses or
  how the proper names sound. The match of voice and picture between the checked cues is unverified.
- **Scope decisions taken without asking:** first exposure, the whole lecture as one file in acts,
  derivations written out, calibrated and course examples, English, 720p30. They are the choices
  made for the two earlier videos of this course.

## Known imperfections

- The centipede result with chess players is told from Tadelis p. 160 only; a later study does not
  reproduce it (see the source table), and the video does not say so.
- `BeatTwoParts` and the 60 per cent capacity of `BeatPriceDance` are this video's own constructions.

The API key lives in the gitignored `.env` and is never recorded here.
