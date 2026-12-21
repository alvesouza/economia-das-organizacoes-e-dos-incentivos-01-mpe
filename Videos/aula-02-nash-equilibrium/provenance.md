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

## Production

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

The API key lives in the gitignored `.env` and is never recorded here.
