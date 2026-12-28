"""Build the 30-item exam-review list from the real-exercise blocks, statements unchanged.

Reads `Listas/lista-reais-lectures-01-05/block{1..9}.tex` (the single source of the 90 rated
items), keeps the items listed in SELECTION verbatim, and writes
`Listas/lista-exam-review/items.tex`: one `\\origin{...}` line (the list the item comes from)
before each item, the item exactly as the block prints it, lecture headings between groups.
It also writes `Listas/lista-exam-review/rows.tex`, the macro `\\examrows` with the table rows,
copied from the `\\rownum{n}` rows of the block preambles with the exam number and origin columns added.
For the solutions it writes `Listas/lista-exam-review/solutions/<slug>.tex`: a copy of
`lista-reais-lectures-01-05-solutions/sol-<slug>.tex` with the full item in an `examstmt` box after
the heading, and each part's statement in a `partstmt` box before that part's solution
(rules/00_estilo_avaliacao.md §4, "Statement before solution"). The shared sol files are not edited.

Usage:  python Listas/make_exam_review.py
Fails loudly if a block does not split into ten items, a selected row is missing, or a solution's
part marks `\\textbf{(x)` do not match the statement's parts one to one.
"""
import re
import sys
from pathlib import Path

LISTAS = Path(__file__).resolve().parent
BLOCKS = LISTAS / "lista-reais-lectures-01-05"
OUT = LISTAS / "lista-exam-review"

# Combined-list numbers (All#) per lecture; order and rationale in .agent/plans/exam-review-30.md.
SELECTION = {1: [6, 7, 8], 2: [16, 17, 18], 3: [25, 27, 30], 4: [34, 37, 38],
             5: [45, 46, 48, 49], 6: [56, 57, 58, 60], 7: [64, 67, 68, 70],
             8: [77, 78, 80], 9: [85, 87, 88]}
TITLES = {1: "Static games I: dominance and iterated elimination",
          2: "Static games II: Nash equilibrium and mixed strategies",
          3: "Dynamic games: extensive form, backward induction, SPE",
          4: "Credible threats and subgame perfection",
          5: "Repeated games and bargaining",
          6: "Bargaining and Bayesian games",
          7: "Adverse selection, PBE and signaling",
          8: "Auctions",
          9: "Mechanism design and screening"}
SEP = re.compile(r"^% -{20,}\s*$", re.M)
PRACTICE = re.compile(r"\\texttt\{Listas/(pratica-lecture-0\d)\.md\}, item (\d+)")
ROW = re.compile(r"^\s*(?:L\d+)?\s*&\s*\\rownum\{(\d+)\}\s*&(.*)\\\\\s*\}?\s*$", re.M)
SOLS = LISTAS / "lista-reais-lectures-01-05-solutions"
FRAG = re.compile(r"\\stmtfrag\{(\d+)\}\{(\d+)\}")
LISTENV = re.compile(r"\\(begin|end)\{(partes|enumerate|itemize)\}|\\item\b")
# Blocks 1-5 letter parts with `partes`; pandoc fragments with enumerate + \alph labels.
# Hand-written blocks may use enumitem labels instead: [label=(\alph*),...].
ALPHA = re.compile(r"\s*(?:\\def\\labelenumi\{\(?\\alph|\[label=\(?\\alph\*)")
# Pandoc splits a lettered list at intervening text; the rest restarts with \setcounter{enumi}{k}.
RESUME = re.compile(r"\s*\\def\\labelenumi\{\(?\\alph[^\n]*\n\s*\\setcounter\{enumi\}")
# Part headings that open a paragraph: Muñoz-Garcia's \textbf{Part (a)}, MWG's \textbf{(a)}.
PARTHEAD = re.compile(r"(?<=\n\n)\\textbf\{(?:Part )?\(([a-z])\)\}")
# Where an item's own statement ends.
TAIL = re.compile(r"\\end\{quote\}|\\resolespaco|\\begin\{referencia\}|\Z")
# \begin{exsol}{..}{..}{..}{..}, 4 arguments (5 in the 01-04 list), at most one level of inner braces.
EXSOL = re.compile(r"\\begin\{exsol\}(?:\{(?:[^{}]|\{[^{}]*\})*\}){4,5}")
SOLMARK = re.compile(r"\\textbf\{\(([a-z])\)")


def items(block: int) -> list[str]:
    """Return the ten items of one block, each from its separator line to the next."""
    text = (BLOCKS / f"block{block}.tex").read_text(encoding="utf-8")
    parts = SEP.split(text)[1:]
    if len(parts) != 10:
        sys.exit(f"block{block}.tex: expected 10 items, found {len(parts)}")
    return [p.strip() + "\n" for p in parts]


def origin(lecture: int, k: int, comb: int, body: str) -> str:
    """The 'originally from' text: per-lecture list, combined list and practice list, if any."""
    s = (rf"\texttt{{lista-reais-lecture-0{lecture}.pdf}}, Exercise~{k} "
         rf"(= item~{comb} of \texttt{{lista-reais-lectures-01-09.pdf}}; "
         rf"solution in \texttt{{lista-reais-lecture-0{lecture}-solutions.pdf}})")
    m = PRACTICE.search(body)
    if m:
        s += rf"; statement first transcribed in \texttt{{{m.group(1)}.md}}, item~{m.group(2)}"
    return s


def rows() -> dict[int, str]:
    """Map All# -> the columns after \\rownum{} in the block preambles' selection rows."""
    found = {}
    for f in sorted(BLOCKS.glob("preamble*.tex")):
        for m in ROW.finditer(f.read_text(encoding="utf-8")):
            found[int(m.group(1))] = m.group(2).strip()
    return found


def resolve(item: str) -> str:
    """The item with each \\stmtfrag replaced by the practice-list fragment it inputs."""
    return FRAG.sub(lambda m: (LISTAS / f"pratica-lecture-{m.group(1)}-solutions/stmt/"
                               f"item-{m.group(2)}.tex").read_text(encoding="utf-8"), item)


def parts(item: str) -> list[str]:
    """The statement of each lettered part (a), (b)... of an item, in order; [] if it has none.

    Takes the first lettered list to close (the item's own, before any referenced material) and its
    continuations, else `\\textbf{Part (x)}` or `\\textbf{(x)}` paragraphs. Text between a list and its
    continuation goes with the part before it if that part ends in a colon, else with the next one."""
    text = resolve(item)
    stack, found, closed = [], [], 0
    for m in LISTENV.finditer(text):
        if m.group(1) == "begin":
            stack.append((m.group(2), m.end(), []))
        elif m.group(1) == "end":
            env, start, marks = stack.pop()
            if marks and (env == "partes" or ALPHA.match(text, start)):
                if found and not RESUME.match(text, start):
                    break
                ends = [a for a, _ in marks[1:]] + [m.start()]
                new = [text[b:e].strip() for (_, b), e in zip(marks, ends)]
                if found:
                    between = text[closed:text.rindex(r"\begin{", 0, start)].strip()
                    if found[-1].endswith(":"):
                        found[-1] += "\n\n" + between
                    else:
                        new[0] = (between + "\n\n" + new[0]).strip()
                found, closed = found + new, m.end()
        elif stack:
            stack[-1][2].append((m.start(), m.end()))
    if found:
        if found[-1].endswith(":"):  # its sub-steps are printed as a separate list after it
            tail = TAIL.search(text, closed)
            found[-1] += "\n\n" + text[closed:tail.start()].strip()
        return found
    heads = list(PARTHEAD.finditer(text))
    if heads:
        tail = TAIL.search(text, heads[-1].end())
        ends = [h.start() for h in heads[1:]] + [tail.start()]
        return [text[h.end():e].strip() for h, e in zip(heads, ends)]
    return []


def solution(slug: str, item: str) -> str:
    """sol-<slug>.tex with the full item after the heading and each part before its solution."""
    return weave(SOLS / f"sol-{slug}.tex", item, "make_exam_review.py")


def weave(path: Path, item: str, script: str) -> str:
    """The solution file `path` with the full `item` after its heading and each part's statement
    before that part's solution; `script` is the generator named in the header comment.

    Exits if the file has no exsol heading or its part marks differ from the statement's parts."""
    name = path.name
    sol = path.read_text(encoding="utf-8")
    head = EXSOL.search(sol)
    if not head:
        sys.exit(f"{name}: no \\begin{{exsol}} heading")
    ps = parts(item)
    s = sol.index(r"\solution", head.end())
    e = sol.index(r"\interp", s)
    first = {}
    for m in SOLMARK.finditer(sol, s, e):
        first.setdefault(m.group(1), m.start())
    letters = "abcdefghij"[:len(ps)]
    if not ps and set(first) == {"i"}:  # roman steps (i), (ii) of an unlettered statement
        first = {}
    if set(first) != set(letters):
        sys.exit(f"{name}: solution marks ({''.join(sorted(first))}) "
                 f"!= statement parts ({letters})")
    for letter in sorted(first, key=first.get, reverse=True):
        box = (f"\\begin{{partstmt}}{{{letter}}}\n{ps[letters.index(letter)]}\n"
               f"\\end{{partstmt}}\n")
        sol = sol[:first[letter]] + box + sol[first[letter]:]
    return (f"% Generated by Listas/{script} from {name} and the list item. "
            f"Do not edit.\n{sol[:head.end()]}\n\\begin{{examstmt}}\n{item.strip()}\n"
            f"\\end{{examstmt}}\n{sol[head.end():].lstrip()}")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "solutions").mkdir(exist_ok=True)
    slugs = {int(n): s for f in SOLS.glob("*.tex")
             for n, s in re.findall(r"\\solitem\{(\d+)\}\{([^}]+)\}", f.read_text(encoding="utf-8"))}
    table = rows()
    body, trows, n = [], [], 0
    head = "% Generated by Listas/make_exam_review.py from lista-reais-lectures-01-05/block*.tex. Do not edit.\n"
    for lecture, combs in SELECTION.items():
        block = items(lecture)
        body.append(f"\n\\examlecture{{{lecture}}}{{{TITLES[lecture]}}}\n")
        for comb in combs:
            k = comb - 10 * (lecture - 1)
            n += 1
            item = block[k - 1]
            body.append(f"\n% --- exam item {n}: lecture {lecture}, item {k} (combined {comb})\n"
                        f"\\origin{{{origin(lecture, k, comb, item)}}}\n{item}")
            if comb not in table:
                sys.exit(f"no selection-table row for combined item {comb}")
            if comb not in slugs:
                sys.exit(f"no \\solitem for combined item {comb}")
            (OUT / "solutions" / f"{slugs[comb]}.tex").write_text(solution(slugs[comb], item),
                                                                  encoding="utf-8")
            # The dagger marks record list versions of the 01-05 list; they mean nothing here.
            cols = [c.strip() for c in re.sub(r"\$\^\\d?dagger\$", "", table[comb]).split("&")]
            # cols: source, pages, level, what it trains, diff, answer
            trows.append(f"{n} & {cols[0]} & {cols[1]} & L{lecture}, \\#{k} ({comb}) & "
                         f"{cols[3]} & {cols[4]} & {cols[5]} \\\\")
    (OUT / "items.tex").write_text(head + "".join(body), encoding="utf-8")
    # A macro, not a bare \input inside the tabular: \input before \bottomrule breaks \noalign.
    (OUT / "rows.tex").write_text(head + "\\newcommand{\\examrows}{%\n" + "\n".join(trows) + "}\n",
                                  encoding="utf-8")
    print(f"{n} items -> {(OUT / 'items.tex').relative_to(LISTAS.parent)}")


if __name__ == "__main__":
    main()
