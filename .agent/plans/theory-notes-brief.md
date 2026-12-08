# Brief for agents: theory notes and theory maps for the lists

Plan: `.agent/plans/theory-notes-for-lists.md`. Catalog and map block format:
`Listas/theory/00-index.md` (read it first; it is the contract).

## Common rules

- Write in **English**. Quotes from Portuguese sources stay in Portuguese. Math in `$...$` /
  `$$...$$`; never a bare `$` for currency (write `\$5` or "USD 5").
- Link with vault-root Obsidian links: `[[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|label]]`.
  The text after `#` must be a catalog heading **verbatim** (the build script fails otherwise).
- Edit **only** the files you are assigned. Do not touch lists, solutions, `Notas/`, rules.
- **No solutions.** Never state an exercise's numerical result, equilibrium, threshold, final
  answer, or which option is right. Notes never use a list exercise as an illustration.
- Do not invent book pages: take section names and pages from `Map/books-index.md`.

## Notes agents (math/ and concepts/)

File: `Listas/theory/<folder>/<note>.md`. Layout:

```markdown
---
tags: [theory, concept]        # or [theory, math]
date: 2026-12-05
---

# <Title from the catalog>

<One paragraph: what this tool is for and the kind of question that calls for it.>

**Prerequisites:** links to math notes (and earlier concept notes).
**Lecture notes:** links to the overlapping `Notas/LNN/...` notes (find them in `Notas/00-index.md` and the unit maps).
**Books:** section and pages, from `Map/books-index.md`.

## <Catalog heading 1>
...
## <Catalog heading k>
...
## Used in
<!-- used-in:start -->
_Filled by `Listas/theory/build_theory_links.py`._
<!-- used-in:end -->
```

The `##` headings are exactly the catalog's, in catalog order, and no others (use `###` inside a
section). Every section contains:

1. **Statement**: the definition or result, formally, every symbol defined.
2. **Intuition**: 2–4 sentences.
3. **Derivation**: every algebra and calculus step on its own line with its justification (e.g.
   "expand the product", "differentiate term by term: power rule", "divide both sides by $2b>0$, the
   inequality keeps its direction"), down to the basic rules. Cite the math note section for each
   non-trivial step. Never skip "it is easy to show". Math notes build each rule from its definition
   (the derivative from the difference quotient, the power rule from expanding $(x+h)^n$, the geometric
   sum from $S-\delta S$, Bayes' rule from the definition of conditional probability, etc.).
4. **Generic illustration**: worked fully, symbolic or with numbers that do not come from any list
   exercise.
5. **Recognize it when**: the cues in a statement that call for this section.
6. **Common mistakes**.

Audience: a master's student in economics who knows the ideas but has forgotten calculus. Depth over
brevity: a concept note typically runs 300–600 lines.

Report back: files written with line counts, and any heading you think the catalog lacks (do not
add it yourself).

## Map agents (maps/)

For each question of your list(s): read the statement and the worked solution, list every concept
and math step the solution uses, and write one block in the format of `00-index.md` ("Block
format"). File: `Listas/theory/maps/<name>.md`:

```markdown
---
tags: [theory, map]
date: 2026-12-05
---

# Theory map · <list name>

<One sentence: which list, where the statements and the solutions are.> Index: [[Listas/theory/00-index|theory index]].

<blocks, in item order>
```

- **Heading**: for `pratica-lecture-NN.md`, the item's own heading text without `####` (e.g.
  `## 6. Tadelis 4.5`); for PS and `.tex` exam-style lists, `## Question N`.
- **`<!-- ex: slug -->`** on the line after the heading. Slug: book-chapter-exercise in lowercase:
  `tadelis-4-5`, `gibbons-1-2`, `munoz-garcia-1-13` (chapter from the source line even when the
  heading omits it), `mwg-8-b-4`, `cabral-7-13`, `mr-8-math-4` (M&R Ch. 8 Mathematical Exercise 4),
  `mr-8-fft-3` (Food for Thought 3); PS: `ps1-q3`; exam-style lists: `lista-lecture-01-q2`,
  `lista-aulas-01-02-q5`.
- **Statement / Solution**: link to the list item (md lists) or name the file and question (PDF/tex);
  give the solution file path (find it with grep: `pratica-lecture-NN-solutions/` has `main.tex`,
  `sol-*.tex` or `itemNN.tex`, and `stmt/`).
- **Theory used / Math used**: links to catalog sections, deduplicated, in order of first use.
  Include the math steps actually performed (FOC, solving a linear system, geometric sum, Bayes,
  integrals, inequality manipulation...).
- **How the theory enters (method, no answers)**: one bullet per part (a), (b)...: the concept and
  section applied, the object it is applied to, why its conditions hold here, and the math step that
  carries it out. E.g. "(b) each firm's profit is a quadratic in its own quantity, so its best
  response comes from the first-order condition (C06 · Best-response functions..., M01 power rule,
  M02 FOC; concavity checked by M02 SOC); the two best responses are linear, so the equilibrium is
  their intersection (M03 substitution)". Never give the value, the equilibrium, the threshold or
  the conclusion.
- **Trap**: the mistake the question is built to catch (one line).
- If the solution needs a concept the catalog lacks, link the closest section and report it.

Report back: map path, number of blocks vs. number of items in the list, missing concepts.
