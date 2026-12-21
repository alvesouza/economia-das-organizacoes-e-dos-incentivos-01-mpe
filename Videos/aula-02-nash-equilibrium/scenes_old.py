"""Scenes for aula-02-nash-equilibrium. One Scene per beat; the kit owns pacing and layout.

Durations and word timings come from beats.json; every named step starts on its cue words.
Render:  python -m manim render -ql --media_dir media scenes.py BeatOpen

Colour roles, fixed for the whole video and declared in plan.md:
    BLUE   the row player's object (Alex, firm 1, the employee)
    ORANGE the column player's object (Chris, firm 2, the manager)
    YELLOW the live derivation line; the object of attention
    GREEN  the equilibrium; the result that survives
    RED    what breaks: the wrong first attempt, a profitable deviation
    GREY   muted: lines already past, background, axes
"""
from manim import *
from video_explainer import SLOTS, Beat, Stage, axes_panel, eq, note, table
from video_explainer import title as kit_title

ROW, COL, FOCUS, KEEP, BROKEN, MUTED = BLUE, ORANGE, YELLOW, GREEN, RED, GREY

# Manim's Text drops word spaces below roughly font_size 24 (re-checked on a still,
# 2026-12-20: size 20 renders "hoursper car"). Small text is built at twice the size and
# scaled down. ponytail: local workaround carried from the L1 video; the real fix belongs
# in the kit's table()/axes_panel().
X2 = 2


def title(text, colour=GREY_A, size=30):
    """kit title(), but GREY_A by default: prose is never mid-grey on black at 480p."""
    return kit_title(text, colour=colour, size=size)


def small(text, size=22, colour=WHITE):
    """Text at `size` that keeps its word spacing."""
    return Text(text, font_size=size * X2, color=colour).scale(1 / X2)


def grid(head, rows, widths, size=22, colours=None, row_height=0.62):
    """table() built at twice the size and scaled down, so cell text keeps its spaces."""
    return table(head, rows, col_widths=[w * X2 for w in widths], font_size=size * X2,
                 row_height=row_height * X2, cell_colours=colours or {}).scale(1 / X2)


def tbl(head, rows, widths, n=None, **kw):
    """A real table; `n` reveals only the first n rows (the rest drawn empty)."""
    shown = [r if (n is None or i < n) else tuple("" for _ in r) for i, r in enumerate(rows)]
    return grid(head, shown, widths, **kw)


def texts(t):
    return [m for m in t.submobjects if isinstance(m, Text)]


def cellt(t, head, r, c):
    """Text of data row r, column c of a full table (no empty data cells)."""
    return texts(t)[sum(1 for h in head if h) + r * len(head) + c]


def game(corner, cols, rows, cells, w=(2.5, 1.8, 1.8), size=24):
    """A 2x2 payoff matrix as a real table: corner names the players, row label first."""
    return grid([corner, *cols], [(rows[i], *cells[i]) for i in range(len(rows))],
                list(w), size=size, row_height=0.8)


def pay(g, r, c):
    """The payoff Text in matrix row r, column c (2x2 games)."""
    return texts(g)[3 * (r + 1) + c + 1]


def box(m, colour, buff):
    return SurroundingRectangle(m, color=colour, buff=buff, stroke_width=4)


def abox(g, r, c):            # the row player's best-response mark
    return box(pay(g, r, c), ROW, 0.07)


def bbox(g, r, c):            # the column player's best-response mark
    return box(pay(g, r, c), COL, 0.17)


def bos(q=False):
    cols = ["O (q)", "F (1 - q)"] if q else ["O", "F"]
    return game("Alex \\ Chris", cols, ["O", "F"], [("2, 1", "0, 0"), ("0, 0", "1, 2")])


def pd():
    return game("1 \\ 2", ["M", "F"], ["M", "F"], [("-2, -2", "-5, -1"), ("-1, -5", "-4, -4")])


def panel(xr, yr, xl, yl, width=5.0, height=4.0, xt=(), yt=(), ybuff=0.5):
    """axes_panel() with spaced axis titles and tick labels anchored to their data points."""
    ax, group = axes_panel(xr, yr, width=width, height=height)
    for x, lab in xt:
        group.add(small(lab, 22, GREY_A).next_to(ax.c2p(x, yr[0]), DOWN, buff=0.12))
    for y, lab in yt:
        group.add(small(lab, 22, GREY_A).next_to(ax.c2p(xr[0], y), LEFT, buff=0.12))
    group.add(small(xl, 22, GREY_A).next_to(ax.x_axis, DOWN, buff=0.5))
    group.add(small(yl, 22, GREY_A).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=ybuff))
    return ax, group


def seg(ax, a, b, colour, width=6, dashed=False):
    line = Line(ax.c2p(*a), ax.c2p(*b), color=colour, stroke_width=width)
    return DashedLine(ax.c2p(*a), ax.c2p(*b), color=colour, stroke_width=width) if dashed else line


def path(ax, pts, colour, width=7):
    return VMobject(color=colour, stroke_width=width).set_points_as_corners(
        [ax.c2p(*p) for p in pts])


def dot(ax, x, y, colour=KEEP, r=0.09):
    return Dot(ax.c2p(x, y), radius=r, color=colour)


class Stack:
    """A column of equation lines on a FIXED grid: live line FOCUS, lines above MUTED.

    Carried from the L1 video. The grid is sized once from the slot's geometry, so a line
    is never repositioned after it is placed.
    """

    def __init__(self, stage, size=34, rows=6, slot="main"):
        self.st, self.size, self.rows, self.slot = stage, size, rows, slot
        self.group = VGroup()
        box_ = SLOTS[slot]
        self.pitch = box_["height"] / rows
        self.top = box_["center"][1] + box_["height"] / 2
        self.x = box_["center"][0]

    def _place(self, line, row):
        box_ = SLOTS[self.slot]
        if line.width > box_["width"]:
            line.scale_to_fit_width(box_["width"])
        if line.height > self.pitch * 0.86:
            line.scale_to_fit_height(self.pitch * 0.86)
        return line.move_to([self.x, self.top - self.pitch * (row + 0.5), 0])

    def add(self, tex, colour=FOCUS, size=None):
        """Animations that mute the current live line and write `tex` on the next row.

        Beat declares every step before playing any, so a mobject handed to an animation
        must not change afterwards: growing the group the first step fades in would show
        every line at step one. Each line is therefore its own FadeIn, registered with the
        slot through add_to (which never mutates what is already on stage).
        """
        line = eq(tex, size=size or self.size, colour=colour)
        row = len(self.group)
        self._place(line, row)
        if row == 0:
            anims = self.st.show(self.slot, VGroup(line), fit=False)
            self._place(line, 0)              # show() centred it in the slot; put it on row 0
        else:
            anims = [FadeToColor(self.group[-1], MUTED)] + self.st.add_to(self.slot, line)
        self.group.add(line)                  # bookkeeping only; never handed to an animation
        return anims


# ------------------------------------------------------------------ shared figures

def cournot(br1=False, br2=False, ne=False):
    """Firm 1 output across, firm 2 up; best responses q_i = 45 - q_j / 2."""
    ax, g = panel([0, 95, 15], [0, 95, 15], "firm 1 output q1", "firm 2 output q2",
                  xt=[(45, "45"), (90, "90")], yt=[(45, "45"), (90, "90")])
    lines = {"br1": seg(ax, (45, 0), (0, 90), ROW), "br2": seg(ax, (0, 45), (90, 0), COL)}
    for key, on in (("br1", br1), ("br2", br2)):
        if on:
            g.add(lines[key])
    if ne:
        g.add(dot(ax, 30, 30))
    return ax, g


def bertrand(pj):
    """Firm i's profit against the rival's price pj: the curve below pj, half at pj, 0 above."""
    ax, g = panel([0, 100, 10], [0, 2100, 300], "own price p_i", "profit of firm i",
                  xt=[(10, "10"), (pj, str(pj)), (100, "100")], yt=[(900, "900"), (1800, "1800")],
                  ybuff=0.75)
    g.add(DashedLine(ax.c2p(pj, 0), ax.c2p(pj, 2050), color=MUTED, stroke_width=2))
    g.add(small(f"rival at {pj}", 22, COL).next_to(ax.c2p(pj, 2050), UP, buff=0.08))
    return ax, g


def profit_curve(ax, lo, hi):
    return ax.plot(lambda p: (p - 10) * (100 - p), x_range=[lo, hi], color=ROW, stroke_width=6)


def bos_square():
    """q (Chris: opera) across, p (Alex: opera) up."""
    return panel([0, 1, 1], [0, 1, 1], "q = Pr(Chris at the opera)", "p = Pr(Alex at the opera)",
                 width=4.3, height=4.3, xt=[(1 / 3, "1/3"), (1, "1")],
                 yt=[(2 / 3, "2/3"), (1, "1")], ybuff=0.8)


def alex_br(ax):
    return path(ax, [(0, 0), (1 / 3, 0), (1 / 3, 1), (1, 1)], ROW)


def chris_br(ax):
    return path(ax, [(0, 0), (0, 2 / 3), (1, 2 / 3), (1, 1)], COL, width=5)


S_MAX = 0.25    # the square shows shirking from 0 to 0.25 only; the crossing lives there


def monitor_square():
    """s (employee shirks) across, zoomed to [0, 0.25]; m (manager monitors) up."""
    return panel([0, S_MAX, 0.05], [0, 1, 0.2], "s = Pr(employee shirks), 0 to 0.25 shown",
                 "m = Pr(manager monitors)", width=4.6, height=4.3,
                 xt=[(0.05, "0.05"), (0.1, "0.1"), (0.2, "0.2")], yt=[(0.2, "0.2"), (1, "1")],
                 ybuff=0.8)


def employee_br(ax):
    """Below m = 0.2 she shirks for sure (s = 1, off this chart); above it she works."""
    return path(ax, [(S_MAX, 0.2), (0, 0.2), (0, 1)], ROW)


def manager_br(ax, s):
    return path(ax, [(0, 0), (s, 0), (s, 1), (S_MAX, 1)], COL, width=5)


# ================================================================== Act I

class BeatOpen(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")
        head, w = ["", "today", "software at half price"], [2.6, 2.0, 3.6]
        rows = [("monitoring", "1 in 5", "1 in 5"), ("shirking", "1 in 10", "1 in 20")]
        acts = [("I", "what can rationality alone predict?"), ("II", "Nash equilibrium"),
                ("III", "quantities: Cournot"), ("IV", "prices: Bertrand"),
                ("V", "mixing"), ("VI", "back to the bank")]
        b.step(st.show("title", title("September 2025: remote work at a large bank")), t=0.8, hold=1)
        b.step(st.show("note", note("monitoring software: clock-in records vs. computer activity")),
               t=0.7, hold=1, cue="Its monitoring software had found")
        b.step(st.show("main", small("remote employees dismissed:\nclock-in records did not match\n"
                                     "the activity on their computers", 32)), t=0.8, hold=2,
               cue="did not match the activity on their computers")
        b.step(st.show("note", note("union estimate: about 1,000 dismissals")), t=0.7, hold=2,
               cue="union estimated about a thousand dismissals")
        b.step(st.show("title", title("Monitoring gets cheaper. Does the bank monitor more?",
                                      colour=FOCUS)), t=0.8, hold=2,
               cue="Suppose monitoring software gets cheaper")
        b.step(st.show("main", tbl(head, rows, w, n=1, size=26, row_height=0.8)), t=1.0, hold=2,
               cue="the bank monitors exactly as often as before")
        b.step(st.show("main", tbl(head, rows, w, size=26, row_height=0.8,
                                   colours={(1, 2): KEEP})), t=1.0, hold=2,
               cue="What falls is shirking")
        b.step(st.show("note", note("by the end: derived in four lines")), t=0.7, hold=2,
               cue="you will derive that in four lines")
        b.step(st.clear("main") + st.show("title", title("Lecture 1: one firm, two peaks")),
               t=0.8, hold=2, cue="Last class ended on a cube")
        b.step(st.show("main", small("one firm, many complementary choices:\n"
                                     "two peaks, Ford's system and Toyota's", 32)), t=0.8, hold=1,
               cue="system sat on one peak")
        b.step(st.show("note", note("GM saw the better peak, and could not walk there "
                                    "one practice at a time")), t=0.7, hold=2,
               cue="General Motors could see the better peak")
        b.step(st.show("title", title("Today: the choices belong to different people")),
               t=0.8, hold=2, cue="Today the choices belong to different people")
        b.step(st.show("main", grid(["player", "chooses"],
                                    [("the worker", "work or shirk"),
                                     ("the manager", "check or not")], [3.2, 3.6], size=26,
                                    row_height=0.8)), t=1.0, hold=2,
               cue="The worker decides whether to work")
        b.step(st.show("note", note("each guesses the other, and each guess changes the best move")),
               t=0.7, hold=2, cue="Each one is guessing")
        b.step(st.show("title", title("Nash equilibrium: where the best responses cross",
                                      colour=KEEP)), t=0.8, hold=2,
               cue="A Nash equilibrium is where the best responses cross")
        b.step(st.show("note", note("everyone right about everyone else: nobody gains by moving alone")),
               t=0.7, hold=2, cue="Everyone is right about everyone else")
        b.step(st.show("note", note("no pure crossing? then players mix, set by the OTHER's payoffs")),
               t=0.7, hold=2, cue="the players mix")
        b.step(st.show("main", grid(["act", "question"], acts, [1.0, 6.0], size=24,
                                    row_height=0.66)), t=1.0, hold=3, cue="Here is the road")
        b.run()


class BeatRecap(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatRecap")
        g = pd()
        b.step(st.show("title", title("Lecture 1: what a rational player never does")), t=0.8, hold=1)
        b.step(st.show("main", eq(r"G=\langle I,\ \{S_i\}_{i\in I},\ \{u_i\}_{i\in I}\rangle", size=52)),
               t=1.0, hold=2, cue="We write it as G")
        b.step(st.show("note", note("u_i takes the whole profile: my payoff depends on everyone")),
               t=0.7, hold=2, cue="The payoff function is the key piece")
        b.step(st.show("title", title("The prisoner's dilemma")), t=0.8, hold=1,
               cue="is the standard example")
        b.step(st.show("left", g), t=1.0, hold=2, cue="Player one picks the row")
        b.step(st.show("note", note("payoffs: years in prison, as negative numbers")), t=0.7, hold=2,
               cue="Payoffs are years in prison")
        b.step([pay(g, 1, 0).animate.set_color(ROW)], t=0.6, hold=2,
               cue="finking gives minus one instead of minus two")
        b.step([pay(g, 1, 1).animate.set_color(ROW)], t=0.6, hold=2,
               cue="finking gives minus four instead of minus five")
        b.step(st.show("right", small("F strictly dominates M,\nfor each player", 28)),
               t=0.7, hold=2, cue="Fink strictly dominates mum")
        b.step([pay(g, 1, 1).animate.set_color(KEEP)], t=0.6, hold=2,
               cue="that profile is a strict dominant strategy equilibrium")
        b.step(st.show("note", note("Lesson 1: never play a strictly dominated strategy")),
               t=0.7, hold=2, cue="Lesson one")
        b.step([pay(g, 0, 0).animate.set_color(FOCUS)], t=0.6, hold=2,
               cue="Pareto dominates the equilibrium")
        b.step(st.show("note", note("Lesson 2: individually rational, socially bad")),
               t=0.7, hold=2, cue="Lesson two")
        b.step(st.show("right", VGroup(eq(r"S_i^{k}", size=48),
                                       small("rationality + (k - 1) levels\nof belief in rationality", 26))
                       .arrange(DOWN, buff=0.35)), t=0.8, hold=2,
               cue="The strategies left after k rounds")
        b.step(st.show("note", note("common knowledge: I know that you know that I am rational...")),
               t=0.7, hold=2, cue="Common knowledge is stronger")
        b.step(st.show("note", note("pharmacy game: three rounds leave block 4 for both chains")),
               t=0.7, hold=3, cue="In the pharmacy game")
        b.step(st.show("title", title("What if nothing is ever dominated?", colour=FOCUS)),
               t=0.8, hold=2, cue="What if nothing is ever dominated")
        b.run()


class BeatBoS(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBoS")
        g = bos()
        b.step(st.show("title", title("Alex and Chris: the Battle of the Sexes")), t=0.8, hold=1)
        b.step(st.show("note", note("Alex prefers the opera, Chris the football; both want to be together")),
               t=0.7, hold=2, cue="Alex prefers the opera")
        b.step(st.show("left", g), t=1.0, hold=2, cue="Alex picks the row, Chris the column")
        b.step(st.show("note", note("together: opera (2, 1), football (1, 2); apart: (0, 0)")),
               t=0.7, hold=2, cue="Both at the opera gives Alex two")
        b.step([pay(g, 0, 0).animate.set_color(ROW)], t=0.6, hold=2,
               cue="If Chris goes to the opera, opera is better for Alex")
        b.step([pay(g, 1, 1).animate.set_color(ROW)], t=0.6, hold=2,
               cue="If Chris goes to the football, football is better")
        b.step(st.show("right", small("nothing is dominated:\niterated elimination\nremoves nothing", 28)),
               t=0.7, hold=2, cue="Iterated elimination removes nothing at all")
        b.step(st.show("title", title("Tempting: each goes where they like best", colour=BROKEN)),
               t=0.8, hold=2, cue="So here is a tempting first answer")
        b.step([pay(g, 0, 1).animate.set_color(BROKEN)], t=0.6, hold=2,
               cue="Opera for Alex, football for Chris")
        b.step(st.show("note", note("(O, F): zero for both, the worst cell in the game")),
               t=0.7, hold=2, cue="Zero for both")
        b.step(st.show("right", small("both rational,\nboth beliefs wrong", 28, BROKEN)),
               t=0.7, hold=3, cue="Neither player was irrational")
        b.step([pay(g, 1, 0).animate.set_color(BROKEN)], t=0.6, hold=2,
               cue="They land in the bottom left cell")
        b.step(st.show("note", note("the polite version fails too: good will is not a belief")),
               t=0.7, hold=2, cue="Kindness does not fix it either")
        b.step(st.show("title", title("Rationality: an action per belief, not the right belief",
                                      colour=FOCUS)), t=0.8, hold=2,
               cue="It does not tell us which belief is right")
        b.step(st.show("note", note("to predict, we need a theory of beliefs")), t=0.7, hold=2,
               cue="we need a theory of beliefs")
        b.run()


class BeatBestResponse(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBestResponse")
        s = Stack(st, size=36, rows=5)
        g = bos()
        b.step(st.show("title", title("Best response")), t=0.8, hold=1)
        b.step(s.add(r"\text{fix the others: } s_{-i}\in S_{-i}"), t=0.8, hold=2,
               cue="Fix what the others do")
        b.step(s.add(r"u_i(s_i,s_{-i})\ \ge\ u_i(s_i',s_{-i})\quad \forall\, s_i'\in S_i"),
               t=0.8, hold=3, cue="written as an inequality")
        b.step(s.add(r"BR_i(s_{-i})=\{\text{all best responses of } i \text{ to } s_{-i}\}"),
               t=0.8, hold=3, cue="The best response correspondence")
        b.step(s.add(r"s_i\notin BR_i(s_{-i})\ \ \forall\, s_{-i}:\ \text{never a best response}"),
               t=0.8, hold=2, cue="is called never a best response")
        b.step(st.show("note", note("a correspondence because of ties: two elements, or even none")),
               t=0.7, hold=3, cue="Why a correspondence and not a function")
        b.step(st.show("left", g), t=1.0, hold=1, cue="Now mark the best responses in the matrix")
        b.step(st.add_to("left", abox(g, 0, 0)), t=0.6, hold=1, cue="response is opera. Box it")
        b.step(st.add_to("left", abox(g, 1, 1)), t=0.6, hold=1, cue="response is football. Box it")
        b.step(st.add_to("left", bbox(g, 0, 0)), t=0.6, hold=1, cue="If Alex goes to the opera")
        b.step(st.add_to("left", bbox(g, 1, 1)), t=0.6, hold=2, cue="If Alex goes to the football")
        b.step(st.show("note", note("a rational player plays only best responses to some belief")),
               t=0.7, hold=2, cue="A rational player only plays strategies")
        b.step(st.show("right", small("rationalizable: survives\nrepeated removal of\nnever-best responses", 28)),
               t=0.7, hold=3, cue="What survives are the rationalizable strategies")
        b.step(st.show("right", small("Battle of the Sexes:\nevery strategy is\nrationalizable", 28, FOCUS)),
               t=0.7, hold=2, cue="So every strategy is rationalizable")
        b.step(st.show("note", note("opera, because Chris at the opera, because Alex at the opera... unbroken")),
               t=0.7, hold=3, cue="the chain of beliefs supporting opera never breaks")
        b.step(st.show("right", eq(r"\{s^*\}=\text{IESDS}\ \Rightarrow\ s_i^*\in BR_i(s_{-i}^*)", size=34)),
               t=0.8, hold=2, cue="One proposition connects this to last week")
        b.step(st.show("title", title("Rationality alone predicts only in dominance-solvable games",
                                      colour=FOCUS)), t=0.8, hold=3,
               cue="Rationality alone predicts only when")
        b.run()


# ================================================================== Act II

class BeatNashDef(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNashDef")
        g = bos()
        marks = VGroup(abox(g, 0, 0), abox(g, 1, 1), bbox(g, 0, 0), bbox(g, 1, 1))
        s = Stack(st, size=34, rows=5, slot="right")
        b.step(st.show("title", title("Nash equilibrium: one more demand")), t=0.8, hold=1)
        b.step(st.show("note", note("the beliefs must be correct", FOCUS)), t=0.7, hold=1,
               cue="The beliefs must be correct")
        b.step(st.show("main", eq(r"u_i(s_i^*,s_{-i}^*)\ \ge\ u_i(s_i,s_{-i}^*)"
                                  r"\qquad \forall\, s_i\in S_i,\ \forall\, i\in I", size=44)),
               t=1.0, hold=3, cue="Here is the definition")
        b.step(st.show("note", note("each strategy is a best response to the others' equilibrium strategies")),
               t=0.7, hold=2, cue="equilibrium strategy is a best response")
        b.step(st.show("note", note("nobody gains from a unilateral deviation")), t=0.7, hold=1,
               cue="Nobody gains from a unilateral deviation")
        b.step(st.show("note", note("unilateral: move one player, hold everyone else fixed")),
               t=0.7, hold=2, cue="Unilateral matters")
        b.step(st.show("left", VGroup(g, marks)), t=1.0, hold=2,
               cue="A Nash equilibrium is a cell with both boxes in it")
        b.step([pay(g, 0, 0).animate.set_color(KEEP)], t=0.6, hold=1, cue="Opera, opera has both")
        b.step([pay(g, 1, 1).animate.set_color(KEEP)], t=0.6, hold=2, cue="So does football, football")
        b.step(s.add(r"\text{Alex}\to F:\ 0<2"), t=0.7, hold=1,
               cue="suppose Alex alone switches to football")
        b.step(s.add(r"\text{Chris}\to F:\ 0<1"), t=0.7, hold=2, cue="Suppose Chris alone switches")
        b.step([pay(g, 0, 1).animate.set_color(BROKEN)], t=0.6, hold=2,
               cue="It is rationalizable. But it is not a Nash equilibrium")
        b.step(st.show("note", note("at (O, F) each best-responds to a false belief")),
               t=0.7, hold=2, cue="Each player best responds to a belief that is false")
        b.step(st.show("note", note("underline method: two marks in a cell = a pure Nash equilibrium")),
               t=0.7, hold=3, cue="sometimes called the underline method")
        b.step(st.show("right", grid(["concept", "rests on"],
                                     [("IESDS, rationalizability", "knowledge"),
                                      ("Nash equilibrium", "stability")], [3.4, 1.9], size=22)),
               t=0.8, hold=2, cue="So iterated elimination and rationalizability are about knowledge")
        b.step(st.show("note", note("correct beliefs from where? experience, talk, convention")),
               t=0.7, hold=3, cue="Where would correct beliefs come from")
        b.step(st.show("right", small("self-fulfilling expectations\nself-enforcing agreement\n"
                                      "social convention", 26)), t=0.7, hold=3,
               cue="There are three ways to read that stability")
        b.step(st.show("note", note("where play can rest, not the road that leads there")),
               t=0.7, hold=2, cue="not about the road that leads there")
        b.run()


class BeatNashIESDS(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNashIESDS")
        s = Stack(st, size=34, rows=6)
        g = pd()
        b.step(st.show("title", title("Nash equilibrium and iterated elimination")), t=0.8, hold=1)
        b.step(st.show("note", note("Proposition 1: a Nash equilibrium survives IESDS")),
               t=0.7, hold=2, cue="Proposition one")
        b.step(s.add(r"\text{suppose } s_i^* \text{ is first eliminated, in round } k"),
               t=0.8, hold=2, cue="Proof by contradiction")
        b.step(s.add(r"\exists\, s_i':\ u_i(s_i',s_{-i})>u_i(s_i^*,s_{-i})\ \ \forall\, s_{-i}\in S_{-i}^{k-1}"),
               t=0.8, hold=3, cue="Being eliminated in round k means")
        b.step(s.add(r"\text{nothing in } s^* \text{ removed before } k\ \Rightarrow\ s_{-i}^*\in S_{-i}^{k-1}"),
               t=0.8, hold=3, cue="Nothing in s star was eliminated before round k")
        b.step(s.add(r"u_i(s_i',s_{-i}^*)\ >\ u_i(s_i^*,s_{-i}^*)"), t=0.8, hold=2,
               cue="Apply the domination to that particular profile")
        b.step(s.add(r"\Rightarrow\ s_i^*\notin BR_i(s_{-i}^*):\ \text{contradiction}", colour=BROKEN),
               t=0.8, hold=2, cue="That contradicts s star being a Nash equilibrium")
        b.step(st.show("note", note("strict domination matters: a tie would prove nothing")),
               t=0.7, hold=2, cue="Why does the proof need strict domination")
        b.step(st.clear("main") + st.show("title", title("Proposition 2: a unique IESDS survivor is the NE")),
               t=0.8, hold=1, cue="Proposition two goes the other way")
        b.step(st.show("main", eq(r"\{s^*\}=\text{IESDS survivors}\ \Rightarrow\ s^*\ \text{is the unique NE}",
                                  size=40)), t=0.8, hold=2,
               cue="if a single profile survives iterated elimination")
        b.step(st.show("note", note("finite game: the chain of eliminators ends at the survivor")),
               t=0.7, hold=2, cue="finiteness makes the chain end")
        b.step(st.show("left", g), t=0.8, hold=1, cue="dilemma is the example")
        b.step([pay(g, 1, 1).animate.set_color(KEEP)], t=0.6, hold=1)
        b.step(st.show("right", eq(r"NE\ \subseteq\ \text{rationalizable}\ \subseteq\ \text{IESDS}", size=36)),
               t=0.8, hold=2, cue="So we have a chain of inclusions")
        b.step(st.show("note", note("one way only: (O, F) in the Battle of the Sexes is rationalizable, not Nash")),
               t=0.7, hold=2, cue="The inclusions run one way only")
        b.step(st.show("note", note("a Nash equilibrium may use a weakly dominated strategy: Bertrand, soon")),
               t=0.7, hold=2, cue="A Nash equilibrium can use a weakly dominated strategy")
        b.run()


class BeatTwoGames(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoGames")
        road = game("1 \\ 2", ["L", "R"], ["L", "R"], [("1, 1", "0, 0"), ("0, 0", "1, 1")])
        g = pd()
        b.step(st.show("title", title("Two small games")), t=0.8, hold=1)
        b.step(st.show("title", title("Which side of the road?")), t=0.8, hold=1,
               cue="which side of the road to drive on")
        b.step(st.show("left", road), t=0.8, hold=2, cue="Each driver chooses left or right")
        b.step(st.show("right", small("iterated elimination\nremoves nothing", 28)), t=0.7, hold=1,
               cue="Iterated elimination removes nothing here")
        b.step(st.add_to("left", VGroup(abox(road, 0, 0), abox(road, 1, 1),
                                        bbox(road, 0, 0), bbox(road, 1, 1))), t=0.8, hold=1,
               cue="two cells get both boxes")
        b.step([pay(road, 0, 0).animate.set_color(KEEP), pay(road, 1, 1).animate.set_color(KEEP)],
               t=0.6, hold=2, cue="Two Nash equilibria, two conventions")
        b.step(st.show("right", small("each convention, once\nin place, holds itself up", 28, KEEP)),
               t=0.7, hold=2, cue="once in place, holds itself up")
        b.step(st.show("note", note("same payoffs in both: nothing in the game prefers a side")),
               t=0.7, hold=2, cue="the two equilibria give exactly the same payoffs")
        b.step(st.show("right", small("Lecture 1: two peaks in one firm\nhere: two peaks between people",
                                      26)), t=0.7, hold=3, cue="Lecture one had two peaks inside one firm")
        b.step(st.show("note", note("focal points: history, a law, a landmark, a habit")),
               t=0.7, hold=3, cue="These are called focal points")
        b.step(st.show("title", title("The prisoner's dilemma, again")) + st.clear("right")
               + st.show("left", g),
               t=0.8, hold=1, cue="dilemma again. Mark the best responses")
        b.step(st.add_to("left", VGroup(abox(g, 1, 0), abox(g, 1, 1))), t=0.6, hold=1,
               cue="For player one, fink in both columns")
        b.step(st.add_to("left", VGroup(bbox(g, 0, 1), bbox(g, 1, 1))), t=0.6, hold=1,
               cue="For player two, fink in both rows")
        b.step([pay(g, 1, 1).animate.set_color(KEEP)], t=0.6, hold=1,
               cue="Fink, fink is the unique Nash equilibrium")
        b.step([pay(g, 0, 0).animate.set_color(FOCUS)], t=0.6, hold=2, cue="And mum, mum still sits there")
        b.step(st.show("right", small("a Nash equilibrium\nneed not be efficient", 28, FOCUS)),
               t=0.7, hold=3, cue="So a Nash equilibrium need not be efficient")
        b.step(st.show("note", note("Pareto: better off together?   Nash: better off alone?")),
               t=0.7, hold=2, cue="Keep the two tests apart")
        b.run()


class BeatSynergies(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatSynergies")
        s = Stack(st, size=32, rows=6, slot="right")
        head = ["efforts (a = 2)", "payoff each"]
        rows = [("both at 2: the NE", "4"), ("both at 3", "6"), ("one alone at 3", "3")]
        b.step(st.show("title", title("Inside an organisation: Tadelis 5.10 (p. 97)")), t=0.8, hold=1)
        b.step(st.show("note", note("two division managers each invest effort e_i in a working relationship")),
               t=0.7, hold=2, cue="Two division managers can each invest effort")
        b.step(s.add(r"v_i(e_i,e_j)=(a+e_j)\,e_i-e_i^2"), t=0.8, hold=2, cue="payoff is a plus e j")
        b.step(s.add(r"\partial v_i/\partial e_i=a+e_j-2e_i=0"), t=0.8, hold=2,
               cue="The first order condition is a plus e j")
        b.step(s.add(r"\partial^2 v_i/\partial e_i^2=-2<0"), t=0.8, hold=1,
               cue="The second derivative is minus two")
        b.step(s.add(r"e_i=\dfrac{a+e_j}{2}"), t=0.8, hold=2, cue="The best response is e i equals")
        ax, pnl = panel([0, 5, 1], [0, 5, 1], "manager 1 effort e1", "manager 2 effort e2",
                        xt=[(2, "2"), (4, "4")], yt=[(2, "2"), (4, "4")])
        b.step(st.show("left", pnl), t=0.8, hold=1, cue="Notice the slope")
        br1 = seg(ax, (1, 0), (3.5, 5), ROW)
        br2 = seg(ax, (0, 1), (5, 3.5), COL)
        b.step(st.add_to("left", br1), t=0.8, hold=2, cue="The more the other manager invests")
        b.step(st.add_to("left", br2), t=0.8, hold=2, cue="The efforts are complements")
        b.step(s.add(r"e=\dfrac{a+e}{2}\ \Rightarrow\ e^*=a"), t=0.8, hold=2,
               cue="By symmetry, set e i equal to e j")
        b.step(st.add_to("left", dot(ax, 2, 2)), t=0.6, hold=2, cue="they cross exactly once")
        b.step(st.show("right", tbl(head, rows, [2.9, 2.2], n=1, size=24, row_height=0.75)),
               t=0.8, hold=2, cue="Take a equal to two")
        b.step(st.show("right", tbl(head, rows, [2.9, 2.2], n=2, size=24, row_height=0.75)),
               t=0.8, hold=1, cue="If both invested three instead")
        b.step(st.show("right", tbl(head, rows, [2.9, 2.2], size=24, row_height=0.75,
                                    colours={(2, 1): BROKEN})), t=0.8, hold=2,
               cue="if one manager alone moves to three")
        b.step(st.show("note", note("alone at 3 against 2: (2 + 2) x 3 - 9 = 3")), t=0.7, hold=2,
               cue="Check that number")
        b.step(st.show("note", note("each manager ignores the benefit his effort gives the other")),
               t=0.7, hold=3, cue="Each manager ignores the benefit")
        b.step(st.show("title", title("The crossing need not be good for the players", colour=FOCUS)),
               t=0.8, hold=2, cue="the crossing need not be good for the players")
        b.run()


# ================================================================== Act III

class BeatCournotSetup(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotSetup")
        s = Stack(st, size=36, rows=5)
        b.step(st.show("title", title("Cournot: two firms choose quantities")), t=0.8, hold=1)
        b.step(s.add(r"P(Q)=100-Q,\qquad Q=q_1+q_2,\qquad c=10"), t=0.8, hold=2,
               cue="The inverse demand is P of Q")
        b.step(st.show("note", note("homogeneous good; simultaneous moves; the price clears the market")),
               t=0.7, hold=3, cue="Three assumptions are hiding")
        b.step(s.add(r"S_i=\{q_i\ge 0\}"), t=0.8, hold=1, cue="A strategy is any output q i")
        b.step(s.add(r"\pi_i=(100-q_i-q_j)\,q_i-10\,q_i"), t=0.8, hold=2,
               cue="Written out, one hundred minus q i")
        b.step(st.show("note", note("the rival's output enters only through the price")),
               t=0.7, hold=2, cue="Notice where the interaction sits")
        b.step(st.show("title", title("Two benchmarks")), t=0.8, hold=1, cue="Two benchmarks frame the answer")
        b.step(s.add(r"\text{monopoly: } MR=MC\ \Rightarrow\ q^m=45"), t=0.8, hold=1,
               cue="A monopolist sets marginal revenue")
        b.step(s.add(r"\text{competition: } P=c=10\ \Rightarrow\ q^{cp}=90=2q^m"), t=0.8, hold=2,
               cue="Perfect competition drives the price down")
        b.step(st.show("note", note("MR = 100 - 2Q = 10 gives Q = 45, at a price of 55")),
               t=0.7, hold=2, cue="Where does")
        b.step(st.show("title", title("Where does a duopoly fall?", colour=FOCUS)), t=0.8, hold=1,
               cue="So where does a duopoly fall")
        b.step(st.show("note", note("tempting: split the monopoly output, 22.5 each", BROKEN)),
               t=0.7, hold=2, cue="So each produces half of it")
        b.step(st.show("note", note("keep the guess: we test it against the definition")),
               t=0.7, hold=1, cue="Keep that guess in mind")
        b.run()


class BeatCournotBR(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotBR")
        s = Stack(st, size=32, rows=6, slot="right")
        b.step(st.show("title", title("Firm i's best response")), t=0.8, hold=1)
        b.step(s.add(r"\max_{q_i\ge 0}\ \big(a-c-b(q_i+q_j)\big)\,q_i"), t=0.8, hold=2,
               cue="firm i chooses q i to maximise")
        b.step(s.add(r"a-c-2b\,q_i-b\,q_j=0"), t=0.8, hold=2,
               cue="The first order condition is a minus c")
        b.step(st.show("note", note("second derivative -2b < 0: a maximum")), t=0.7, hold=1,
               cue="The second derivative is minus two b")
        b.step(s.add(r"q_i=\frac{a-c}{2b}-\tfrac12 q_j=q^m-\tfrac12 q_j"), t=0.8, hold=2,
               cue="Solve for q i")
        b.step(st.show("note", note("a monopolist on the demand the rival leaves over")),
               t=0.7, hold=2, cue="acts like a monopolist on the demand")
        b.step(s.add(r"90-2q_1-q_2=0"), t=0.8, hold=1, cue="In our example, the condition reads")
        b.step(s.add(r"q_1=45-\tfrac12 q_2"), t=0.8, hold=1, cue="minus half of q two")
        b.step(st.show("note", note("checks: q2 = 0 gives 45, the monopoly; q2 = 60 gives 15")),
               t=0.7, hold=2, cue="Check the two ends")
        b.step(s.add(r"q_1=0\ \ \text{if}\ \ q_2\ge 90"), t=0.8, hold=1, cue="Output cannot be negative")
        ax, pnl = cournot()
        b.step(st.show("left", pnl), t=0.8, hold=1, cue="Now draw it")
        br1 = seg(ax, (45, 0), (0, 90), ROW)
        b.step(st.add_to("left", br1), t=0.8, hold=2, cue="when firm two produces nothing")
        b.step(st.show("note", note("slope negative: the more my rival produces, the less I want")),
               t=0.7, hold=2, cue="The slope is negative")
        b.step(st.show("title", title("Quantities are strategic substitutes", colour=FOCUS)),
               t=0.8, hold=2, cue="Quantities here are strategic substitutes")
        b.run()


class BeatCournotNash(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotNash")
        s = Stack(st, size=32, rows=5, slot="right")
        b.step(st.show("title", title("The crossing")), t=0.8, hold=1)
        ax, pnl = cournot(br1=True)
        b.step(st.show("left", pnl), t=0.8, hold=1)
        b.step(st.add_to("left", seg(ax, (0, 45), (90, 0), COL)), t=0.8, hold=2, cue="the mirror image")
        b.step(st.show("note", note("Nash equilibrium: mutual best responses, where the lines cross")),
               t=0.7, hold=2, cue="On the graph, it is where the two lines cross")
        b.step(s.add(r"q_1=45-\tfrac12q_2,\quad q_2=45-\tfrac12q_1"), t=0.8, hold=2,
               cue="Write the two conditions")
        b.step(s.add(r"q=45-\tfrac12 q"), t=0.8, hold=1, cue="Then q equals")
        b.step(s.add(r"\tfrac32\,q=45"), t=0.8, hold=1, cue="Three halves of q equals")
        b.step(s.add(r"q^*=30=\tfrac23\,q^m"), t=0.8, hold=2, cue="So q equals thirty")
        b.step(st.add_to("left", dot(ax, 30, 30)), t=0.6, hold=2, cue="If firm two produces thirty")
        b.step(s.add(r"Q=60,\quad P=40,\quad \pi_i=900", colour=KEEP), t=0.8, hold=2,
               cue="Read off the market")
        b.step(st.show("note", note("45 < 60 < 90: between monopoly and competition")),
               t=0.7, hold=2, cue="And sixty sits between the benchmarks")
        corners = lambda lo, hi: Polygon(*[ax.c2p(x, y) for x, y in
                                           ((lo, lo), (hi, lo), (hi, hi), (lo, hi))],
                                         color=FOCUS, stroke_width=4)
        sq = corners(0, 45)
        b.step(st.add_to("left", sq), t=0.8, hold=2, cue="So the box shrinks to between zero and")
        b.step([Transform(sq, corners(22.5, 45))], t=0.8, hold=1,
               cue="Knowing that, no firm produces less than")
        b.step([Transform(sq, corners(22.5, 33.75))], t=0.8, hold=1, cue="Then no more than")
        b.step([Transform(sq, corners(28.125, 33.75))], t=0.8, hold=2, cue="Then no less than")
        b.step(st.show("note", note("rationalizable outputs = the Nash equilibrium: 30 each", KEEP)),
               t=0.7, hold=2, cue="So in this game the two theories agree")
        b.step(st.show("note", note("each round halves the box: beliefs squeezed toward one point")),
               t=0.7, hold=2, cue="Why did elimination work here")
        b.run()


class BeatCartel(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCartel")
        s = Stack(st, size=30, rows=5, slot="right")
        b.step(st.show("title", title("The cartel guess, tested")), t=0.8, hold=1)
        ax, pnl = cournot(br1=True, br2=True, ne=True)
        b.step(st.show("left", pnl), t=0.8, hold=1)
        b.step(st.add_to("left", dot(ax, 22.5, 22.5, BROKEN)), t=0.6, hold=2,
               cue="each produces half the monopoly output")
        b.step(s.add(r"Q=45,\ P=55:\ \ \pi_i=45\times 22.5=1012.5"), t=0.8, hold=2,
               cue="Total output is")
        b.step(s.add(r"BR_1(22.5)=45-11.25=33.75"), t=0.8, hold=1, cue="Ask what firm")
        b.step(st.add_to("left", Arrow(ax.c2p(22.5, 22.5), ax.c2p(33.75, 22.5), buff=0.05,
                                       color=BROKEN, stroke_width=5)), t=0.6, hold=1)
        b.step(s.add(r"P=43.75:\ \ \pi_1\approx 1139,\ \ \pi_2\approx 759"), t=0.8, hold=2,
               cue="At that output the price falls")
        b.step(st.show("note", note("deviator: margin 33.75 times output 33.75, about 1,139")),
               t=0.7, hold=2, cue="Think it through for the deviator")
        b.step(st.show("note", note("the cartel split is not a mutual best response", BROKEN)),
               t=0.7, hold=2, cue="So the cartel split is not a mutual best response")
        m = game("1 \\ 2", ["22.5", "30"], ["22.5", "30"],
                 [("1012.5, 1012.5", "843.75, 1125"), ("1125, 843.75", "900, 900")],
                 w=(1.6, 3.4, 3.4), size=26)
        b.step(st.show("main", m), t=0.8, hold=3, cue="Now shrink the game to two choices")
        b.step([pay(m, 1, 1).animate.set_color(KEEP)], t=0.6, hold=1,
               cue="Thirty is better whatever the rival does")
        b.step([pay(m, 0, 0).animate.set_color(FOCUS)], t=0.6, hold=1,
               cue="with firms instead of suspects")
        b.step(st.show("note", note("Gibbons problem 1.5 (p. 49) builds this game")), t=0.7, hold=2,
               cue="Gibbons problem one point five")
        b.step(st.show("note", note("played once, the cartel collapses; repetition: Lectures 5-6")),
               t=0.7, hold=2, cue="In a game played once")
        b.run()


class BeatNFirms(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNFirms")
        s = Stack(st, size=36, rows=5)
        head = ["firms n", "total output Q", "price P"]
        rows = [("1", "45", "55"), ("2", "60", "40"), ("3", "67.5", "32.5"), ("9", "81", "19"),
                ("many", "toward 90", "toward 10")]
        w = [2.2, 3.2, 2.6]
        b.step(st.show("title", title("n identical firms")), t=0.8, hold=1)
        b.step(s.add(r"q_i=q^m-\tfrac12\textstyle\sum_{j\ne i}q_j"), t=0.8, hold=2,
               cue="Take n identical firms")
        b.step(s.add(r"q_i=2q^m-\textstyle\sum_{j\ne i}q_j-q_i"), t=0.8, hold=2,
               cue="Add half of q i to both sides")
        b.step(s.add(r"q_i=2q^m-Q"), t=0.8, hold=1, cue="That is, q i equals two q m minus total output Q")
        b.step(s.add(r"\textstyle\sum_i:\quad Q=2n\,q^m-nQ"), t=0.8, hold=1,
               cue="Now add this up over all n firms")
        b.step(s.add(r"Q^*=\dfrac{2n}{n+1}\,q^m,\qquad q_i^*=\dfrac{2q^m}{n+1}", colour=KEEP),
               t=0.8, hold=2, cue="Solve. Q equals two n over n plus one")
        b.step(st.show("main", tbl(head, rows, w, n=2, size=24, row_height=0.66)), t=0.8, hold=1,
               cue="One firm produces")
        b.step(st.show("main", tbl(head, rows, w, n=4, size=24, row_height=0.66)), t=0.8, hold=1,
               cue="Nine firms produce")
        b.step(st.show("note", note("check: 2 x 2/3 x 45 = 60")), t=0.7, hold=1,
               cue="Check the formula against the duopoly")
        b.step(st.show("main", tbl(head, rows, w, size=24, row_height=0.66,
                                   colours={(4, 1): KEEP, (4, 2): KEEP})), t=0.8, hold=2,
               cue="total output approaches ninety")
        b.step(st.show("note", note("Tadelis exercise 5.8 (pp. 96-97) asks for this limit")),
               t=0.7, hold=1, cue="Tadelis exercise five point eight")
        b.step(st.show("note", note("each firm's own price effect shrinks: almost a price taker")),
               t=0.7, hold=2, cue="The reason is simple")
        b.step(st.show("title", title("Quantities: the crossing lies between monopoly and competition",
                                      colour=KEEP)), t=0.8, hold=2, cue="answer is now complete")
        b.run()


# ================================================================== Act IV

class BeatBertrandSetup(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandSetup")
        s = Stack(st, size=32, rows=4, slot="right")
        b.step(st.show("title", title("Bertrand: two firms choose prices")), t=0.8, hold=1)
        b.step(s.add(r"Q(p)=100-p,\qquad c=10"), t=0.8, hold=2,
               cue="Demand at price p is one hundred minus p")
        b.step(st.show("note", note("consumers buy from the cheaper firm; a tie splits the market")),
               t=0.7, hold=2, cue="so they buy from the cheaper firm")
        b.step(st.show("note", note("higher price sells nothing; each firm can serve the whole market")),
               t=0.7, hold=2, cue="The firm with the higher price sells nothing")
        b.step(st.show("note", note("the even split is a convenience: any share below the whole market works")),
               t=0.7, hold=2, cue="The even split is a convenient assumption")
        b.step(s.add(r"\max_p\ (p-10)(100-p)"), t=0.8, hold=1, cue="A monopolist here would charge")
        b.step(s.add(r"p^m=55,\ \ q=45,\ \ \pi^m=2025"), t=0.8, hold=2, cue="which sells")
        b.step(s.add(r"\tfrac{d}{dp}:\ 110-2p=0"), t=0.8, hold=2,
               cue="differentiate. The derivative of p minus ten")
        ax, pnl = bertrand(40)
        b.step(st.show("left", pnl), t=0.8, hold=2, cue="Now draw firm")
        b.step(st.add_to("left", profit_curve(ax, 10, 39.5)), t=0.8, hold=2,
               cue="Below forty, firm i takes the whole market")
        b.step(st.add_to("left", VGroup(Circle(radius=0.08, color=ROW, stroke_width=3)
                                        .move_to(ax.c2p(40, 1800)), dot(ax, 40, 900, ROW))),
               t=0.6, hold=2, cue="Exactly at forty, the firms tie")
        b.step(st.add_to("left", seg(ax, (40.6, 0), (100, 0), ROW)), t=0.6, hold=1,
               cue="Above forty, firm i sells nothing")
        b.step(st.show("note", note("a cliff at the rival's price: a tiny cut wins the whole market",
                                    FOCUS)), t=0.7, hold=2, cue="So the payoff has a cliff")
        b.step(st.show("note", note("profit jumps: no calculus, reason with cases")),
               t=0.7, hold=2, cue="Here, profit jumps")
        b.run()


class BeatBertrandBR(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandBR")
        head = ["rival price", "best response"]
        rows = [("below 10", "any price above it"), ("exactly 10", "any price from 10 up"),
                ("from 10 to 55", "none: empty set"), ("above 55", "55")]
        w = [2.5, 3.2]
        ax, pnl = bertrand(40)
        pnl.add(profit_curve(ax, 10, 39.5), seg(ax, (40.6, 0), (100, 0), ROW))
        b.step(st.show("title", title("Firm i's best response, case by case")), t=0.8, hold=1)
        b.step(st.show("left", pnl), t=0.8, hold=1)
        b.step(st.show("right", tbl(head, rows, w, n=1, size=22)), t=0.8, hold=2,
               cue="Case one. The rival charges a price below cost")
        b.step(st.show("note", note("rival at 5: match it and lose; price above and lose nothing")),
               t=0.7, hold=2, cue="Think it through with a number")
        b.step(st.show("right", tbl(head, rows, w, n=2, size=22)), t=0.8, hold=2,
               cue="Case two. The rival charges exactly cost")
        b.step(st.show("right", tbl(head, rows, w, n=3, size=22, colours={(2, 1): BROKEN})),
               t=0.8, hold=2, cue="Case three, the strange one")
        b.step(st.add_to("left", VGroup(*[dot(ax, p, (p - 10) * (100 - p), FOCUS, 0.06)
                                          for p in (34, 37, 39)])), t=0.6, hold=2,
               cue="There is always a higher price")
        b.step(st.show("note", note("profit approaches 1,800 and never reaches it", BROKEN)),
               t=0.7, hold=2, cue="So the profit gets closer and closer")
        b.step(st.show("right", tbl(head, rows, w, size=22, colours={(2, 1): BROKEN, (3, 1): KEEP})),
               t=0.8, hold=1, cue="Case four. The rival charges more than the monopoly price")
        ax70, p70 = bertrand(70)
        b.step(st.show("left", p70), t=0.8, hold=1, cue="say seventy")
        b.step(st.add_to("left", VGroup(profit_curve(ax70, 10, 69.5), dot(ax70, 55, 2025))),
               t=0.8, hold=2, cue="So the unique best response is")
        b.step(st.show("note", note("Cournot: a small change, a small response; here, jumps")),
               t=0.7, hold=2, cue="Notice how different this is from Cournot")
        b.step(st.show("note", note("not unique (case two); may not exist (case three)")),
               t=0.7, hold=2, cue="So best responses need not be unique")
        b.step(st.show("title", title("No lines to cross: reason case by case", colour=FOCUS)),
               t=0.8, hold=1, cue="We have to reason case by case")
        b.run()


class BeatBertrandUnique(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandUnique")
        s = Stack(st, size=32, rows=6)
        s2 = Stack(st, size=32, rows=6)
        head, w = ["the paradox rests on"], [7.0]
        rows = [("identical products",), ("simultaneous choices",),
                ("each firm can serve the whole market",)]
        b.step(st.show("title", title("The Bertrand equilibrium")), t=0.8, hold=1)
        b.step(s.add(r"p_2=10\ \Rightarrow\ BR_1=\{p_1\ge 10\}\ni 10"), t=0.8, hold=2,
               cue="Suppose firm two charges ten")
        b.step(s.add(r"(p_1,p_2)=(10,10)\ \text{is a NE};\ \ \pi_1=\pi_2=0", colour=KEEP),
               t=0.8, hold=2, cue="So ten, ten is a Nash equilibrium")
        b.step(st.show("note", note("pricing at cost is weakly dominated: the equilibrium promised earlier")),
               t=0.7, hold=3, cue="Pricing at cost is weakly dominated")
        b.step(s.add(r"\text{Step 1: } p_1>p_2\ \text{is impossible}"), t=0.8, hold=1,
               cue="Step one. In any equilibrium")
        b.step(s.add(r"p_2<c:\ \text{firm 2 loses; above } p_1 \text{ it earns } 0"), t=0.8, hold=1,
               cue="price is below cost, firm two makes a loss")
        b.step(s.add(r"p_2=c:\ \text{firm 2 earns } 0;\ \text{matching } p_1 \text{ earns more}"),
               t=0.8, hold=1, cue="If firm two prices at cost")
        b.step(s.add(r"p_2>c:\ \text{firm 1 sells nothing; } p_1\in(c,p_2) \text{ earns more}"),
               t=0.8, hold=1, cue="If firm two prices above cost")
        b.step(st.show("note", note("numbers: at (50, 40), firm 1 moves to 39, sells 61 at a margin of 29")),
               t=0.7, hold=2, cue="Put numbers on the last case")
        b.step(s2.add(r"\text{Step 2: } p_1=p_2=p>c\ \Rightarrow\ \text{undercut, take the whole market}"),
               t=0.8, hold=1, cue="If both charge the same price above cost")
        b.step(s2.add(r"p_1=p_2=p<c\ \Rightarrow\ \text{both lose; price higher, sell nothing}"),
               t=0.8, hold=1, cue="If both charge below cost")
        b.step(st.show("note", note("both at 40 earn 900 each; at 39.99 one earns almost 1,800")),
               t=0.7, hold=2, cue="With numbers again")
        b.step(s2.add(r"\Rightarrow\ (10,10)\ \text{is the unique Nash equilibrium}", colour=KEEP),
               t=0.8, hold=2, cue="So ten, ten is the unique Nash equilibrium")
        b.step(st.show("title", title("The Bertrand paradox: two firms are enough for P = MC",
                                      colour=FOCUS)), t=0.8, hold=1, cue="This is the Bertrand paradox")
        b.step(st.show("main", tbl(head, rows, w, n=1, size=26, row_height=0.8)), t=0.8, hold=1,
               cue="The products are identical")
        b.step(st.show("main", tbl(head, rows, w, n=2, size=26, row_height=0.8)), t=0.6, hold=1,
               cue="The choices are simultaneous")
        b.step(st.show("main", tbl(head, rows, w, size=26, row_height=0.8)), t=0.6, hold=2,
               cue="And each firm can serve the whole market")
        b.step(st.show("note", note("capacity limits: undercutting no longer wins everything")),
               t=0.7, hold=2, cue="Think about the last one")
        b.step(st.show("note", note("Gibbons problem 1.7 (pp. 49-50): prove the uniqueness")),
               t=0.7, hold=1, cue="Gibbons problem one point seven")
        b.step(st.show("note", note("positive margins in a duopoly? ask which assumption failed")),
               t=0.7, hold=2, cue="In real markets, two firms usually do earn profits")
        b.run()


class BeatCournotOrBertrand(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotOrBertrand")
        head = ["same market", "price", "total output", "profit"]
        rows = [("monopoly or cartel", "55", "45", "2,025 in all"),
                ("Cournot duopoly", "40", "60", "900 each"),
                ("Bertrand duopoly", "10", "90", "0 each")]
        w = [3.6, 1.5, 2.3, 2.6]
        full = tbl(head, rows, w, size=26, row_height=0.85)
        b.step(st.show("title", title("Same market, two games")), t=0.8, hold=1)
        b.step(st.show("main", tbl(head, rows, w, n=1, size=26, row_height=0.85)), t=0.8, hold=2,
               cue="A monopoly, or a perfect cartel")
        b.step(st.show("main", tbl(head, rows, w, n=2, size=26, row_height=0.85)), t=0.8, hold=2,
               cue="Cournot duopoly charges forty")
        b.step(st.show("main", full), t=0.8, hold=1, cue="Bertrand duopoly charges ten")
        b.step(st.show("note", note("Bertrand duopoly = the competitive outcome")), t=0.7, hold=2,
               cue="Exactly the competitive outcome")
        b.step(st.show("title", title("One solution concept, two games", colour=FOCUS)),
               t=0.8, hold=2, cue="These are not two solution concepts")
        b.step(st.show("note", note("not a Cournot idea and a Bertrand idea: one idea, Nash")),
               t=0.7, hold=2, cue="A common confusion is to speak")
        b.step(st.show("note", note("slopes: Cournot BR falls with rival output; Bertrand BR rises with rival price")),
               t=0.7, hold=2, cue="And the slopes differ too")
        b.step(st.show("title", title("Which variable is hard to adjust?")), t=0.8, hold=1,
               cue="So which model fits a market")
        b.step(st.show("note", note("capacity hard to change (cars, cement, steel): Cournot")),
               t=0.7, hold=2, cue="When capacity is hard to change")
        b.step(st.show("note", note("output expands at almost no cost (software): Bertrand")),
               t=0.7, hold=2, cue="When output can expand at almost no cost")
        b.step(st.show("note", note("Cournot: quantities first, then the price clears; Bertrand: prices first")),
               t=0.7, hold=2, cue="Cournot hides a step here")
        b.step([cellt(full, head, r, 1).animate.set_color(FOCUS) for r in range(3)], t=0.6, hold=2,
               cue="Read the table down the price column")
        b.step(st.show("note", note("each firm wants the cartel to hold, and alone gains by breaking it")),
               t=0.7, hold=2, cue="And remember the cartel row")
        b.step(st.show("title", title("Same concept, different game, very different market",
                                      colour=KEEP)), t=0.8, hold=2, cue="Same concept, different game")
        b.run()


# ================================================================== Act V

class BeatMixedDef(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMixedDef")
        s = Stack(st, size=36, rows=4)
        s2 = Stack(st, size=32, rows=4, slot="right")
        b.step(st.show("title", title("Mixed strategies")), t=0.8, hold=1)
        b.step(st.show("note", note("two equilibria, and in both each knows what the other does")),
               t=0.7, hold=2, cue="They had two equilibria")
        b.step(s.add(r"\sigma_i\in\Sigma_i=\Delta(S_i)"), t=0.8, hold=2,
               cue="A mixed strategy for player i is a probability distribution")
        b.step(st.show("note", note("a pure strategy: probability one on a single action")),
               t=0.7, hold=2, cue="A pure strategy is just the special mix")
        b.step(st.show("note", note("why mix? to avoid being predictable")), t=0.7, hold=2,
               cue="Why would anyone randomise")
        b.step(s.add(r"u_i(\sigma)=\sum_{s\in S}\sigma_1(s_1)\cdots\sigma_n(s_n)\,u_i(s)"),
               t=0.8, hold=2, cue="In symbols")
        b.step(st.show("note", note("independent randomisation: the probabilities multiply")),
               t=0.7, hold=2, cue="Players randomise independently")
        b.step(st.show("left", bos(q=True)), t=0.8, hold=2,
               cue="Let Chris go to the opera with probability q")
        b.step(s2.add(r"u_A(O,q)=2q+0\,(1-q)=2q"), t=0.8, hold=2,
               cue="If Alex goes to the opera, she gets two")
        b.step(s2.add(r"u_A(F,q)=0\cdot q+1\,(1-q)=1-q"), t=0.8, hold=2,
               cue="If Alex goes to the football, she gets zero")
        b.step(st.show("note", note("two straight lines in q: their crossing decides what Alex does",
                                    FOCUS)), t=0.7, hold=2, cue="Two straight lines in q")
        b.step(st.show("note", note("q = 1/2: opera gives 1, football gives 1/2, so Alex goes to the opera")),
               t=0.7, hold=2, cue="Try one value")
        b.run()


class BeatAlexBR(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatAlexBR")
        s = Stack(st, size=34, rows=5, slot="right")
        ax, pnl = panel([0, 1, 1], [0, 2, 1], "q = Pr(Chris at the opera)", "Alex: expected payoff",
                        width=5.0, height=4.0, xt=[(1 / 3, "1/3"), (1, "1")],
                        yt=[(1, "1"), (2, "2")])
        b.step(st.show("title", title("Alex's best response")), t=0.8, hold=1)
        b.step(st.show("left", pnl), t=0.8, hold=1, cue="The probability q runs along the horizontal axis")
        b.step(st.add_to("left", VGroup(seg(ax, (0, 0), (1, 2), ROW),
                                        small("opera: 2q", 22, ROW).next_to(ax.c2p(1, 2), LEFT, buff=0.15))),
               t=0.8, hold=2, cue="The opera line, two q")
        b.step(st.add_to("left", VGroup(seg(ax, (0, 1), (1, 0), ROW, dashed=True),
                                        small("football: 1 - q", 22, ROW).next_to(ax.c2p(0, 1), UR, buff=0.12))),
               t=0.8, hold=2, cue="The football line, one minus q")
        b.step(s.add(r"2q=1-q"), t=0.8, hold=1, cue="Set two q equal to one minus q")
        b.step(s.add(r"3q=1"), t=0.8, hold=1, cue="Three q equals one")
        b.step(s.add(r"q=\tfrac13,\qquad u_A=\tfrac23"), t=0.8, hold=2, cue="So q equals one third")
        b.step(st.add_to("left", dot(ax, 1 / 3, 2 / 3, FOCUS)), t=0.6, hold=2, cue="The lines meet")
        b.step(st.show("note", note("q < 1/3: football;  q > 1/3: opera;  q = 1/3: any mix")),
               t=0.7, hold=3, cue="Read the best response off the picture")
        ax2, sq = bos_square()
        b.step(st.show("left", sq), t=0.8, hold=2, cue="in a new square")
        b.step(st.add_to("left", seg(ax2, (0, 0), (1 / 3, 0), ROW, width=7)), t=0.6, hold=2,
               cue="For q below one third, p equals zero")
        b.step(st.add_to("left", seg(ax2, (1 / 3, 0), (1 / 3, 1), ROW, width=7)), t=0.6, hold=2,
               cue="That is a vertical segment")
        b.step(st.add_to("left", seg(ax2, (1 / 3, 1), (1, 1), ROW, width=7)), t=0.6, hold=2,
               cue="For q above one third, p equals one")
        b.step(st.show("note", note("a correspondence: at q = 1/3 it is the whole interval [0, 1]")),
               t=0.7, hold=2, cue="This is a correspondence again")
        b.step(st.show("note", note("the step sits at a probability chosen by Chris", FOCUS)),
               t=0.7, hold=2, cue="sits at a probability chosen by Chris")
        b.run()


class BeatIndifference(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatIndifference")
        s = Stack(st, size=36, rows=5)
        s2 = Stack(st, size=34, rows=6)
        b.step(st.show("title", title("The principle of indifference")), t=0.8, hold=1)
        b.step(s.add(r"\operatorname{supp}\sigma_i=\{s_i:\ \sigma_i(s_i)>0\}"), t=0.8, hold=2,
               cue="The support of sigma i")
        b.step(s.add(r"\sigma^*\ \text{is a NE}\iff \text{for every } i:"), t=0.8, hold=1,
               cue="if and only if, for every player")
        b.step(s.add(r"(1)\ \ u_i(s_i,\sigma_{-i}^*)=u_i(\sigma^*)\quad\forall\, s_i\in\operatorname{supp}\sigma_i^*"),
               t=0.8, hold=2, cue="Condition one")
        b.step(s.add(r"(2)\ \ u_i(s_i,\sigma_{-i}^*)\le u_i(\sigma^*)\quad\forall\, s_i\notin\operatorname{supp}\sigma_i^*"),
               t=0.8, hold=2, cue="Condition two")
        b.step(st.show("title", title("Proof: (1) and (2) imply Nash")), t=0.8, hold=1,
               cue="The proof runs in both directions")
        b.step(s2.add(r"u_i(\sigma_i',\sigma_{-i}^*)=\sum_{s_i}\sigma_i'(s_i)\,u_i(s_i,\sigma_{-i}^*)"),
               t=0.8, hold=2, cue="Take any mix sigma i prime")
        b.step(s2.add(r"\le\sum_{s_i}\sigma_i'(s_i)\,u_i(\sigma^*)=u_i(\sigma^*)"), t=0.8, hold=2,
               cue="each of those pure payoffs is at most")
        b.step(st.show("title", title("Nash implies (1): move probability to the better strategy")),
               t=0.8, hold=1, cue="Now Nash implies indifference")
        b.step(s2.add(r"u_i(s_i',\sigma_{-i}^*)>u_i(s_i'',\sigma_{-i}^*),\quad s_i',s_i''\in\operatorname{supp}\sigma_i^*"),
               t=0.8, hold=1, cue="Then two strategies in the support earn different payoffs")
        b.step(s2.add(r"\hat\sigma_i(s_i')=\sigma_i^*(s_i')+\sigma_i^*(s_i''),\qquad \hat\sigma_i(s_i'')=0"),
               t=0.8, hold=1, cue="Take the probability on the worse one")
        b.step(s2.add(r"u_i(\hat\sigma_i,\sigma_{-i}^*)>u_i(\sigma_i^*,\sigma_{-i}^*):\ \text{contradiction}",
                      colour=BROKEN), t=0.8, hold=2, cue="That new mix earns strictly more")
        b.step(st.show("note", note("(2): a better action outside the mix would attract the whole mix")),
               t=0.7, hold=2, cue="Condition two matters too")
        b.step(st.show("title", title("My mix makes YOU indifferent, not me", colour=FOCUS)),
               t=0.8, hold=2, cue="So my probabilities are chosen to make you indifferent")
        b.step(st.show("note", note("check: at q = 1/3, Alex's opera and football both pay 2/3")),
               t=0.7, hold=2, cue="Check it on the Battle of the Sexes")
        b.run()


class BeatAllEquilibria(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatAllEquilibria")
        s = Stack(st, size=34, rows=5, slot="right")
        ax, sq = bos_square()
        sq.add(alex_br(ax))
        b.step(st.show("title", title("Chris's best response, and every equilibrium")), t=0.8, hold=1)
        b.step(st.show("left", sq), t=0.8, hold=1)
        b.step(s.add(r"u_C(O,p)=1\cdot p+0=p"), t=0.8, hold=2,
               cue="If Chris goes to the opera, he gets one")
        b.step(s.add(r"u_C(F,p)=0+2(1-p)=2-2p"), t=0.8, hold=2,
               cue="If Chris goes to the football, he gets zero")
        b.step(s.add(r"p=2-2p"), t=0.8, hold=1, cue="Chris is indifferent when p equals two minus two p")
        b.step(s.add(r"3p=2\ \Rightarrow\ p=\tfrac23"), t=0.8, hold=2, cue="Three p equals two")
        b.step(st.add_to("left", seg(ax, (0, 0), (0, 2 / 3), COL, width=5)), t=0.6, hold=1,
               cue="For p below two thirds, Chris goes to the football")
        b.step(st.add_to("left", seg(ax, (0, 2 / 3), (1, 2 / 3), COL, width=5)), t=0.6, hold=1,
               cue="At p equal to two thirds, any q")
        b.step(st.add_to("left", seg(ax, (1, 2 / 3), (1, 1), COL, width=5)), t=0.6, hold=2,
               cue="Above two thirds, q equals one")
        b.step(st.add_to("left", dot(ax, 0, 0)), t=0.6, hold=1, cue="The bottom left corner")
        b.step(st.add_to("left", dot(ax, 1, 1)), t=0.6, hold=2, cue="The top right corner")
        b.step(st.add_to("left", dot(ax, 1 / 3, 2 / 3, r=0.12)), t=0.6, hold=2,
               cue="And one more, in the middle")
        b.step(st.show("note", note("Alex's 2/3 comes from Chris's payoffs; Chris's 1/3 from Alex's", FOCUS)),
               t=0.7, hold=2, cue="Notice the pattern")
        b.step(st.show("note", note("each expects 2/3: less than in either pure equilibrium")),
               t=0.7, hold=2, cue="Each player expects two thirds")
        b.step(st.show("right", grid(["outcome", "probability"],
                                     [("both at the opera", "2/9"), ("both at the football", "2/9"),
                                      ("apart", "4/9 + 1/9 = 5/9")], [2.9, 2.6], size=22,
                                     colours={(2, 1): BROKEN})), t=0.8, hold=2, cue="Check that number")
        b.step(st.show("note", note("stable, but it wastes more than half the evenings")),
               t=0.7, hold=2, cue="So randomising here is not a clever plan")
        b.step(st.show("note", note("Tadelis exercise 6.1 (p. 123) asks for this analysis")),
               t=0.7, hold=2, cue="Tadelis exercise six point one")
        b.run()


class BeatExistence(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatExistence")
        head, w = ["reading", "the mix is"], [2.6, 7.0]
        rows = [("beliefs", "what i believes the others will do"),
                ("frequencies", "how often each action is played"),
                ("populations", "the share of a population using each action")]
        b.step(st.show("title", title("What does it mean to mix?")), t=0.8, hold=1)
        b.step(st.show("main", tbl(head, rows, w, n=1, size=24, row_height=0.8)), t=0.8, hold=1,
               cue="Beliefs. Sigma minus i describes")
        b.step(st.show("main", tbl(head, rows, w, n=2, size=24, row_height=0.8)), t=0.6, hold=1,
               cue="Frequencies. In repeated interactions")
        b.step(st.show("main", tbl(head, rows, w, size=24, row_height=0.8)), t=0.6, hold=1,
               cue="Populations. The mix is the share")
        b.step(st.show("title", title("Does every game have an equilibrium?", colour=FOCUS)),
               t=0.8, hold=1, cue="Does every game have an equilibrium")
        b.step(st.show("main", small("Nash (1950): every finite normal-form game\n"
                                     "has a Nash equilibrium in mixed strategies", 32, KEEP)),
               t=0.8, hold=2, cue="Nash proved in nineteen fifty")
        b.step(st.show("note", note("a pure profile is a degenerate mix: the equilibrium may be pure")),
               t=0.7, hold=1, cue="Since a pure profile is just a degenerate")
        b.step(st.show("note", note("sufficient, not necessary: Cournot is infinite and has a pure NE")),
               t=0.7, hold=1, cue="The theorem is sufficient, not necessary")
        b.step(st.show("note", note("with probabilities, best responses have no gaps")), t=0.7, hold=1,
               cue="Why does mixing help")
        b.step(st.show("note", note("two staircases in a square cannot slip past each other")),
               t=0.7, hold=1, cue="cannot slip past each other")
        b.step(st.show("note", note("pure strategies alone can miss: the bank is next")), t=0.7, hold=1,
               cue="Pure strategies alone can miss")
        b.step(st.show("title", title("A crossing always exists, possibly a mixed one", colour=KEEP)),
               t=0.8, hold=2, cue="answer is yes")
        b.run()


# ================================================================== Act VI

class BeatWorkShirk(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWorkShirk")
        cells = [("8, 9", "8, 10"), ("0, -1", "10, -10")]
        g = game("employee \\ manager", ["M", "N"], ["W", "S"], cells, w=(3.4, 1.9, 1.9))
        params = grid(["parameter", "value"],
                      [("wage w", "10"), ("cost of effort g", "2"),
                       ("value of output v", "20"), ("cost of monitoring h", "1")], [3.4, 1.4], size=22)
        b.step(st.show("title", title("Work or shirk? Monitoring remote work")), t=0.8, hold=1)
        b.step(st.show("note", note("work or shirk; monitor or not; a caught shirker loses the wage")),
               t=0.7, hold=2, cue="A remote employee chooses to work or to shirk")
        b.step(st.show("right", params), t=0.8, hold=3, cue="The parameters are the ones from class")
        b.step(st.show("note", note("the firm values the work at 20 and pays 10; a check costs 1")),
               t=0.7, hold=2, cue="The story behind these numbers is simple")
        b.step(st.show("left", game("employee \\ manager", ["M", "N"], ["W", "S"],
                                    [cells[0], ("", "")], w=(3.4, 1.9, 1.9))), t=0.8, hold=3,
               cue="Fill in the matrix")
        b.step(st.show("left", g), t=0.8, hold=3, cue="If the employee shirks and is caught")
        b.step(st.show("title", title("A pure Nash equilibrium? Follow the best responses",
                                      colour=FOCUS)), t=0.8, hold=1,
               cue="Is there a Nash equilibrium in pure strategies")
        def arrow(a, z, c):
            """Edge to edge between two payoff cells, so the arrow never covers a number."""
            m0, m1 = pay(g, *a), pay(g, *z)
            if a[0] == z[0]:
                ends = (m0.get_right(), m1.get_left()) if a[1] < z[1] else (m0.get_left(), m1.get_right())
            else:
                ends = (m0.get_bottom(), m1.get_top()) if a[0] < z[0] else (m0.get_top(), m1.get_bottom())
            return Arrow(*ends, buff=0.08, color=c, stroke_width=5, max_tip_length_to_length_ratio=0.35)
        b.step(st.add_to("left", arrow((0, 0), (0, 1), COL)), t=0.6, hold=1,
               cue="If the employee works, the manager prefers not to monitor")
        b.step(st.add_to("left", arrow((0, 1), (1, 1), ROW)), t=0.6, hold=1,
               cue="If the manager does not monitor, the employee prefers to shirk")
        b.step(st.add_to("left", arrow((1, 1), (1, 0), COL)), t=0.6, hold=1,
               cue="If the employee shirks, the manager prefers to monitor")
        b.step(st.add_to("left", arrow((1, 0), (0, 0), ROW)), t=0.6, hold=2,
               cue="if the manager monitors, the employee prefers to work")
        b.step(st.show("note", note("column N: work pays 8, shirk pays 10, so she shirks")),
               t=0.7, hold=2, cue="Check one arrow")
        b.step(st.show("note", note("the arrows circle: no pure Nash equilibrium", BROKEN)),
               t=0.7, hold=2, cue="The arrows chase each other in a circle")
        b.step(st.show("note", note("whatever one is sure to do, the other exploits")),
               t=0.7, hold=1, cue="Notice what the circle means")
        b.step(st.show("note", note("a predictable manager invites shirking; a predictable worker, no checks")),
               t=0.7, hold=2, cue="A predictable manager invites shirking")
        b.step(st.show("note", note("Tadelis 6.4 (pp. 123-124): the same game, another calibration")),
               t=0.7, hold=2, cue="The book has the same game")
        b.run()


class BeatMonitorSolve(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMonitorSolve")
        e = Stack(st, size=32, rows=5, slot="left")
        m = Stack(st, size=32, rows=5, slot="right")
        b.step(st.show("title", title("Solve by indifference")), t=0.8, hold=1)
        b.step(st.show("note", note("each probability makes the OTHER player indifferent", FOCUS)),
               t=0.7, hold=1, cue="is chosen to make the other indifferent")
        b.step(st.show("note", note("employee side; m = Pr(manager monitors)", ROW)), t=0.7, hold=1,
               cue="Let m be the probability")
        b.step(e.add(r"\text{work: } w-g"), t=0.8, hold=1, cue="Working pays w minus g for sure")
        b.step(e.add(r"\text{shirk: } (1-m)\,w"), t=0.8, hold=2, cue="Shirking pays zero when monitored")
        b.step(e.add(r"w-g=(1-m)\,w"), t=0.8, hold=1, cue="The employee is indifferent when")
        b.step(e.add(r"m^*=g/w=2/10=0.2", colour=KEEP), t=0.8, hold=2, cue="m star equals g over w")
        b.step(st.show("note", note("manager side; s = Pr(employee shirks)", COL)), t=0.7, hold=1,
               cue="Let s be the probability")
        b.step(m.add(r"M:\ (1-s)(v-w)-h"), t=0.8, hold=2, cue="Monitoring pays one minus s")
        b.step(m.add(r"N:\ (1-s)(v-w)-s\,w"), t=0.8, hold=2, cue="Not monitoring pays one minus s")
        b.step(m.add(r"h=s\,w"), t=0.8, hold=1, cue="The first terms cancel")
        b.step(m.add(r"s^*=h/w=1/10=0.1", colour=KEEP), t=0.8, hold=2, cue="So s star equals h over w")
        b.step(st.show("note", note("check: 0.8 x 10 = 8 = work; the manager earns 8 either way")),
               t=0.7, hold=2, cue="Check it. With monitoring at zero point two")
        b.step(st.show("title", title("m* = g/w: the employee's cost.  s* = h/w: the manager's cost")),
               t=0.8, hold=2, cue="Now read the two formulas again")
        b.step(st.show("note", note("each probability is pinned by the other player's payoffs", KEEP)),
               t=0.7, hold=2, cue="Each probability is pinned down")
        b.step(st.show("note", note("valid probabilities need g < w and h < w")), t=0.7, hold=2,
               cue="One more check, on the assumptions")
        b.step(st.show("note", note("a manager known never to monitor faces a workforce that always shirks")),
               t=0.7, hold=2, cue="Why would a manager ever monitor")
        b.run()


class BeatPolicy(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPolicy")
        s = Stack(st, size=32, rows=4, slot="right")
        b.step(st.show("title", title("Cheaper software: h falls from 1 to 1/2")), t=0.8, hold=1)
        b.step(s.add(r"s^*=h/w:\ \ 0.1\ \to\ 0.05"), t=0.8, hold=2, cue="Shirking is h over w")
        b.step(s.add(r"m^*=g/w:\ \ 0.2\ \to\ 0.2"), t=0.8, hold=2, cue="Monitoring is g over w")
        b.step(st.show("note", note("cheaper monitoring is absorbed by the employee, not the manager")),
               t=0.7, hold=2, cue="Here is the intuition")
        b.step(st.show("note", note("the manager must stay indifferent, so shirking falls")),
               t=0.7, hold=2, cue="the manager must stay indifferent")
        b.step(st.show("note", note("the firm: 8 to 9;  the employee: 8 to 8")), t=0.7, hold=2,
               cue="And the firm does gain")
        b.step(st.show("note", note("the whole gain from cheaper software goes to the firm")),
               t=0.7, hold=2, cue="The whole gain from cheaper software")
        ax, sq = monitor_square()
        b.step(st.show("left", sq), t=0.8, hold=1, cue="Draw it in the square")
        b.step(st.add_to("left", employee_br(ax)), t=0.8, hold=1,
               cue="steps across at monitoring zero point two")
        mgr = manager_br(ax, 0.1)
        b.step(st.add_to("left", mgr), t=0.8, hold=1, cue="steps up at shirking zero point one")
        nd = dot(ax, 0.1, 0.2)
        b.step(st.add_to("left", nd), t=0.6, hold=2, cue="They cross once")
        b.step([Transform(mgr, manager_br(ax, 0.05))], t=1.0, hold=1, cue="When h falls")
        b.step([nd.animate.move_to(ax.c2p(0.05, 0.2))], t=0.8, hold=2,
               cue="The crossing slides left with it")
        b.step(s.add(r"w=20:\ \ s^*=0.05,\ \ m^*=0.1"), t=0.8, hold=2, cue="Now a raise")
        b.step(st.show("note", note("h above w: never monitor, always shirk; no mixed equilibrium")),
               t=0.7, hold=2, cue="And what if monitoring cost more than the wage")
        b.step(st.show("title", title("Which policy? Question the assumptions", colour=FOCUS)),
               t=0.8, hold=1, cue="Which policy would you recommend")
        b.step(st.show("note", note("one shot; simultaneous; caught = one wage; one worker, not a thousand")),
               t=0.7, hold=3, cue="The game is played once")
        b.step(st.show("note", note("a model says which number moves which behaviour, and why")),
               t=0.7, hold=2, cue="That is the job of a model")
        b.run()


class BeatClose(Scene):
    def construct(self):
        st, b = Stage(self), Beat(self, "BeatClose")
        head, w = ["act", "answer"], [3.4, 6.8]
        rows = [("I  rationality", "predicts only if dominance solvable"),
                ("II  Nash", "correct beliefs; need not be efficient"),
                ("III  Cournot", "30 each: between monopoly and competition"),
                ("IV  Bertrand", "price = marginal cost"),
                ("V  mixing", "an equilibrium always exists"),
                ("VI  the bank", "cheaper monitoring cuts shirking")]
        b.step(st.show("title", title("What we built today")), t=0.8, hold=1)
        b.step(st.show("main", tbl(head, rows, w, n=2, size=24, row_height=0.62)), t=0.8, hold=2,
               cue="Six acts, six answers")
        b.step(st.show("main", tbl(head, rows, w, n=4, size=24, row_height=0.62)), t=0.6, hold=1,
               cue="With quantities")
        b.step(st.show("main", tbl(head, rows, w, size=24, row_height=0.62)), t=0.6, hold=2,
               cue="With mixing")
        b.step(st.show("note", note("best response: best action given a belief; NE: best responses to correct beliefs")),
               t=0.7, hold=2, cue="A best response is the best action given a belief")
        b.step(st.show("note", note("Cournot 30;  Bertrand c;  BoS two pure + one mixed;  bank 0.2 and 0.1")),
               t=0.7, hold=2, cue="In Cournot, the crossing was thirty each")
        ax, sq = monitor_square()
        b.step(st.show("main", sq), t=0.8, hold=1, cue="Here is the picture to keep")
        mgr, nd = manager_br(ax, 0.1), dot(ax, 0.1, 0.2, r=0.11)
        b.step(st.add_to("main", employee_br(ax)), t=0.8, hold=1, cue="step across at zero point two")
        b.step(st.add_to("main", mgr), t=0.8, hold=1, cue="step up at zero point one")
        b.step(st.add_to("main", nd), t=0.6, hold=1, cue="One green crossing")
        b.step([Transform(mgr, manager_br(ax, 0.05))], t=1.0, hold=1, cue="when monitoring gets cheaper")
        b.step([nd.animate.move_to(ax.c2p(0.05, 0.2))], t=0.8, hold=2, cue="the crossing slides with it")
        b.step(st.show("note", note("equilibrium is where best responses cross; each mix is set by the other's payoffs",
                                    KEEP)), t=0.7, hold=4, cue="Equilibrium is where best responses cross")
        b.step(st.show("title", title("Today: simultaneous moves. Next: moves in turns")), t=0.8, hold=2,
               cue="Everything today was simultaneous")
        b.step(st.show("note", note("read: Tadelis 4.3 and ch. 5-6 (pp. 69-126); Gibbons 1.1-1.3")),
               t=0.7, hold=2, cue="Before next class")
        b.step(st.show("note", note("try: Tadelis 5.2, 5.3 (p. 95), 6.1, 6.4 (pp. 123-124); Gibbons 1.3, 1.5, 1.7")),
               t=0.7, hold=3, cue="Try Tadelis exercises")
        b.step(st.show("title", title("Next: dynamic games. Which threats are credible?", colour=FOCUS)),
               t=0.8, hold=2, cue="Next time: dynamic games")
        b.run()
