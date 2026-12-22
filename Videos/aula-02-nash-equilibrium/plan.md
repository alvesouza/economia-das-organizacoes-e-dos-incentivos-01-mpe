---
tags: [video, lecture-02, explainer, plan]
date: 2026-12-20
slug: aula-02-nash-equilibrium
---

# Plan — Lecture 2: Static games II, Nash equilibrium and mixed strategies

> **Update 2026-12-22.** The pictures of this video were rebuilt on the same narration
> (720p30, drawings, photographs, 3D models). What changed and how it was checked:
> `provenance.md`, section *Picture rebuild*. The beat sheet below is unchanged.

**Scoping answers (decided by the user, 2026-12-20; no question round).** Same scoping as the
Lecture 1 video: purpose *first exposure*; length *full lecture*, ~40–50 min, built as **acts of
8–12 minutes**, each opening on its own question and closing on a one-sentence recap, thesis
visible by minute 10; math *textbook derivation* (every line on screen) for the derivations
that matter: best responses, Nash equilibria, mixed-strategy indifference; examples: calibrated
numerical cases, the course's own book exercises by number and printed page, and an
organisational application in the spirit of Lecture 1. Narration English, voice `george`, model
`simba-3.2`. Plan approval waived by the user: build straight through to the 480p draft.

**Allocation, stated rather than asked.** 26 beats in 6 acts. The first draft of the script came
out at 33.5 min against the 40–50 min scope, so, Lecture 2 being a foundational class, each beat
was deepened (why each assumption is needed, common confusions, think-aloud checks) rather than
the budgets cut: final script 9,048 words, 47.2 min estimated at 195 wpm including 42 `[pause]`
silences (1.2 s each), acts of 7.7–8.0 min. Fifteen beats carry a textbook derivation (`D`).

**Sources read for this plan.** `CLAUDE.md`; `rules/11_curso_programa.md` (L2 row; Lecture 2 is
a foundational class); `Map/study-guide.md` (Lecture 2: Tadelis §4.3 pp. 69–76, Ch. 5 pp.
79–100, Ch. 6 pp. 101–126; Gibbons §1.1.C, §1.2, §1.3); `Aula/Lecture02.pdf` (56 slides, read as
text for every derivation); `Notas/L02/` (map, pitfalls); the Lecture 1 video's plan, script and
scenes. `Aula/aula-02-notes.md` turned out to be the old syllabus record's *bargaining / Coase*
class, not this lecture: **not used** (bargaining belongs to Lecture 4).
`Aula/advanced/lecture-02-advanced.tex` was not needed beyond the slides and notes.

---

## Thesis

> **A Nash equilibrium is where the best responses cross: every player is right about what the
> others do, so nobody gains by moving alone. When no pure crossing exists, the crossing is a
> mix, and each player's mix is set by the *other* player's payoffs.**

## The cold open, with its clock (0:00–0:30), then the bridge to Lecture 1 (0:30–1:35)

0:00 A bank (Itaú, September 2025, slide 53) dismisses remote workers after its monitoring
software finds clock-in records that do not match computer activity; the union estimates about
a thousand dismissals. 0:15 *"Suppose monitoring software gets cheaper, half the price. Does the
bank monitor more? It seems obvious. In equilibrium it monitors exactly as often as before,
one time in five. What falls is shirking, from one in ten to one in twenty. By the end of this
lecture you will derive that in four lines."* (0:30)

Then the bridge: Lecture 1 ended on a cube with two peaks; GM could see Toyota's peak and not
walk to it one practice at a time. That was **one** decision-maker. Today the choices belong to
**different people**, each guessing the others, and we need a new idea to predict anything:
equilibrium. Thesis spoken at ~1:20.

No definition before 1:35. The puzzle cannot be resolved by the viewer yet: *why would cheaper
monitoring not mean more monitoring?*

## Colour mapping (fixed for the whole video)

| Colour | Role |
|---|---|
| `BLUE` | the row player's object: Alex, firm 1, the employee — their payoffs and best response |
| `ORANGE` | the column player's object: Chris, firm 2, the manager — their payoffs and best response |
| `YELLOW` | the live derivation line; the object of attention |
| `GREEN` | the equilibrium / the result that survives |
| `RED` | what breaks: the wrong first attempt, a profitable deviation |
| `GREY` | muted: lines already past, background, axes |

Players are also always named by label; colour never carries identity alone.

## Beat sheet — 26 beats, 6 acts (seconds below are the planning budgets; the script's
headings carry the final per-beat budgets)

`D` marks a textbook derivation (one line per step, live line yellow, earlier lines grey).

### Act I — What can rationality alone predict? (450 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatOpen` | Itaú facts as notes; the monitoring question; the L1 cube recalled as a sentence; the thesis | hook by 0:30, bridge to L1, thesis | 95 | slide 53 |
| `BeatRecap` | normal form $G=\langle I,\{S_i\},\{u_i\}\rangle$; the prisoner's dilemma matrix; F dominates M cell by cell; (M,M) Pareto dominates (F,F); IESDS levels $S_i^k$ | the Lecture 1 toolkit: what a rational player never does | 120 | slides 2–7; Tadelis Ch. 3–4 |
| `BeatBoS` | the Battle of the Sexes matrix; nothing dominated; **wrong first attempt**: each goes to the favourite → (O,F), zero for both | rationality rules out nothing; rational players can still miscoordinate | 105 | slide 9; Tadelis p. 80 |
| `BeatBestResponse` **D** | best response, BR correspondence, never-a-best-response, rationalizability; BRs boxed in the matrix (blue Alex, orange Chris) | a rational player best-responds to *some* belief; in BoS every strategy is rationalizable | 130 | slides 10–12; Tadelis §4.3, pp. 69–76 |

### Act II — What makes a prediction stable? (480 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatNashDef` **D** | the NE inequality; both boxes in the same cell → (O,O), (F,F) green; (O,F) red: rationalizable but not Nash | Nash adds one demand: beliefs are correct. Three readings | 120 | slides 14–15; Tadelis Def. 5.1, p. 80 |
| `BeatNashIESDS` **D** | Prop. 1 proof by the first elimination round, line by line; Prop. 2; NE ⊆ rationalizable ⊆ IESDS | Nash never uses a strictly dominated strategy; a unique IESDS survivor is the NE | 130 | slides 16–17; Tadelis Prop. 5.1 |
| `BeatTwoGames` | road game: (L,L), (R,R) green, IESDS eliminates nothing; the PD again: unique NE (F,F), Pareto dominated | NE selects conventions; NE need not be efficient; L1's two peaks, now between people | 105 | slide 18 |
| `BeatSynergies` **D** | Tadelis 5.10 (p. 97): $v_i=(a+e_j)e_i-e_i^2$; FOC; $e_i=(a+e_j)/2$; NE $e=a$; with $a=2$ (chosen here): NE payoff 4, both at 3 → 6, one alone at 3 → 3 | an organisational game: complementary efforts, upward best responses, NE under-invests | 125 | Tadelis ex. 5.10, p. 97 |

### Act III — Where do two quantity-setters meet? (540 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatCournotSetup` | $P=100-Q$, $c=10$; the normal form; benchmarks $q^m=45$, $q^{cp}=90$; **wrong first attempt**: "two firms just split the monopoly output" | strategies are now numbers | 95 | slides 20–22; Tadelis §5.2.3 |
| `BeatCournotBR` **D** | profit, FOC, $q_i=q^m-\tfrac12q_j$, example $45-\tfrac12q_j$, corner; BR1 drawn | best response function, downward sloping (contrast with 5.10) | 115 | slide 23 |
| `BeatCournotNash` **D** | BR2 drawn; the crossing $q=45-q/2\Rightarrow q=30$; $Q=60$, $P=40$, $\pi=900$; the rationalizability squares 45, 22.5, 33.75, 28.1, 30.9 → 30 | equilibrium = crossing; IESDS gives the same answer | 125 | slide 24 |
| `BeatCartel` **D** | cartel 22.5 each, 1,012.5; $BR(22.5)=33.75$ earns 1,139; 2×2 table cartel/Cournot output = a prisoner's dilemma | the wrong attempt fails: the cartel is not self-enforcing | 110 | slide 25; Gibbons 1.5, p. 49 |
| `BeatNFirms` **D** | $q_i=2q^m-Q$; sum; $Q=\tfrac{2n}{n+1}q^m$; table n = 1, 2, 3, 9, ∞ | more firms → competition | 95 | slides 26–27; Tadelis 5.8, pp. 96–97 |

### Act IV — What if they set prices instead? (450 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatBertrandSetup` | $Q(p)=100-p$, $c=10$, cheapest firm sells, ties split; $p^m=55$; payoff of $i$ against $p_j=40$: rising, a half-dot, then zero | the payoff has a cliff at the rival's price | 105 | slides 29–31; Tadelis §5.2.4 |
| `BeatBertrandBR` | the four cases of $BR_i(p_j)$, one per step, read off the graph with $p_j$ moved | no best response at all between $c$ and $p^m$ | 120 | slides 31–34 |
| `BeatBertrandUnique` **D** | (c,c) is a NE; Step 1 no unequal prices; Step 2 not both above c, not both below; weakly dominated $c$; the paradox and its three assumptions | two firms are enough for competition | 135 | slides 35–39; Gibbons 1.7, pp. 49–50 |
| `BeatCournotOrBertrand` | one table, same market: monopoly, Cournot, Bertrand, competition (price, output, profit) | same solution concept, different games; which variable is hard to adjust | 90 | slide 40 |

### Act V — Can a rational player be unpredictable? (540 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatMixedDef` **D** | $\sigma_i\in\Delta(S_i)$; expected payoff; Chris plays O with $q$: $u_A(O,q)=2q$, $u_A(F,q)=1-q$ | beliefs as probabilities | 100 | slides 42–43; Tadelis Defs. 6.1–6.3 |
| `BeatAlexBR` **D** | the two payoff lines crossing at $q=\tfrac13$; Alex's BR drawn in the $(q,p)$ square | a best response to a mixed belief | 115 | slide 48 |
| `BeatIndifference` **D** | the principle of indifference (1) and (2); proof both directions, line by line | every strategy in the support pays the same | 120 | slides 44–46; Tadelis Prop. 6.1 |
| `BeatAllEquilibria` **D** | Chris: $p=2-2p\Rightarrow p=\tfrac23$; Chris's BR in the square; three crossings; each expects $\tfrac23$; miscoordination $\tfrac59$ | Alex's mix is set by Chris's payoffs | 125 | slides 49–50; Tadelis ex. 6.1, p. 123 |
| `BeatExistence` | three interpretations; Nash's theorem (1950); pure ⊂ mixed | there is always a crossing in a finite game | 80 | slide 51; Tadelis §6.4, p. 117 |

### Act VI — How much should a firm monitor? (475 s)

| Beat | On screen | Narration's job | s | Anchor |
|---|---|---|---|---|
| `BeatWorkShirk` | the mini-case matrix with $w=10,g=2,v=20,h=1$; best-response arrows cycle; no pure NE | the cold open's game, part (a) | 110 | slides 53–55 |
| `BeatMonitorSolve` **D** | employee indifference → $m^*=g/w=0.2$; manager indifference → $s^*=h/w=0.1$; both checked: 8 = 8 | each probability is pinned by the other player's payoffs | 135 | slide 55 (b), (e) |
| `BeatPolicy` **D** | $h:1\to0.5$: $s^*$ 0.1 → 0.05, $m^*$ stays 0.2; $w:10\to20$: $s^*=0.05$, $m^*=0.1$; the BR square with the crossing sliding | the cold open answered; which assumptions to question | 125 | slide 55 (c)–(e) |
| `BeatClose` | recap table; the closing image; readings and exercises | thesis restated over the image | 105 | |

**Planning budget: 2,935 s; final script estimate 2,833 s (47.2 min) at 195 wpm.**

## The wrong first attempts

| Where | The plausible move | How it fails |
|---|---|---|
| Act I, `BeatBoS` | "each rational player simply goes where they like best" | (O,F): both get 0; each was rational, each was wrong about the other |
| Act III, `BeatCournotSetup` → `BeatCartel` | "two identical firms split the monopoly output, 22.5 each" | each gains by deviating to 33.75 (1,139 > 1,012.5): the split is not a mutual best response |
| Act VI, cold open → `BeatPolicy` | "cheaper monitoring means more monitoring" | $m^*=g/w$ does not contain $h$: monitoring stays at 0.2, shirking halves |

## Numbers (all asserted in `check_numbers.py`)

| Object | Values |
|---|---|
| PD (slide 4) | (M,M) −2,−2 · (M,F) −5,−1 · (F,M) −1,−5 · (F,F) −4,−4 |
| BoS (slide 9) | (O,O) 2,1 · (O,F) 0,0 · (F,O) 0,0 · (F,F) 1,2; mixed $(p,q)=(\tfrac23,\tfrac13)$, payoffs $\tfrac23$, miscoordination $\tfrac59$ |
| Synergies, $a=2$ (constructed calibration of Tadelis 5.10) | $e_i=1+e_j/2$; NE (2,2), payoff 4; both at 3: 6; one alone at 3: 3 |
| Cournot $P=100-Q$, $c=10$ | $q^m=45$, $q^{cp}=90$, $q^*=30$, $Q=60$, $P=40$, $\pi=900$; cartel 22.5 → 1,012.5; $BR(22.5)=33.75$ → 1,139.06 vs 759.38; matrix 22.5/30: 1,012.5 · 843.75/1,125 · 900; rationalizability bounds 45, 22.5, 33.75, 28.125, 30.9375; $n$ firms $q_i=90/(n+1)$ |
| Bertrand $Q=100-p$, $c=10$ | $p^m=55$, monopoly profit 2,025; against $p_j=40$: sup 1,800 not attained, tie 900 |
| Monitoring $w=10,g=2,v=20,h=1$ | matrix (8,9) (8,10) (0,−1) (10,−10); $m^*=0.2$, $s^*=0.1$, both sides 8; $h=0.5$: $s^*=0.05$; $w=20$: $s^*=0.05$, $m^*=0.1$ |

## Scope line

- **In:** the deck's slides 2–56 only. Commons (§5.2.2), Hotelling voting (§5.2.5), Stag Hunt,
  Matching Pennies, Rock-Paper-Scissors, mixed dominance (§6.3) and the Kakutani proof (§6.4)
  are **reading, not covered in class** (`Notas/L02/L02-00-map.md`): named only in the closing
  reading list, never animated.
- Dynamic games, credibility and subgame perfection belong to **Lecture 3**; repeated-game
  collusion (why real cartels sometimes hold) to **Lectures 5–6**: the cartel beat says "one
  shot" and hands the question forward.
- Nash's theorem is **stated**, not proved.
- Out of scope per `CLAUDE.md`: mechanism design, cheap talk, moral hazard. The monitoring game
  is the slides' simultaneous-move inspection game, solved by indifference only; no contract
  design, no incentive pay.
- **Exercise statements are not animated.** Exercises are cited by number and page; the one
  book exercise solved on screen (Tadelis 5.10) shows its source line and its payoff function
  only, and its calibration $a=2$ is labelled as chosen here.

## Closing image

**The monitoring square.** Shirking probability across, monitoring probability up. The
employee's best response (blue) steps across at monitoring 0.2; the manager's (orange) steps up
at shirking 0.1; they cross once, in green. Then the orange step slides left to 0.05 while the
blue step does not move, and the green point slides with it. One line underneath:
*equilibrium is where best responses cross — and each player's mix is set by the other's payoffs.*

Why it is the memorable frame: it answers the cold open (cheaper monitoring moves shirking,
not monitoring) and it is the thesis drawn: a crossing, and a mix pinned by the other side.

## The novelty line

The slides solve four games one after another; this video shows them as **one picture drawn
four times** — two best responses crossing — so that Cournot's 30, Bertrand's marginal cost,
the Battle of the Sexes' one-third and the bank's one-in-five are visibly the same operation,
and the counterintuitive monitoring result becomes something you can see move.

## Build order

1. `check_numbers.py` passes → `script.md` → `speechify-tts --from-script` (budget at 195 wpm).
2. `scenes.py` with cues copied from the script; `layoutcheck`, `beatcheck` on the estimates;
   settle the text **before** synthesis (re-synthesis is billed).
3. Synthesise under the shared Speechify lock; `beatcheck`, `layoutcheck`; render all beats at
   `-ql`; `beatcheck --rendered`; `explainer-compile --name aula-02-nash-equilibrium-480p`;
   contact sheets and three cue spot-checks. No 1080p render without the user's go-ahead.

## Measured (2026-12-21)

Synthesised narration: **3,269.4 s (54.5 min)**, against the 47.2 min estimate. `george` on
`simba-3.2` spoke this script at **about 169 wpm**, not the 195 wpm the budget rule assumes, so
every act came out longer: I 8.8 · II 9.3 · III 9.3 · IV 9.0 · V 9.0 · VI 9.1 min, all inside the
8–12 min act rule, but the total is 4.5 min over the 40–50 min scope. Not re-synthesised (billed);
if a shorter cut is wanted, trimming the deepened think-aloud paragraphs is the cheapest lever.
Draft: `aula-02-nash-equilibrium-480p.mp4`, 29.4 ms drift. Details in `provenance.md`.
