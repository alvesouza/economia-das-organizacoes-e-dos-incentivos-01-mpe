# Assessment style (MPE): rules for lists, mock exams and grading

Style specification for **Economia das Organizações e dos Incentivos (MPE Insper)**, adapted
from the `macro-1` style (Macroeconomia I, MPE). It is the single source of truth for
`/exam-gen` (generate list + answer key) and `/exam-grade` (grade the student's resolution).
Paired with the template `Listas/lista-exam.tex`.

## 1. Document structure

- Organized in **thematic blocks** (1 to 4). Each block maps to a set of topics and carries a
  point total (full mock exam: 4 blocks × 25 = 100 pts; a thematic list uses 1–2 blocks).
- Each block has, typically, **two questions**:
  - **Objective question** (10 pts): items **a) and b)** multiple choice (3 pts each, 4–5
    options, no penalty for errors) + items **c) and d)** **True/False** (2 pts each).
  - **Discursive question** (15 pts): one contextualized parent statement + sub-items **a), b),
    c)** (5 pts each), with a "Resolution:" space.
- In an **exercise list** the length is flexible (the student picks the scope); keep the same
  question anatomy.

### True/False rule (always on the cover/instructions)
T/F score $=\max\{0,\ \text{correct}-\text{wrong}/2\}\times$ item value. Blank items do not
count as wrong.

### Natural blocks in this course

| Block | Topics (`rules/`) | Theme | M&R |
|---|---|---|---|
| I | 01–03 (Aulas 1–5) | Organization, bargaining and efficiency (+ NEPKE) | Ch. 1–2 (+ Ch. 4 pp. 106–113, Ch. 5 pp. 140–149) |
| II | 04–05 (Aulas 6–8) | Coordination: market vs. management (+ Sears) | Ch. 3–4 (+ Ch. 6 pp. 192–194) |
| III | 06–07 (Aulas 9–12) | Bounded rationality, private information, adverse selection and signaling | Ch. 5 |
| IV | 08–09 (Aulas 13–16) | Moral hazard and incentive contracts (+ S&L crisis) | Ch. 6–7 |

Aula numbers follow the draft class plan (`Map/study-guide.md`); update them when the real schedule arrives.

## 2. Question taxonomy

- **Multiple choice (a, b):** direct application of a result or identification of a concept.
  4–5 options. Plausible distractors of the **same length** as the key (anti-guessing),
  reflecting common mistakes in organizational economics:
  - confusing **adverse selection × moral hazard** (hidden information before vs. hidden
    action after the contract);
  - confusing **signaling × screening** (who moves first: the informed or the uninformed party);
  - reading the **Coase theorem** without its conditions (zero bargaining costs, full
    information, no wealth effects);
  - confusing **Pareto efficiency × value maximization × fairness**;
  - claiming that **stronger incentives are always better**, ignoring the risk premium the
    agent demands;
  - treating **pooling** as separating, or believing a signal must be productive to work;
  - assuming market coordination is efficient **outside** the First Welfare Theorem's
    assumptions.
- **True/False (c, d):** test **false converses** and conceptual traps (e.g. "education
  raises wages in a signaling equilibrium" is T; "education raises productivity in a
  signaling equilibrium" is F in the pure Spence model; "full insurance is optimal under
  moral hazard" needs observable effort). One claim per item, no ambiguity.
- **Discursive (a, b, c):** increasing progression: set up the problem (agents,
  information, timing, contract space) → solve/derive (participation and incentive
  constraints, equilibrium, optimal contract) → interpret (efficiency, organizational design,
  policy). Each sub-item tests a distinct aspect of the same scenario.

### Conceptual questions (every list and mock exam)

Computation alone does not show that the student knows when a model applies. Every list and mock
exam includes conceptual questions of these four kinds:

1. **The theory and its concepts, asked directly.** State a definition or result precisely and
   explain what it means; say why it holds (the idea of the proof) and what each assumption does;
   distinguish neighbouring concepts with an example that separates them (strict and weak
   dominance, IESDS and rationalizability, Nash and subgame-perfect equilibrium, strategy and
   action, Pareto optimality and equilibrium); say which implication holds and give a
   counterexample to its converse. Ask for understanding, not a memorized sentence.
2. **Design an experiment.** How would you test this prediction, in class, in the lab, in the
   field or with observational data? The answer names the participants and how they are matched,
   the choices and what each one observes, the payments (and how they induce the model's payoffs),
   the treatment and the control, the outcome measured, the result the theory predicts, and the
   result that would reject it.
3. **Works or fails.** Given a design or an observed outcome, does it test the theory, and does
   the outcome agree with it? If not, is the cause the design (payments that do not induce the
   payoffs, leaked information, repeated matching, instructions not understood, confounding,
   selection, too little data) or the theory (an assumption that does not hold for these people)?
   How would you tell the two apart?
4. **What is missing.** A setting or argument omits or violates one ingredient (common knowledge,
   rationality, observability of a move, commitment, simultaneity, a payoff that matters to the
   player, a feasible action, finiteness, a tie-breaking rule). Name it, say exactly which step of
   the argument breaks, what can still be predicted, and what would restore the result.

Rules:
- **Amount.** Up to 30% of the points of a mock exam or generated list: aim for 30%, never go
  above it, and never below 20%. All four kinds present, and at least one conceptual item per
  block. With fewer than three blocks, at least two kinds, one of them kind 1. One discursive
  sub-item can carry a kind; a full question is better for kind 2.
- **Lecture first.** Take the setting from the lecture when possible: its in-class games, mini
  cases, examples and applications. Say which in the `Ref:`. Use another setting only when the
  lecture offers none for that topic.
- **Tied to a result.** Each question names the definition, proposition or equilibrium at stake.
  "Discuss the limitations of the model" is not a question; "which step of the IESDS argument fails
  if firm B does not know firm A's payoffs?" is.
- **One defensible answer.** Objective items have one correct option, and the distractors are real
  confusions (blaming the theory for a bad design, calling one deviating player a rejection,
  naming an assumption the result does not use). Discursive items have a rubric that scores each
  element above separately and says which alternative answers also earn full marks.
- **No invented evidence.** A hypothetical experiment or outcome is labelled hypothetical. A real
  study or finding is cited from a source that was read; never quote results from memory.
- **Lists of real book exercises.** Use the books' own conceptual exercises first, verbatim. If a
  kind is still missing, add original questions in a separate closing block, each marked
  `Origin: original question on <topic>, built on <lecture slides / section>`. This rule is the
  standing permission for that block; a topic with no exercise at all still needs the question to
  the user first.

*Why:* a student can solve for an equilibrium and still not know what evidence would contradict
it, or which assumption the result depends on.
*Check:* the final report lists the conceptual items by kind, with their share of the points and
the lecture setting each one uses.

**Settings from this course's lectures** (check the slides for the exact wording; extend the table
as lectures are used):

| L | Setting in the slides | Experiment | Works or fails | What is missing |
|---|---|---|---|---|
| 1 | Grade game, played in class with random anonymous pairs | Run it with payments: how to make money equal the payoff matrix | Many pick the dominated letter: selfish-payoff model wrong, or grades of the pair matter to them? | Payoffs are stated as grades, not utilities: dominance cannot be claimed yet |
| 1 | Pharmacies on a 7-block avenue | Let pairs choose blocks once, then again with new partners: do choices move to block 4? | Choices of 3 or 5: which round of elimination was not reached? | One chain does not know the other is rational; or prices are also chosen |
| 1–2 | Prisoner's dilemma | One-shot with strangers against fixed pairs | Cooperation in fixed pairs does not reject the one-shot prediction | Confessing has a cost outside the matrix |
| 2 | Battle of the sexes | Does a message before play change coordination? | Pairs miscoordinate: does that contradict Nash equilibrium? | Nothing in rationality selects one of the equilibria |
| 2 | Cournot and Bertrand | Price-setting with two sellers against three | Prices stay above cost: repetition, price units, or capacity? | Capacity limits remove Bertrand's pure equilibrium (Lecture 3) |
| 3 | "Work or shirk?" monitoring | Vary the monitoring cost and measure shirking | Cheaper monitoring lowers shirking but leaves the monitoring rate unchanged: which player's indifference explains each? | Monitoring is seen before the choice: the game is no longer simultaneous |
| 3 | Sequential battle of the sexes (the 4:45 call) | Compare the call with no call | The second mover refuses to follow: spite, or payoffs not induced? | The call cannot be verified: the first move is not observed |

## 3. Contextualization (hallmark of the style)

- **Every** question is anchored in a **plausible, current Brazilian scenario**: a real
  institution, indicator or episode, such as executive compensation at listed companies (CVM
  disclosures), bank regulation and deposit insurance (Banco Central, FGC), health plans and
  ANS, used-car and insurance markets (SUSEP), public procurement and concessions,
  franchising, platform work, organ donation (SNT), public-sector career design, or the 2008
  crisis as read in Giambiagi & Garcia. The context is the shell; the core is the course's
  model.
- Numeric parameters **chosen to give clean closed answers** (CARA utility, normal noise,
  quadratic effort cost, two types). Declare "illustrative values" when convenient.
- Do not confuse institutional realism with theoretical extrapolation: **course models only**
  (see `CLAUDE.md`, "Scope — do not extrapolate").

## 4. Solution format (answer key)

- **Objective:** `Answer: X` + 1–3 lines of justification (calculation or concept).
- **Discursive:** numbered sequence **"Step — title. text."** (setup → derivation → result →
  check). Include:
  - **Economic intuition.** A short paragraph with the "why".
  - **Ref:** bibliographic anchor (chapter + section, and page when `Map/` has it).
  - **Grading rubric.** Points per step, with:
    - **Caps for conceptual errors** (e.g. "omits the participation constraint → max. 2 pts
      on the sub-item"; "treats effort as observable in a moral-hazard question → max. 1 pt";
      "separating equilibrium without checking the low type's incentive constraint → max.
      half").
    - **Light penalties** for arithmetic slips with the correct method ($-1$ pt).
    - **Non-cumulativity:** conceptual caps override light penalties (they do not add up).
  - **Residual risk** (optional): a common trap / ambiguity in the statement to avoid.
- **Graphs.** Much of the course reads graphically (indifference curves in the signaling
  diagram, the Edgeworth box, the bargaining frontier, the incentive–insurance trade-off). The
  rubric scores **labelled axes, named curves and the equilibrium point** separately from the
  verbal conclusion.
- **Statement before solution (every solution file and answer key).** Each exercise's solution
  opens with the exercise's full statement (source line included, §5), and each item's solution
  opens with a verbatim replica of that item's statement: (a) statement → (a) solution →
  (b) statement → (b) solution. This holds in separate solution files too. A pointer such as
  "see Exercise 3" or "Tadelis 4.5, p. 77" does not replace the statement. Set the replica apart
  visually (a quote block in Markdown, a statement box in LaTeX).
  *Why:* a solution read without the question beside it forces the reader to flip back to the list
  or the book for each item, and a misread item hides when its own wording is not next to the answer.
  *Check:* in every solution file, each `(a)`, `(b)`… answer is preceded by the item's statement text.
- **Equations, notation and layout (every solution).**
  1. Number every equation a later step uses (`\label`/`\eqref`, or `(1)`, `(2)`... in
     Markdown) and name the source at each step: "Using (2) and (4)...", "Substituting (7)
     into (5)...", "Dividing (3) by $p$...". Equations of the statement keep the statement's
     numbers. *Why:* a step that does not say where its terms come from cannot be checked
     line by line; the reader has to reverse-engineer it.
  2. Open each solution with a **Notation** list: every variable and parameter, what it
     means, and its admissible range. Define any new symbol on the line where it first
     appears. *Why:* the same letter means different things across topics ($\sigma$ is a
     mixed strategy in Tadelis Ch. 6 and a standard deviation in the risk-sharing models).
  3. One operation per displayed line. Use display equations, not long inline chains, with a
     short sentence between displays saying what was done. *Why:* clustered math hides the
     step where an error happens.
  4. Show every substitution as its own line: write the receiving equation with the substituted
     expression in place, in parentheses, before simplifying. With (1) $A=B+C$ and (2) $B=2A$,
     "substituting (2) into (1)" gives $A=(2A)+C$ on one line, and only the next line gives
     $C=-A$. *Why:* jumping from the cited equations straight to the result hides the one line a
     reader needs to check the substitution, and sign and exponent errors live there.
     Plugging in numbers is a substitution too: show the numbers in place, then the result,
     e.g. $VA_B=(1000)-(600)$, then $=400$. The displayed arithmetic must reproduce the printed
     result: carry enough decimals that the shown operation gives the stated value (not
     $-0.6365-(-0.6460)$ printed as $0.00946$), and keep any check script asserting that value.

## 5. Use of the bibliography (mandatory)

Anchor content and references in the course books, through `Map/` and `rules/` when they exist:

- **Milgrom & Roberts (1992)**: the **floor** (chapter/section in every question).
  In `Livros/` (sections and printed pages: `Map/books-index.md`). Cite `Ref: M&R Ch. N,
  "<section>", p. NNN`; never invent a section number. Its *Food for Thought* items are the
  model for discursive questions.
- **Mas-Colell, Whinston & Green (1995)**: formal depth: 9.AA (bargaining), 13.B–D (adverse
  selection, signaling, screening), 14.B–D (principal–agent), 16.C (First Welfare Theorem).
- **Varian, *Intermediate Microeconomics with Calculus* (2014)**: intuition and intermediate-level
  exposition (Ch. 12, 30, 32, 33, 35, 38). The syllabus cites the 8th ed. of the non-calculus
  book: cite the local edition and say which it is.
- **Cabral (2017, 2nd ed.)**: firm boundaries and agency (§3.3–3.5), market failure (Ch. 5),
  vertical relations (Ch. 13).
- **Giambiagi & Garcia (2010)**: Brazilian and 2008-crisis context: Cap. 7 (incentives),
  Quadro 8.1 (S&L), Cap. 16 (Sadia). Essays only, no exercises.

**Book questions used in a list, mock exam or practice plan** (global rule "Exercise lists
built from real exercises"; this paragraph adds detail and drops none of it). Each exercise block:

1. **Opens with its source line:** author (year), title, chapter, exercise number and name,
   printed page with the PDF page in brackets (`p. 77 [PDF 95]`, offsets in
   `Livros/book-registry.json`), whether the source gives the answer (e.g. "worked answer in
   the book", "answer in the MWG solutions manual", "no answer in the book"), and
   "reproduced verbatim".
2. **Reproduces the statement completely**, with everything needed to solve it: every part
   (a), (b)…, every number and data table, the values of any figure the question reads from
   (crop the figure to `Listas/figures/` or rebuild it as a table), and any earlier exercise,
   example, equation or table it refers to ("Repeat Exercise 6 with…", "the game in
   Figure 9.2"), copied into the same block under its own source line.
3. **Keeps the source's wording.** No paraphrasing or trimming. Allowed edits only: math
   re-typeset in LaTeX, tables rebuilt, hyphenation and line breaks undone, margin notes that
   are not part of the problem dropped.

Mark anything added or changed ("Added parts (not in the book)", "numbers changed", "items
(a)-(c) only", "note: not in the book"). Take the text from the PDF, checked against the
rendered page image, not from the `.md` conversion, which garbles spacing, tables and glyphs.
When the source has no exercise (an article section), say so in the source line and write the
statement as your own. *Why:* the lists are studied away from the books; a list that says
"Tadelis 4.5, p. 77", or that sends the reader back for a missing table or a referenced
problem, cannot be worked where it is read, and a paraphrase silently drops conditions.
Questions you create stay original: do not disguise a book exercise as your own.
Use `Map/` for topic weights and for pages in the `Ref:` lines.

## 6. LaTeX conventions

- Template: `Listas/lista-exam.tex`. A single `.tex` with `\ifsolucoes`:
  - `\solucoesfalse` → **blank list** (space to solve).
  - `\solucoestrue` → **answer key + rubric** (same file).
- Macros: `\bloco`, `\questao`, `\alternativas`, `\gabarito`, `\resolespaco`, `\passo`,
  `\intuicao`, `\refbib`, `\rubrica`; solution blocks inside the `sol` environment (excluded
  from the blank list via the `comment` package).
- **Global copyable-PDF rule:** the preamble already has `\usepackage{lmodern}` and
  `\usepackage{cmap}` after `fontenc`. Compile with `pdflatex` (2×) and check `pdffonts`
  (all **Type 1**, never Type 3).
- Math in `$...$`/`$$...$$`. Never a bare `$` for currency (write "120 reais").
- Graphs in **TikZ/pgfplots** (signaling diagram, bargaining frontier, Edgeworth box), never
  a raster image.

## 7. Anti-patterns

- Do not extrapolate beyond the course (check `CLAUDE.md`). In particular: no general
  mechanism design (MWG 23), no M&R Parts V–VII unless a lecture brings them, no IO models
  beyond what coordination needs.
- **Formatting anti-guessing:** the key cannot systematically be the longest, nor the only
  one with parentheses/formula/example. Write distractors at the same level of detail and in
  the same style as the key (parentheses, hedges, symbols, units), sometimes longer,
  sometimes shorter. The only thing that distinguishes the key is being true, never its
  format. Vary the key's position (do not fix A).
- **Majority-vote guessing.** If every distractor changes exactly one feature of the key, the
  key is the feature-by-feature majority of the options and can be found without the
  content: at least one distractor per item combines two named mistakes. Check the correct
  letters across the whole list too (every letter used, no repeating pattern), above all
  when different blocks were written separately.
- T/F without a trap = weak question; prefer converses and assumptions that "break".
- A solution without a rubric and without intuition is incomplete.
- A contracting question that does not state **what is observable and verifiable** (effort,
  output, type) and **the timing** (who offers, who moves first) is ambiguous. Always state both.

## 8. Graduate level (opt-in for lists and mock exams)

Chosen in `/exam-gen` Step 3 (*Graduate level* depth, *Graduate* math complexity). The
anatomy of §1–§4 stays (blocks, objective + discursive, rubric, intuition, `Ref:`); the bar
moves.

**Scope.** The syllabus does not grow: the exclusions of §7 and `CLAUDE.md` hold. What rises is
the mathematics applied to the course's own models. In this mode MWG 9.AA, 13 and 14 are the
main source of ideas. *Why:* a harder list that changes the topics trains for an exam the
student will not sit.

**Symbolic by default.** Graduate lists and mock exams are posed and solved in parameters
(risk aversion $r$, noise variance $\sigma^2$, discount factors $\delta_i$, type productivities
$\theta_L<\theta_H$, with their admissible ranges), without calibrated numbers: answers are
closed forms, conditions, signs, orderings and limits; multiple-choice options are
expressions or conditions; a result with no closed form is characterized (existence,
uniqueness, monotonicity, bounds) and proved. The Brazilian context stays as narrative.
`/exam-gen` asks whether to include numbers; only on an explicit yes do items add calibrated
values, numeric sensitivity tables and numbered axes.

**Questions.**
- Every discursive question starts from **primitives** (preferences and risk attitudes,
  technology, information structure, timing, contract space). The student derives what an
  intermediate list would hand over (participation and incentive constraints, the optimal
  contract, the separating condition, the subgame-perfect split) and then uses it.
- General forms come before special cases: general $u(w)$ before CARA, general cost $c(e)$
  before quadratic, $n$ rounds before the infinite horizon. Distractors and traps come from
  applying the special case where it fails.
- Each block contains at least one item of each kind: a **proof** ("show that", existence,
  uniqueness, the sign of a derivative); a **characterization** (which constraints bind,
  the set of separating equilibria, the Intuitive Criterion selection); a **limit or
  knife-edge case** ($r\to0$, $\sigma^2\to0$, $\delta\to1$, $\theta_H\to\theta_L$); a
  **quantification** in closed form (agency cost, information rent, welfare loss from
  signaling; calibrated numbers only when opted in).
- Objective items need three or more derivation steps or a trap only the general case
  reveals; none is answerable by plugging into a memorized formula.
- **Cross-topic questions.** Every discursive question chains at least two course topics
  inside one model (adverse selection × moral hazard, bargaining × efficiency, market vs.
  management × incentive design, moral hazard × deposit insurance). Name the topics in the
  question's heading. At least two objective items per block also cross topics.
- **Integrative questions.** Each graduate list has an integrative block, and each block of a
  graduate mock exam has at least one integrative question: one model in which three or more
  topics from at least two blocks cross. Name the topics in the heading.
- **No answer in the statement.** Ask to find, characterize or determine; do not print the
  formula to be proven, except when the result has a name the student should recognize.
- **Parameter analysis in every discursive question**: (i) the sign of each comparative
  static, proved; (ii) a table of those signs (results × parameters); (iii) limiting and
  knife-edge values; (iv) the economic reading of each change.
- **Graphs where the model is read graphically, not in every question.** Each block has at
  least one sub-item that asks the student to draw, and at most half of the sub-items do. The
  answer key draws it in TikZ/pgfplots from the model's own equations.
- Discursive questions have four or five sub-items **a)–e)**: set up → derive → characterize
  → quantify → parameter analysis.

**Solutions.**
- Rebuild each model from its primitives every time: state the problem, the constraints, the
  Lagrangian or the substitution used, every FOC (with what the multiplier means), then solve.
  No step is "it can be shown".
- Each step says what it uses ("from the incentive constraint (2) and participation (3)").
- An independent script (`Listas/<list>-check.py`) verifies every result and aborts on a
  mismatch (sympy closed forms; signs, limits and orderings at many random admissible
  parameter draws; every distractor differs from the key).
- **Length: 10 to 15 pages of answer key per list.** Below 10, add questions (integrative ones
  first), never pad the prose; above 15, cut questions, never steps.

**Rubric.** Score the setup and each derivation step separately. Caps: a special-case result
used in the general case (max. half the item); a result the item asks to derive that is
quoted instead (max. a third); a binding-constraint, sign or limit claim without proof (0 for
that line); a parameter analysis that lists signs without proving them or reading them
economically (max. half the item); a cross-topic question answered inside one model only
(max. half the item). A requested graph is scored on its own lines: axes and labels, each
curve, the equilibrium point, and the reading off it; a graph contradicting the student's
algebra loses the graph points.

## 9. Study-roadmap PDF and practice-plan solutions (every exercise list)

- After building any exercise list, ask the user whether to split its study roadmap into a
  PDF. This covers `/exam-gen` lists and mock exams, and `/exercise-plan` practice plans built
  from existing book exercises. Ask once, at the end, after the list exists; it is never a
  silent default in either direction.
  *Why:* the roadmap lists reading pages and exercise pages scattered across several book
  PDFs; without the extracted PDF the student re-finds each page by hand, and generating it
  unasked costs a build the student may not want.
  *Check:* the final report of every list ends with this question (AskUserQuestion), and a
  "yes" produces `/study-pack <roadmap file>`.
- On "yes", run `/study-pack` on the file that carries the roadmap tables (an `/exercise-plan`
  file already does; for an `/exam-gen` list, first write the reading and roadmap tables of the
  `/exercise-plan` format to `Listas/roteiro-<topic>.md`).
- After building an `/exercise-plan` practice plan, also ask whether to write the solutions of
  its exercises as a PDF, in the same AskUserQuestion call as the roadmap question.
  *Why:* a practice plan points to book exercises whose answers are not in M&R, Cabral or MWG,
  so without solutions the student cannot check the work; writing 30 solutions unasked is a
  long build the student may not want. (`/exam-gen` lists already ship their answer key.)
  *Check:* the plan's final question offers both PDFs; a "yes" produces
  `Listas/pratica-<topic>-solutions.pdf`.
- On "yes", solve every exercise of the plan with `/solution` in plan order, put the full statement
  before each solution and each item's statement before that item's solution (§4), and compile one pdflatex PDF (lmodern + cmap) from
  `Listas/pratica-<topic>-solutions.tex`, with a check script for every computed number.

## 10. Theory notes and theory map (every solved list, problem set or project)

- Whenever exercises are solved (a practice plan's solutions, an `/exam-gen` list, a course problem
  set, a homework, a case or project with worked answers), also write its **theory map**
  `Listas/theory/maps/<list>.md`: one block per question, in the block format of
  `Listas/theory/00-index.md`, naming the concept and math notes (and their sections) the solution
  uses and saying, part by part, how each enters: the method, never the result.
  *Why:* a solution shows what was done but not which theory licensed each step; without the map the
  student cannot tell which result to revise when a step fails to make sense, nor find every
  question that trains a given result.
  *Check:* `python Listas/theory/build_theory_links.py --check` reports no broken link and no
  practice item without a block.
- A concept or math step the catalog lacks gets a new note (or a new section) in
  `Listas/theory/concepts/` or `math/`, added to the catalog first. Notes derive every step down to
  basic calculus (each algebra or calculus move on its own line, with its justification and a link
  to the math note that builds it from the definition), use generic illustrations, and never solve
  a list exercise.
  *Why:* a map that links to a note skipping steps sends the student to the same gap the solution
  had; an illustration taken from a list leaks that list's answer.
- Then run `python Listas/theory/build_theory_links.py`: it refreshes the "Used in" section of every
  note, the "Theory used" line under each item of the `Listas/pratica-*.md` lists, and the maps of
  lists that reprint already-mapped exercises (keyed by the `<!-- ex: slug -->` line).
- The same holds without being asked: it is part of delivering solutions, not an optional extra.
  Ask only when the user explicitly declines notes for that list.
