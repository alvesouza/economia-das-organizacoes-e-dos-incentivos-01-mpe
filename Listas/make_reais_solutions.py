"""Write the lista-reais solutions with the statement before each solution.

For every item of the real-exercise lists (Lectures 1-9, and the older 01-04 list) writes
`<solutions folder>/with-statements/<name>.tex`: the solution file with the item's full statement
after its heading and each part's statement right before that part's solution
(rules/00_estilo_avaliacao.md §4). The weaving is make_exam_review.weave; solution files and list
blocks stay the only sources.

Usage:  python Listas/make_reais_solutions.py   (then recompile the drivers)
Fails loudly if an item has no solution or its part marks do not match the statement's parts.
"""
import re
import sys

from make_exam_review import LISTAS, SEP, SOLS, items, weave

SCRIPT = "make_reais_solutions.py"


def main():
    slugs = dict(re.findall(r"\\solitem\{(\d+)\}\{([^}]+)\}",
                            (SOLS / "sol-items.tex").read_text(encoding="utf-8")))
    out = SOLS / "with-statements"
    out.mkdir(exist_ok=True)
    for block in range(1, 10):
        for k, item in enumerate(items(block), 10 * (block - 1) + 1):
            slug = slugs[str(k)]
            (out / f"{slug}.tex").write_text(weave(SOLS / f"sol-{slug}.tex", item, SCRIPT),
                                             encoding="utf-8")
    old = LISTAS / "lista-reais-lectures-01-04-solutions"
    body = (LISTAS / "lista-reais-lectures-01-04.tex").read_text(encoding="utf-8")
    olditems = SEP.split(body.split(r"\end{document}")[0])[1:]
    if len(olditems) != 24:
        sys.exit(f"lista-reais-lectures-01-04.tex: expected 24 items, found {len(olditems)}")
    (old / "with-statements").mkdir(exist_ok=True)
    for k, item in enumerate(olditems, 1):
        # Text after the resolution space belongs to the next lecture's heading, not to the item.
        item = item[:item.rindex(r"\resolespaco")]
        (old / "with-statements" / f"item{k:02d}.tex").write_text(
            weave(old / f"item{k:02d}.tex", item, SCRIPT), encoding="utf-8")
    print(f"{len(slugs)} + {len(olditems)} solutions written")


if __name__ == "__main__":
    main()
