---
tags: [video, lecture-03, explainer, plan]
date: 2026-12-25
slug: aula-03-dynamic-games
---

# Plan — Lecture 3: Dynamic games, backward induction and subgame perfection

**Scoping.** Same answers as the Lecture 1 and 2 videos (no new question round): *first exposure*;
*full lecture* in acts of 5–9 minutes, each opening on its own question and closing on one sentence;
*textbook derivation* where the algebra is the argument (the leader's output); calibrated numbers plus
the course's own examples. Narration in English, voice `george`, model `simba-3.2`.

**Size.** 27 beats, 6 acts, 6,899 words, **39.5 min measured** (175 words per minute, silences included).

**Sources read.** `Aula/Lecture03.pdf` (slides cited by their printed number); Tadelis (2013) §7.1–7.3
(pp. 130–147) and §8.1–8.3 (pp. 152–166); Gibbons (1992) §2.1, §2.4; Cabral §8.1 (pp. 190–193) for capacity limits;
the deep narration `Leituras/lecture-03-deep-narrated.txt` and its notes
`.agent/notes/lecture-03-deep-sources.md` (numbers, errata). `rules/11_curso_programa.md`: Lecture 3 is a
foundational class.

## Thesis

> **A strategy must say what you would do everywhere, even in places your own plan never reaches,
> because what you would do there is what holds everyone here. And a plan deserves belief only if,
> in every one of those places, you would really carry it out.**

## The cold open, with its clock

0:00 An American spy plane, Cuba, October 1962, a photograph of a launch site. 0:13 the choices of two men,
drawn as they are named. 0:31 *"Back down, or we both pay dearly. Should Khrushchev believe him?"*
0:50 *"By the end of this lecture you will compute that the war that never came is exactly what decided the
crisis."* Thesis at 1:05. No definition before 3:10.

## Wrong first attempts, each shown failing

1. `BeatPlan` — a one-line letter, "go to the football", handed to a friend: useless on the first phone call.
2. `BeatFootballOrNothing` — "always football" passes the Nash test, then Alex calls the bluff.
3. `BeatVoluntary` — (no, then opera; football) is Nash and is not subgame perfect.
4. `BeatWriteItWhole` — "the equilibrium is 45 and 22.5": those are not mutual best responses.

## Colour roles (fixed for the whole video; constants in `scenes_common.py`)

| Constant | Colour | Role |
|---|---|---|
| `ROW` | blue | the first mover's object: Alex, firm 1, the United States |
| `COL` | orange | the second mover's object: Chris, firm 2, the Soviet Union |
| `FOCUS` | yellow | what the voice is on right now; the oval; the glowing branch nobody took |
| `KEEP` | green | the path taken, the equilibrium, what passes a test |
| `BROKEN` | red | a bluff, a profitable deviation, an illegal cut, war |
| `MUTED` | grey | background, branches nobody takes |

Players are always named as well: colour never carries identity alone.

## Two recurring objects

- **The tree** (`GameTree`). Same game, same shape, every time it returns: Alex above, Chris below, opera on the
  left. The October tree always grows to the right.
- **The letter** (`Letter`). A strategy is a sheet of paper with one line for every place its owner may have to
  choose. The line nobody reads is the one that glows.

## Beat sheet

| Beat | s | The narration's job | Anchor |
|---|---|---|---|
| **Act I — What changes when the moves take turns?** | 372 | | |
| `BeatOpen` | 90 | the hook, the thesis, the road | slide 38; Tadelis pp. 163–166 |
| `BeatPhoneCall` | 90 | the same game with one phone call has one answer | slide 19 |
| `BeatTree` | 94 | root, nodes, one path to every ending; three parts of an extensive form | slides 20–21; Tadelis pp. 130–133 |
| `BeatInfoSets` | 97 | what a player knows, not the clock, separates the two games | slides 22–24; Tadelis pp. 133–136 |
| **Act II — What is a plan?** | 352 | | |
| `BeatPlan` | 98 | a strategy is a complete letter; counting letters | slides 25–26; Tadelis pp. 137–139 |
| `BeatWhyEverywhere` | 76 | why lines that are never read matter | slide 25 |
| `BeatTreeToMatrix` | 87 | the tree folds into a matrix with three Nash equilibria | slide 26; Tadelis pp. 142–144 |
| `BeatLetterOrCoin` | 91 | mixed or behavioural; perfect recall | slides 27–28; Tadelis pp. 139–142 |
| **Act III — Which plans would anyone carry out?** | 343 | | |
| `BeatFootballOrNothing` | 91 | a Nash equilibrium held up by a bluff | slide 29; Tadelis pp. 151–152 |
| `BeatSequential` | 78 | best in every place; an equilibrium is not its outcome | slide 29; Tadelis pp. 152–153 |
| `BeatBackward` | 86 | three steps from the end; equilibrium, path, outcome | slides 30–31; Tadelis p. 153 |
| `BeatZermelo` | 88 | when it works, and whether people do it | slide 30; Tadelis pp. 153, 159–160 |
| **Act IV — What if a player cannot see the position?** | 299 | | |
| `BeatCut` | 99 | the method breaks at an oval; subgames | slides 32–33, 36; Tadelis pp. 153–156 |
| `BeatSPE` | 75 | the definition; how to show it on paper | slides 34–35; Tadelis p. 157 |
| `BeatVoluntary` | 124 | all the equilibria of the voluntary game, and a trap | slide 36; Tadelis pp. 154–159 |
| **Act V — What if firms take turns?** | 542 | | |
| `BeatCapacity` | 83 | with small factories, price at cost is not an equilibrium | slides 4–5; Cabral pp. 190–193 |
| `BeatFourCases` | 98 | a proof by cases that covers every pair of prices | slide 6 |
| `BeatPriceDance` | 104 | the cycle, and the mixed equilibrium of the appendix | slides 45–49 |
| `BeatLeader` | 102 | the leader's output, derived line by line | slide 37; Tadelis pp. 160–163 |
| `BeatWriteItWhole` | 86 | the equilibrium is a number and a whole line | slide 37; Tadelis pp. 160–163 |
| `BeatWhoGains` | 69 | equilibrium, winners and waste are three questions | slide 37 |
| **Act VI — Thirteen days** | 464 | | |
| `BeatMissiles` | 81 | October as a game; six Nash equilibria, three subgames | slide 38; Tadelis pp. 163–166 |
| `BeatWarStage` | 71 | two equilibria in the last stage, one of them terrible | Tadelis p. 165 |
| `BeatBrink` | 101 | the tree solved twice; both equilibria written whole | Tadelis pp. 165–166 |
| `BeatTwoParts` | 48 | severity and credibility | slides 29, 38 |
| `BeatEveryMonth` | 78 | the same check on a cartel (bridge to Lecture 5) | Gibbons §2.3, pp. 102–104 |
| `BeatClose` | 86 | the picture to keep, four habits, the reading | slide 43 |

## Picture plan

`n.` numbers the pictures of a beat; each lasts 15–35 s. Words in quotes are the cue. A title is a short question
or phrase in the `title` slot, shown after the first drawing.

### Group 1 — `scenes_g1.py`

**BeatOpen.**
1. `drift(photo("launch-site"))`, large. "spy plane": a plane icon crosses above it. "half built": yellow frames
   on two of the labels that are printed on the photograph. "within range of Washington": an arrow leaving the photo to
   a map-pin named Washington.
2. The October choices as a SHORT tree growing right (own spec, three endings, `pays=False`, whole words): Kennedy;
   ignore; escalate (ship icons on that branch at "ring the island"); Khrushchev; back down; refuse; at the end of refuse a red
   explosion or skull drawing, "destroys both countries".
3. `photo("kennedy-khrushchev")` with the words of the message appearing over or under it, blue, and a large yellow
   question mark on the right side at "believe him". Hold for the pause.
4. `photo("quarantine")` for "The warships went out"; missiles (rocket icons) turn round and leave.
5. The short tree again: green path escalate → back down; the third branch glows yellow at "exactly what decided the
   crisis"; an arrow climbs from it to Khrushchev and then to Kennedy at "settled every step before it".
6. "chose at the same moment" two figures acting together; "take turns" one after the other with an arrow. Then a
   `Letter` with three lines at "A strategy must say"; its last line glows at "never reaches"; a green tick at "carry it out".
7. "Here is the road": five drawings in a row joined by a road, each lit when named: tree, letter, tick,
   factory, rocket.

**BeatPhoneCall.**
1. Alex (blue) and Chris (orange), an opera mask and a football between them; payoff bars rise as named: opera
   2 and 1, football 1 and 2, apart 0 and 0.
2. Last week's board (`PayoffMatrix`, whole words) with two green rings, and a third answer as a two-coloured disc
   "mixed" beside it; three question marks at "which one to expect".
3. A clock line 3:00 — 4:45 — 5:00. Alex leaves at 3:00 and walks along it, a phone rings at 4:45 with "I am here", Chris stands at 5:00.
4. Two situations side by side, "the call comes from the opera" and "from the stadium"; in each, two bars for Chris: 1 against
   0, then 2 against 0. The winning bar turns green, Chris walks there.
5. Alex at 3:00 looking down two roads, 2 and 1; the opera road turns green.
6. "The same two people": the board shrinks to three rings; two go out, one stays: 3 → 1.
7. Chris with a phone; the football evening is crossed out at "is gone". Then a grey tree outline appears with a
   question mark at "who moves when".

**BeatTree.** One `GameTree(PHONE, words=BOS_WORDS)`, then variations.
1. The tree is grown level by level, each part on its word (root, opera, football, two nodes, small letters, payoffs).
   Between "Capital letters" and "never mix them up" the labels change from words to letters.
2. "What makes this a tree?": one yellow token runs root → an ending, four times; at "exactly one node just before it" an
   arrow points back from one node to its only predecessor. Pause on the finished tree.
3. The two zero endings are ringed; beside each its story: Alex alone at the opera, Alex alone at the stadium. "a
   whole history": the road from the root to that node lights.
4. Nature: a rain cloud as the mover at a node with two branches, *the match is played* / *cancelled*, probabilities `p` and `1 − p`.
5. Three parts, three drawings: players; payoffs; the tree. At "what each player knows" the tree's two orange nodes get
   a yellow question mark.

**BeatInfoSets.**
1. Last week's board beside an empty tree; the tree is drawn with Alex first, although they choose together.
2. The phone breaks (`phone-off`); Chris (figure) between the two orange nodes, question mark; the oval is drawn at "draw an oval".
3. Two trees side by side, *the phone works* / *the phone is dead*, identical except for the oval, which pulses at "the whole difference".
4. "the clock is not the point": Alex at 3, Chris at 5, a message on its way is lost between them: still simultaneous.
5. Two menus: opera, football / opera, dinner. Chris reads the menu, the oval breaks (red cross).
6. Chess board drawing with single nodes = perfect; cards with an oval = imperfect. Answer: clock greyed, eye lit.

**BeatPlan.**
1. Chris in a meeting, a friend, a sheet of paper handed over. One line: *go to the football*. The phone rings, "I am at the opera", the friend
   has two question marks. The one-line letter gets a red cross.
2. A new `Letter` with two empty lines (*opera calls*, *stadium calls*), filled as the voice reads. Named *strategy*.
   Its two lines are joined to the two orange nodes of the tree.
3. Four letters side by side: always opera, follow, opposite, always football; short names `oo`, `of`, `fo`, `ff`
   under them, first character lit for the opera call, second for the stadium call. Before them, 2 × 2 = 4 as two pairs of branches multiplying.
4. Dead phone: the oval, and two one-line letters. 4 → 2.
5. 2 × 3 × 4: three rows of boxes, then 24 small letters in a grid.
6. The word *opera* crossed out as an answer (*an action*), the whole letter ticked (*a strategy*).

**BeatWhyEverywhere.**
1. The full October tree (`CUBA`, `pays=False`, whole words, oval), grown to the right; Kennedy's two decision places
   ringed at "Kennedy moves first" and "he moves again at the very end".
2. Model `button`: the lid opens at "Retreat, or press the button". Beside it, Kennedy's letter with two lines: *at the
   start: ignore*, *in the war: the button*.
3. "What war?": on the tree, the ignore branch green, everything after escalate dim; a question mark on the far end.
4. Pause. The far end lights; an arrow goes from it to Khrushchev's node ("by asking what Kennedy would do"),
   another from there to Kennedy's first node.
5. The opera tree: Alex compares two evenings; the football side stays dim but its payoff 1 is lit. At "nothing to compare"
   it vanishes, and 2 stands alone with a question mark; it comes back.
6. The path in green, all the rest yellow: *on the path* / *off the path*.

**BeatTreeToMatrix.**
1. The tree on the left, an empty 2 × 4 board on the right; two rows named, four columns named by the letters.
2. The board is filled cell by cell; for every cell its road lights on the tree for a moment.
3. Best responses underlined, column by column for Alex (blue), row by row for Chris (orange).
4. Three green rings. Pause. The three endings are lit on the tree: opera, opera, football. "Something in the tree was lost".

**BeatLetterOrCoin.**
1. Model `hat`: four sheets go in, one comes out, sealed. *mixed strategy*.
2. Model `coin-toss` over the two orange nodes, once for each call. *behavioural strategy*.
3. Four bars of 1/4: first built by the two coins (1/2 × 1/2 on a small probability tree), then the hat's four
   sheets land on the same four bars. Alex, on the other side of a wall, sees the same thing.
4. "Harold Kuhn", 1953 and the condition *perfect recall*: a head with a memory of its own past nodes (no photograph).
5. The motorway: a car, two identical exits, home at the second. *always take it* leaves at the first;
   *never take it* goes past both; the coin sometimes gives past, then out.
6. Recap: the letter, with the line for "the places you do not intend to go" glowing.

**BeatFootballOrNothing.**
1. The tree with the third equilibrium in red and green: Alex's football branch, Chris's letter *football / football*.
2. Noon: Chris (with a megaphone or speech bubble) announces. Alex's two roads: 0 against 1. Alex goes to the football; Chris gets 2.
3. The Nash check: each player's possible move alone is drawn as an arrow with its payoff, crossed.
4. Pause. The bluff is called: Alex goes to the opera, the phone rings, Chris compares 0 with 1, the letter is torn in two
   (two halves moving apart), Chris goes to the opera.
5. The tree: the opera line of the letter is grey, *never read*. "Nash checks the plans against the path": only the green path is inspected by a
   magnifier; the bluff sits outside its light. Last: the word *not credible* in red on it.

### Group 2 — `scenes_g2.py`

**BeatSequential.**
1. The tree with both orange nodes ringed at "In every place where you could be called".
2. The four letters in a row over a two-line test (*after the opera*, *after the football*); payoffs compared at each node (1
   against 0, 2 against 0); ticks and crosses land letter by letter. Only `of` keeps two ticks, turns green.
3. Pause. Two trees side by side: opera with always opera, opera with follow; same green path, same 2, 1. The unread line
   of the first glows and is wrong (0 against 2).
4. "an equilibrium is not its outcome": two different pairs of letters with arrows to one single ending.

**BeatBackward.** One tree throughout the first half.
1. The bottom layer is lit first, the top is grey. Left node: 1 against 0; right node: 2 against 0.
2. The unused branches are erased and the payoffs slide up into the nodes: (2, 1) and (1, 2).
3. Alex's choice, 2 against 1; the opera branch turns green. Pause.
4. The answer in full: Alex's letter (one line) and Chris's letter (two lines).
5. Three drawings kept apart: *equilibrium* (the letters), *path* (the green branches), *outcome* (the ending 2, 1). The outcome
   offered as an answer gets a red cross. Last: Alex's 2, the largest number in the tree.

**BeatZermelo.**
1. A larger finite tree (three levels, no payoffs) loses its last layer, again and again, down to the root.
2. Two endings with equal payoffs: two green branches; with different payoffs: one.
3. `photo("zermelo")` with 1913 and a small chess board drawing; then a board whose tree explodes off the
   frame.
4. Pause. The centipede: six dots in a row, *pass* arrows between them, *stop* arrows down, a pot growing along the way; the
   first stop turns green.
5. "most pairs pass": tokens walk along the row. `photo("chess")`: two bars, 69% and 100%.
6. Answer: the tree lit from the end.

**BeatCut.**
1. `GameTree(VOLUNTARY, sets=[("YO","YF")])` with payoffs, drawn on its words. *no* 1.5, 1.5.
2. Chris inside the oval: if opera then opera, if football then football, two arrows that cannot both be followed;
   red question mark: stuck.
3. Scissors arrive. Pause. Three rules as three small drawings: one node at the top; everything below; no oval cut.
4. The tempting cut below the opera branch: scissors pass through the oval, red, cross.
5. The cut just after yes: the piece is framed and lifts out, beside last week's board. The whole tree is framed too: 2.
6. The phone tree: "Count them before I do", hold 3 s; then three frames, one at a time: 3.

**BeatSPE.**
1. The voluntary tree with its two frames; in each frame a small *Nash?* turns into a green tick.
2. `photo("selten")`, 1994, with the names Nash and Harsanyi beside it.
3. "Read it slowly": the tree; the path is already ticked; off the path a yellow light moves to the part nobody checked.
4. Pause. A small green circle inside a large one; the bluff (a red dot) in the ring between them.
5. The checklist as an object: the list of subgames, one line each, ticks; one line missing, and the red dot slips through the gap.

**BeatVoluntary.**
1. The small piece lifted out (last week's board) with three equilibria: 2, 1; 1, 2; and 2/3, 2/3.
2. Three times: the piece is replaced by its value on the *yes* branch and compared with 1.5: 2 > 1.5 go in; 1 < 1.5
   stay out; 2/3 < 1.5 stay out. Letters for the first two are written in full.
3. Pause. The second equilibrium: the unread line *football* glows; arrow to Chris, arrow back to Alex's first choice.
4. The trap: letters *no, then opera* and *football*. Hold 3 s for the viewer. Nash: tick (1.5 against at most 1). Inside the piece: opera
   against football, both want to switch: red, out.
5. Three Nash equilibria in a row, two pass; the failed one and a survivor end on the same 1.5, 1.5.
6. Two survivors compared as pairs of bars: 2, 1 and 1.5, 1.5: neither dominates. Answer: scissors around the oval.

**BeatCapacity.**
1. Two shops undercutting each other: price tags drop in turns to the cost. Then the assumption: one factory with a giant queue.
2. The demand line p = 100 − q with the wall at 60; "below forty" the price line drops under 40 and passes the wall.
3. Model `queue`: eight customers, the cheap shop serves six and shuts, two walk to the other. *residual demand 40 − p*.
4. Pause. Price 20: 20 units × 15 = 300 as a rectangle.
5. Both at 5: both earn 0. One goes to 6: 94 wanted, 60 served, 34 left × 1: 34 > 0. Tick, cross: not an equilibrium.

**BeatFourCases.** One square throughout, `p₁` across, `p₂` up, from 5 to 100, with the diagonal.
1. The square is drawn; two or three pairs of prices drop in as dots; cut into cases in grey.
2. Case 1: the corner; arrow from 5 to 6; 0 → 34. Case 2: the diagonal lights; at (10, 10) an arrow left to 9.5; 225 → 270.
3. Case 3: both off-diagonal regions with the lower price at 40 or more; the dearer firm's arrow jumps to just below its rival.
4. Case 4: the regions with the lower price under 40; the cheaper firm's arrow moves up towards the diagonal.
5. Pause. All four regions coloured, no gap: *no equilibrium in pure strategies*; `photo("edgeworth")` beside the square.
6. The proof as a list: case, who moves, to what price (three short columns), one line per case.

**BeatPriceDance.**
1. A price chart over time, two colours of steps: 22.5, just below, lower, down to about 10.1, then the jump back to 22.5; the
   cycle runs a second time.
2. While it falls: a margin bar shrinks; the alternative is drawn as a bar of 306, 17.5 units at 22.5.
3. Pause. The appendix market: one unit, prices up to 1, capacity 60%: two shops, bars of 0.6 and 0.4.
4. Price 1: serve 0.4, earn 0.4: a horizontal line at 0.4 across the chart. At a price p: two outcomes, sells 0.4 with
   probability F, 0.6 otherwise; the equation is solved line by line beside the chart, ending in F(p) = 3 − 2/p.
5. F is drawn from 2/3 to 1; then price tags are drawn at random from it, week after week: *full price*, *sale*.

### Group 3 — `scenes_g3.py`

**BeatLeader.**
1. Firm 1's plant is built (factory drawing, blue), firm 2 (orange) looks at it, then builds. Last week's 30 and 30, 900 each.
2. The plane q₁ across, q₂ up. For three values of q₁ firm 2's answer is a dot; then the whole line q₂ = (90 − q₁)/2
   is drawn through them. *the letter of firm 2*.
3. Step back: firm 1's dot slides along the line, not anywhere else.
4. The derivation beside the chart, one line at a time, each echoed by the dot: margin 90 − q₁ − q₂; the line put in the place of
   q₂; 45 − q₁/2; profit 45q₁ − q₁²/2; derivative 45 − q₁ = 0; q₁ = 45.
5. The dot stops at (45, 22.5); price 32.5; bars 1,012.5 and 506.25 against two grey bars of 900. Pause.

**BeatWriteItWhole.**
1. An empty answer sheet, hold 3 s for the viewer. Then *45* and *22.5* written on it, with a yellow question mark.
2. The profit of firm 1 against a FIXED 22.5: a hill with its top at 33.75 (1,139), higher than the value at 45 (1,012.5). Red.
3. The profit of firm 1 along the LINE: a hill with its top at 45. Green. Both curves meet at 45.
4. The equilibrium as letters: firm 1, *45*; firm 2, the whole line, drawn on its sheet as a small chart. "If it cut back": the dot moves left and firm 2 rises.
5. Pause. The bluff: a horizontal line at 30 (firm 2 announces); firm 1's best is 30: back at Cournot. Then a plant of 45 appears
   and firm 2 moves to 22.5: the bluff turns red.
6. Regret: after 22.5 the plant would like to shrink to 33.75; a lock on it: *commitment*. Hidden plant: both back to 30.

**BeatWhoGains.**
1. Two demand charts side by side (price 100 − Q, cost 10): 60 at 40, and 67.5 at 32.5; consumer triangles and
   profit boxes shaded as named.
2. Changes as bars up or down: firm 1 +112.5, firm 2 −393.75, buyers 1,800 → 2,278.
3. Totals 3,600 → 3,797; not a Pareto improvement: firm 2's face is sad. Pause; a third bar, 4,050 at a price equal to the cost.
4. Three questions as three doors or lamps: *an equilibrium?*, *who gains, who loses?*, *anything wasted?*; the first one lights without lighting the others.
   Then the visible plant (eye) = money, the hidden one = none.

**BeatMissiles.**
1. `drift(photo("excomm"))` for the question. Then the October tree with payoffs, on its words, whole words on the branches: 0, 0;
   10, −10; the oval; −5, −5; three times −100, −100.
2. "only put the endings in order": the four values on a vertical ladder for each side, best to worst.
3. Pause. Two letters with two lines each: 4 × 4; the 4 × 4 board (`cell` about (2.1, 0.95)) with sixteen cells and six green rings;
   some of them flash red: bluffs.
4. The three frames on the tree, one at a time: the last stage, the Soviet decision with everything after it, the whole tree. The last
   stage lights.

**BeatWarStage.** The 2 × 2 board, large, with the model `button` or two buttons at its sides.
1. Three red cells, one grey. The good cell: each side's switch is drawn as an arrow to −100, crossed: green ring.
2. The opposite corner: one side's switch leads to −100 again: 0 gained: green ring, red border.
3. Pause. "if I am sure you will press the button": the other side's button is down; my two choices both end in −100.
4. Bars −5 and −100 for both: the first Pareto dominates; *a different question*.
5. Two roads leave the piece: one from −5, one from −100.

**BeatBrink.** The October tree with payoffs, solved twice.
1. First history: the last stage folds into −5, −5. Soviet: −10 against −5: go on. American: 0 against −5: ignore. Green path = ignore.
   "Nobody fears": the threat is a paper tiger (a faded button).
2. Pause. Second history: the stage folds into −100, −100. Soviet: −10 against −100: back down. American: 10 against 0: escalate. Green path.
3. Pause. The ships sail, the missiles leave (`photo("quarantine")` may return, small).
4. The two letters in full: *escalate / doomsday*, *back down / doomsday*; the second lines glow, unread; when they are
   removed the tree loses its far end and a question mark stays on Khrushchev's node.
5. Six rings, four go out, two stay. Two answers side by side: the threat believed (yes) and not believed (no).

**BeatTwoParts.**
1. Two scales: what is left for the other side, bars at −5 and −100 below a line.
2. Would you do it when the moment comes: the button under a hand, or a torn letter.
3. The map: across *how much it hurts*, up *would you really do it?*; three points land: Chris's bluff bottom right, retreating together top left,
   the far corner top right in green.

**BeatEveryMonth.**
1. Calendar pages turn; two factories share 22.5 and 22.5; a letter each: *cheat once: 30 each, for ever*.
2. The endless tree as two kinds of rooms: *nobody has cheated*, *somebody has*; infinitely many dots sorted into two boxes.
3. First kind: bars of +127 once and −112.5 every month (a row that keeps going). Second kind: 30 against 30, best response, tick.
   The second check covered: half a proof.
4. Pause. One month: 112.5 against the gain 127: too small. One month of price war at 37.5 each: 450. Same width (one month), four times the height.

**BeatClose.**
1. The recap as the objects themselves: the tree and its oval; a letter; Nash's light on the path; the frames; the arrow from the end.
2. Pause. **The closing image** (below), built slowly.
3. Pause. Four habits as four drawings: the full letter; frames ticked, reached or not; a list of plans; a scale of who gains.
4. The books: chapter and section on two spines, the four exercise numbers.
5. A closed door, and £5bn in front of it.

## 3D models (`models/`)

| Model | Beat | Motion |
|---|---|---|
| `button` | `BeatWhyEverywhere`, `BeatWarStage`, `BeatTwoParts` | the lid opens (0–0.5), the button goes down (0.6–1) |
| `hat` | `BeatLetterOrCoin` | four letters go into a hat, one comes out |
| `coin-toss` | `BeatLetterOrCoin` | a coin is tossed and lands |
| `queue` | `BeatCapacity` | six customers go into the cheap shop, it shuts, two walk to the other shop |

## Photographs (Wikimedia Commons, credits in `assets/credits.json`)

`launch-site` (San Cristóbal, 14 October 1962), `excomm`, `kennedy-khrushchev`, `quarantine` (public domain); `selten` (CC BY-SA 4.0);
`zermelo`, `edgeworth` (public domain); `chess` (a tournament in the Netherlands, CC0: it illustrates tournament chess, not the
experiment). No photograph of Harold Kuhn was found under a free licence: his name and the year appear as text.

## Scope line

Left out, and where it belongs: computing mixed equilibria and the work-or-shirk mini case (both in this deck, both in the
Lecture 2 video); commitment as a strategic move and the Brexit negotiation (Lecture 4); repeated games beyond the one check in
`BeatEveryMonth` (Lecture 5); private information (Lectures 6 to 8). The deep narration goes further on every definition.

## Closing image

The October tree. In green, escalate and back down. Far to the right, *doomsday, doomsday*, glowing, with an arrow that climbs back to the Soviet
decision and another to the American one. **The branch nobody took decided the one they did.** It is the lecture in one
drawing: a tree, complete plans, a path, and what sits off the path holding it in place.

## Novelty line

The deck treats its five examples one by one. The video follows one character through all of them, the line of the letter
that nobody ever reads: Chris's answer to a call that never comes, Alex's plan for a game not entered, the follower's reply to outputs
never chosen, and a button nobody pressed.
