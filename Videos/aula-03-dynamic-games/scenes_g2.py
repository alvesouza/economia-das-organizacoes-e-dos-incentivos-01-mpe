"""Lecture 3, group 2: Act III (best in every place), Act IV (cutting the tree) and Act V up to the
price dance (capacity limits, the four cases, the cycle).

Walk:    layoutcheck . --file scenes_g2.py --scene BeatSequential --min-text 20 --min-math 28
"""
from scenes_common import *
from scenes_common import _on_line

# ---- scenes ----


def g2_ring(tree, h, colour=FOCUS, radius=0.34):
    """A ring on a decision node. Call it after st.place."""
    return Circle(radius=radius, color=colour, stroke_width=6).move_to(tree.node[h].get_center())


def g2_letter(owner, lines, colour=COL, width=3.0, size=24):
    return Letter(owner, lines, colour, width=width, size=size, row=0.7)


def g2_tick(at, good=True, size=0.55):
    """A tick or a cross drawn at a point."""
    return icon("check" if good else "x", size, KEEP if good else BROKEN).move_to(at)


def g2_fix(t):
    """Keep names clear of rings, lift the second Alex, flatten the oval and lower the labels under it."""
    if "" in t.who:
        t.who[""].shift(UP * 0.15)
    if not t.sets:
        for h, shift in (("O", LEFT * 0.3), ("F", RIGHT * 0.3)):
            if h in t.who:
                t.who[h].shift(shift)
    if "Y" in t.who:
        t.who["Y"].shift(UP * 0.4 + RIGHT * 0.25)
    for o in t.oval:
        o.stretch(0.7, 1)
    for s in t.sets:
        for h, m in t.act.items():
            if len(h) == len(s[0]) + 1 and any(h.startswith(x) for x in s):
                m.shift(t.edge[h].get_unit_vector() * 0.35)      # along its branch, never into it
    return t


def g2_tree(*args, **kw):
    """A GameTree with the layout touches of g2_fix."""
    return g2_fix(GameTree(*args, **kw))


class BeatSequential(Scene):
    """Best in every place: the test, run on the four letters, a good letter and a bad one with the
    same ending, and the difference between an equilibrium and its outcome. Four pictures, 78.4 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatSequential")

        # ---- 1. the tree and the two places where Chris may be called
        t = g2_tree(PHONE, words=BOS_WORDS)
        first = st.place("full", t)
        ring_o, ring_f = g2_ring(t, "O"), g2_ring(t, "F")

        b.step(first + t.reveal(), t=1.6)
        b.step(st.show("title", title("Best in every place")) +
               [Indicate(t.node["O"], color=FOCUS, scale_factor=2.5)], t=0.8,
               cue="Whenever you are called to move")
        b.step(t.walk(["Oo"]), t=0.8, cue="do what is best from there on")
        b.step(t.walk(["O"]), t=0.8, cue="Not only where the play goes")
        b.step([Create(ring_o), Create(ring_f)], t=1.0, cue="In every place where you could be called")
        b.step([Indicate(VGroup(ring_o, ring_f), color=FOCUS)], t=0.8, cue="That is sequential rationality")

        # ---- 2. the four letters against the two places
        names = ["always opera", "always football", "opposite", "follow Alex"]
        says = [("opera", "opera"), ("football", "football"), ("football", "opera"), ("opera", "football")]
        ok = [(True, False), (False, True), (False, False), (True, True)]      # test 1 / test 2 per letter
        letters = [g2_letter(n, [("if opera", s[0]), ("if football", s[1])], width=4.0, size=26)
                   for n, s in zip(names, says)]
        grid = VGroup(*letters).arrange_in_grid(2, 2, buff=(0.9, 0.45))
        level(letters[2].head, letters[3].head, to=max)
        marks = [[g2_tick(L.paper.get_right() + RIGHT * 0.4 + UP * (L.ask[j].get_y() - L.paper.get_center()[1]),
                          ok[i][j], 0.6) for j in range(2)] for i, L in enumerate(letters)]
        asks = [VGroup(_on_line("from the opera", LABEL, GREY_A, 0.2), _on_line("1 against 0", LABEL, COL, -0.2)),
                VGroup(_on_line("from the stadium", LABEL, GREY_A, 0.2), _on_line("2 against 0", LABEL, COL, -0.2))]
        legend = VGroup(*asks).arrange(DOWN, buff=0.9)
        board = VGroup(grid, *[m for ms in marks for m in ms])
        second = st.place("full", VGroup(board, legend).arrange(RIGHT, buff=0.6))

        b.step(second + [FadeIn(m) for m in letters], t=1.2, cue="Run it on the four letters")
        b.step([FadeIn(asks[0][0]), FadeIn(asks[1][0])], t=0.8, cue="There are two places to check")
        b.step([Indicate(asks[0][0], color=FOCUS), *[Indicate(L.ask[0], color=FOCUS) for L in letters]], t=0.9,
               cue="When the call comes from the opera")
        b.step([FadeIn(asks[0][1])], t=0.7, cue="following pays one and football pays zero")
        b.step([Indicate(letters[0].say[0], color=KEEP), Indicate(letters[3].say[0], color=KEEP)], t=0.8,
               cue="So the first line must say opera")
        b.step([Indicate(asks[1][0], color=FOCUS), *[Indicate(L.ask[1], color=FOCUS) for L in letters]], t=0.9,
               cue="When the call comes from the stadium")
        b.step([FadeIn(asks[1][1])], t=0.7, cue="football pays two and opera pays zero")
        b.step([Indicate(letters[3].say[1], color=KEEP), Indicate(letters[1].say[1], color=KEEP)], t=0.8,
               cue="So the second line must say football")
        b.step([FadeIn(marks[0][0]), FadeIn(marks[0][1], scale=1.4)], t=0.8, cue="Always opera fails in the second place")
        b.step([FadeIn(marks[1][0], scale=1.4), FadeIn(marks[1][1])], t=0.8, cue="Always football fails in the first")
        b.step([FadeIn(marks[2][0], scale=1.4), FadeIn(marks[2][1], scale=1.4)], t=0.8, cue="Opposite fails in both")
        b.step([FadeIn(marks[3][0]), FadeIn(marks[3][1])], t=0.8, cue="Only one letter passes")
        b.step([letters[3].paper.animate.set_stroke(KEEP, 9), letters[3].head.animate.set_color(KEEP),
                *[m.animate.set_opacity(0.3) for m in (letters[0], letters[2], letters[1])],
                *[FadeToColor(m, GREY_D) for m in (*marks[0], *marks[2], *marks[1])]], t=1.0, cue="Follow Alex")
        b.step([Indicate(VGroup(letters[0], letters[1]), color=BROKEN)], t=0.9, cue="So two of the three")
        b.step([Indicate(letters[1], color=BROKEN, scale_factor=1.1)], t=0.9, cue="Always football was the bluff")

        # ---- 3. two trees, the same path, one unread line
        kw = dict(width=5.2, height=3.4, size=36, pay_size=36, name_size=30)
        ta, tb = g2_tree(PHONE, **kw), g2_tree(PHONE, **kw)
        la, lb = text("always opera", HEAD, COL), text("follow Alex", HEAD, COL)
        left, right = VGroup(ta, la).arrange(DOWN, buff=0.4), VGroup(tb, lb).arrange(DOWN, buff=0.4)
        VGroup(left, right).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        level(la, lb)
        third = st.place("full", VGroup(left, right))

        b.step(third + ta.reveal() + tb.reveal() + [FadeIn(la), FadeIn(lb)], t=1.0, cue="But look at the other one")
        b.step(ta.walk(["Oo", "Fo"], COL, 8) + [Indicate(la, color=FOCUS)], t=0.9, cue="the opera with always opera")
        b.step(ta.walk("Oo"), t=0.8, cue="It ends at the opera")
        b.step(tb.walk(["O", "Oo"]) + tb.walk(["Ff"], COL, 8) + [Indicate(lb, color=FOCUS)], t=1.0,
               cue="exactly like the good")
        b.step([Indicate(VGroup(ta.edge["Oo"], tb.edge["Oo"]), color=FOCUS)], t=0.8, cue="The same path")
        b.step([Indicate(ta.pay["Oo"], color=FOCUS), Indicate(tb.pay["Oo"], color=FOCUS)], t=0.8,
               cue="The same payoffs")
        b.step([Indicate(la, color=BROKEN)], t=0.7, cue="What is wrong with it")
        b.step([ta.edge["Fo"].animate.set_stroke(FOCUS, 12), FadeToColor(ta.act["Fo"], FOCUS)], t=0.9,
               cue="The line that is never read")
        b.step([Indicate(ta.node["F"], color=FOCUS, scale_factor=2.5)], t=0.8, cue="If the call came from the stadium")
        b.step([FadeToColor(ta.pay["Fo"], BROKEN)], t=0.8, cue="that letter would send Chris to the opera")
        b.step([Indicate(ta.pay["Fo"][1], color=BROKEN, scale_factor=1.5),
                Indicate(ta.pay["Ff"][1], color=KEEP, scale_factor=1.5)], t=0.9, cue="Chris would never do it")

        # ---- 4. one ending, two equilibria
        def pairrow(second_line, colour):
            alex = g2_letter("Alex", [("first", "opera")], ROW, width=3.2)
            chris = g2_letter("Chris", [("if opera", "opera"), ("if football", second_line)], colour, width=3.6)
            return VGroup(alex, chris).arrange(RIGHT, buff=0.3)
        r1, r2 = pairrow("opera", COL), pairrow("football", COL)
        end = VGroup(pair(2, 1, 56), text("both at the opera", LABEL, GREY_A)).arrange(DOWN, buff=0.2)
        rows4 = VGroup(r1, r2).arrange(DOWN, buff=0.6)
        fourth = st.place("full", VGroup(rows4, end).arrange(RIGHT, buff=2.4))
        a1, a2 = flow(r1, end[0], colour=GREY_A), flow(r2, end[0], colour=GREY_A)
        x, tk = g2_tick(r1.get_corner(UR), False, 0.8), g2_tick(r2.get_corner(UR), True, 0.8)

        b.step(fourth + [FadeIn(r1), FadeIn(r2)], t=1.2, cue="an equilibrium is not its outcome")
        b.step([GrowArrow(a1.arrow), GrowArrow(a2.arrow), FadeIn(end)], t=1.2,
               cue="Two equilibria can end in the same place")
        b.step([Create(x), Create(tk), FadeToColor(r1[1].say[1], BROKEN)], t=1.0,
               cue="and one of them can still be nonsense")
        b.step([Indicate(VGroup(r1[0].head, r1[1].head, r2[0].head, r2[1].head), color=FOCUS)], t=0.8,
               cue="find the equilibrium")
        b.step([Indicate(VGroup(r1[1], r2[1]), color=FOCUS, scale_factor=1.04)], t=0.8, cue="complete strategies")
        b.step([Indicate(VGroup(r2[0].head, r2[1].head), color=KEEP)], t=0.8, cue="one for each player")
        b.run()


class BeatBackward(Scene):
    """Backward induction on the phone tree, then the answer written whole, then equilibrium, path and
    outcome kept apart. Three pictures, 85.7 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBackward")

        # ---- 1. the tree solved from the bottom
        t = g2_tree(PHONE, words=BOS_WORDS, height=5.0)
        steps = [text(f"step {i}", HEAD, FOCUS) for i in (1, 2, 3)]
        up = Arrow(DOWN * 1.6, UP * 1.6, color=FOCUS, stroke_width=8)
        side = VGroup(*steps, up)
        for s in steps:
            s.move_to(LEFT * 6.4 + UP * 2.2)
        up.move_to(RIGHT * 6.5)
        first = st.place("full", VGroup(t, side))
        rings = [g2_ring(t, "O"), g2_ring(t, "F")]
        top = [t.edge["O"], t.act["O"], t.edge["F"], t.act["F"], t.node[""], t.who[""]]
        goal = {h: t.node[h].get_center() + DOWN * 0.5 for h in ("O", "F")}
        at_root = Circle(radius=0.34, color=FOCUS, stroke_width=6).move_to(t.node[""].get_center())
        pays = VGroup(*t.pay.values())

        b.step(first + t.reveal(), t=1.4)
        b.step(st.show("title", title("Backward induction")) + [m.animate.set_opacity(0.3) for m in top], t=0.9,
               cue="Start at the end")
        b.step([FadeIn(steps[0])], t=0.6, cue="Step one")
        b.step([Create(r) for r in rings], t=0.9, cue="Go to the last decisions")
        b.step([Indicate(pays, color=FOCUS, scale_factor=1.1)], t=0.8, cue="the nodes just before the endings")
        b.step([Indicate(VGroup(*rings), color=FOCUS)], t=0.8, cue="Nobody comes after you there")
        b.step([Indicate(t.pay["Oo"][1], color=KEEP, scale_factor=1.5), Indicate(t.pay["Of"][1], color=BROKEN)],
               t=0.9, cue="After the opera, Chris compares one with zero")
        b.step(t.walk(["Oo"]), t=0.6, cue="and picks opera")
        b.step([Indicate(t.pay["Ff"][1], color=KEEP, scale_factor=1.5), Indicate(t.pay["Fo"][1], color=BROKEN)],
               t=0.9, cue="After the football, Chris compares two with zero")
        b.step(t.walk(["Ff"]), t=0.6, cue="and picks football")
        b.step([FadeOut(steps[0]), FadeIn(steps[1])], t=0.6, cue="Step two")
        b.step([FadeOut(m) for m in (t.edge["Of"], t.act["Of"], t.pay["Of"], t.edge["Fo"], t.act["Fo"], t.pay["Fo"])]
               + [FadeOut(r) for r in rings], t=1.0, cue="Erase the branches that will")
        b.step([t.pay["Oo"].animate.move_to(goal["O"]), t.pay["Ff"].animate.move_to(goal["F"]),
                *[FadeOut(m) for m in (t.edge["Oo"], t.act["Oo"], t.edge["Ff"], t.act["Ff"], t.who["O"], t.who["F"])]],
               t=0.91, cue="carry the payoffs up")
        b.step([Later(lambda: [VGroup(t.node[""], t.who[""], t.edge["O"], t.act["O"], t.edge["F"], t.act["F"], t.node["O"],
                                      t.node["F"], t.pay["Oo"], t.pay["Ff"])
                               .animate.scale(1.5).move_to(DOWN * 0.6)])], t=0.5)
        b.step([Indicate(t.pay["Oo"], color=FOCUS, scale_factor=1.3)], t=0.7, cue="The left node is now worth two and one")
        b.step([Indicate(t.pay["Ff"], color=FOCUS, scale_factor=1.3)], t=0.7, cue="The right node is now worth one and two")
        b.step([FadeOut(steps[1]), FadeIn(steps[2])], t=0.6, cue="Step three")
        b.step([m.animate.set_opacity(1) for m in top], t=0.8, cue="Step back")
        b.step([Later(lambda: [Create(Circle(radius=0.4, color=FOCUS, stroke_width=6).move_to(t.node[""].get_center()))])],
               t=0.7, cue="Alex now has a simple choice")
        b.step([Indicate(t.pay["Oo"][0], color=ROW, scale_factor=1.6)], t=0.7, cue="Two at the opera")
        b.step([Indicate(t.pay["Ff"][0], color=ROW, scale_factor=1.6)], t=0.7, cue="or one at the football")
        b.step(t.walk(["O"]), t=0.7, cue="Alex picks the opera")
        b.step([Indicate(t.node[""], color=FOCUS, scale_factor=2.5)], t=0.7, cue="We are at the root")
        b.step([Indicate(t.edge["O"], color=FOCUS)], t=0.7, cue="This is backward induction")
        b.step([GrowArrow(up)], t=1.2, cue="reason backward")

        # ---- 2. the answer, written whole
        la = g2_letter("Alex", [("first move", "opera")], ROW, width=5.0, size=28)
        lc = g2_letter("Chris", [("after the opera", "opera"), ("after the football", "football")], COL, width=5.6,
                       size=28)
        mini = g2_tree(PHONE, words=BOS_WORDS, width=6.0, height=3.6, size=26, pay_size=32, name_size=26)
        left = VGroup(la, lc).arrange(DOWN, buff=0.6)
        second = st.place("full", VGroup(left, mini).arrange(RIGHT, buff=0.9))
        halo = SurroundingRectangle(left, buff=0.25, color=KEEP, corner_radius=0.2, stroke_width=5)

        b.step(second + [FadeIn(la.paper), FadeIn(la.head), FadeIn(lc.paper), FadeIn(lc.head)] + mini.reveal(), t=1.2,
               cue="Now write the answer down")
        b.step([Indicate(VGroup(la.paper, la.head, lc.paper, lc.head), color=FOCUS, scale_factor=1.03)], t=0.8,
               cue="and write all of it")
        b.step([FadeIn(la.ask[0]), FadeIn(la.say[0])], t=0.8, cue="Alex plays opera")
        b.step([FadeIn(lc.ask[0]), FadeIn(lc.say[0])], t=0.8, cue="Chris plays opera after the opera")
        b.step([FadeIn(lc.ask[1]), FadeIn(lc.say[1])], t=0.8, cue="and football after the football")
        b.step([Create(halo)], t=0.8, cue="That pair is the equilibrium")
        b.step(mini.walk("Oo"), t=0.8, cue="What you would see on the night")
        b.step([Indicate(mini.pay["Oo"], color=FOCUS, scale_factor=1.3)], t=0.8, cue="Both at the opera")
        b.step([Indicate(mini.pay["Oo"][0], color=ROW, scale_factor=1.5), Indicate(mini.pay["Oo"][1], color=COL,
                scale_factor=1.5)], t=0.8, cue="Two for Alex and one for Chris")

        # ---- 3. three things kept apart
        c1 = VGroup(g2_letter("Alex", [("first", "opera")], ROW, width=4.0, size=24),
                    g2_letter("Chris", [("if opera", "opera"), ("if football", "football")], COL, width=4.0,
                              size=24)).arrange(DOWN, buff=0.3)
        c2 = g2_tree(PHONE, words=BOS_WORDS, width=5.4, height=3.0, size=24, pay_size=28, name_size=24)
        c3 = VGroup(Dot(color=KEEP, radius=0.14), pair(2, 1, 64)).arrange(DOWN, buff=0.25)
        heads = [text(n, HEAD, GREY_A) for n in ("equilibrium", "path", "outcome")]
        cols = [VGroup(h, c) for h, c in zip(heads, (c1, c2, c3))]
        for col in cols:
            col[0].next_to(col[1], UP, buff=0.4)
        row3 = VGroup(*cols).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        level(*heads)
        cross = g2_tick(heads[2].get_right() + RIGHT * 0.6, False, 0.9)
        third = st.place("full", VGroup(row3, cross))

        b.step(third + [FadeIn(m) for m in (c1, c3)] + c2.reveal() + [FadeIn(h) for h in heads], t=1.4,
               cue="So keep three things apart")
        b.step([FadeToColor(heads[0], FOCUS), Indicate(c1, color=FOCUS, scale_factor=1.03)], t=0.9,
               cue="The equilibrium is a pair of complete plans")
        b.step([FadeToColor(heads[1], FOCUS)] + c2.walk("Oo"), t=0.9, cue="The path is the set of branches")
        b.step([FadeToColor(heads[2], FOCUS), Indicate(c3, color=FOCUS)], t=0.9, cue="The outcome is where the path ends")
        b.step([Indicate(heads[0], color=BROKEN)], t=0.8, cue="An easy way to lose marks")
        b.step([Create(cross)], t=0.8, cue="write the outcome")
        b.step([Indicate(c1, color=KEEP, scale_factor=1.04)], t=0.8, cue="when the question asks for the equilibrium")
        b.step([Indicate(c3[1][0], color=ROW, scale_factor=1.6)], t=0.8, cue="And notice that Alex gets two")
        b.step([Indicate(c2.pay["Oo"][0], color=ROW, scale_factor=1.7)] +
               [m.animate.set_opacity(0.4) for k, m in c2.pay.items() if k != "Oo"], t=0.9,
               cue="the best number in the tree")
        b.step([Indicate(c2.who[""], color=ROW, scale_factor=1.4)], t=0.8, cue="Here it pays to move first")
        b.run()


def g2_spec(depth, player=0, fan=("a", "b")):
    """A full tree without payoffs: `depth` levels of decisions, alternating players."""
    if depth == 0:
        return (0, 0)
    return (player, {a: g2_spec(depth - 1, 1 - player, fan) for a in fan})


def g2_bare(tree):
    """Strip the names and the action words from a tree: only its shape is wanted."""
    tree.remove(*tree.act.values(), *tree.who.values())
    tree.act, tree.who = {}, {}
    return tree


def g2_layer(tree, n, edges=True, nodes=True):
    """The lines into, and the dots at, the histories that are n actions long."""
    keep = [m for on, d in ((edges, tree.edge), (nodes, tree.node)) if on for h, m in d.items() if len(h) == n]
    return VGroup(*keep)


def g2_board(side=2.6, n=6):
    """A chess board drawn as squares: alternate ones filled."""
    cell = side / n
    sq = VGroup(*[Square(cell, stroke_width=2, color=GREY_B, fill_color=GREY_B if (i + j) % 2 else BLACK,
                         fill_opacity=0.55 if (i + j) % 2 else 0).move_to([i * cell, j * cell, 0])
                  for i in range(n) for j in range(n)])
    return sq.center()


class BeatZermelo(Scene):
    """Why the method always ends, ties, Zermelo and chess, the centipede and the chess tournament.
    Seven pictures, 87.9 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatZermelo")

        # ---- 1. a larger finite tree loses its last layer, again and again
        t = g2_bare(g2_tree(g2_spec(3), width=11.0, height=4.8, pays=False))
        first = st.place("full", t)
        L1, L2, L3 = (g2_layer(t, n) for n in (1, 2, 3))
        rings2 = [Circle(radius=0.3, color=FOCUS, stroke_width=6).move_to(t.node[h].get_center())
                  for h in t.node if len(h) == 2]
        rings1 = [Circle(radius=0.3, color=FOCUS, stroke_width=6).move_to(t.node[h].get_center())
                  for h in t.node if len(h) == 1]
        ring0 = Circle(radius=0.3, color=FOCUS, stroke_width=6).move_to(t.node[""].get_center())
        nodes = lambda n: [t.node[h] for h in t.node if len(h) == n]          # noqa: E731

        b.step(first + t.reveal(), t=1.4)
        b.step(st.show("title", title("Does it always work?")), t=0.8, cue="If the game is finite")
        b.step([Indicate(VGroup(*t), color=FOCUS, scale_factor=1.04)], t=0.8, cue="And the proof is the method itself")
        b.step([Create(r) for r in rings2], t=0.9, cue="A finite tree has a last decision")
        b.step([FadeToColor(m, KEEP) for m in nodes(2)] + [FadeOut(L3), *[FadeOut(r) for r in rings2]], t=1.1,
               cue="Solve it, erase it")
        b.step([Create(r) for r in rings1], t=0.8, cue="It still has a last decision")
        b.step([FadeToColor(m, KEEP) for m in nodes(1)] + [FadeOut(g2_layer(t, 2)), *[FadeOut(r) for r in rings1]],
               t=0.7, cue="Keep going")
        b.step([Later(lambda: [VGroup(L1, t.node[""]).animate.scale(1.9, about_point=t.node[""].get_center())
                               .shift(DOWN * 1.0)])], t=0.9, cue="in a finite number of steps")
        b.step([FadeToColor(t.node[""], KEEP),
                Later(lambda: [FadeIn(icon("check", 1.3, KEEP).move_to(t.node[""].get_center() + RIGHT * 1.4))])]
               + t.walk(["a"]), t=1.0, cue="you must reach the root")

        # ---- 2. ties
        kw = dict(words=BOS_WORDS, width=4.2, height=2.6, size=30, pay_size=38, name_size=30)
        ta, tb = g2_tree((0, {"o": (2, 1), "f": (2, 0)}), **kw), g2_tree((0, {"o": (2, 1), "f": (1, 2)}), **kw)
        la, lb = text("equal payoffs", HEAD, GREY_A), text("different payoffs", HEAD, GREY_A)
        second = st.place("full", VGroup(VGroup(tb, lb).arrange(DOWN, buff=0.5),
                                         VGroup(ta, la).arrange(DOWN, buff=0.5)).arrange(RIGHT, buff=1.2))

        b.step(second + tb.reveal() + ta.reveal() + [FadeIn(la), FadeIn(lb)], t=1.3,
               cue="If no player has two endings")
        b.step([Indicate(VGroup(ta.pay["o"][0], ta.pay["f"][0]), color=FOCUS, scale_factor=1.4)], t=0.8,
               cue="with the same payoff")
        b.step(tb.walk(["o"]) + [Indicate(tb.pay["o"][0], color=ROW, scale_factor=1.4)], t=0.9,
               cue="then every choice has one best answer")
        b.step([Indicate(tb.edge["o"], color=KEEP)], t=0.8, cue="and the solution is unique")
        b.step([Indicate(ta.node[""], color=FOCUS, scale_factor=2.5)], t=0.8, cue="If there are ties")
        b.step(ta.walk(["o", "f"]), t=0.9, cue="there can be more than one")

        # ---- 3. Zermelo and chess
        zer = photo("zermelo", 3.4)
        who = text("Ernst Zermelo", LABEL, GREY_A)
        left = Group(zer, who).arrange(DOWN, buff=0.15)
        board = g2_board(2.4, 8)
        year = text("1913", HEAD, FOCUS)
        mid = VGroup(board, year).arrange(DOWN, buff=0.3)
        big = g2_bare(g2_tree(g2_spec(5, fan=("a", "b", "c")), width=6.0, height=4.4, pays=False, dot=0.05))
        third = st.place("full", Group(left, mid, VGroup(*big)).arrange(RIGHT, buff=0.6))
        tick = icon("check", 0.9, KEEP).move_to(big.get_corner(UR) + LEFT * 0.4)
        layers = [g2_layer(big, n) for n in range(0, 6)]
        layers[0] = VGroup(big.node[""])

        b.step(third + [FadeIn(zer)], t=1.2, cue="The book calls this Zermelo's theorem")
        b.step([FadeIn(who)], t=0.8, cue="the mathematician Ernst Zermelo")
        b.step([FadeIn(board)], t=0.8, cue="who wrote about chess")
        b.step([FadeIn(year, scale=1.3)], t=0.7, cue="in nineteen thirteen")
        b.step([Create(VGroup(*layers[:4]))], t=1.4, cue="The tree of chess is finite")
        b.step([Create(layers[4]), FadeIn(tick)], t=1.2, cue="So the solution exists")
        b.step([Create(layers[5])], t=1.4, cue="Nobody has ever written it down")
        b.step([Indicate(VGroup(*big), color=BROKEN, scale_factor=1.05)], t=0.8, cue="far too big")

        # ---- 4. the centipede
        xs = [i * 2.05 for i in range(6)]
        dots = [Dot([x, 0, 0], radius=0.2, color=MUTED) for x in xs]
        passes = [Arrow(dots[i].get_center() + RIGHT * 0.3, dots[i + 1].get_center() + LEFT * 0.3, buff=0,
                        color=GREY_B, stroke_width=5) for i in range(5)]
        passes.append(Arrow(dots[5].get_center() + RIGHT * 0.3, dots[5].get_center() + RIGHT * 1.7, buff=0,
                            color=GREY_B, stroke_width=5))
        stops = [Arrow(d.get_center() + DOWN * 0.3, d.get_center() + DOWN * 1.3, buff=0, color=GREY_B,
                       stroke_width=5) for d in dots]
        pots = [icon("coins", 0.6 + 0.22 * i, FOCUS).move_to(dots[i].get_center() + DOWN * (1.9 + 0.1 * i))
                for i in range(6)]
        pots.append(icon("coins", 2.0, FOCUS).move_to(dots[5].get_center() + RIGHT * 2.95))
        who2 = [text("Alex" if i % 2 == 0 else "Chris", LABEL, ROW if i % 2 == 0 else COL)
                .next_to(d, UP, buff=0.3) for i, d in enumerate(dots)]
        word_stop, word_pass = text("stop", LABEL, GREY_A).next_to(stops[0], RIGHT, buff=0.15), \
            text("pass", LABEL, GREY_A).next_to(passes[0], UP, buff=0.12)
        name = text("the centipede", HEAD, FOCUS).move_to(UP * 2.0 + RIGHT * 5.0)
        row = VGroup(*dots, *passes, *stops, *pots, *who2, word_stop, word_pass, name)
        row.center()
        row.shift(DOWN * 0.3)
        fourth = st.place("full", row)
        walker = Dot(dots[0].get_center(), radius=0.14, color=FOCUS).set_z_index(3)
        trail = VMobject().set_points_as_corners([d.get_center() for d in dots[:4]])

        b.step(fourth + [Create(VGroup(*dots)), *[GrowArrow(p) for p in passes]], t=1.4,
               cue="Do real people reason like this")
        b.step([Indicate(VGroup(*dots), color=FOCUS)], t=0.8, cue="One famous game was invented")
        b.step([FadeIn(name)], t=0.8, cue="It is called the centipede")
        b.step([FadeToColor(d, ROW if i % 2 == 0 else COL) for i, d in enumerate(dots)] + [FadeIn(w) for w in who2],
               t=1.0, cue="Two players take turns")
        b.step([GrowArrow(s) for s in stops] + [FadeIn(word_stop)], t=0.8, cue="you can stop")
        b.step([FadeIn(word_pass), Indicate(VGroup(*passes), color=FOCUS)], t=0.8, cue="or you can pass")
        b.step([FadeIn(p, shift=UP * 0.2) for p in pots], t=1.3, cue="let the total grow")
        b.step([FadeToColor(stops[0], KEEP)] + [m.animate.set_opacity(0.35) for m in (*stops[1:], *passes)] + [FadeToColor(m, GREY_D) for m in pots[1:]],
               t=1.0, cue="stop at the very first move")
        b.step([FadeIn(walker), MoveAlongPath(walker, trail)], t=1.6, cue="most pairs pass")

        # ---- 5. the chess tournament
        pic = photo("chess", 6.6)
        pc = bars([69, 100], ["chess players", "grandmasters"], [KEEP, KEEP], height=3.6, width=1.5, gap=1.0,
                  fmt="{:g}%")
        fifth = st.place("full", Group(pic, pc).arrange(RIGHT, buff=0.9))

        b.step(fifth + [FadeIn(pic), FadeIn(pc.base)], t=1.2, cue="Then two economists took the game")
        b.step([Indicate(pic.image, color=FOCUS, scale_factor=1.03)], t=0.8, cue="to a chess tournament")
        b.step([GrowFromEdge(pc.bar[0], DOWN), FadeIn(pc.value[0]), FadeIn(pc.label[0])], t=1.0,
               cue="per cent of the chess players")
        b.step([Indicate(pc.value[0], color=FOCUS)], t=0.7, cue="stopped at once")
        b.step([FadeIn(pc.label[1])], t=0.7, cue="And among grandmasters")
        b.step([GrowFromEdge(pc.bar[1], DOWN), FadeIn(pc.value[1])], t=1.0, cue="every single one did")

        # ---- 6. when it describes people well
        fig = [actor("user", "good at it", 2.2, MUTED) for _ in range(3)]
        tri = VGroup(*fig)
        fig[0].move_to(UP * 1.2)
        fig[1].move_to(LEFT * 3.2 + DOWN * 1.4)
        fig[2].move_to(RIGHT * 3.2 + DOWN * 1.4)
        links = [flow(fig[i], fig[j], colour=FOCUS, arc=0.4) for i in range(3) for j in range(3) if i != j]
        sixth = st.place("full", VGroup(tri, *links))

        b.step(sixth + [Create(f.pic) for f in fig] + [FadeIn(f.cap) for f in fig], t=1.2,
               cue="So backward induction describes people well")
        b.step([FadeToColor(f, KEEP) for f in fig], t=0.9, cue="everyone is good at it")
        b.step([GrowArrow(l.arrow) for l in links], t=0.8, cue="everyone knows")
        b.step([Indicate(VGroup(*[l.arrow for l in links]), color=FOCUS)], t=0.8, cue="the others are too")

        # ---- 7. the answer: the tree lit from the end
        u = g2_tree(PHONE, words=BOS_WORDS, height=4.6)
        up = Arrow(DOWN * 1.6, UP * 1.6, color=FOCUS, stroke_width=8).move_to(RIGHT * 6.4)
        seventh = st.place("full", VGroup(u, up))
        rr = [g2_ring(u, h) for h in ("O", "F", "")]

        b.step(seventh + u.reveal(), t=0.9, cue="That answers the third question")
        b.step(u.walk(["O", "Oo", "Ff"]), t=0.9, cue="The believable plans")
        b.step([Create(r) for r in rr], t=1.0, cue="best in every place")
        b.step([GrowArrow(up), Indicate(VGroup(*u.pay.values()), color=FOCUS)], t=0.9, cue="starting at the end")
        b.run()


def g2_week():
    """Last week's board: Battle of the Sexes, whole words."""
    return PayoffMatrix(["opera", "football"], ["opera", "football"], [[(2, 1), (0, 0)], [(0, 0), (1, 2)]],
                        cell=(1.8, 1.0), size=36)


class BeatCut(Scene):
    """The voluntary game, the method stuck at the oval, scissors, the three rules, a bad cut and a good
    one, the piece beside last week's board, and the three subgames of the phone game. Six pictures, 99.3 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCut")

        # ---- 1. the voluntary game and where the method gets stuck
        t = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.8)
        first = st.place("full", t)
        frame_y = t.frame("Y")
        mark = text("?", NUMBER, BROKEN).move_to(t.oval[0].get_center())
        cut = icon("scissors", 1.2, FOCUS).move_to(frame_y.get_left() + LEFT * 0.6 + DOWN * 0.6)
        sub = text("subgame", HEAD, FOCUS).next_to(frame_y, UP, buff=0.15).align_to(frame_y, RIGHT)

        b.step(first + t.reveal(), t=1.4)
        b.step(st.show("title", title("Where may we cut the tree?")), t=0.8, cue="Here is a game that breaks")
        b.step([Indicate(t.who[""], color=ROW)], t=0.8, cue="Alex first decides whether to play")
        b.step([Indicate(t.pay["N"], color=FOCUS, scale_factor=1.3)], t=0.8, cue="and each of them gets one and a half")
        b.step([Indicate(VGroup(*[m for m in t.after("Y") if m not in t.oval]), color=FOCUS, scale_factor=1.04)], t=0.9, cue="Say yes")
        b.step([Create(t.oval[0])], t=0.9, cue="The same moment")
        b.step([Indicate(VGroup(*[t.pay[h] for h in ("YOo", "YOf", "YFo", "YFf")]), color=FOCUS)], t=0.8,
               cue="Start at the end")
        b.step([Indicate(t.oval[0], color=COL)], t=0.8, cue="The last to move is Chris")
        b.step([Indicate(t.node["YO"], color=FOCUS, scale_factor=2.5)], t=0.7, cue="If Alex chose the opera")
        b.step(t.walk(["YOo"]), t=0.7, cue="then the opera")
        b.step([Indicate(t.node["YF"], color=FOCUS, scale_factor=2.5)], t=0.7, cue="If Alex chose the football")
        b.step(t.walk(["YFf"]), t=0.7, cue="then the football")
        b.step([Indicate(t.oval[0], color=BROKEN)], t=0.8, cue="But Chris cannot tell")
        b.step([FadeOut(t.who["YO"]), FadeIn(mark, scale=1.4)], t=0.8, cue="no best choice to write down")
        b.step([Indicate(mark, color=BROKEN, scale_factor=1.4)], t=0.8, cue="backward induction is stuck")
        b.step([FadeOut(mark), FadeIn(t.who["YO"]), Indicate(VGroup(t.node["Y"], t.node["N"] if "N" in t.node else t.node[""]),
                                        color=FOCUS)], t=0.8, cue="stop solving single nodes")
        b.step([Create(frame_y)], t=1.0, cue="solve a whole piece at once")
        b.step([FadeIn(cut, shift=DOWN * 0.3)], t=0.8, cue="Take a pair of scissors")
        b.step([Indicate(frame_y, color=KEEP)], t=0.8, cue="A piece that we can lift out")
        b.step([FadeIn(sub)], t=0.8, cue="is called a subgame")

        # ---- 2. the three rules, as three small drawings
        kw = dict(size=30, pay_size=32, name_size=28)
        pa = g2_tree((0, {"o": (2, 1), "f": (1, 2)}), width=3.0, height=2.4, **kw)
        pa.who[""].shift(UP * 0.22)                                     # clear of the ring round its node
        pb = g2_tree(PHONE, width=3.8, height=3.0, **kw)
        pc = g2_tree(PHONE, sets=[("O", "F")], width=3.8, height=3.0, **kw)
        names = ["one node at the top", "everything below", "ovals stay whole"]
        cols = [VGroup(p, text(n, BODY, GREY_A)).arrange(DOWN, buff=0.6) for p, n in zip((pa, pb, pc), names)]
        second = st.place("full", VGroup(*cols).arrange(RIGHT, buff=1.4, aligned_edge=DOWN))
        fa, fb, fc = pa.frame("", KEEP), pb.frame("", KEEP), pc.frame("", KEEP)
        root = g2_ring(pa, "")

        b.step(second + pa.reveal() + pb.reveal() + pc.reveal() + [Create(pc.oval[0])], t=1.2, cue="Where may we cut")
        b.step([Indicate(VGroup(*pa.edge.values(), *pb.edge.values(), *pc.edge.values()), color=FOCUS)], t=0.8, cue="Three rules")
        b.step([Create(root), Create(fa), FadeIn(cols[0][1])], t=1.0, cue="The piece begins at a single node")
        b.step([Create(fb), FadeIn(cols[1][1])], t=1.0, cue="It takes everything that comes after")
        b.step([Create(fc), FadeIn(cols[2][1])], t=0.8, cue="And it never")

        # ---- 3. the tempting cut, which splits the oval
        u = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.8)
        third = st.place("full", u)
        bad, good = u.frame("YO", BROKEN, buff=0.12), u.frame("Y", KEEP)     # between "Chris" and the next "opera"
        scis = icon("scissors", 1.2, BROKEN).move_to(bad.get_corner(UL) + LEFT * 0.4 + UP * 0.2)
        no = icon("x", 1.2, BROKEN).move_to(bad.get_left() + LEFT * 0.7 + DOWN * 0.8)
        okay = icon("check", 1.2, KEEP).move_to(good.get_corner(UR) + LEFT * 0.7 + UP * 0.5)

        b.step(third + u.reveal() + [Create(u.oval[0])], t=1.0, cue="Try to cut here")
        b.step([Create(bad), FadeIn(scis)], t=1.0, cue="below the opera branch")
        b.step([Indicate(u.node["YO"], color=FOCUS, scale_factor=2.5)], t=0.8, cue="It begins at one node")
        b.step([Indicate(u.oval[0], color=FOCUS)], t=0.9, cue="shares its oval with the one beside it")
        b.step([Indicate(VGroup(u.node["YO"], u.node["YF"]), color=COL, scale_factor=2.2)], t=0.9,
               cue="Chris would be standing in two pieces")
        b.step([Create(no)], t=0.8, cue="Not allowed")

        # ---- 4. the cut after yes
        b.step([FadeOut(bad), FadeOut(scis), FadeOut(no), Create(good)], t=1.0, cue="Cut here instead")
        b.step([Indicate(u.node["Y"], color=FOCUS, scale_factor=2.5)], t=0.8, cue="One node")
        b.step([Indicate(VGroup(u.after("Y")), color=FOCUS, scale_factor=1.03)], t=0.8, cue="everything below it")
        b.step([Indicate(u.oval[0], color=KEEP)], t=0.8, cue="and the oval in one piece")
        b.step([Create(okay)], t=0.8, cue="That is a subgame")

        # ---- 5. the piece is last week's game; the whole tree counts
        w = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=7.8, height=5.4, size=26, pay_size=30,
                     name_size=26)
        for h in ("YOo", "YOf", "YFo", "YFf"):                          # steep branches: "football" and "opera"
            w.act[h].shift(w.edge[h].get_unit_vector() * -0.35)         # touched where the wide tree needs the room
        m = g2_week()
        same = text("=", NUMBER, KEEP)
        fifth = st.place("full", VGroup(w, same, m).arrange(RIGHT, buff=0.75))
        inner, outer = w.frame("Y", KEEP, buff=0.14), w.frame("", FOCUS, buff=0.36)
        two = text("2", NUMBER, FOCUS).next_to(m, DOWN, buff=0.4)

        b.step(fifth + w.reveal() + [Create(w.oval[0]), Create(inner)], t=1.0, cue="In fact it is last week's game")
        b.step([FadeIn(same), FadeIn(m)], t=1.0)
        b.step([Create(outer)], t=0.9, cue="the whole tree also counts")
        b.step([FadeIn(two, scale=1.4), Indicate(inner, color=KEEP), Indicate(outer, color=FOCUS)], t=1.0,
               cue="So this game has two subgames")

        # ---- 6. perfect information: every decision node begins one
        p = g2_tree(PHONE, words=BOS_WORDS, height=4.5)
        sixth = st.place("full", p)
        rings = [g2_ring(p, h) for h in ("", "O", "F")]
        f_all, f_o, f_f = p.frame("", FOCUS, buff=0.4), p.frame("O", KEEP, buff=0.12), p.frame("F", KEEP, buff=0.12)
        q = text("?", NUMBER, FOCUS).move_to(p.get_corner(UR) + LEFT * 0.4 + DOWN * 0.3)
        three = text("3", NUMBER, FOCUS).move_to(q)

        b.step(sixth + p.reveal(), t=1.2, cue="With perfect information")
        b.step([Indicate(VGroup(*p.edge.values()), color=FOCUS)], t=0.8, cue="no ovals to protect")
        b.step([Create(r) for r in rings], t=1.0, cue="Every decision node begins a subgame")
        b.step([FadeIn(q, scale=1.3)], t=0.8, cue="So how many are there")
        b.step([Indicate(q, color=FOCUS, scale_factor=1.4)], t=0.8, cue="Count them before I do")
        b.step([FadeOut(q), FadeIn(three), Create(f_all)], t=1.0, cue="Three")
        b.step([Create(f_o)], t=0.8, cue="and one for each call")
        b.step([Create(f_f)], t=0.8, cue="that Chris could receive")
        b.run()


class BeatSPE(Scene):
    """The definition on the voluntary tree, its author, the part nobody checked, circles inside circles, the
    smallest pieces, and the checklist with a hole. Six pictures, 75.3 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatSPE")

        # ---- 1. Nash in every subgame
        t = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.5)
        first = st.place("full", t)
        fin, fout = t.frame("Y", KEEP, buff=0.17), t.frame("", FOCUS, buff=0.42)
        lin = text("Nash?", BODY, FOCUS).next_to(fin, UP, buff=0.1).align_to(fin, RIGHT).shift(LEFT * 0.3)
        lout = text("Nash?", BODY, FOCUS).move_to(fout.get_corner(UL) + RIGHT * 1.1 + DOWN * 0.4)
        tick_in, tick_out = icon("check", 0.7, KEEP).move_to(lin), icon("check", 0.7, KEEP).move_to(lout)

        b.step(first + t.reveal() + [Create(t.oval[0])], t=1.4)
        b.step(t.walk(["Y", "YO"], ROW, 8) + t.walk(["YOo", "YFo"], COL, 8), t=0.8, cue="A profile of strategies")
        b.step(st.show("title", title("Subgame perfect equilibrium")), t=0.8, cue="subgame perfect equilibrium")
        b.step([Create(fout), Create(fin)], t=1.0, cue="in every subgame")
        b.step([FadeIn(lout), Indicate(fout, color=FOCUS)], t=0.7, cue="In the whole game")
        b.step([FadeIn(lin), Indicate(fin, color=FOCUS)], t=0.7, cue="every piece you can cut out")
        b.step([FadeOut(lin), FadeOut(lout), FadeIn(tick_in, scale=1.4), FadeIn(tick_out, scale=1.4)], t=0.6)

        # ---- 2. Selten
        pic = photo("selten", 4.0)
        left = Group(pic, text("Reinhard Selten", BODY, WHITE)).arrange(DOWN, buff=0.2)
        year, prize = text("1994", NUMBER, FOCUS), icon("award", 1.5, FOCUS)
        names = [text("John Nash", HEAD, WHITE), text("John Harsanyi", HEAD, WHITE)]
        right = VGroup(VGroup(prize, year).arrange(RIGHT, buff=0.4), *names).arrange(DOWN, buff=0.25)
        second = st.place("full", Group(left, right).arrange(RIGHT, buff=1.4))

        b.step(second + [FadeIn(pic), FadeIn(left[1])], t=1.2, cue="The idea belongs to Reinhard Selten")
        b.step([FadeIn(prize), FadeIn(year, scale=1.3)], t=0.9, cue="the Nobel prize")
        b.step([FadeIn(names[0])], t=0.8, cue="next to John Nash")
        b.step([FadeIn(names[1])], t=0.8, cue="and John Harsanyi")

        # ---- 3. read it slowly: what nobody checked
        u = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.5)
        third = st.place("full", u)
        gin, gout = u.frame("Y", KEEP, buff=0.17), u.frame("", FOCUS, buff=0.42)
        glow = Dot(u.pay["YOo"].get_center(), radius=0.38, color=FOCUS).set_fill(FOCUS, 0.55).set_z_index(3)
        tickp = icon("check", 0.7, KEEP).next_to(u.pay["YOo"], RIGHT, buff=0.2)

        b.step(third + u.reveal() + [Create(u.oval[0])], t=1.2, cue="Read it slowly")
        b.step([Create(gout), Create(gin)], t=1.0, cue="In every subgame")
        b.step([Circumscribe(VGroup(u.after("YF")), color=FOCUS), Indicate(u.edge["N"], color=FOCUS)], t=1.2,
               cue="the play never reaches")
        b.step(u.walk(["Y", "YO", "YOo"]), t=0.9, cue="On the path")
        b.step([FadeIn(tickp, scale=1.4)], t=0.8, cue="Nash has already done the checking")
        b.step([FadeIn(glow), MoveAlongPath(glow, Line(u.pay["YOo"].get_center(), u.node["YF"].get_center()))],
               t=1.1, cue="Off the path")
        b.step([FadeToColor(glow, BROKEN), Indicate(VGroup(u.after("YF")), color=BROKEN, scale_factor=1.05)], t=1.0,
               cue="the check was missing")

        # ---- 4. circles inside circles
        big = Circle(radius=2.8, color=GREY_A, stroke_width=5)
        small = Circle(radius=1.4, color=KEEP, stroke_width=6).shift(LEFT * 0.9)
        lbig = text("Nash", HEAD, GREY_A).move_to(big.get_top() + DOWN * 0.45)
        lsmall = text("subgame\nperfect", LABEL, KEEP, line_spacing=0.8).move_to(small)
        dot = Dot(big.get_center() + RIGHT * 2.0, radius=0.22, color=BROKEN)
        lbluff = text("always football", LABEL, BROKEN).next_to(big, RIGHT, buff=0.6)
        link = Line(dot.get_center(), lbluff.get_left() + LEFT * 0.1, color=BROKEN, stroke_width=3)
        spacer = Rectangle(width=lbluff.width + 0.6, height=0.1, stroke_opacity=0, fill_opacity=0).next_to(big, LEFT, buff=0)
        fourth = st.place("full", VGroup(big, small, lbig, lsmall, dot, lbluff, link, spacer))

        b.step(fourth + [Create(big), Create(small), FadeIn(lsmall)], t=1.2, cue="The whole game is one of its own")
        b.step([FadeIn(lbig), Indicate(big, color=GREY_A, scale_factor=1.03)], t=1.0, cue="also a Nash equilibrium")
        b.step([Indicate(big, color=BROKEN, scale_factor=1.03)], t=0.8, cue="The reverse is false")
        b.step([FadeIn(dot, scale=2), Create(link), FadeIn(lbluff)], t=1.0, cue="always football showed us why")
        b.step([Indicate(small, color=KEEP), Indicate(big, color=GREY_A)], t=1.0,
               cue="a small circle inside a larger one")

        # ---- 5. perfect information: the smallest pieces
        p = g2_tree(PHONE, words=BOS_WORDS, width=10.0, height=4.8)
        up = Arrow(DOWN * 1.6, UP * 1.6, color=FOCUS, stroke_width=8).move_to(RIGHT * 7.0)
        lup = text("backward induction", LABEL, FOCUS).next_to(up, UP, buff=0.15)
        fifth = st.place("full", VGroup(p, up, lup))
        po, pf = p.frame("O", KEEP), p.frame("F", KEEP)

        b.step(fifth + p.reveal(), t=1.2, cue="When the information is perfect")
        b.step([Create(po), Create(pf)], t=1.0, cue="the smallest pieces")
        b.step([Indicate(p.node["O"], color=FOCUS, scale_factor=2.5), Indicate(p.node["F"], color=FOCUS,
                scale_factor=2.5)], t=0.9, cue="one person making one choice")
        b.step([GrowArrow(up), FadeIn(lup)], t=1.0, cue="the same as backward induction")

        # ---- 6. the checklist, with a hole
        heads = ["subgame", "what each does", "why nobody gains"]
        widths, rowh = [3.4, 4.9, 3.6], 1.0
        body = [["whole game", "Alex: opera; Chris: follow", "2 beats 1"], ["after the opera", "Chris: opera", "1 beats 0"],
                ["after the football", "Chris: football", "2 beats 0"]]
        cells, texts = {}, {}
        for r in range(4):
            for c in range(3):
                x = sum(widths[:c]) + widths[c] / 2
                box = Rectangle(width=widths[c], height=rowh, color=GREY_B, stroke_width=2.5).move_to([x, -r * rowh, 0])
                cells[(r, c)] = box
                words = heads[c] if r == 0 else body[r - 1][c]
                texts[(r, c)] = text(words, LABEL, GREY_A if r == 0 else (WHITE if c == 0 else ROW if c == 1 else KEEP)).move_to(box)
        for r, n in ((1, len("Alex:opera;")), (2, 0), (3, 0)):
            texts[(r, 1)][n:].set_color(COL)
        for r in range(4):
            level(*[texts[(r, c)] for c in range(3)])
        grid = VGroup(*cells.values(), *texts.values())
        gap = Rectangle(width=sum(widths), height=3 * rowh + 0.3, color=GREY_D, stroke_width=0).move_to(grid)
        sixth = st.place("full", VGroup(grid, gap))
        frame6 = DashedVMobject(SurroundingRectangle(VGroup(*[cells[(r, c)] for r in range(1, 4) for c in range(3)]),
                                                     buff=0.12, corner_radius=0.15, color=FOCUS, stroke_width=4), num_dashes=70)
        row2 = VGroup(texts[(2, 0)], texts[(2, 1)], texts[(2, 2)])
        bluff = VGroup(text("always football", LABEL, BROKEN), Dot(radius=0.25, color=BROKEN)).arrange(RIGHT, buff=0.2)
        bluff.move_to(cells[(2, 0)].get_center() + RIGHT * 0.2)
        end_dx = cells[(2, 2)].get_right()[0] + 0.3 - bluff[1].get_center()[0]

        b.step(sixth + [Create(VGroup(*cells.values()))] + [FadeIn(texts[(0, c)]) for c in range(3)], t=1.2,
               cue="how do you show, on paper")
        b.step([FadeIn(texts[(r, 0)]) for r in (1, 2, 3)] + [Create(frame6)], t=1.0, cue="List the subgames")
        b.step([Indicate(texts[(r, 0)], color=FOCUS) for r in (1, 2, 3)], t=1.4, cue="Then take them one by one")
        b.step([FadeIn(texts[(r, 1)]) for r in (1, 2, 3)], t=1.0, cue="say what each player does there")
        b.step([FadeIn(texts[(r, 2)]) for r in (1, 2, 3)], t=1.0, cue="why nobody gains by changing it")
        b.step([Indicate(VGroup(*[cells[(r, 0)] for r in (1, 2, 3)]), color=FOCUS, scale_factor=1.02)], t=0.9,
               cue="One line for each subgame")
        b.step([FadeOut(row2), *[FadeToColor(cells[(2, c)], BROKEN) for c in range(3)]], t=1.0, cue="Leave one out")
        b.step([Indicate(VGroup(*[cells[(2, c)] for c in range(3)]), color=BROKEN, scale_factor=1.03)], t=0.9,
               cue="the argument has a hole")
        b.step([FadeIn(bluff)], t=0.7, cue="the hole is exactly")
        b.step([bluff.animate.shift(RIGHT * end_dx)], t=1.1, cue="a bluff can hide")
        b.run()


def g2_eq(first, then, chris, size=24, width=3.7):
    """A voluntary-game profile written whole: Alex's letter (two lines) over Chris's (one)."""
    return VGroup(g2_letter("Alex", [("first move", first), ("then", then)], ROW, width=width, size=size),
                  g2_letter("Chris", [("in the oval", chris)], COL, width=width, size=size)).arrange(DOWN, buff=0.3)


class BeatVoluntary(Scene):
    """All the equilibria of the game where Alex may stay out, and the trap. Nine pictures, 124.1 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatVoluntary")

        # ---- 1. the game, then the small piece with its three equilibria
        t = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.8)
        first = st.place("full", t)
        fy = t.frame("Y")

        b.step(first + t.reveal() + [Create(t.oval[0])], t=0.98)
        b.step(st.show("title", title("Alex may stay out")) + [Indicate(t.edge["N"], color=FOCUS)], t=0.8,
               cue="where Alex may stay out")
        b.step([Indicate(t.pay["N"], color=FOCUS, scale_factor=1.3)], t=0.8, cue="worth one and a half")
        b.step([Create(fy)], t=0.9, cue="First the small piece")

        piece = g2_tree(PHONE, sets=[("O", "F")], words=BOS_WORDS, width=6.4, height=4.2, size=26, pay_size=30,
                         name_size=26)
        week = PayoffMatrix(["opera", "football"], ["opera", "football"], [[(2, 1), (0, 0)], [(0, 0), (1, 2)]],
                            cell=(2.0, 1.0), size=34)
        disc = VGroup(Sector(radius=0.55, start_angle=PI / 2, angle=PI, color=ROW, fill_opacity=0.9,
                             stroke_width=0),
                      Sector(radius=0.55, start_angle=-PI / 2, angle=PI, color=COL, fill_opacity=0.9,
                             stroke_width=0))
        mixed = VGroup(disc, text("mixed", LABEL, GREY_A), pair("2/3", "2/3", 36)).arrange(RIGHT, buff=0.3)
        right = VGroup(week, mixed).arrange(DOWN, buff=0.5)
        second = st.place("full", VGroup(piece, right).arrange(RIGHT, buff=0.8))
        r1, r2 = week.ring(0, 0), week.ring(1, 1)

        b.step(second + piece.reveal() + [Create(piece.oval[0])], t=1.0, cue="last week's game")
        b.step([FadeIn(week)], t=0.9, cue="three Nash equilibria")
        b.step([Create(r1)], t=0.7, cue="Both at the opera")
        b.step([Indicate(week.pay[(0, 0)][0], color=ROW), Indicate(week.pay[(0, 0)][1], color=COL)], t=0.7,
               cue="worth two and one")
        b.step([Create(r2)], t=0.7, cue="Both at the football")
        b.step([Indicate(week.pay[(1, 1)][0], color=ROW), Indicate(week.pay[(1, 1)][1], color=COL)], t=0.7,
               cue="worth one and two")
        b.step([FadeIn(disc, scale=1.4), FadeIn(mixed[1])], t=0.8, cue="And the mixed one")
        b.step([FadeIn(mixed[2])], t=0.8, cue="each expects two thirds")

        # ---- 2. three times: the piece replaced by its value, compared with 1.5
        red = g2_tree((0, {"N": (1.5, 1.5), "Y": (2, 1)}), words=BOS_WORDS, width=7.4, height=3.8, size=32,
                       pay_size=48, name_size=32)
        spot = red.pay["Y"].get_center()
        red.remove(red.pay["Y"])
        del red.pay["Y"]
        box = VGroup(DashedVMobject(RoundedRectangle(width=3.0, height=0.9, corner_radius=0.2, color=FOCUS,
                                                     stroke_width=4)), text("last week's game", LABEL, FOCUS))
        box.move_to(spot)
        pa_, pb_, pc_ = (pair(2, 1, 48).move_to(spot), pair(1, 2, 48).move_to(spot), pair("2/3", "2/3", 48).move_to(spot))
        cmps = [text("2 > 1.5", HEAD, KEEP), text("1 < 1.5", HEAD, BROKEN), text("2/3 < 1.5", HEAD, BROKEN)]
        low = red.get_bottom() + DOWN * 0.7
        for c in cmps:
            c.move_to(low)
        def card(l1, l2):
            box_ = Rectangle(width=4.8, height=1.5, color=GREY_B, stroke_width=2.5)
            t1 = text(l1, LABEL, ROW).move_to(box_.get_center() + UP * 0.33)
            t2 = text(l2, LABEL, COL).move_to(box_.get_center() + DOWN * 0.33)
            c = VGroup(box_, t1, t2)
            c.box, c.l1, c.l2 = box_, t1, t2
            return c
        cards = [card("Alex: yes, then opera", "Chris: opera"), card("Alex: no, then football", "Chris: football"),
                 card("Alex: no, then mix", "Chris: mix")]
        col_ = VGroup(*cards).arrange(DOWN, buff=0.3)
        third = st.place("full", VGroup(VGroup(red, box, pa_, pb_, pc_, *cmps), col_).arrange(RIGHT, buff=0.9))

        b.step(third + red.reveal() + [FadeIn(box)] + [Create(c.box) for c in cards], t=1.0, cue="Take them one at a time")
        b.step([Indicate(red.who[""], color=ROW)], t=0.8, cue="step back to the first choice of Alex")
        b.step([FadeOut(box), FadeIn(pa_)], t=0.8, cue="Suppose the piece ends at the opera")
        b.step([Indicate(pa_[0], color=ROW, scale_factor=1.4)], t=0.7, cue="Then going in is worth two")
        b.step([FadeIn(cmps[0])], t=0.8, cue="two beats one and a half")
        b.step(red.walk(["Y"]), t=0.7, cue="Alex goes in")
        b.step([Indicate(cards[0].box, color=FOCUS, scale_factor=1.03)], t=0.9, cue="The first equilibrium reads like this")
        b.step([FadeIn(cards[0].l1)], t=0.9, cue="Alex yes and then opera")
        b.step([FadeIn(cards[0].l2)], t=0.7, cue="Chris opera")
        b.step([FadeOut(pa_), FadeOut(cmps[0]), FadeIn(pb_), red.edge["Y"].animate.set_stroke(GREY_A, 4.5)],
               t=0.9, cue="Suppose it ends at the football")
        b.step([Indicate(pb_[0], color=ROW, scale_factor=1.4)], t=0.7, cue="Then going in is worth one")
        b.step([FadeIn(cmps[1])], t=0.8, cue="one is less than one and a half")
        b.step(red.walk(["N"]), t=0.7, cue="Alex stays out")
        b.step([Indicate(cards[1].box, color=FOCUS, scale_factor=1.03)], t=0.8, cue="The second equilibrium")
        b.step([FadeIn(cards[1].l1)], t=0.9, cue="Alex no and then football")
        b.step([FadeIn(cards[1].l2)], t=0.7, cue="Chris football")
        b.step([FadeOut(pb_), FadeOut(cmps[1]), FadeIn(pc_), red.edge["N"].animate.set_stroke(GREY_A, 4.5)],
               t=0.9, cue="Suppose they mix")
        b.step([Indicate(pc_[0], color=ROW, scale_factor=1.3)], t=0.7, cue="Going in is worth two thirds")
        b.step([FadeIn(cmps[2])] + red.walk(["N"]), t=0.8, cue="Alex stays out again")
        b.step([Indicate(cards[2].box, color=FOCUS, scale_factor=1.03), FadeIn(cards[2].l1), FadeIn(cards[2].l2)], t=0.9,
               cue="That is the third")

        # ---- 3. the unread line of the second equilibrium
        u = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=11.0, height=4.8)
        fourth = st.place("full", u)
        eye = icon("eye-off", 1.0, GREY_A).move_to(u.act["YF"].get_right() + RIGHT * 0.7)
        ex, p0 = u.act["YFf"].get_right()[0] + 0.3, u.pay["YFf"].get_right() + RIGHT * 0.15
        p1 = np.array([ex, u.node[""].get_center()[1], 0])
        elbow = VGroup(VMobject(color=FOCUS, stroke_width=6).set_points_as_corners([p0, [ex, p0[1], 0], p1]),
                       Arrow(p1, u.node[""].get_center() + RIGHT * 0.35, buff=0, color=FOCUS, stroke_width=6))

        b.step(fourth + u.reveal() + [Create(u.oval[0])] + u.walk(["N"]), t=1.2, cue="Look at the second one")
        b.step([Indicate(u.pay["N"], color=FOCUS, scale_factor=1.3)], t=0.8, cue="Alex stays out and the plan")
        b.step(u.walk(["Y", "YF", "YFf"], FOCUS, 9), t=0.9, cue="still has to say football")
        b.step([FadeIn(eye, scale=1.3)], t=0.8, cue="Nobody will ever read that line")
        b.step([Indicate(u.oval[0], color=COL), Indicate(u.pay["YFf"][1], color=COL, scale_factor=1.4)], t=1.0,
               cue="the reason that Chris would go")
        b.step([Create(elbow)], t=1.2, cue="the reason that Alex stays out")

        # ---- 4. the trap
        la = g2_letter("Alex", [("first move", "no"), ("then", "opera")], ROW, width=4.6, size=28)
        lc = g2_letter("Chris", [("in the oval", "football")], COL, width=4.6, size=28)
        qs = VGroup(text("Nash?", NUMBER, FOCUS), text("subgame perfect?", NUMBER, FOCUS)).arrange(DOWN, buff=0.8,
                                                                                                  aligned_edge=LEFT)
        fifth = st.place("full", VGroup(VGroup(la, lc).arrange(DOWN, buff=0.6), qs).arrange(RIGHT, buff=1.2))
        yes_ = icon("check", 1.4, KEEP).next_to(qs[0], RIGHT, buff=0.4)

        b.step(fifth + [FadeIn(la.paper), FadeIn(la.head), FadeIn(lc.paper), FadeIn(lc.head)], t=1.0,
               cue="Now a trap")
        b.step([FadeIn(la.ask[0]), FadeIn(la.say[0]), FadeIn(la.ask[1]), FadeIn(la.say[1])], t=1.0,
               cue="Alex says no and then opera")
        b.step([FadeIn(lc.ask[0]), FadeIn(lc.say[0])], t=0.8, cue="Chris says football")
        b.step([FadeIn(qs[0])], t=0.8, cue="Is that a Nash equilibrium")
        b.step([FadeIn(qs[1])], t=0.8, cue="Is it subgame perfect")
        b.step([Indicate(qs, color=FOCUS, scale_factor=1.06)], t=1.0, cue="Decide before I go on")
        b.step([FadeToColor(qs[0], KEEP), FadeIn(yes_, scale=1.3)], t=0.9, cue="Nash yes")

        # ---- 5. why it is Nash
        v = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.8)
        sixth = st.place("full", v)

        b.step(sixth + v.reveal() + [Create(v.oval[0])] + v.walk(["N"]) + v.walk(["YO"], GREY_A, 4.5), t=0.5,
               cue="Alex gets")
        b.step([Indicate(v.pay["N"], color=FOCUS, scale_factor=1.3)], t=0.8, cue="one and a half")
        b.step(v.walk(["YFf"], COL, 8) + v.walk(["YOf"], COL, 8), t=0.9, cue="going in against football")
        b.step([Indicate(v.pay["YOf"][0], color=ROW, scale_factor=1.5), Indicate(v.pay["YFf"][0], color=ROW,
                scale_factor=1.5)], t=0.9, cue="pays one at most")
        b.step([Indicate(v.oval[0], color=COL)], t=0.9, cue="Chris is never asked")
        b.step([FadeIn(icon("check", 1.2, KEEP).next_to(v.pay["N"], DOWN, buff=0.25))], t=0.9,
               cue="Nobody gains by moving alone")

        # ---- 6. inside the small piece
        bd = PayoffMatrix(["opera", "football"], ["opera", "football"], [[(2, 1), (0, 0)], [(0, 0), (1, 2)]],
                          row_player="Alex", col_player="Chris", cell=(2.8, 1.5), size=50)
        seventh = st.place("full", bd)
        ring_bad = bd.ring(0, 1, BROKEN)
        c01, c00, c11 = bd.cells[(0, 1)], bd.cells[(0, 0)], bd.cells[(1, 1)]
        sw_c = Arrow([c01.get_center()[0], c01.get_bottom()[1] + 0.25, 0], [c00.get_center()[0], c00.get_bottom()[1] + 0.25, 0],
                     color=COL, buff=0, stroke_width=10)
        sw_a = Arrow([c01.get_right()[0] - 0.25, c01.get_center()[1], 0], [c01.get_right()[0] - 0.25, c11.get_center()[1], 0],
                     color=ROW, buff=0, stroke_width=10)
        out = icon("x", 1.0, BROKEN).move_to(c01.get_corner(UR))

        b.step(seventh + [FadeIn(bd)], t=1.0, cue="Now look inside the small piece")
        b.step([Create(ring_bad)], t=0.8, cue="Opera against football")
        b.step([GrowArrow(sw_a), GrowArrow(sw_c), Indicate(bd.pay[(1, 1)][0], color=ROW),
                Indicate(bd.pay[(0, 0)][1], color=COL)], t=1.2, cue="Either one would rather switch")
        b.step([FadeIn(out, scale=1.3)], t=0.8, cue="It is not Nash there")
        b.step([FadeOut(sw_a), FadeOut(sw_c)], t=0.7, cue="so it is out")

        # ---- 7. three pure equilibria, two pass
        cols = [g2_eq("yes", "opera", "opera", 22, 3.5), g2_eq("no", "football", "football", 22, 3.5),
                g2_eq("no", "opera", "football", 22, 3.5)]
        end = text("1.5, 1.5", HEAD, GREY_A)
        eighth = st.place("full", VGroup(VGroup(*cols).arrange(RIGHT, buff=0.7), end).arrange(DOWN, buff=1.0))
        ticks = [icon("check", 0.9, KEEP).move_to(c.get_corner(UR)) for c in cols[:2]]
        bad = icon("x", 0.9, BROKEN).move_to(cols[2].get_corner(UR))
        mid_x = (cols[1].get_center()[0] + cols[2].get_center()[0]) / 2
        end.move_to([mid_x, end.get_center()[1], 0])
        arr = [Arrow(cols[i].get_bottom() + DOWN * 0.1, end.get_top() + UP * 0.2 + RIGHT * 0.35 * (1 if i == 2 else -1),
                     buff=0.05, color=GREY_A, stroke_width=5) for i in (1, 2)]

        b.step(eighth + [FadeIn(c) for c in cols], t=1.2, cue="Three pure Nash equilibria")
        b.step([FadeIn(t_, scale=1.3) for t_ in ticks], t=0.8, cue="two of them pass")
        b.step([FadeIn(bad, scale=1.3)], t=0.8, cue="The one that failed")
        b.step([GrowArrow(a_) for a_ in arr] + [FadeIn(end)], t=1.0, cue="ends exactly like one that passed")
        b.step([Indicate(end, color=FOCUS, scale_factor=1.2)], t=0.8, cue="Both have Alex at home")
        b.step([Indicate(cols[1][0].say[1], color=KEEP), Indicate(cols[2][0].say[1], color=BROKEN)], t=1.0,
               cue="Only the whole letter")

        # ---- 8. the survivors compared
        g1 = bars([2, 1], ["Alex", "Chris"], [ROW, COL], height=3.2, width=1.2, gap=0.5)
        g2 = bars([1.5, 1.5], ["Alex", "Chris"], [ROW, COL], height=3.2 * 1.5 / 2, width=1.2, gap=0.5)
        cap1, cap2 = text("yes, opera", LABEL, GREY_A), text("no, football", LABEL, GREY_A)
        left, right2 = VGroup(g1, cap1).arrange(DOWN, buff=0.4), VGroup(g2, cap2).arrange(DOWN, buff=0.4)
        both = VGroup(left, right2).arrange(RIGHT, buff=2.4)
        g2.shift(UP * (g1.base.get_y() - g2.base.get_y())), level(cap1, cap2)
        ninth = st.place("full", both)
        verdict = text("neither dominates", HEAD, FOCUS).move_to(UP * 2.2)

        b.step(ninth + [FadeIn(g1.base), FadeIn(g2.base), FadeIn(cap1), FadeIn(cap2)] +
               [FadeIn(g1.label[i]) for i in (0, 1)] + [FadeIn(g2.label[i]) for i in (0, 1)], t=1.0,
               cue="Is one of the survivors better")
        b.step([GrowFromEdge(g1.bar[0], DOWN), FadeIn(g1.value[0]), GrowFromEdge(g1.bar[1], DOWN), FadeIn(g1.value[1])],
               t=0.7, cue="Two and one")
        b.step([GrowFromEdge(g2.bar[0], DOWN), FadeIn(g2.value[0]), GrowFromEdge(g2.bar[1], DOWN), FadeIn(g2.value[1])],
               t=1.0, cue="or one and a half each")
        b.step([Indicate(VGroup(g1.bar[0], g1.value[0]), color=FOCUS)], t=0.8, cue="Alex prefers the first")
        b.step([Indicate(VGroup(g2.bar[1], g2.value[1]), color=FOCUS)], t=0.8, cue="and Chris the second")
        b.step([FadeIn(verdict)], t=0.9, cue="Neither one Pareto dominates")

        # ---- 9. the answer: cut where the ovals allow it
        z = g2_tree(VOLUNTARY, sets=[("YO", "YF")], words=BOS_WORDS, width=12.0, height=4.5)
        tenth = st.place("full", z)
        zin, zout = z.frame("Y", KEEP, buff=0.17), z.frame("", FOCUS, buff=0.42)
        sc = icon("scissors", 1.2, FOCUS).move_to(zin.get_left() + LEFT * 0.6 + DOWN * 0.6)
        n1, n2 = (icon("check", 0.8, KEEP).move_to(zin.get_corner(UL) + RIGHT * 0.55 + DOWN * 0.5),
                  icon("check", 0.8, KEEP).move_to(zout.get_corner(UL) + RIGHT * 0.6 + DOWN * 0.3))

        b.step(tenth + z.reveal() + [Create(z.oval[0])], t=1.2, cue="That answers the fourth question")
        b.step([Create(zin), Create(zout), FadeIn(sc)], t=1.2, cue="cut the tree where the ovals allow it")
        b.step([FadeIn(n1, scale=1.4), FadeIn(n2, scale=1.4)], t=1.0, cue="ask for Nash in every piece")
        b.run()


class BeatCapacity(Scene):
    """Two shops undercut to cost, the hidden assumption, demand with a wall at sixty, the queue model,
    residual demand, and price at cost failing. Six pictures, 82.8 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCapacity")

        # ---- 1. last week: undercutting down to the cost
        sa, sb = actor("building-store", "firm 1", 2.6, ROW), actor("building-store", "firm 2", 2.6, COL)
        sa.move_to(LEFT * 5.2), sb.move_to(RIGHT * 5.2)
        ta, tb = icon("tag", 1.7, ROW).move_to(LEFT * 1.6 + UP * 1.8), icon("tag", 1.7, COL).move_to(RIGHT * 1.6 + UP * 1.8)
        base = DashedLine(LEFT * 6.4, RIGHT * 6.4, color=MUTED).shift(DOWN * 2.2)
        lbase = text("cost", LABEL, MUTED).next_to(base, UP, buff=0.12).align_to(base, LEFT)
        first = st.place("full", VGroup(sa, sb, ta, tb, base, lbase))

        b.step(first + [Create(sa.pic), Create(sb.pic), FadeIn(sa.cap), FadeIn(sb.cap), Create(base), FadeIn(lbase)], t=1.4)
        b.step(st.show("title", title("What if the factories are small?")) + [FadeIn(ta), FadeIn(tb)], t=0.9,
               cue="What does all this say about firms")
        b.step([Indicate(VGroup(ta, tb), color=FOCUS)], t=0.8, cue="two firms set prices")
        b.step([FadeToColor(ta, BROKEN), FadeToColor(tb, BROKEN)], t=0.8, cue="it went badly for them")
        b.step([ta.animate.shift(DOWN * 1.0)], t=0.56, cue="They undercut each other")
        b.step([tb.animate.shift(DOWN * 1.6)], t=0.56)
        b.step([ta.animate.shift(DOWN * 2.1), tb.animate.shift(DOWN * 1.5)], t=1.0, cue="until the price was equal to the cost")
        b.step([Indicate(VGroup(ta, tb, base), color=KEEP)], t=0.8, cue="Two firms were enough for perfect competition")

        # ---- 2. the quiet assumption: one factory serves a giant queue
        fac = actor("building-factory-2", "one factory", 3.6, MUTED)
        queue = VGroup(*[icon("user", 1.7, GREY_B) for _ in range(8)]).arrange(RIGHT, buff=0.05)
        row = VGroup(queue, fac).arrange(RIGHT, buff=1.8)
        toward = flow(queue, fac.pic, colour=GREY_A, width=10)
        second = st.place("full", VGroup(row, toward))
        no = icon("x", 1.6, BROKEN).move_to(queue.get_center())

        b.step(second + [Create(fac.pic), FadeIn(fac.cap), FadeIn(queue)], t=1.2, cue="used a quiet assumption")
        b.step([FadeToColor(fac, ROW), GrowArrow(toward.arrow)], t=0.9, cue="could always serve the whole market")
        b.step([FadeIn(no, scale=1.4)], t=0.8, cue="Take it away")

        # ---- 3. demand with a wall at sixty
        ax, g = axes_panel((0, 100, 20), (0, 100, 20), None, None, width=9.6, height=4.8)
        lq = text("quantity", LABEL, GREY_B).next_to(ax.c2p(100, 0), DOWN, buff=0.35)
        lp = text("price", LABEL, GREY_B).next_to(ax.c2p(0, 100), UP, buff=0.15)
        dem = ax.plot(lambda q: 100 - q, x_range=[0, 100], color=WHITE, stroke_width=5)
        ldem = text("100 \u2212 p", LABEL, WHITE).next_to(ax.c2p(12, 88), UR, buff=0.1)
        cost = DashedLine(ax.c2p(0, 5), ax.c2p(100, 5), color=MUTED)
        lcost = text("cost 5", LABEL, MUTED).next_to(ax.c2p(0, 5), LEFT, buff=0.15)
        wall = Line(ax.c2p(60, 0), ax.c2p(60, 100), color=FOCUS, stroke_width=6)
        l60 = text("60", LABEL, FOCUS).next_to(ax.c2p(60, 0), DOWN, buff=0.12)
        l40 = text("40", LABEL, FOCUS).next_to(ax.c2p(0, 40), LEFT, buff=0.15)
        h40 = DashedLine(ax.c2p(0, 40), ax.c2p(60, 40), color=FOCUS, stroke_width=3)
        dot = Dot(ax.c2p(60, 40), radius=0.12, color=FOCUS)
        past = Line(ax.c2p(60, 30), ax.c2p(70, 30), color=BROKEN, stroke_width=7)
        dot2 = Dot(ax.c2p(70, 30), radius=0.12, color=BROKEN)
        third = st.place("full", VGroup(g, lq, lp, dem, ldem, cost, lcost, wall, l60, l40, h40, dot, past, dot2))

        b.step(third + [Create(g), FadeIn(lq), FadeIn(lp), Create(dem), FadeIn(ldem)], t=1.3, cue="Demand is one hundred minus the price")
        b.step([Create(cost), FadeIn(lcost)], t=0.8, cue="Each unit costs five")
        b.step([Create(wall), FadeIn(l60)], t=0.9, cue="each factory can make sixty units")
        b.step([Indicate(wall, color=FOCUS)], t=0.7, cue="no more")
        b.step([Create(h40), FadeIn(l40), FadeIn(dot)], t=0.9, cue="below forty")
        b.step([Create(past), FadeIn(dot2)], t=1.0, cue="want more than sixty units")

        # ---- 4. the queue model: the cheap shop sells out, two customers walk over
        m = model("queue", 8.4, loop=False)
        res = VGroup(text("residual demand", HEAD, GREY_A), text("40 \u2212 p", NUMBER, FOCUS)).arrange(UP, buff=0.25)
        lose = VGroup(text("undercut:", BODY, GREY_A), text("sells nothing", BODY, GREY_A)).arrange(RIGHT, buff=0.25)
        level(*lose)
        fourth = st.place("full", Group(m, VGroup(res, lose).arrange(DOWN, buff=0.9)).arrange(RIGHT, buff=0.3))
        struck = Line(lose[1].get_left() + LEFT * 0.1, lose[1].get_right() + RIGHT * 0.1, color=BROKEN, stroke_width=6)

        b.step(fourth + [FadeIn(m), Run(m, 0.0, 0.55)], t=1.6, cue="The factory sells out")
        b.step([Run(m, 0.55, 0.68)], t=1.0, cue="still customers in the street")
        b.step([Run(m, 0.68, 1.0)], t=1.7, cue="walk over to the other firm")
        b.step([FadeIn(res[1], scale=1.3)], t=0.8, cue="What is left for it")
        b.step([FadeIn(res[0])], t=0.8, cue="That is the residual demand")
        b.step([FadeIn(lose)], t=0.6, cue="So being undercut")
        b.step([Create(struck)], t=0.6, cue="no longer the end")

        # ---- 5. price twenty on the residual demand
        ax2, g2_ = axes_panel((0, 45, 10), (0, 45, 10), None, None, width=7.4, height=4.8)
        rd = ax2.plot(lambda q: 40 - q, x_range=[0, 40], color=WHITE, stroke_width=5)
        c5 = DashedLine(ax2.c2p(0, 5), ax2.c2p(45, 5), color=MUTED)
        h20 = DashedLine(ax2.c2p(0, 20), ax2.c2p(20, 20), color=FOCUS, stroke_width=3)
        v20 = DashedLine(ax2.c2p(20, 20), ax2.c2p(20, 0), color=FOCUS, stroke_width=3)
        d20 = Dot(ax2.c2p(20, 20), radius=0.12, color=FOCUS)
        rect = Rectangle(width=ax2.c2p(20, 0)[0] - ax2.c2p(0, 0)[0], height=ax2.c2p(0, 20)[1] - ax2.c2p(0, 5)[1],
                         stroke_width=0, fill_color=FOCUS, fill_opacity=0.4).move_to(
            (ax2.c2p(0, 5) + ax2.c2p(20, 20)) / 2)
        q20 = text("20 units", LABEL, FOCUS).next_to(ax2.c2p(10, 20), UP, buff=0.1)
        m15 = text("15", LABEL, FOCUS).next_to(ax2.c2p(20, 12.5), RIGHT, buff=0.15)
        ends5 = VGroup(text("quantity", LABEL, GREY_B).next_to(ax2.c2p(45, 0), DOWN, buff=0.3).shift(LEFT * 0.5),
                       text("price", LABEL, GREY_B).next_to(ax2.c2p(0, 45), UP, buff=0.12),
                       text("cost 5", LABEL, MUTED).next_to(ax2.c2p(0, 5), LEFT, buff=0.15))
        p20 = text("20", LABEL, FOCUS).next_to(ax2.c2p(0, 20), LEFT, buff=0.15)
        out = VGroup(text("20 \u00d7 15", NUMBER, FOCUS), text("= 300", NUMBER, FOCUS)).arrange(DOWN, buff=0.3)
        rival = actor("building-store", "rival: sold out", 2.2, MUTED)
        yours = actor("building-store", "you: 20", 2.2, ROW)
        shops5 = VGroup(rival, yours).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        level(rival.cap, yours.cap)
        out.arrange(RIGHT, buff=0.3)
        fifth = st.place("full", VGroup(VGroup(g2_, rd, c5, h20, v20, d20, rect, q20, m15, ends5, p20),
                                        VGroup(shops5, out).arrange(DOWN, buff=0.7)).arrange(RIGHT, buff=0.7))

        b.step(fifth + [Create(g2_), FadeIn(ends5), Create(rd), Create(c5), Create(rival.pic), FadeIn(rival.cap)], t=1.2,
               cue="Suppose your rival is cheaper and sold out")
        b.step([Create(h20), FadeIn(p20), FadeIn(d20), Create(yours.pic), FadeIn(yours.cap)], t=0.8, cue="you charge twenty")
        b.step([Create(v20), FadeIn(q20)], t=0.8, cue="You still sell twenty units")
        b.step([FadeIn(m15)], t=0.8, cue="a margin of fifteen")
        b.step([FadeIn(rect), FadeIn(out, scale=1.2)], t=1.0, cue="You earn three hundred")

        # ---- 6. price at cost is not an equilibrium
        fa, fb = actor("building-store", "firm 1", 3.0, ROW), actor("building-store", "firm 2", 3.0, COL)
        p5a, p5b = text("5", NUMBER, ROW), text("5", NUMBER, COL)
        z1, z2 = text("earns 0", LABEL, ROW), text("earns 0", LABEL, COL)
        ca, cb = VGroup(fa, p5a, z1).arrange(DOWN, buff=0.2), VGroup(fb, p5b, z2).arrange(DOWN, buff=0.2)
        p6 = text("6", NUMBER, ROW).move_to(p5a)
        z34 = text("earns 34", LABEL, ROW).move_to(z1)
        ca.add(p6, z34)
        shops = VGroup(ca, cb).arrange(RIGHT, buff=2.4)
        scale_ = 4.8 / 94
        served = Rectangle(width=2.0, height=60 * scale_, stroke_width=0, fill_color=GREY_B, fill_opacity=0.9)
        left_ = Rectangle(width=2.0, height=34 * scale_, stroke_width=0, fill_color=FOCUS, fill_opacity=0.9)
        left_.next_to(served, UP, buff=0)
        stack = VGroup(served, left_)
        l94 = text("94 wanted", LABEL, GREY_A)
        l60b = text("60 served", LABEL, BLACK).move_to(served)
        l34 = text("34 left", LABEL, BLACK).move_to(left_)
        mul = text("34 \u00d7 1 = 34", BODY, FOCUS)
        chart = VGroup(stack, l60b, l34)
        l94.next_to(stack, DOWN, buff=0.25)
        mul.next_to(left_, RIGHT, buff=0.4)
        cmp_ = text("34 > 0", HEAD, KEEP).next_to(mul, DOWN, buff=0.9)
        right = VGroup(chart, l94, mul, cmp_)
        sixth = st.place("full", VGroup(shops, right).arrange(RIGHT, buff=1.4))
        stackp = chart
        bad = icon("x", 1.5, BROKEN).move_to(shops.get_center())
        ask = text("?", NUMBER, FOCUS).move_to(shops.get_center() + UP * 0.2)

        b.step(sixth + [Create(fa.pic), Create(fb.pic), FadeIn(fa.cap), FadeIn(fb.cap)], t=1.2,
               cue="Now ask last week's question")
        b.step([FadeIn(p5a), FadeIn(p5b)], t=0.8, cue="Both charge five")
        b.step([FadeIn(z1), FadeIn(z2)], t=0.8, cue="both earn nothing")
        b.step([FadeOut(p5a), FadeIn(p6, scale=1.3)], t=0.8, cue="Raise your price to six")
        b.step([FadeIn(served, shift=UP * 0.01), FadeIn(left_), FadeIn(l94)], t=1.0, cue="the market wants ninety-four units")
        b.step([FadeIn(l60b), Indicate(served, color=FOCUS, scale_factor=1.04)], t=0.8, cue="rival has already served sixty")
        b.step([FadeIn(l34), Indicate(left_, color=FOCUS, scale_factor=1.06)], t=0.8, cue="Thirty-four are left")
        b.step([FadeIn(mul), FadeOut(z1), FadeIn(z34)], t=0.8, cue="You earn one on each")
        b.step([FadeIn(cmp_, scale=1.3), FadeToColor(z34, KEEP)], t=0.9, cue="Thirty-four beats zero")
        b.step([FadeIn(bad, scale=1.3)], t=0.9, cue="not an equilibrium any more")
        b.step([FadeOut(bad), FadeIn(ask, scale=1.4)], t=0.9, cue="which prices are")
        b.run()


class BeatFourCases(Scene):
    """The square of all price pairs, cut into four cases, each with who moves and to what price. 98.0 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFourCases")

        ax, g = axes_panel((5, 100, 35), (5, 100, 35), "p\u2081", "p\u2082", width=5.8, height=5.2)
        P = lambda x, y: ax.c2p(x, y)                                                   # noqa: E731
        diag = DashedLine(P(5, 5), P(100, 100), color=GREY_A, stroke_width=3)
        box_ = Rectangle(width=P(100, 5)[0] - P(5, 5)[0], height=P(5, 100)[1] - P(5, 5)[1], color=GREY_B,
                         stroke_width=3).move_to((P(5, 5) + P(100, 100)) / 2)
        cut_v = DashedLine(P(40, 5), P(40, 100), color=GREY_D, stroke_width=2.5)
        cut_h = DashedLine(P(5, 40), P(100, 40), color=GREY_D, stroke_width=2.5)
        l5, l100 = text("5", 26, GREY_A).next_to(P(5, 5), DL, buff=0.05), text("100", 26, GREY_A).next_to(P(100, 5), DOWN, buff=0.1)
        l40 = text("40", 26, GREY_A).next_to(P(40, 5), DOWN, buff=0.1)
        level(l5, l40, l100)
        d1, d2, d3 = (Dot(P(*q), radius=0.09, color=WHITE) for q in ((55, 25), (30, 75), (85, 60)))
        tri1 = Polygon(P(40, 40), P(40, 100), P(100, 100), stroke_width=0, fill_color=FOCUS, fill_opacity=0.28)
        tri2 = Polygon(P(40, 40), P(100, 40), P(100, 100), stroke_width=0, fill_color=FOCUS, fill_opacity=0.28)
        qa = Polygon(P(5, 5), P(5, 100), P(40, 100), P(40, 40), stroke_width=0, fill_color=FOCUS, fill_opacity=0.28)
        qb = Polygon(P(5, 5), P(100, 5), P(100, 40), P(40, 40), stroke_width=0, fill_color=FOCUS, fill_opacity=0.28)
        s3, a3 = Dot(P(80, 55), radius=0.12, color=FOCUS), Arrow(P(80, 55), P(51, 55), buff=0, color=FOCUS, stroke_width=6)
        s4, a4 = Dot(P(18, 70), radius=0.12, color=FOCUS), Arrow(P(18, 70), P(32, 70), buff=0.1, color=FOCUS, stroke_width=6)
        sells = text("sells 60", 26, FOCUS).next_to(a4, UP, buff=0.1)
        main = VGroup(g, box_, diag, cut_v, cut_h, l5, l100, l40, d1, d2, d3, tri1, tri2, qa, qb, s3, a3, s4, a4, sells)

        # the corner, zoomed: both axes now read 5 to 12
        axz, gz = axes_panel((5, 12, 1), (5, 12, 1), "p\u2081", "p\u2082", width=5.8, height=5.2)
        gz.move_to(g.get_center())
        Z = lambda x, y: axz.c2p(x, y)                                                  # noqa: E731
        box_z = Rectangle(width=Z(12, 5)[0] - Z(5, 5)[0], height=Z(5, 12)[1] - Z(5, 5)[1], color=GREY_B,
                          stroke_width=3).move_to((Z(5, 5) + Z(12, 12)) / 2)
        diag_z = DashedLine(Z(5, 5), Z(12, 12), color=GREY_A, stroke_width=3)
        l5z, l12z = text("5", 26, GREY_A).next_to(Z(5, 5), DL, buff=0.2), text("12", 26, GREY_A).next_to(Z(12, 5), DOWN, buff=0.2)
        corner = Dot(Z(5, 5), radius=0.17, color=FOCUS)
        raise6 = Arrow(Z(5, 5), Z(6, 5), buff=0.17, color=FOCUS, stroke_width=8)
        l6 = text("6", 26, FOCUS).next_to(Z(6, 5), UP, buff=0.2)
        gain = text("0 \u2192 34", LABEL, FOCUS).next_to(Z(6, 5), UR, buff=0.4)
        d10 = Dot(Z(10, 10), radius=0.12, color=FOCUS)
        l10 = text("10, 10", 26, FOCUS).next_to(d10, DR, buff=0.15)
        cut95 = Arrow(Z(10, 10), Z(9.5, 10), buff=0.12, color=FOCUS, stroke_width=8, max_tip_length_to_length_ratio=0.5)
        l95 = text("9.5", 26, FOCUS).next_to(Z(9.5, 10), UP, buff=0.2)
        pr = text("225 \u2192 270", LABEL, FOCUS).next_to(Z(5.4, 11.2), RIGHT, buff=0.1)
        zoom = VGroup(gz, box_z, diag_z, l5z, l12z, corner, raise6, l6, gain, d10, l10, cut95, l95, pr)

        widths, rowh = [2.8, 1.9, 2.8], 0.85
        cols_x = [sum(widths[:c]) + widths[c] / 2 for c in range(3)]
        rows = [["case", "who moves", "to what price"], ["1  both at cost", "either", "up to 6"],
                ["2  equal prices", "either", "a little lower"], ["3  lower \u2265 40", "the dearer", "just below rival"],
                ["4  lower < 40", "the cheaper", "up, below rival"]]
        cells = [level(*[text(w, 24, GREY_A if r == 0 else WHITE).move_to([cols_x[c], -r * rowh, 0]) for c, w in enumerate(row)])
                 for r, row in enumerate(rows)]
        rules = [Line([0, -r * rowh + rowh / 2, 0], [sum(widths), -r * rowh + rowh / 2, 0], color=GREY_D, stroke_width=2)
                 for r in range(1, 6)]
        tbl = VGroup(*[c for row in cells for c in row], *rules)
        none = text("no pure equilibrium", HEAD, BROKEN).next_to(tbl, DOWN, buff=0.6)
        photo_e = photo("edgeworth", 2.8)
        edge_name = text("Francis Edgeworth", BODY, WHITE)
        side = Group(photo_e, edge_name).arrange(DOWN, buff=0.25).move_to(tbl.get_center())

        full = Group(VGroup(main, zoom), VGroup(tbl, none)).arrange(RIGHT, buff=0.7)
        side.move_to(tbl.get_center())
        first = st.place("full", Group(full, side))
        zoom_out = [m for m in (g, box_, diag, cut_v, cut_h, l5, l100, l40, d1, d2, d3)]

        b.step(first + [Create(g), Create(box_)], t=1.4)
        b.step([FadeIn(d1, scale=2)], t=0.7, cue="one bad example is not enough")
        b.step(st.show("title", title("Every pair of prices fails")) + [FadeIn(d2, scale=2), FadeIn(d3, scale=2)], t=0.9,
               cue="Every pair of prices has to fail")
        b.step([Circumscribe(g, color=FOCUS)], t=1.0, cue="draw the square of all the pairs")
        b.step([Indicate(g[1], color=FOCUS), Indicate(g[2], color=FOCUS)], t=0.8, cue="one price on each side")
        b.step([FadeIn(l5), FadeIn(l100)], t=0.8, cue="from the cost up to one hundred")
        b.step([Create(diag), Create(cut_v), Create(cut_h), FadeIn(l40)], t=1.2, cue="Cut it into cases")
        b.step([Create(VGroup(*cells[0], rules[0]))], t=0.9, cue="say who moves")
        # case 1, zoomed in
        b.step([FadeOut(m) for m in zoom_out] + [FadeIn(gz), FadeIn(box_z), FadeIn(l5z), FadeIn(l12z), FadeIn(corner, scale=2),
               Create(VGroup(*cells[1], rules[1]))], t=0.9, cue="Case one")
        b.step([Indicate(corner, color=FOCUS, scale_factor=1.4)], t=0.7, cue="Both prices equal the cost")
        b.step([GrowArrow(raise6), FadeIn(l6)], t=0.8, cue="raises its price to six")
        b.step([FadeIn(gain)], t=0.8, cue="earns thirty-four instead of zero")
        # case 2
        b.step([FadeOut(raise6), FadeOut(gain), FadeOut(l6), Create(diag_z), diag_z.animate.set_color(FOCUS),
                Create(VGroup(*cells[2], rules[2]))], t=0.9, cue="Case two")
        b.step([FadeIn(d10, scale=2), FadeIn(l10)], t=0.8, cue="Say ten each")
        b.step([Indicate(l10, color=FOCUS)], t=0.7, cue="forty-five for each firm")
        b.step([FadeIn(pr[:3])], t=0.7, cue="profit of two hundred and twenty-five")
        b.step([GrowArrow(cut95), FadeIn(l95)], t=0.9, cue="One firm cuts to nine and a half")
        b.step([FadeIn(pr[3:])], t=0.8, cue="earns two hundred and seventy")
        b.step([Indicate(diag_z, color=FOCUS)], t=0.9, cue="Ten was only an example")
        b.step([Indicate(diag_z, color=KEEP)], t=0.9, cue="a tiny cut sells more")
        # case 3, zoomed out
        b.step([FadeOut(m) for m in (gz, box_z, diag_z, l5z, l12z, corner, d10, l10, cut95, l95, pr)] +
               [FadeIn(m) for m in (g, box_, diag, cut_v, cut_h, l5, l100, l40)] + [FadeIn(tri1), FadeIn(tri2),
                Create(VGroup(*cells[3], rules[3]))], t=1.0, cue="Case three")
        b.step([Indicate(VGroup(tri1, tri2), color=FOCUS, scale_factor=1.02)], t=0.9, cue="the lower one is forty or more")
        b.step([FadeIn(s3, scale=2)], t=0.8, cue="The cheap firm can serve everybody")
        b.step([Indicate(s3, color=BROKEN, scale_factor=2)], t=0.8, cue="the other sells nothing")
        b.step([GrowArrow(a3)], t=1.0, cue="It moves to just below its rival")
        b.step([Indicate(a3, color=KEEP)], t=0.8, cue="and earns something")
        # case 4
        b.step([FadeOut(s3), FadeOut(a3), tri1.animate.set_fill(GREY_B, 0.25), tri2.animate.set_fill(GREY_B, 0.25),
                FadeIn(qa), FadeIn(qb), Create(VGroup(*cells[4], rules[4]))], t=1.0, cue="Case four")
        b.step([Indicate(VGroup(qa, qb), color=FOCUS, scale_factor=1.02)], t=0.9, cue="the lower one is below forty")
        b.step([FadeIn(s4, scale=2)], t=0.8, cue="Now the cheap firm is sold out")
        b.step([Indicate(s4, color=BROKEN, scale_factor=2)], t=0.8, cue="no reason to be so cheap")
        b.step([GrowArrow(a4)], t=1.0, cue="raises its price a little")
        b.step([Indicate(a4, color=KEEP)], t=0.8, cue="stays below its rival")
        b.step([FadeIn(sells)], t=0.8, cue="still sells sixty")
        # all four
        b.step([FadeOut(s4), FadeOut(a4), FadeOut(sells), qa.animate.set_fill(GREY_B, 0.25), qb.animate.set_fill(GREY_B, 0.25),
                Indicate(VGroup(tri1, tri2, qa, qb), color=KEEP, scale_factor=1.02)], t=1.2, cue="Four cases")
        b.step([Indicate(tbl, color=FOCUS, scale_factor=1.02)], t=0.9, cue="somebody has a better price")
        b.step([FadeIn(none, scale=1.2)], t=0.9, cue="no equilibrium in pure strategies")
        b.step([FadeOut(tbl), FadeOut(none), FadeIn(photo_e), FadeIn(edge_name)], t=1.2, cue="called the Edgeworth paradox")
        b.step([Indicate(photo_e.image, color=FOCUS, scale_factor=1.04)], t=0.8, cue="Francis Edgeworth")
        b.step([FadeOut(photo_e), FadeOut(edge_name), FadeIn(tbl)], t=1.2, cue="what a proof by cases looks like")
        b.step([Indicate(VGroup(*[cells[r][0] for r in range(1, 5)]), color=FOCUS)], t=0.9, cue="a list with no gaps")
        b.step([Indicate(VGroup(*[cells[r][1] for r in range(1, 5)]), color=ROW)], t=0.8, cue="a name")
        b.step([Indicate(VGroup(*[cells[r][2] for r in range(1, 5)]), color=KEEP)], t=0.8, cue="a better move")
        b.run()


class BeatPriceDance(Scene):
    """The price cycle with its margin and its way out, then the appendix market and its mixed equilibrium.
    Five pictures, 103.7 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPriceDance")

        # ---- 1. the cycle: 22.5 down to about 10.1, a jump back, and again
        ax, g = axes_panel((0, 23, 5), (0, 25, 5), "time", "price", width=8.2, height=5.0)
        P = lambda x, y: ax.c2p(x, y)                                                   # noqa: E731
        n = 11
        prices = [22.5 - k * (22.5 - 10.1) / (n - 1) for k in range(n)]
        pts1 = [(k, prices[k]) for k in range(n)]
        pts2 = [(n + k, prices[k]) for k in range(n)]
        dots1 = [Dot(P(*q), radius=0.13, color=ROW if k % 2 == 0 else COL) for k, q in enumerate(pts1)]
        dots2 = [Dot(P(*q), radius=0.13, color=ROW if k % 2 == 0 else COL) for k, q in enumerate(pts2)]
        line1 = VMobject(color=GREY_B, stroke_width=3).set_points_as_corners([P(*q) for q in pts1])
        line2 = VMobject(color=GREY_B, stroke_width=3).set_points_as_corners([P(*q) for q in pts2])
        hollow = Circle(radius=0.14, color=FOCUS, stroke_width=5).move_to(P(*pts2[0]))
        jump = Arrow(dots1[-1].get_center() + UP * 0.2, hollow.get_center() + DOWN * 0.2, buff=0.1, color=FOCUS, stroke_width=5)
        top, low = text("22.5", LABEL, FOCUS).next_to(P(0, 22.5), LEFT, buff=0.15), text("10.1", LABEL, FOCUS).next_to(P(10, 10.1), DOWN, buff=0.2)
        sells = text("sells 60", LABEL, COL).next_to(dots1[1], UR, buff=0.5)
        units = text("17.5 units", LABEL, FOCUS).next_to(hollow, UP, buff=0.15)
        res = text("residual demand", LABEL, FOCUS).next_to(hollow, DOWN, buff=0.3)
        floor = Line(LEFT * 2.0, RIGHT * 2.0, color=GREY_B, stroke_width=3)
        h_of = lambda p: 60 * (p - 5) * 3.8 / 1050                                        # noqa: E731
        bar_a = Rectangle(width=1.2, height=h_of(22.5), stroke_width=0, fill_color=ROW, fill_opacity=0.85)
        bar_b = Rectangle(width=1.2, height=306 * 3.8 / 1050, stroke_width=0, fill_color=FOCUS, fill_opacity=0.85)
        bar_a.move_to(floor.get_left() + RIGHT * 0.9 + UP * h_of(22.5) / 2 + UP * 0.0)
        bar_b.move_to(floor.get_right() + LEFT * 0.9 + UP * (306 * 3.8 / 1050) / 2)
        la, lb = text("sell 60", LABEL, ROW).next_to(floor.get_left() + RIGHT * 0.9, DOWN, buff=0.15), \
            text("leave the race", LABEL, FOCUS).next_to(floor.get_right() + LEFT * 0.9, DOWN, buff=0.15)
        v306 = text("306", BODY, FOCUS).next_to(bar_b, UP, buff=0.1)
        panel = VGroup(floor, bar_a, bar_b, la, lb, v306)
        chart = VGroup(g, line1, line2, *dots1, *dots2, hollow, jump, top, low, sells, units, res)
        first = st.place("full", VGroup(chart, panel).arrange(RIGHT, buff=0.7))
        a_dots = lambda ds: [FadeIn(d, scale=2) for d in ds]                              # noqa: E731
        bar_floor = floor.get_center()[1]
        shrink = lambda h: bar_a.animate.stretch_to_fit_height(h).align_to(floor, DOWN)   # noqa: E731

        b.step(first + [Create(g), Create(floor)], t=1.4)
        b.step(a_dots(dots1[:1]) + [FadeIn(top), FadeIn(bar_a), FadeIn(la)], t=0.9,
               cue="One firm charges twenty-two and a half")
        b.step(a_dots(dots1[1:2]) + [Create(line1)] + st.show("title", title("No resting point")), t=0.7, cue="The other goes just below")
        b.step([FadeIn(sells)], t=0.7, cue="and sells sixty")
        b.step(a_dots(dots1[2:3]), t=0.7, cue="The first goes lower still")
        b.step(a_dots(dots1[3:8]) + [shrink(h_of(prices[7]))], t=1.6, cue="Down they go")
        b.step(a_dots(dots1[8:]) + [FadeOut(sells), shrink(h_of(prices[-1]))], t=1.4, cue="makes the margin thinner")
        b.step([FadeIn(low)], t=0.7, cue="always another choice")
        b.step([FadeIn(hollow, scale=2), FadeIn(bar_b)], t=0.9, cue="charge a high price")
        b.step([FadeIn(res)], t=0.8, cue="live on the residual demand")
        b.step([Indicate(top, color=FOCUS, scale_factor=1.3)], t=0.7, cue="The best price for that")
        b.step([FadeOut(res), FadeIn(units)], t=0.8, cue="seventeen and a half units")
        b.step([FadeIn(lb), FadeIn(v306, scale=1.3)], t=0.9, cue="about three hundred and six")
        b.step([Indicate(VGroup(bar_a, bar_b), color=FOCUS, scale_factor=1.03)], t=0.8, cue="When does that beat another cut")
        b.step([Indicate(bar_a, color=ROW, scale_factor=1.08)], t=0.9, cue="sixty units at the lower price")
        b.step([Indicate(low, color=FOCUS, scale_factor=1.3), Indicate(dots1[-1], color=FOCUS, scale_factor=2)], t=0.9,
               cue="near ten")
        b.step([GrowArrow(jump)], t=0.9, cue="somebody gives up")
        b.step([FadeToColor(hollow, ROW), FadeOut(units), shrink(h_of(22.5))], t=0.9, cue="jumps back to")
        b.step(a_dots(dots2[1:7]) + [Create(line2)], t=1.6, cue="the dance begins again")
        b.step(a_dots(dots2[7:]) + [shrink(h_of(prices[-1]))], t=1.4, cue="no resting point")
        b.step([Indicate(VGroup(*dots1, *dots2[1:]), color=FOCUS, scale_factor=1.04)], t=1.0, cue="unpredictable")

        # ---- 2. the appendix market
        sa, sb = actor("building-store", "firm 1", 2.4, ROW), actor("building-store", "firm 2", 2.4, COL)
        unit = Rectangle(width=1.5, height=3.6, color=GREY_A, stroke_width=4)
        lu = text("1 unit", BODY, GREY_A).next_to(unit, DOWN, buff=0.2)
        up1 = text("price up to 1", BODY, FOCUS).next_to(unit, UP, buff=0.3)
        zero = text("cost 0", BODY, MUTED)
        c1 = Rectangle(width=0.9, height=0.6 * 3.6, stroke_width=0, fill_color=ROW, fill_opacity=0.85)
        c2 = Rectangle(width=0.9, height=0.6 * 3.6, stroke_width=0, fill_color=COL, fill_opacity=0.85)
        o1, o2 = (Rectangle(width=0.9, height=3.6, color=GREY_D, stroke_width=2) for _ in range(2))
        for o, c in ((o1, c1), (o2, c2)):
            c.move_to(o.get_bottom(), aligned_edge=DOWN)
        k1, k2 = text("0.6", BODY, ROW).next_to(o1, UP, buff=0.15), text("0.6", BODY, COL).next_to(o2, UP, buff=0.15)
        side1, side2 = VGroup(sa, VGroup(o1, c1)).arrange(RIGHT, buff=0.3), VGroup(sb, VGroup(o2, c2)).arrange(RIGHT, buff=0.3)
        mk = VGroup(VGroup(unit, lu, up1), zero).arrange(DOWN, buff=0.3)
        second = st.place("full", VGroup(mk, side1, side2, k1, k2).arrange(RIGHT, buff=0.9))
        k1.next_to(o1, UP, buff=0.15)
        k2.next_to(o2, UP, buff=0.15)

        b.step(second + [Create(sa.pic), Create(sb.pic), FadeIn(sa.cap), FadeIn(sb.cap), Create(o1), Create(o2)], t=1.2,
               cue="The appendix of the lecture")
        b.step([Create(unit), FadeIn(lu)], t=0.8, cue="The market is one unit")
        b.step([FadeIn(up1)], t=0.8, cue="buyers pay up to one")
        b.step([FadeIn(zero)], t=0.7, cue="Costs are zero")
        b.step([GrowFromEdge(c1, DOWN), GrowFromEdge(c2, DOWN), FadeIn(k1), FadeIn(k2)], t=1.1, cue="sixty per cent")

        # ---- 3. price one earns 0.4; the indifference condition
        ax3, g3 = axes_panel((0.6, 1.05, 0.1), (0, 0.7, 0.1), "price p", "profit", width=5.8, height=4.4)
        Q = lambda x, y: ax3.c2p(x, y)                                                   # noqa: E731
        line4 = DashedLine(Q(0.6, 0.4), Q(1.05, 0.4), color=FOCUS, stroke_width=4)
        l04 = text("0.4", LABEL, FOCUS).next_to(Q(0.6, 0.4), UR, buff=0.08)
        d1 = Dot(Q(1.0, 0.4), radius=0.13, color=FOCUS)
        l1 = text("p = 1", LABEL, FOCUS).next_to(Q(1.0, 0), DOWN, buff=0.12)
        e1 = eq(r"p\,[\,0.4\,F(p)+0.6\,(1-F(p))\,]=0.4", 36, WHITE)
        e2 = eq(r"0.6-0.2\,F(p)=\frac{0.4}{p}", 40, WHITE)
        e3 = eq(r"F(p)=3-\frac{2}{p}", 46, KEEP)
        eqs = VGroup(e1, e2, e3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        t40 = text("sell 0.4 with probability F", LABEL, COL)
        t60 = text("otherwise sell 0.6", LABEL, ROW)
        notes = VGroup(t40, t60).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        right = VGroup(notes, eqs).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        mkt_out = Rectangle(width=1.6, height=3.4, color=GREY_A, stroke_width=4)
        mkt_r = Rectangle(width=1.6, height=0.6 * 3.4, stroke_width=0, fill_color=GREY_B, fill_opacity=0.9)
        mkt_y = Rectangle(width=1.6, height=0.4 * 3.4, stroke_width=0, fill_color=FOCUS, fill_opacity=0.9)
        mkt_r.move_to(mkt_out.get_bottom(), aligned_edge=DOWN)
        mkt_y.next_to(mkt_r, UP, buff=0)
        ml = [text("rival 0.6", LABEL, GREY_A).next_to(mkt_r, RIGHT, buff=0.25), text("you 0.4", LABEL, FOCUS).next_to(mkt_y, RIGHT, buff=0.25)]
        market = VGroup(mkt_out, mkt_r, mkt_y, *ml)
        market.move_to(right.get_center())
        third = st.place("full", VGroup(VGroup(g3, line4, l04, d1, l1), VGroup(right, market)).arrange(RIGHT, buff=0.6))

        b.step(third + [Create(g3)], t=1.2, cue="Charge the top price")
        b.step([FadeIn(d1, scale=2), FadeIn(l1), Create(mkt_out), FadeIn(mkt_r), FadeIn(ml[0])], t=0.8,
               cue="the rival is surely cheaper")
        b.step([FadeIn(mkt_y), FadeIn(ml[1])], t=0.8, cue="You serve the forty per cent that is left")
        b.step([Create(line4), FadeIn(l04)], t=1.0, cue="zero point four")
        b.step([Indicate(line4, color=KEEP)], t=0.9, cue="every price that you use")
        b.step([FadeOut(market), FadeIn(t40)], t=0.8, cue="the rival is cheaper with probability")
        b.step([Indicate(t40, color=COL)], t=0.8, cue="Then you sell forty per cent")
        b.step([FadeIn(t60)], t=0.8, cue="Otherwise you sell sixty")
        b.step([Write(e1)], t=1.2, cue="Set the average equal")
        b.step([Write(e2)], t=0.84, cue="and solve")
        b.step([Write(e3)], t=1.2, cue="F of p equals three")

        # ---- 4. F, and the weekly draws
        ax4, g4 = axes_panel((0.6, 1.05, 0.1), (0, 1.05, 0.25), None, None, width=9.0, height=4.6)
        lpx = text("price p", LABEL, GREY_B).next_to(ax4.c2p(1.05, 0), RIGHT, buff=0.2)
        lfy = text("F(p)", LABEL, GREY_B).next_to(ax4.c2p(0.6, 1.05), UP, buff=0.15)
        R = lambda x, y: ax4.c2p(x, y)                                                   # noqa: E731
        curve = ax4.plot(lambda p: 3 - 2 / p, x_range=[2 / 3, 1.0], color=KEEP, stroke_width=6)
        d0, d1_ = Dot(R(2 / 3, 0), radius=0.13, color=KEEP), Dot(R(1.0, 1.0), radius=0.13, color=KEEP)
        l23, l10 = text("2/3", LABEL, KEEP).next_to(R(2 / 3, 0), DOWN, buff=0.15), text("1", LABEL, KEEP).next_to(R(1.0, 0), DOWN, buff=0.15)
        us = [0.9, 0.15, 0.65, 0.4, 0.8]
        draws = [2 / (3 - u) for u in us]
        tags = [icon("tag", 0.9, FOCUS).move_to(R(p, 0) + DOWN * 1.0) for p in draws]
        full_, sale = text("full price", LABEL, FOCUS).next_to(tags[0], DOWN, buff=0.1), text("sale", LABEL, FOCUS).next_to(tags[1], DOWN, buff=0.1)
        sub = VGroup(g4, lpx, lfy, curve, d0, d1_, l23, l10, *tags, full_, sale)
        fourth = st.place("full", sub)

        b.step(fourth + [Create(g4), FadeIn(lpx), FadeIn(lfy)], t=1.0, cue="It is zero at a price of two thirds")
        b.step([FadeIn(d0, scale=2), FadeIn(l23)], t=0.8)
        b.step([Create(curve)], t=0.84, cue="it reaches one")
        b.step([FadeIn(d1_, scale=2), FadeIn(l10)], t=0.8, cue="at a price of one")
        b.step([FadeIn(tags[2]), FadeIn(tags[3])], t=0.9, cue="draw their prices between")
        b.step([FadeIn(tags[0]), FadeIn(full_)], t=0.9, cue="Some weeks the full price")
        b.step([FadeIn(tags[1]), FadeIn(sale), FadeIn(tags[4])], t=0.9, cue="some weeks a sale")
        b.run()
