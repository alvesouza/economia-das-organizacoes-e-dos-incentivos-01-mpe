"""Cross-link the theory notes, the theory maps and the lists.

Reads the catalog in `Listas/theory/00-index.md` (notes and their `##` headings) and the
hand-written maps in `Listas/theory/maps/` (one `## ` block per question, keyed by an
`<!-- ex: slug -->` line). Then:

1. writes the maps of the real-exercise lists, which reprint exercises already mapped in the
   practice lists: `lista-reais-lectures-01-09.md` (also covers the per-lecture, 01-05 and 01-07
   lists, same items), `lista-reais-lectures-01-04.md` and `lista-exam-review.md`;
2. rewrites the `## Used in` section of every note (between `<!-- used-in:start -->` and
   `<!-- used-in:end -->`) with every question that links to each of its sections;
3. puts a "Theory used" line (ending in `<!-- theory -->`) under the `<!-- id: ... -->` line of
   every item of `Listas/pratica-lecture-NN.md`.

Usage:  python Listas/theory/build_theory_links.py [--check]
`--check` writes nothing; it only reports. Exit status 1 if a link targets a note or heading
missing from the catalog or from the note file, a catalog note has no file or lacks a catalog
heading, a practice item has no map block, or a real-list exercise has no block to reuse.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

THEORY = Path(__file__).resolve().parent
LISTAS = THEORY.parent
MAPS = THEORY / "maps"
ORDER = LISTAS / "lista-reais-lectures-01-05"
GENERATED = {"lista-reais-lectures-01-09", "lista-reais-lectures-01-04", "lista-exam-review"}
LINK = re.compile(r"\[\[Listas/theory/((?:math|concepts)/[^#|\]]+)(?:#([^|\]]+))?(?:\|([^\]]*))?\]\]")
EX = re.compile(r"^<!-- ex: ([a-z0-9-]+) -->\s*$", re.M)
THEORY_LINE = "<!-- theory -->"
# Items of lista-reais-lectures-01-04.tex in print order (the list carries no slugs).
LIST_01_04 = ["tadelis-4-5", "gibbons-1-2", "tadelis-4-6", "tadelis-4-7", "munoz-garcia-1-12",
              "mwg-8-b-5", "tadelis-5-6", "munoz-garcia-3-1", "tadelis-5-8", "tadelis-6-8",
              "gibbons-1-6", "mwg-8-d-6", "tadelis-8-8", "munoz-garcia-4-3", "tadelis-8-10",
              "tadelis-8-13", "munoz-garcia-4-12", "gibbons-2-1", "tadelis-9-1", "gibbons-2-6",
              "tadelis-9-4", "tadelis-11-2", "tadelis-11-5", "munoz-garcia-6-8"]
MAP_LABEL = {"lista-lecture-01": "Exam-style list, Lecture 1",
             "lista-aulas-01-02": "Exam-style list, Aulas 1-2",
             "extra-real-lists": "Real lists only",
             "conceptual-lectures-01-09": "Conceptual questions",
             "mock-exam-G1-lectures-1-3": "Mock exam G1 (L1-3)",
             "mock-exam-G2-lectures-4-6": "Mock exam G2 (L4-6)",
             "mock-exam-G3-lectures-7-8": "Mock exam G3 (L7-8)"}


def map_label(name: str) -> str:
    """Short human label of a map file name, used in the notes' Used in sections."""
    if name.startswith("pratica-lecture-"):
        return f"Practice L{int(name[-2:])}"
    if name.startswith("ps-"):
        return f"PS {name[3:]}"
    return MAP_LABEL.get(name, name)


def read_catalog() -> dict[str, list[str]]:
    """Return {"concepts/C10-mixed-strategies": [headings...]} from the index's Catalog section."""
    text = (THEORY / "00-index.md").read_text(encoding="utf-8")
    cat: dict[str, list[str]] = {}
    current = None
    for line in text.split("## Maps")[0].splitlines():
        m = re.match(r"^#### ((?:math|concepts)/[\w-]+) \|", line)
        if m:
            current = m.group(1)
            cat[current] = []
        elif current and line.startswith("- "):
            cat[current].append(line[2:].strip())
    return cat


def split_blocks(text: str) -> list[tuple[str, str]]:
    """Split a map into (heading, body) pairs at each `## ` line; the preamble is dropped."""
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def read_maps() -> dict[str, list[tuple[str, str]]]:
    """Return the hand-written maps: {map name: [(heading, body), ...]}."""
    return {p.stem: split_blocks(p.read_text(encoding="utf-8"))
            for p in sorted(MAPS.glob("*.md")) if p.stem not in GENERATED}


def blocks_by_slug(maps: dict) -> dict[str, tuple[str, str, str]]:
    """Return {slug: (map name, heading, body)}, the first map holding each exercise winning."""
    out: dict[str, tuple[str, str, str]] = {}
    for name, blocks in maps.items():
        for head, body in blocks:
            m = EX.search(body)
            if m and m.group(1) not in out:
                out[m.group(1)] = (name, head, body)
    return out


def read_order() -> list[dict]:
    """Rows of the 90-item real list: lecture, per-lecture and combined numbers, exercise, slug."""
    rows = []
    for f in ["order.md", "order-08.md", "order-09.md"]:
        lecture = None
        for line in (ORDER / f).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^## Lecture (\d+)", line)
            if m:
                lecture = int(m.group(1))
            m = re.match(r"^\| (\d+) \| (\d+) \| ([^|]+)\| `([a-z0-9-]+)` \|", line)
            if m and lecture:
                rows.append({"lecture": lecture, "k": int(m.group(1)), "all": int(m.group(2)),
                             "exercise": m.group(3).strip(), "slug": m.group(4)})
    return rows


def reuse_block(slug: str, head: str, where: str, index: dict, missing: list) -> str:
    """One generated block: the practice block for `slug`, re-headed and re-pointed to `where`."""
    if slug not in index:
        missing.append(slug)
        return f"## {head}\n<!-- ex: {slug} -->\n- **Not mapped yet.** No map block holds `{slug}`.\n\n"
    name, src_head, body = index[slug]
    lines = [ln for ln in body.strip("\n").splitlines() if not ln.startswith("- **Statement:**")]
    lines = [ln for ln in lines if not EX.match(ln)]
    src = f"[[Listas/theory/maps/{name}#{src_head}|{map_label(name)}, {src_head}]]"
    return (f"## {head}\n<!-- ex: {slug} -->\n- **Statement and solution:** {where}\n"
            f"- **Same exercise as:** {src}\n" + "\n".join(lines) + "\n\n")


def build_real_maps(index: dict, missing: list) -> dict[str, str]:
    """Text of the three generated maps, keyed by map name."""
    rows = read_order()
    by_all = {r["all"]: r for r in rows}
    front = "---\ntags: [theory, map, generated]\ndate: 2026-12-05\n---\n\n"
    note = ("Generated by `Listas/theory/build_theory_links.py` from the practice-list maps; do not "
            "edit by hand. Index: [[Listas/theory/00-index|theory index]].\n\n")

    out = {}
    body = [front, "# Theory map · lista-reais-lectures-01-09\n\n",
            "The 90 real book exercises, Lectures 1-9. Headings give the combined number; each block "
            "also gives the number in the per-lecture list `lista-reais-lecture-0N.pdf` (the 01-05 "
            "and 01-07 lists use the combined numbers). ", note]
    lecture = None
    for r in rows:
        if r["lecture"] != lecture:
            lecture = r["lecture"]
            body.append(f"# Lecture {lecture}\n\n")
        where = (f"`Listas/lista-reais-lectures-01-09.pdf` item {r['all']} = "
                 f"`lista-reais-lecture-0{r['lecture']}.pdf` Exercise {r['k']}; solution in "
                 f"`Listas/lista-reais-lecture-0{r['lecture']}-solutions.pdf`")
        body.append(reuse_block(r["slug"], f"{r['all']}. {r['exercise']}", where, index, missing))
    out["lista-reais-lectures-01-09"] = "".join(body)

    body = [front, "# Theory map · lista-reais-lectures-01-04\n\n",
            "The 24 real book exercises of the first version of the list, Lectures 1-4. ", note]
    for n, slug in enumerate(LIST_01_04, 1):
        where = (f"`Listas/lista-reais-lectures-01-04.pdf` item {n}; solution in "
                 f"`Listas/lista-reais-lectures-01-04-solutions.pdf` item {n}")
        body.append(reuse_block(slug, f"{n}. {slug}", where, index, missing))
    out["lista-reais-lectures-01-04"] = "".join(body)

    sys.path.insert(0, str(LISTAS))
    from make_exam_review import SELECTION  # the 30 combined numbers, by lecture
    body = [front, "# Theory map · lista-exam-review\n\n",
            "The 30 exam-review items, statements unchanged from the real list. ", note]
    n = 0
    for lec in sorted(SELECTION):
        for comb in SELECTION[lec]:
            n += 1
            r = by_all[comb]
            where = (f"`Listas/lista-exam-review.pdf` item {n} (= real list item {comb}, "
                     f"Lecture {lec} Exercise {r['k']}); solution in "
                     f"`Listas/lista-exam-review-solutions.pdf` item {n}")
            body.append(reuse_block(r["slug"], f"{n}. {r['exercise']}", where, index, missing))
    out["lista-exam-review"] = "".join(body)
    return out


def check_links(where: str, text: str, cat: dict, notes: dict, errors: list) -> list[tuple]:
    """Validate every theory link in `text`; return the valid (note, heading) pairs."""
    ok = []
    for m in LINK.finditer(text):
        note, head = m.group(1), m.group(2)
        if note not in cat:
            errors.append(f"{where}: link to note not in catalog: {note}")
        elif head and head not in cat[note]:
            errors.append(f"{where}: heading not in catalog: {note}#{head}")
        elif head and note in notes and f"\n## {head}\n" not in notes[note]:
            errors.append(f"{where}: heading missing from note file: {note}#{head}")
        else:
            ok.append((note, head))
    return ok


def used_in_section(uses: list[tuple[str, str, str]], headings: list[str]) -> str:
    """Body of a note's Used in section: per catalog heading, the questions grouped by map."""
    by_head: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for head, name, qhead in uses:
        link = f"[[Listas/theory/maps/{name}#{qhead}|{qhead}]]"
        if link not in by_head[head or "Whole note"][name]:
            by_head[head or "Whole note"][name].append(link)
    lines = ["Questions whose solution uses each section (from the theory maps; the real-exercise "
             "lists reuse the practice-list blocks, so they are not repeated here)."]
    for head in headings + ["Whole note"]:
        if head not in by_head:
            continue
        lines.append(f"\n### {head}\n")
        for name in sorted(by_head[head]):
            lines.append(f"- **{map_label(name)}:** " + " · ".join(by_head[head][name]))
    if len(lines) == 1:
        lines.append("\nNo question links here yet.")
    return "\n".join(lines)


def practice_theory_line(name: str, head: str, body: str, cat: dict, notes: dict) -> str:
    """The line inserted under a practice-list item: its map block and its concept links."""
    links, seen = [f"[[Listas/theory/maps/{name}#{head}|theory map]]"], set()
    for m in LINK.finditer(body):
        if m.group(1).startswith("concepts/") and m.group(0) not in seen:
            seen.add(m.group(0))
            links.append(m.group(0))
    return "**Theory used.** " + " · ".join(links) + " " + THEORY_LINE


def main() -> None:
    check = "--check" in sys.argv
    errors: list[str] = []
    cat = read_catalog()
    notes = {}
    for note, heads in cat.items():
        p = THEORY / f"{note}.md"
        if not p.exists():
            errors.append(f"catalog note has no file: {note}.md")
            continue
        notes[note] = p.read_text(encoding="utf-8")
        for h in heads + ["Used in"]:
            if f"\n## {h}\n" not in notes[note]:
                errors.append(f"{note}.md lacks catalog heading: ## {h}")

    maps = read_maps()
    index = blocks_by_slug(maps)
    missing: list[str] = []
    real = build_real_maps(index, missing)
    errors += [f"real-list exercise with no map block to reuse: {s}" for s in sorted(set(missing))]

    uses: dict[str, list] = defaultdict(list)
    for name, blocks in maps.items():
        for head, body in blocks:
            for note, h in check_links(f"maps/{name}.md#{head}", body, cat, notes, errors):
                uses[note].append((h, name, head))
    for note, text in notes.items():
        check_links(f"{note}.md", text.split("<!-- used-in:start -->")[0], cat, notes, errors)

    practice_edits = {}
    for p in sorted(LISTAS.glob("pratica-lecture-0*.md")):
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"^.*" + re.escape(THEORY_LINE) + r"\n\n?", "", text, flags=re.M)
        blocks = dict(maps.get(p.stem, []))
        # The line goes after the item's Source paragraph: an exercise block opens with its source.
        out, head, in_source = [], None, False
        for line in text.splitlines(keepends=True):
            out.append(line)
            m = re.match(r"^#### (\d+\. .+?)\s*$", line)
            if m:
                head = m.group(1)
            elif head and line.startswith("**Source.**"):
                in_source = True
            elif in_source and not line.strip():
                if head in blocks:
                    out.append(practice_theory_line(p.stem, head, blocks[head], cat, notes) + "\n\n")
                else:
                    errors.append(f"{p.name}: item without a map block: {head}")
                head, in_source = None, False
        practice_edits[p] = "".join(out)

    if not check:
        for name, text in real.items():
            (MAPS / f"{name}.md").write_text(text, encoding="utf-8")
        for note, text in notes.items():
            new = used_in_section(uses.get(note, []), cat[note])
            text = re.sub(r"<!-- used-in:start -->.*?<!-- used-in:end -->",
                          lambda _: f"<!-- used-in:start -->\n{new}\n<!-- used-in:end -->",
                          text, flags=re.S)
            (THEORY / f"{note}.md").write_text(text, encoding="utf-8")
        for p, text in practice_edits.items():
            p.write_text(text, encoding="utf-8")

    n_blocks = sum(len(b) for b in maps.values())
    print(f"{len(cat)} catalog notes, {len(notes)} written; {len(maps)} maps, {n_blocks} blocks")
    for e in errors:
        print("  !", e)
    print(f"{len(errors)} problem(s)" + (" (check only, nothing written)" if check else ""))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
