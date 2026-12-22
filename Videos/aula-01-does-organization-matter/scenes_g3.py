"""Lecture 1, group 3: two complements solved, the evidence, the cube, the valley, NUMMI, the close.

Walk:    layoutcheck . --file scenes_g3.py --scene BeatTwoChoices
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g3.py BeatTwoChoices
"""
from scenes_common import *

# ---- scenes ----


def g3_xline(ax, t=1.0, b=1.0, colour=OBJ):
    """Best x for each y in the two-choice model with c = 2: the line x = (t + b y) / 2."""
    return Line(ax.c2p(t / 2, 0), ax.c2p((t + 2.5 * b) / 2, 2.5), color=colour, stroke_width=5)


def g3_yline(ax, b=1.0, colour=OBJ):
    """Best y for each x, with c = 2 and s = 1: y = (1 + b x) / 2, cut where it leaves the chart."""
    x = min(3.0, 4.0 / b)
    return Line(ax.c2p(0, 0.5), ax.c2p(x, (1 + b * x) / 2), color=colour, stroke_width=5)


class BeatTwoChoices(Scene):
    """Two complementary choices solved line by line beside their two conditions. Three pictures, 128 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoChoices")

        # ---- 1. the two choices, what rewards each, what links them, what each costs
        profit = MathTex(r"\pi", "=", r"t\,x", "+", r"s\,y", "+", r"b\,x\,y", "-",
                         r"\tfrac{c}{2}\,x^2", "-", r"\tfrac{c}{2}\,y^2", font_size=58)
        world = actor("world", "the environment", 1.6, MUTED)
        flex = actor("arrows-shuffle", "x: flexibility", 2.4, OBJ)
        skill = actor("school", "y: worker skill", 2.4, OBJ)
        own = actor("coins", "its own return", 1.6, MUTED)
        row = VGroup(VGroup(world, flex).arrange(RIGHT, buff=1.3),
                     VGroup(skill, own).arrange(RIGHT, buff=1.3)).arrange(RIGHT, buff=2.8)
        reward, direct = flow(world, flex, colour=FOCUS), flow(own, skill, colour=FOCUS)
        t_tag = eq("t", 48, FOCUS).next_to(reward, UP, buff=0.12)
        s_tag = eq("s", 48, FOCUS).next_to(direct, UP, buff=0.12)
        link = DoubleArrow(flex.pic.get_right(), skill.pic.get_left(), buff=0.2, color=KEEP,
                           stroke_width=5, tip_length=0.25)
        b_tag = eq("b", 52, KEEP).next_to(link, UP, buff=0.12)
        cross_xy = MathTex(r"\frac{\partial^2 \pi}{\partial x\,\partial y}", "=", "b", font_size=40) \
            .next_to(link, DOWN, buff=0.25)

        def cost(var, under):
            curve = ParametricFunction(lambda u: np.array([1.9 * u, 0.85 * u * u, 0]),
                                       t_range=[0, 1], color=BROKEN, stroke_width=5)
            base = Line(curve.get_start(), curve.get_start() + RIGHT * 1.9, color=MUTED,
                        stroke_width=3)
            tag = MathTex(r"\tfrac{c}{2}\," + var + "^2", font_size=40, color=BROKEN) \
                .next_to(curve.get_end(), RIGHT, buff=0.15)
            sketch = VGroup(base, curve, tag).next_to(under, DOWN, buff=0.3)
            sketch.curve = curve
            return sketch

        costs = [cost("x", flex), cost("y", skill)]
        drawing = VGroup(row, reward, direct, t_tag, s_tag, link, b_tag, cross_xy, *costs)
        first = st.place("full", VGroup(profit, drawing).arrange(DOWN, buff=0.45))
        climbers = [Dot(c.curve.get_start(), color=FOCUS, radius=0.1) for c in costs]

        b.step(first + [Create(flex.pic), FadeIn(flex.cap), Create(skill.pic), FadeIn(skill.cap),
                        Create(world.pic), Create(own.pic)], t=1.2)
        b.step([GrowFromCenter(link), Indicate(flex.pic, color=FOCUS),
                Indicate(skill.pic, color=FOCUS)], t=0.9, cue="move together")
        b.step([Write(profit[:3])], t=0.8, cue="Profit is t x")
        b.step([Write(profit[3:5])], t=0.6, cue="plus s y")
        b.step([Write(profit[5:7])], t=0.6, cue="plus b x y")
        b.step([Write(profit[7:9])], t=0.8, cue="minus c over two x squared")
        b.step([Write(profit[9:])], t=0.8, cue="minus c over two y squared")
        b.step([FadeToColor(flex, FOCUS)], t=0.6, cue="x is, say, flexibility")
        b.step([FadeToColor(world, WHITE), FadeIn(world.cap), GrowArrow(reward.arrow),
                FadeIn(t_tag), Indicate(profit[2], color=FOCUS)], t=0.9,
               cue="t is how much the environment")
        b.step([FadeToColor(flex, OBJ), FadeToColor(skill, FOCUS)], t=0.6, cue="y is worker skill")
        b.step([FadeToColor(own, WHITE), FadeIn(own.cap), GrowArrow(direct.arrow), FadeIn(s_tag),
                Indicate(profit[4], color=FOCUS)], t=0.9, cue="s is its own direct return")
        b.step([FadeToColor(skill, OBJ), FadeIn(b_tag, scale=1.5), Indicate(profit[6], color=KEEP)],
               t=0.9, cue="b, positive")
        b.step([Write(cross_xy)], t=1.2, cue="the cross partial")
        b.step([Indicate(cross_xy[2], color=KEEP), Indicate(b_tag, color=KEEP)], t=0.8,
               cue="is exactly b")
        b.step([FadeToColor(profit[7:], BROKEN)], t=0.6, cue="And the squared terms")
        b.step([Create(costs[0][:2]), Create(costs[1][:2]), FadeIn(costs[0][2]), FadeIn(costs[1][2])],
               t=1.0, cue="each choice gets more expensive")
        b.step([MoveAlongPath(climbers[0], costs[0].curve), MoveAlongPath(climbers[1], costs[1].curve)],
               t=1.4, cue="the more you do of it")

        # ---- 2. the two conditions as two lines, and the algebra that finds where they cross
        ax, plot = axes_panel([0, 3, 1], [0, 2.5, 0.5], "x: flexibility", "y: worker skill",
                              width=5.2, height=4.7)
        xl, yl = g3_xline(ax, colour=MUTED), g3_yline(ax, colour=MUTED)
        xlab = text("condition for x", LABEL, OBJ).next_to(xl.get_end(), RIGHT, buff=0.15)
        ylab = text("condition for y", LABEL, OBJ).next_to(yl.get_end(), UP, buff=0.15) \
            .align_to(yl.get_end(), RIGHT)
        dot = Dot(yl.get_start(), color=FOCUS, radius=0.11)
        drop_x = DashedLine(ax.c2p(1, 1), ax.c2p(1, 0), color=KEEP)
        drop_y = DashedLine(ax.c2p(1, 1), ax.c2p(0, 1), color=KEEP)
        xstar = eq("x^*", 44, KEEP).next_to(ax.c2p(1, 0), UR, buff=0.1)
        ystar = eq("y^*", 44, KEEP).next_to(ax.c2p(0, 1), UR, buff=0.1)
        none = text("no optimum", BODY, BROKEN).next_to(ax.c2p(3, 0), UL, buff=0.25)
        chart = VGroup(plot, xl, yl, xlab, ylab, dot, drop_x, drop_y, xstar, ystar, none)

        size = 46
        for_x = [MathTex("t", "+", "b", "y", "-", r"c\,x", "=", "0", font_size=size),
                 MathTex("t", "+", "b", r"\frac{s + b\,x}{c}", "-", r"c\,x", "=", "0", font_size=size),
                 MathTex(r"c\,t", "+", r"b\,s", "+", "b^2 x", "-", "c^2 x", "=", "0", font_size=size),
                 MathTex("x", "(c^2 - b^2)", "=", r"c\,t", "+", r"b\,s", font_size=size),
                 MathTex("x^*", "=", r"\frac{c\,t + b\,s}{c^2 - b^2}", font_size=size, color=KEEP)]
        for_y = [MathTex("s", "+", r"b\,x", "-", "c", "y", "=", "0", font_size=size),
                 MathTex("y", "=", r"\frac{s + b\,x}{c}", font_size=size),
                 MathTex("y^*", "=", r"\frac{s + b\,x^*}{c}", font_size=size),
                 MathTex("y^*", "=", r"\frac{c^2 s - b^2 s + b\,c\,t + b^2 s}{c\,(c^2 - b^2)}",
                         font_size=size),
                 MathTex("y^*", "=", r"\frac{c\,(c\,s + b\,t)}{c\,(c^2 - b^2)}", font_size=size),
                 MathTex("y^*", "=", r"\frac{c\,s + b\,t}{c^2 - b^2}", font_size=size, color=KEEP)]
        # the last picture of the column: both results above, the second-order condition below
        got_x, got_y = for_x[-1].copy().scale(0.8), for_y[-1].copy().scale(0.8)
        hessian = Matrix([["-c", "b"], ["b", "-c"]], left_bracket="(", right_bracket=")",
                         h_buff=1.1, v_buff=0.7, element_to_mobject_config={"font_size": size})
        second_order = VGroup(MathTex("H", "=", font_size=size), hessian).arrange(RIGHT, buff=0.2)
        det = MathTex(r"\det H", "=", "c^2 - b^2", "> 0", font_size=size)
        must = MathTex("c", ">", "b", font_size=64, color=KEEP)
        column = VGroup(got_x, got_y, second_order, det, must).arrange(DOWN, buff=0.36)
        for line in for_x:
            line.move_to(column.get_center() + UP * 1.0)
        for line in for_y:
            line.move_to(column.get_center() + DOWN * 0.9)
        second = st.place("full", VGroup(chart, VGroup(column, *for_x, *for_y)).arrange(RIGHT, buff=0.6))

        def morph(lines, k):                    # line k rearranges itself into line k + 1
            return Later(lambda: [TransformMatchingTex(lines[k], lines[k + 1])])

        b.step(second + st.show("title", title("Two conditions, one for each choice"))
               + [Create(ax), FadeIn(plot[1:]), Create(xl), Create(yl), Write(for_x[0])], t=1.3,
               cue="First-order condition for x")
        b.step([FadeToColor(xl, OBJ), FadeIn(xlab)], t=0.8, cue="t plus b y minus c x")
        b.step([Write(for_y[0])], t=1.0, cue="First-order condition for y")
        b.step([FadeToColor(yl, OBJ), FadeIn(ylab)], t=0.8, cue="s plus b x minus c y")
        b.step([morph(for_y, 0)], t=1.4, cue="Solve the second for y")
        b.step([Later(lambda: [MoveAlongPath(dot, Line(yl.get_start(), ax.c2p(1, 1)))])], t=2.0,
               cue="y equals s plus b x")
        b.step([morph(for_x, 0)], t=1.5, cue="Substitute that into the first")
        b.step([Flash(dot, color=FOCUS, flash_radius=0.45)], t=0.8, cue="b times s plus b x over c")
        b.step([morph(for_x, 1)], t=1.4, cue="Multiply through by c")
        b.step([Create(drop_x)], t=0.9, cue="b squared x minus c squared x")
        b.step([morph(for_x, 2)], t=1.3, cue="Collect the x terms")
        b.step([Indicate(for_x[3][1], color=FOCUS)], t=0.9, cue="c squared minus b squared equals")
        b.step([morph(for_x, 3)], t=1.4, cue="Divide: x star equals")
        b.step([FadeIn(xstar, scale=1.5), Flash(ax.c2p(1, 0), color=KEEP)], t=0.8,
               cue="over c squared minus b squared")

        # ---- 2, continued. back for y: substitute, cancel, read it off the other axis
        b.step([FadeToColor(for_y[1], FOCUS)], t=0.6, cue="Now go back for y")
        b.step([morph(for_y, 1)], t=1.3, cue="Put x star into")
        b.step([morph(for_y, 2)], t=1.5, cue="bring everything over the common denominator")
        b.step([FadeToColor(VGroup(*for_y[3][2][3:7], *for_y[3][2][11:15]), BROKEN)], t=0.6,
               cue="The b squared s terms cancel")
        b.step([morph(for_y, 3)], t=1.3, cue="a c comes out of the numerator")
        b.step([morph(for_y, 4)], t=1.3, cue="and y star equals c s plus b t")
        b.step([Create(drop_y), FadeIn(ystar, scale=1.5)], t=0.9,
               cue="over c squared minus b squared")

        # ---- 3. the second-order condition, and what the lines do when it fails
        def cross(d):                           # the dot sits wherever the two lines meet
            try:
                p = line_intersection(xl.get_start_and_end(), yl.get_start_and_end())
                x, y = ax.p2c(p)
            except ValueError:                  # parallel lines: they never meet
                p, x, y = d.get_center(), 9, 9
            d.move_to(p).set_opacity(float(x <= 3 and y <= 2.5))

        def turn(bb, tone=OBJ):                 # both lines when the complementarity is bb
            return [Transform(xl, g3_xline(ax, 1, bb, tone)), Transform(yl, g3_yline(ax, bb, tone))]

        def loosen():                           # from here on the dot follows the crossing
            dot.add_updater(cross)
            return turn(1.5)

        b.step(st.show("title", title("One condition remains"))
               + [Transform(for_x[-1], got_x), Transform(for_y[-1], got_y)], t=1.0,
               cue="One condition remains")
        b.step([Write(second_order)], t=1.3, cue="the matrix of second derivatives")
        entries = hessian.get_entries()
        b.step([Indicate(VGroup(entries[0], entries[3]), color=FOCUS)], t=0.9,
               cue="Its diagonal is minus c")
        b.step([Write(det[:3])], t=1.0, cue="Its determinant is")
        b.step([Write(det[3])], t=0.6, cue="which must be positive")
        b.step([Write(must)], t=0.8, cue="So c must be greater than b")
        b.step([FadeOut(VGroup(drop_x, drop_y, xstar, ystar, xlab, ylab)), Later(loosen)], t=1.6,
               cue="the complementarity cannot be stronger")
        b.step([Later(lambda: turn(2.0, BROKEN))], t=2.0, cue="If it were")
        b.step([FadeIn(none, shift=UP * 0.2), FadeToColor(must, BROKEN)], t=0.7,
               cue="there would be no optimum")
        b.step([FadeOut(none), FadeToColor(must, KEEP), Later(lambda: turn(1.0))], t=1.1,
               cue="That is also what keeps")
        b.step([Indicate(for_x[-1][2][6:], color=FOCUS), Indicate(for_y[-1][2][6:], color=FOCUS),
                Indicate(det[2], color=FOCUS)], t=1.0, cue="the denominator of both formulas")
        b.run()


# ---------------------------------------------------------------- shared pieces for the cube beats

G3_PAY = {(0, 0, 0): 10, (1, 0, 0): 6, (0, 1, 0): 8, (0, 0, 1): 9,
          (1, 1, 0): 8, (1, 0, 1): 10, (0, 1, 1): 9, (1, 1, 1): 16}
G3_SIDE = {(0, 0, 0): LEFT, (1, 0, 0): RIGHT, (0, 1, 0): LEFT, (1, 1, 0): RIGHT,
           (0, 0, 1): LEFT, (1, 0, 1): UL, (0, 1, 1): LEFT, (1, 1, 1): RIGHT}


def g3_cube(scale=1.0, size=BODY):
    """The lattice {0,1}^3 in oblique projection (J right, T into the page, S up).

    Returns a VGroup with .dot[v], .lab[v] (payoff, hidden), .edge[(u, v)] (both orders),
    .ford and .toyota (captions). Build the paths AFTER placing it, from .dot centres.
    """
    o = np.array([-1.7, -1.3, 0]) * scale
    ej, et, es = RIGHT * 2.4 * scale, np.array([1.1, 0.8, 0]) * scale, UP * 2.1 * scale
    pos = {v: o + v[0] * ej + v[1] * et + v[2] * es for v in G3_PAY}
    edge, lines = {}, []
    for u in G3_PAY:
        for v in G3_PAY:
            if u < v and sum(abs(p - q) for p, q in zip(u, v)) == 1:
                ln = Line(pos[u], pos[v], color=MUTED, stroke_width=3)
                edge[(u, v)] = edge[(v, u)] = ln
                lines.append(ln)
    dot = {v: Dot(pos[v], radius=0.1, color=OBJ) for v in G3_PAY}
    lab = {v: text(str(G3_PAY[v]), size, WHITE).next_to(dot[v], G3_SIDE[v], buff=0.16).set_opacity(0)
           for v in G3_PAY}
    ford = text("Ford", LABEL, MUTED).next_to(dot[(0, 0, 0)], DOWN, buff=0.25)
    toyota = text("Toyota", LABEL, MUTED).next_to(dot[(1, 1, 1)], UP, buff=0.25)
    axis = VGroup(text("J", LABEL, FOCUS).next_to(edge[((0, 0, 0), (1, 0, 0))], DOWN, buff=0.08),
                  text("T", LABEL, FOCUS).next_to(edge[((1, 0, 0), (1, 1, 0))], DR, buff=0.02),
                  text("S", LABEL, FOCUS).next_to(edge[((0, 0, 0), (0, 0, 1))], LEFT, buff=0.35))
    g = VGroup(*lines, *dot.values(), *lab.values(), ford, toyota, axis)
    g.dot, g.lab, g.edge, g.ford, g.toyota, g.axis = dot, lab, edge, ford, toyota, axis
    return g


def g3_path(c, order, colour=BROKEN, width=7):
    """The edge path from Ford's corner that adds the practices of `order` (0=J, 1=T, 2=S)."""
    v, pts = [0, 0, 0], [c.dot[(0, 0, 0)].get_center()]
    for i in order:
        v[i] = 1
        pts.append(c.dot[tuple(v)].get_center())
    return VMobject(color=colour, stroke_width=width).set_points_as_corners(pts)


def g3_jump(c, colour=KEEP):
    return Arrow(c.dot[(0, 0, 0)].get_center(), c.dot[(1, 1, 1)].get_center(), buff=0.14,
                 color=colour, stroke_width=7)


def g3_place(st, group, w=12.4, h=5.9):
    """Scale a picture to fill the frame (up or down), then hand it to the stage."""
    group.scale(min(w / group.width, h / group.height))
    st.g3_pic = group
    return st.place("full", group)


def g3_own(st, *mobs):
    """Make things built after placing (rings, arrows, paths) leave with their picture."""
    st.g3_pic.add(*mobs)


def g3_stair(ax, k):
    """The first k legs of the ping-pong from (1, 1) towards the new crossing, t = 1 -> 3."""
    pts, x, y = [(1, 1)], 1.0, 1.0
    for _ in range(k):
        x = (3 + y) / 2
        pts.append((x, y))
        y = (1 + x) / 2
        pts.append((x, y))
    return pts


class BeatMultiplier(Scene):
    """Raise t: the derivatives, the multiplier, and the ping-pong between two lines. 3 pictures, 129 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMultiplier")

        # ---- 1. the two lines, t rises, and the derivatives answer on the chart
        ax, plot = axes_panel([0, 3, 1], [0, 2.5, 0.5], "x: flexibility", "y: worker skill",
                              width=5.0, height=4.4)
        xl0, yl, xl3 = g3_xline(ax, 1, 1, MUTED), g3_yline(ax, 1, OBJ), g3_xline(ax, 3, 1, OBJ)
        up = text("t raised", LABEL, OBJ).next_to(xl3.get_end(), UP, buff=0.12).shift(LEFT * 0.5)
        dot = Dot(ax.c2p(1, 1), color=FOCUS, radius=0.11)
        dot2 = Dot(ax.c2p(7 / 3, 5 / 3), color=KEEP, radius=0.11)
        move_x = Arrow(ax.c2p(1, 0.12), ax.c2p(7 / 3, 0.12), buff=0, color=KEEP, stroke_width=6)
        move_y = Arrow(ax.c2p(0.12, 1), ax.c2p(0.12, 5 / 3), buff=0, color=KEEP, stroke_width=6)
        yflat = DashedLine(ax.c2p(0, 0.5), ax.c2p(3, 0.5), color=BROKEN, stroke_width=5)
        cum = [1, 2, 2.25, 2.3125, 7 / 3]                       # 1 + 1/4 + 1/16 + ... = 4/3 of x's move
        pieces = [Line(ax.c2p(p, 0.45), ax.c2p(q, 0.45), color=[FOCUS, KEEP][k % 2], stroke_width=10)
                  for k, (p, q) in enumerate(zip(cum, cum[1:]))]
        chart = VGroup(plot, xl0, yl, xl3, dot, dot2, move_x, move_y, up, yflat, *pieces)
        size = 40
        d1 = MathTex(r"\frac{\partial x^*}{\partial t}", "=", r"\frac{c}{c^2-b^2}", ">0", font_size=size)
        d2 = MathTex(r"\frac{\partial y^*}{\partial t}", "=", r"\frac{b}{c^2-b^2}", ">0", font_size=size)
        absent = text("t is not in the condition for y", LABEL, BROKEN)
        zero = MathTex(r"b=0:\ \ \tfrac{1}{c}\ \text{and}\ 0", font_size=size)
        r1 = MathTex(r"\frac{c/(c^2-b^2)}{1/c}", "=", r"\frac{c^2}{c^2-b^2}", font_size=size)
        r2 = MathTex("=", r"\frac{1}{1-(b/c)^2}", font_size=size, color=KEEP)
        r3 = MathTex("=", "1", "+", r"\left(\tfrac{b}{c}\right)^2", "+", r"\left(\tfrac{b}{c}\right)^4",
                     "+", r"\cdots", font_size=size)
        col = VGroup(d1, d2, absent, zero, r1, r2, r3).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        first = g3_place(st, VGroup(chart, col).arrange(RIGHT, buff=0.7))

        b.step(first + [Create(ax), FadeIn(plot[1:]), Create(xl0), Create(yl), FadeIn(dot)], t=1.4)
        b.step([Create(xl3), FadeIn(up)], t=0.9, cue="Raise t")
        b.step([Write(d1), GrowArrow(move_x), MoveAlongPath(dot, Line(dot.get_center(), dot2.get_center()))],
               t=1.4, cue="The derivative of x star")
        b.step([Write(d2), GrowArrow(move_y)], t=1.4, cue="The derivative of y star")
        b.step([Indicate(d2, color=FOCUS)], t=0.9, cue="look at that second one carefully")
        b.step([FadeIn(absent, shift=UP * 0.2)], t=0.9, cue="t does not appear")
        b.step([Indicate(yl, color=FOCUS)], t=1.0, cue="Nothing in the environment pushed")
        b.step([Flash(dot2, color=KEEP, flash_radius=0.4)], t=0.8, cue="And yet it rises")
        b.step([Indicate(move_x, color=FOCUS), Indicate(move_y, color=FOCUS)], t=1.0,
               cue="It rises because x rose")
        b.step([Indicate(d2[2], color=KEEP), Indicate(d1[2], color=KEEP)], t=1.0, cue="y is x's complement")
        b.step([Create(yflat)], t=1.0, cue="Compare with a world without complementarity")
        b.step([Write(zero)], t=1.2, cue="set b to zero")
        b.step([Write(r1[0])], t=1.2, cue="Divide the two")
        b.step([Indicate(zero, color=FOCUS)], t=0.9, cue="against one over c")
        b.step([Write(r1[1:])], t=1.2, cue="is c squared over c squared")
        b.step([Write(r2)], t=1.2, cue="Divide top and bottom")
        b.step([Write(r3), Create(pieces[0])], t=1.5, cue="that is a geometric series")
        b.step([Create(pieces[1]), Indicate(r3[3], color=FOCUS)], t=1.0, cue="plus b over c squared")
        b.step([Create(pieces[2]), Indicate(r3[5], color=FOCUS)], t=1.0, cue="plus b over c to the fourth")
        b.step([Create(pieces[3]), Indicate(r3[7], color=FOCUS)], t=1.0, cue="and so on")

        # ---- 2. the same lines: the staircase of rounds
        ax2, plot2 = axes_panel([0, 3, 1], [0, 2.5, 0.5], "x: flexibility", "y: worker skill",
                                width=6.2, height=5.0)
        old, new = g3_xline(ax2, 1, 1, MUTED), g3_xline(ax2, 3, 1, OBJ)
        ycur = g3_yline(ax2, 1, OBJ)
        pts, x, y = [(1.0, 1.0)], 1.0, 1.0
        for _ in range(4):
            x = (3 + y) / 2
            pts.append((x, y))
            y = (1 + x) / 2
            pts.append((x, y))
        legs = [Line(ax2.c2p(*p), ax2.c2p(*q), color=FOCUS, stroke_width=6) for p, q in zip(pts, pts[1:])]
        start = Dot(ax2.c2p(1, 1), color=MUTED, radius=0.1)
        end = Dot(ax2.c2p(7 / 3, 5 / 3), color=KEEP, radius=0.12)
        lx = text("best x given y", LABEL, OBJ).next_to(new.get_end(), UP, buff=0.12)
        ly = text("best y given x", LABEL, OBJ).next_to(ycur.get_end(), RIGHT, buff=0.12)
        step_eq = MathTex(r"\text{each step}=\left(\tfrac{b}{c}\right)^2\times\text{the last}",
                          font_size=38, color=FOCUS)
        quote = text("each increase raises the marginal return\nto the others, possibly leading to\n"
                     "another round of increases", LABEL, GREY_A, line_spacing=0.85)
        who = text("Milgrom and Roberts", LABEL, MUTED)
        side = VGroup(step_eq, VGroup(quote, who).arrange(DOWN, buff=0.15, aligned_edge=LEFT)) \
            .arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        second = g3_place(st, VGroup(VGroup(plot2, old, new, ycur, lx, ly, start, end, *legs), side)
                          .arrange(RIGHT, buff=0.7))

        b.step(second + [Create(ax2), FadeIn(plot2[1:]), Create(old), Create(ycur), FadeIn(start)], t=1.2,
               cue="These are the two best-response lines")
        b.step([FadeIn(lx), FadeIn(ly)], t=0.9, cue="x as a function of y")
        b.step([Create(new)], t=1.0, cue="Raise t, and the x line shifts")
        b.step([Create(legs[0])], t=0.9, cue="x rises by one over c")
        b.step([Create(legs[1])], t=0.9, cue="That raises the best y")
        b.step([Create(legs[2])], t=0.9, cue="That raises the best x again")
        b.step([Create(legs[3])], t=0.7, cue="by a smaller step")
        b.step([Create(VGroup(*legs[4:6]))], t=0.9, cue="And again")
        b.step([Create(VGroup(*legs[6:]))], t=0.8, cue="A staircase")
        b.step([FadeIn(step_eq, shift=UP * 0.2)], t=1.0, cue="each step b over c squared")
        b.step([FadeIn(end, scale=1.6), Flash(end, color=KEEP, flash_radius=0.4)], t=0.9,
               cue="converging to the new crossing")
        b.step([Indicate(VGroup(*legs), color=KEEP)], t=1.2, cue="The ping-pong between the two")
        b.step([FadeIn(who)], t=0.8, cue="Milgrom and Roberts describe")
        b.step([FadeIn(quote)], t=1.2, cue="each increase raises the marginal return")
        b.step([Indicate(VGroup(*legs), color=FOCUS)], t=1.2, cue="possibly leading to another round")

        # ---- 3. the numbers: how far each system moves
        vals = [1, 4 / 3, 0, 2 / 3]
        shown = ["1", "4/3", "0", "2/3"]
        chart3 = bars(vals, ["x moves\nb = 0", "x moves\nb = 1", "y moves\nb = 0", "y moves\nb = 1"],
                      [MUTED, KEEP, MUTED, KEEP], height=3.6, width=1.1, gap=0.5, shown=shown)
        rows = VGroup(text("c = 2, b = 1, s = 1", BODY, WHITE),
                      text("t: 1 to 3", BODY, FOCUS),
                      text("x*: 1 to 7/3,  y*: 1 to 5/3", BODY, KEEP),
                      text("b = 0:  x: 1/2 to 3/2,  y stays at 1/2", BODY, MUTED)) \
            .arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        big = VGroup(text("4/3", NUMBER, KEEP), text("as far", BODY, WHITE)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        third = g3_place(st, VGroup(VGroup(rows, big).arrange(DOWN, buff=0.6, aligned_edge=LEFT),
                                        chart3).arrange(RIGHT, buff=0.9))
        b.step(third + [FadeIn(rows), Create(chart3.base), *[FadeIn(l) for l in chart3.label]], t=1.2, cue="With c equal to two")
        b.step([Indicate(rows[1], color=WHITE)], t=0.8, cue="raise t from one to three")
        b.step([Indicate(rows[2], color=WHITE), GrowFromEdge(chart3.bar[1], DOWN), FadeIn(chart3.value[1]),
                GrowFromEdge(chart3.bar[3], DOWN), FadeIn(chart3.value[3])], t=1.4, cue="x star goes from one to seven thirds")
        b.step([Indicate(rows[3], color=WHITE), GrowFromEdge(chart3.bar[0], DOWN), FadeIn(chart3.value[0])], t=1.2, cue="Without complementarity")
        b.step([FadeIn(chart3.bar[2]), FadeIn(chart3.value[2])], t=0.9,
               cue="would stay at a half")
        b.step([FadeIn(big, scale=1.3), Indicate(chart3.bar[1], color=FOCUS)], t=1.0,
               cue="The system moves four thirds")
        b.run()


class BeatEvidence(Scene):
    """Two testable predictions, the interaction term, the steel lines, the warning. 4 pictures, 119 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatEvidence")

        # ---- 1. prediction one: complementary practices are adopted together
        def cell(col, row, colour):
            return Square(2.0, color=MUTED, stroke_width=3).move_to([col * 2.0, row * 2.0, 0]) \
                .set_fill(colour, 0.12)
        cells = VGroup(cell(0, 0, MUTED), cell(1, 0, MUTED), cell(0, 1, MUTED), cell(1, 1, MUTED))
        heavy = [cells[0], cells[3]]
        spots = {0: [(-.5, -.4), (.3, -.5), (-.3, .3), (.5, .5), (0, 0), (.6, -.1)],
                 3: [(-.5, -.4), (.3, -.5), (-.3, .3), (.5, .5), (0, 0), (.6, -.1)],
                 1: [(.0, .0)], 2: [(.1, -.1)]}
        plants = VGroup(*[icon("building-factory-2", 0.42, OBJ if k in (0, 3) else MUTED)
                          .move_to(cells[k].get_center() + np.array([dx, dy, 0]))
                          for k, pts in spots.items() for dx, dy in pts])
        xs = VGroup(text("no", LABEL, MUTED).next_to(cells[0], DOWN, buff=0.15),
                    text("yes", LABEL, MUTED).next_to(cells[1], DOWN, buff=0.15),
                    text("practice x (counts illustrative)", LABEL, WHITE).next_to(cells, DOWN, buff=0.7))
        zs = VGroup(text("no", LABEL, MUTED).next_to(cells[0], LEFT, buff=0.15),
                    text("yes", LABEL, MUTED).next_to(cells[2], LEFT, buff=0.15),
                    text("practice z", LABEL, WHITE).rotate(PI / 2).next_to(cells, LEFT, buff=0.9))
        grid = VGroup(cells, plants, xs, zs)
        one = text("1. adopted together", HEAD, KEEP)
        two = text("2. the interaction term", HEAD, FOCUS)
        qs = VGroup(one, two).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        first = g3_place(st, VGroup(grid, qs).arrange(RIGHT, buff=1.0))

        b.step(first + [Create(cells), FadeIn(xs), FadeIn(zs), FadeIn(plants)], t=1.4)
        b.step([FadeToColor(cells[0], KEEP), FadeToColor(cells[3], KEEP)], t=0.9, cue="Complementarity makes two predictions")
        b.step([FadeIn(one, shift=UP * 0.2)], t=0.9, cue="The first")
        b.step([Indicate(VGroup(cells[0], cells[3]), color=FOCUS)], t=1.2, cue="should be adopted together")
        b.step([Indicate(plants, color=FOCUS)], t=1.2, cue="Firms that have one")
        b.step([FadeIn(two, shift=UP * 0.2)], t=0.5, cue="The second is sharper")

        # ---- 2. the regression, and the effect of x line by line on the 2 x 2 grid
        size = 46
        reg = MathTex("y", "=", r"\beta_0", "+", r"\beta_1 x", "+", r"\beta_2 z", "+", r"\beta_3\,x z", "+",
                      r"\varepsilon", font_size=size)
        def box(col, row):
            return Square(2.4, color=MUTED, stroke_width=3).move_to([col * 2.4, row * 2.4, 0])
        sq = [[box(0, 0), box(1, 0)], [box(0, 1), box(1, 1)]]      # sq[z][x]
        # the last cell on two lines: on one, it only fitted at a size too small to read
        mean = [[MathTex(r"\beta_0", font_size=38), MathTex(r"\beta_0+\beta_1", font_size=38)],
                [MathTex(r"\beta_0+\beta_2", font_size=38),
                 MathTex(r"\beta_0+\beta_1\\+\beta_2+\beta_3", font_size=38)]]
        for z in (0, 1):
            for x in (0, 1):
                mean[z][x].move_to(sq[z][x])
        grid2 = VGroup(*[sq[z][x] for z in (0, 1) for x in (0, 1)], *[mean[z][x] for z in (0, 1) for x in (0, 1)])
        gx = VGroup(text("x = 0", LABEL, MUTED).next_to(sq[0][0], DOWN, buff=0.15),
                    text("x = 1", LABEL, MUTED).next_to(sq[0][1], DOWN, buff=0.15))
        gz = VGroup(text("z = 0", LABEL, MUTED).next_to(sq[0][0], LEFT, buff=0.15),
                    text("z = 1", LABEL, MUTED).next_to(sq[1][0], LEFT, buff=0.15))
        eff0 = flow(sq[0][0].get_center() + DOWN * 1.5 + RIGHT * 0.3, sq[0][1].get_center() + DOWN * 1.5 + LEFT * 0.3,
                    colour=OBJ, width=6)
        eff1 = flow(sq[1][0].get_center() + UP * 1.5 + RIGHT * 0.3, sq[1][1].get_center() + UP * 1.5 + LEFT * 0.3,
                    colour=KEEP, width=6)
        l0 = MathTex(r"+\beta_1", font_size=40, color=OBJ).next_to(eff0.arrow, DOWN, buff=0.08)
        l1 = MathTex(r"+\beta_1+\beta_3", font_size=40, color=KEEP).next_to(eff1.arrow, UP, buff=0.08)
        diff = MathTex(r"(\beta_1+\beta_3)-\beta_1", "=", r"\beta_3", font_size=46)
        pos = MathTex(r"\beta_3>0\ \ \text{complements}", font_size=42, color=KEEP)
        zero = MathTex(r"\beta_3=0\ \ \text{additive: best practices}", font_size=42, color=MUTED)
        side = VGroup(diff, pos, zero).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        table_ = VGroup(grid2, gx, gz, eff0, eff1, l0, l1)
        second = g3_place(st, VGroup(reg, VGroup(table_, side).arrange(RIGHT, buff=1.0)).arrange(DOWN, buff=0.7))

        b.step(second + [Create(VGroup(*[sq[z][x] for z in (0, 1) for x in (0, 1)])), FadeIn(gx), FadeIn(gz)], t=0.9)
        b.step([Write(reg[:3])], t=1.0, cue="Run a regression of productivity")
        b.step([Write(reg[3:5])], t=0.8, cue="plus beta one x")
        b.step([Write(reg[5:7])], t=0.8, cue="plus beta two z")
        b.step([Write(reg[7:9])], t=1.0, cue="plus beta three x times z")
        b.step([Write(reg[9:])], t=0.8, cue="plus an error")
        b.step([FadeIn(mean[0][0]), FadeIn(mean[0][1]), FadeIn(mean[1][0]), FadeIn(mean[1][1])], t=1.2,
               cue="compute the effect of x")
        b.step([GrowArrow(eff0.arrow), Indicate(VGroup(sq[0][0], sq[0][1]), color=OBJ)], t=0.9, cue="When z is zero")
        b.step([FadeIn(l0)], t=0.7, cue="switching x on adds beta one")
        b.step([GrowArrow(eff1.arrow), Indicate(VGroup(sq[1][0], sq[1][1]), color=KEEP)], t=0.9, cue="When z is one")
        b.step([FadeIn(l1)], t=0.9, cue="it adds beta one plus beta three")
        b.step([Write(diff[0])], t=1.0, cue="The difference is beta three")
        b.step([Write(diff[1:])], t=0.8, cue="So beta three is the cross effect")
        b.step([Indicate(diff[2], color=KEEP)], t=1.1, cue="the regression version of the double")
        b.step([Indicate(diff[2], color=FOCUS)], t=0.9, cue="and of the cross partial")
        b.step([Write(pos)], t=1.0, cue="predicts that beta three is positive")
        b.step([Write(zero)], t=1.0, cue="the additive world")

        # ---- 3. steel finishing lines: the bundle against the single practices
        lines = VGroup(*[Square(0.62, color=MUTED, stroke_width=2) for _ in range(36)]).arrange_in_grid(6, 6, buff=0.14)
        lines_cap = text("36 lines · 17 companies\nsame job, same machines\n(shading illustrative)", LABEL, WHITE, line_spacing=0.85)
        authors = text("Ichniowski, Shaw and Prennushi, 1997", LABEL, GREY_A)
        left = VGroup(authors, lines, lines_cap).arrange(DOWN, buff=0.3)
        bundle = [("coins", "incentive pay"), ("users", "teams"), ("arrows-shuffle", "flexible job assignments"),
                  ("shield-check", "employment security"), ("school", "training")]
        trad = [("lock", "narrow jobs"), ("list-check", "strict work rules"), ("clock", "hourly pay")]
        def rows_of(items, colour):
            return VGroup(*[VGroup(icon(n, 0.6, colour), text(t, 30, colour)).arrange(RIGHT, buff=0.25)
                            for n, t in items]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        bun, tra = rows_of(bundle, MUTED), rows_of(trad, MUTED)
        bun_h = text("innovative bundle", BODY, MUTED)
        tra_h = text("traditional", BODY, MUTED)
        win = VGroup(icon("trending-up", 0.7, MUTED), text("whole bundle: clearly more productive", LABEL, MUTED)).arrange(RIGHT, buff=0.2)
        none = VGroup(icon("equal", 0.7, MUTED), text("one practice alone: no effect", LABEL, MUTED)).arrange(RIGHT, buff=0.2)
        mid = VGroup(VGroup(bun_h, bun).arrange(DOWN, buff=0.25, aligned_edge=LEFT),
                     VGroup(tra_h, tra).arrange(DOWN, buff=0.25, aligned_edge=LEFT)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        right = VGroup(mid, win, none).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        third = g3_place(st, VGroup(left, right).arrange(RIGHT, buff=1.0))
        b.step(third + [Create(lines, lag_ratio=0.03), FadeIn(right)], t=1.4,
               cue="The classic test is a study of steel finishing lines")
        b.step([FadeIn(authors)], t=0.9, cue="by Casey Ichniowski")
        b.step([Indicate(authors, color=FOCUS)], t=0.9, cue="published in 1997")
        b.step([Indicate(lines, color=FOCUS), FadeIn(lines_cap)], t=1.2, cue="Thirty-six lines")
        b.step([Indicate(lines_cap, color=FOCUS)], t=1.0, cue="all doing nearly the same job")
        b.step([FadeToColor(bun_h, OBJ)], t=1.0, cue="Some lines used a bundle")
        b.step([FadeToColor(bun[0], OBJ), *[sq.animate.set_fill(OBJ, 0.45) for sq in lines[0:2]]], t=1.0, cue="incentive pay")
        b.step([FadeToColor(bun[1], OBJ), *[sq.animate.set_fill(OBJ, 0.45) for sq in lines[0:8:2]]], t=0.6, cue="teams")
        b.step([FadeToColor(bun[2], OBJ), *[sq.animate.set_fill(OBJ, 0.45) for sq in lines[8:16:2]]], t=0.8, cue="flexible job")
        b.step([FadeToColor(bun[3], OBJ), *[sq.animate.set_fill(OBJ, 0.45) for sq in lines[16:26:2]]], t=0.8, cue="employment security")
        b.step([FadeToColor(bun[4], OBJ), *[sq.animate.set_fill(OBJ, 0.45) for sq in lines[26::2]]], t=0.8, cue="and training")
        b.step([FadeToColor(tra_h, WHITE), FadeToColor(tra[0], WHITE), FadeToColor(tra[1], WHITE), *[sq.animate.set_fill(GREY_B, 0.35) for sq in lines[1::2]]], t=1.0, cue="Others kept narrow jobs")
        b.step([FadeToColor(tra[2], WHITE)], t=0.8, cue="and hourly pay")
        b.step([FadeToColor(win, KEEP), *[sq.animate.set_fill(KEEP, 1.0) for sq in lines[::2]], *[sq.animate.set_fill(BLACK, 1.0) for sq in lines[1::2]]], t=1.0, cue="lines with the whole bundle")
        b.step([FadeToColor(none, BROKEN), *[sq.animate.set_fill(BROKEN, 0.9) for sq in lines[1::2]], *[sq.animate.set_fill(OBJ, 0.2) for sq in lines[::2]]], t=1.0, cue="individual practices adopted in isolation")

        # ---- 4. the warning: a hidden common cause
        boss = actor("user-star", "an unobserved\ngood manager", 2.4, BROKEN)
        px = actor("arrows-shuffle", "practice x", 2.2, OBJ)
        pz = actor("users", "practice z", 2.2, OBJ)
        top = boss
        low = VGroup(px, pz).arrange(RIGHT, buff=3.0)
        tree = VGroup(top, low).arrange(DOWN, buff=1.3)
        ax_ = flow(boss, px, colour=BROKEN, arc=0.2)
        az_ = flow(boss, pz, colour=BROKEN, arc=-0.2)
        together = DoubleArrow(px.pic.get_right(), pz.pic.get_left(), buff=0.15, color=KEEP, stroke_width=5)
        corr = text("adopted together", LABEL, KEEP).next_to(together, UP, buff=0.12)
        verdict = VGroup(text("consistent with\ncomplementarity", HEAD, MUTED, line_spacing=0.8),
                         text("not proof of it", HEAD, MUTED)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        fix = VGroup(MathTex(r"\beta_3", font_size=80, color=MUTED),
                     text("measured on comparable\nunits: the stronger test", HEAD, MUTED, line_spacing=0.85)) \
            .arrange(RIGHT, buff=0.4)
        right4 = VGroup(verdict, fix).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fourth = g3_place(st, VGroup(VGroup(tree, ax_, az_, together, corr), right4).arrange(RIGHT, buff=1.0))
        rect_fix = SurroundingRectangle(fix, color=KEEP, stroke_width=8, buff=0.2)
        rect_bad = SurroundingRectangle(verdict[1], color=BROKEN, stroke_width=8, buff=0.15)
        g3_own(st, rect_fix, rect_bad)
        b.step(fourth + [Create(boss.pic), FadeIn(boss.cap), Create(px.pic), FadeIn(px.cap),
                         Create(pz.pic), FadeIn(pz.cap), FadeIn(right4)], t=1.2)
        b.step([GrowArrow(together), FadeIn(corr)], t=0.9, cue="Practices can be adopted together")
        b.step([GrowArrow(ax_.arrow), GrowArrow(az_.arrow)], t=1.0, cue="because some unobserved factor")
        b.step([Indicate(boss.pic, color=FOCUS)], t=1.0, cue="a good plant manager")
        b.step([FadeToColor(verdict[0], KEEP)], t=0.9, cue="is consistent with complementarity")
        b.step([FadeToColor(verdict[1], BROKEN), Create(rect_bad)], t=0.9, cue="it is not proof of it")
        b.step([FadeToColor(fix, KEEP), Create(rect_fix)], t=1.0, cue="The interaction term")
        b.run()


class BeatCube(Scene):
    """Three practices, eight organisations: the cube, the profit, the corner payoffs, supermodularity. 5 pictures, 147 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCube")

        # ---- 1. three yes-or-no choices make a cube
        jit = actor("clock", "J: just in time", 1.4, MUTED)
        teams = actor("users", "T: teams that can\nstop the line", 1.4, MUTED, label_size=26)
        sup = actor("truck", "S: a few long-term\nsuppliers", 1.4, MUTED, label_size=26)
        practices = VGroup(jit, teams, sup).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        turning = model("cube", width=4.0, period=14)
        eight = text("2 x 2 x 2 = 8 organisations", BODY, MUTED)
        ford = VGroup(text("Ford: mass production", BODY, MUTED), text("0 0 0", HEAD, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        toyota = VGroup(text("Toyota: the full system", BODY, MUTED), text("1 1 1", HEAD, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        notes = VGroup(eight, ford, toyota).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        first = g3_place(st, Group(practices, Group(turning, notes).arrange(RIGHT, buff=0.6)).arrange(DOWN, buff=0.5))

        b.step(first + [Create(VGroup(jit.pic, teams.pic, sup.pic), lag_ratio=0.2), FadeIn(jit.cap),
                        FadeIn(teams.cap), FadeIn(sup.cap), FadeIn(turning), FadeIn(notes)], t=1.4)
        b.step([FadeToColor(jit, OBJ)], t=0.6, cue="J, just in time")
        b.step([FadeToColor(teams, OBJ)], t=0.6, cue="T, teams")
        b.step([FadeToColor(sup, OBJ)], t=0.6, cue="S, a few")
        b.step([FadeToColor(eight, WHITE)], t=0.9, cue="Three yes-or-no choices")
        b.step([Circumscribe(turning, color=FOCUS)], t=1.2, cue="the corners of a cube")
        b.step([FadeToColor(ford, KEEP)], t=0.9, cue="Ford's mass production")
        b.step([FadeToColor(toyota, KEEP)], t=0.9, cue="The full Toyota system")

        # ---- 2. the profit, read as stories, corner by corner
        c2 = g3_cube(0.9, 30)
        pi = MathTex(r"\pi", "=", "10", "-4J", "-2T", "-S", "+4JT", "+5JS", "+2TS", "+2JTS", font_size=48)
        stories = [("-4", "J alone: exposed to every late delivery", BROKEN),
                   ("-2", "T alone: skilled people, little to fix", BROKEN),
                   ("-1", "S alone: gives up the pressure of competition", BROKEN),
                   ("+5", "reliable suppliers make just in time safe", KEEP),
                   ("+4", "without buffers, problem solvers have plenty to do", KEEP)]
        rows = VGroup(*[VGroup(MathTex(k, font_size=40, color=MUTED), text(t, 26, MUTED)).arrange(RIGHT, buff=0.3)
                        for k, t, _ in stories]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        idx = text("an illustrative index", LABEL, GREY_A)
        body = VGroup(c2, VGroup(rows, idx).arrange(DOWN, buff=0.4, aligned_edge=LEFT)).arrange(RIGHT, buff=0.7)
        second = g3_place(st, VGroup(pi, body).arrange(DOWN, buff=0.5))

        e = c2.edge
        b.step(second + [Create(VGroup(*e.values())), FadeIn(VGroup(*c2.dot.values())), FadeIn(c2.ford),
                         FadeIn(c2.toyota), FadeIn(c2.axis), FadeIn(rows), Write(pi[:2])], t=1.3)
        b.step([FadeIn(idx)], t=0.7, cue="measured as an index")
        b.step([Write(pi[2])], t=0.7, cue="with Ford's corner at ten")
        b.step([Write(pi[3])], t=0.7, cue="Ten, minus four J")
        b.step([Write(pi[4])], t=0.6, cue="minus two T")
        b.step([Write(pi[5])], t=0.6, cue="minus S")
        b.step([Write(pi[6])], t=0.6, cue="plus four J T")
        b.step([Write(pi[7])], t=0.6, cue="plus five J S")
        b.step([Write(pi[8])], t=0.6, cue="plus two T S")
        b.step([Write(pi[9])], t=0.8, cue="plus two J T S")
        b.step([Indicate(rows, color=FOCUS)], t=1.0, cue="Read the coefficients as stories")
        ends = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1))]
        for k in range(3):
            cue = ["Minus four", "Minus two", "Minus one"][k]
            b.step([FadeToColor(rows[k], BROKEN), FadeToColor(e[ends[k]], BROKEN), Indicate(pi[3 + k], color=FOCUS)],
                   t=1.1, cue=cue)
        b.step([FadeToColor(rows[3], KEEP), Indicate(c2.dot[(1, 0, 1)], color=KEEP, scale_factor=2)], t=1.1, cue="Plus five")
        b.step([FadeToColor(rows[4], KEEP), Indicate(c2.dot[(1, 1, 0)], color=KEEP, scale_factor=2)], t=1.1, cue="Plus four")

        # ---- 3. the payoff at every corner, with the real cube turning beside it
        c3 = g3_cube(1.15, 38)
        spin = model("cube", width=4.2, period=14)
        who = VGroup(text("green: Ford 10, Toyota 16", LABEL, KEEP)).arrange(DOWN)
        third = g3_place(st, Group(c3, Group(spin, who).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=0.8))
        b.step(third + [Create(VGroup(*c3.edge.values())), FadeIn(VGroup(*c3.dot.values())), FadeIn(c3.ford),
                        FadeIn(c3.toyota), FadeIn(c3.axis), FadeIn(spin), FadeIn(who)], t=1.3)
        order = [((0, 0, 0), "Ford's corner ten"), ((1, 0, 0), "Just in time alone"),
                 ((0, 1, 0), "Teams alone"), ((0, 0, 1), "Suppliers alone"), ((1, 1, 0), "Just in time and teams"),
                 ((1, 0, 1), "Just in time and suppliers"), ((0, 1, 1), "Teams and suppliers"), ((1, 1, 1), "All three")]
        for v, cue in order:
            b.step([c3.lab[v].animate.set_opacity(1), Indicate(c3.dot[v], color=FOCUS, scale_factor=2)],
                   t=0.8, cue=cue)

        # ---- 4. supermodular? the pair J and T, line by line, on the cube
        c4 = g3_cube(0.8, 28)
        for lab in c4.lab.values():
            lab.set_opacity(1)
        size = 36
        a1 = VGroup(MathTex(r"\pi(1,1,S)-\pi(0,1,S)", font_size=size),
                    MathTex("=", r"(8+8S)-(8+S)", "=", "7S", font_size=size)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        a2 = VGroup(MathTex(r"\pi(1,0,S)-\pi(0,0,S)", font_size=size),
                    MathTex("=", r"(6+4S)-(10-S)", "=", "-4+5S", font_size=size)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        a3 = MathTex(r"7S-(-4+5S)", "=", "4+2S", ">0", font_size=size, color=KEEP)
        a4 = MathTex(r"J,S:\ 5+2T>0", font_size=size, color=KEEP)
        a5 = MathTex(r"T,S:\ 2+2J>0", font_size=size, color=KEEP)
        verdict = text("every pair complementary:\nsupermodular", BODY, KEEP, line_spacing=0.85)
        alg = VGroup(a1, a2, a3, VGroup(a4, a5).arrange(RIGHT, buff=0.8), verdict).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fourth = g3_place(st, VGroup(c4, alg).arrange(RIGHT, buff=0.5))
        e4 = c4.edge
        top_j = [e4[((0, 1, 0), (1, 1, 0))], e4[((0, 1, 1), (1, 1, 1))]]
        low_j = [e4[((0, 0, 0), (1, 0, 0))], e4[((0, 0, 1), (1, 0, 1))]]
        b.step(fourth + [Create(VGroup(*e4.values())), FadeIn(VGroup(*c4.dot.values())), FadeIn(VGroup(*c4.lab.values())),
                         FadeIn(c4.ford), FadeIn(c4.toyota), FadeIn(c4.axis)], t=1.3)
        b.step([Write(a1[0]), *[FadeToColor(x, FOCUS) for x in top_j]], t=1.2, cue="The gain from J when T is one")
        b.step([Write(a1[1][:2])], t=1.2, cue="That is eight plus eight S")
        b.step([Write(a1[1][2:])], t=0.7, cue="Seven S")
        b.step([Write(a2[0]), *[FadeToColor(x, OBJ) for x in low_j]], t=1.2, cue="The gain from J when T is zero")
        b.step([Write(a2[1][:2])], t=1.2, cue="Six plus four S")
        b.step([Write(a2[1][2:])], t=1.0, cue="Minus four plus five S")
        b.step([Write(a3[:2])], t=1.0, cue="Their difference is four plus two S")
        b.step([Write(a3[2:])], t=0.9, cue="Positive, whatever S is")
        b.step([Write(a4)], t=1.2, cue="The same check gives five plus two T")
        b.step([Write(a5)], t=1.2, cue="two plus two J for T and S")
        b.step([Write(verdict)], t=1.1, cue="Every pair is complementary")
        b.step([FadeToColor(c4.lab[(1, 1, 1)], KEEP), Indicate(c4.dot[(1, 1, 1)], color=KEEP, scale_factor=2.5)],
               t=1.1, cue="So the full system is the best organisation")
        b.step([Indicate(VGroup(c4.lab[(1, 1, 1)], c4.lab[(0, 0, 0)]), color=FOCUS)], t=0.9, cue="Sixteen against ten")

        # ---- 5. standing at Ford's corner: every first step loses
        c5 = g3_cube(0.9, 30)
        for lab in c5.lab.values():
            lab.set_opacity(1)
        chart = bars([10, 6, 8, 9], ["Ford's\ncorner", "J\nalone", "T\nalone", "S\nalone"],
                     [MUTED, BROKEN, BROKEN, BROKEN], height=3.8, width=1.1, gap=0.45)
        ten = DashedLine(chart.bar[0].get_corner(UL), chart.bar[3].get_corner(UL) * np.array([1, 0, 0])
                         + chart.bar[3].get_right() * np.array([1, 0, 0]) + chart.bar[0].get_top() * np.array([0, 1, 0]),
                         color=KEEP)
        loss = VGroup(icon("trending-down", 0.9, BROKEN), text("every first step loses money", 30, BROKEN)).arrange(RIGHT, buff=0.3)
        fifth = g3_place(st, VGroup(c5, VGroup(VGroup(chart, ten), loss).arrange(DOWN, buff=0.4)).arrange(RIGHT, buff=0.7))
        steps3 = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1))]
        b.step(fifth + [Create(VGroup(*c5.edge.values())), FadeIn(VGroup(*c5.dot.values())), FadeIn(VGroup(*c5.lab.values())),
                        FadeIn(c5.ford), FadeIn(c5.toyota), FadeIn(c5.axis), Create(chart.base),
                        FadeIn(chart.label[0]), FadeIn(chart.label[1]), FadeIn(chart.label[2]), FadeIn(chart.label[3]),
                        GrowFromEdge(chart.bar[0], DOWN), FadeIn(chart.value[0])], t=0.8)
        b.step([Indicate(c5.dot[(0, 0, 0)], color=FOCUS, scale_factor=2.5)], t=1.0, cue="Now stand at Ford's corner")
        b.step([FadeToColor(c5.edge[k], BROKEN) for k in steps3], t=1.1, cue="your three possible first steps")
        b.step([GrowFromEdge(chart.bar[1], DOWN), FadeIn(chart.value[1])], t=0.9, cue="Just in time alone: six")
        b.step([GrowFromEdge(chart.bar[2], DOWN), FadeIn(chart.value[2])], t=0.9, cue="Teams alone: eight")
        b.step([GrowFromEdge(chart.bar[3], DOWN), FadeIn(chart.value[3])], t=0.9, cue="Suppliers alone: nine")
        b.step([Create(ten)], t=1.0, cue="Every one of them is below ten")
        b.step([Indicate(c5.lab[(1, 1, 1)], color=KEEP)], t=1.0, cue="A supermodular function")
        b.step([FadeIn(loss, shift=UP * 0.2)], t=1.0, cue="every first step loses money")
        b.run()


G3_ROADS = [("J, T, S", (0, 1, 2), [10, 6, 8, 16]), ("J, S, T", (0, 2, 1), [10, 6, 10, 16]),
            ("T, J, S", (1, 0, 2), [10, 8, 8, 16]), ("T, S, J", (1, 2, 0), [10, 8, 9, 16]),
            ("S, J, T", (2, 0, 1), [10, 9, 10, 16]), ("S, T, J", (2, 1, 0), [10, 9, 9, 16])]


class BeatValley(Scene):
    """Six roads from Ford's corner to Toyota's, each dipping below ten; why increasing differences makes the dip. 2 pictures, 112 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatValley")

        # ---- 1. the six roads, as profit against practices adopted
        ax, plot = axes_panel([0, 3, 1], [0, 18, 4], "practices adopted", "profit index", width=6.4, height=5.0)
        roads = [VMobject(color=MUTED, stroke_width=5).set_points_as_corners([ax.c2p(k, v) for k, v in enumerate(vals)])
                 for _, _, vals in G3_ROADS]
        ten = DashedLine(ax.c2p(0, 10), ax.c2p(3, 10), color=KEEP)
        ten_l = text("Ford: 10", LABEL, KEEP).next_to(ax.c2p(3, 10), RIGHT, buff=0.15).shift(DOWN * 0.3)
        top_l = text("Toyota: 16", LABEL, KEEP).next_to(ax.c2p(3, 16), RIGHT, buff=0.15)
        below = Rectangle(width=ax.c2p(3, 0)[0] - ax.c2p(0, 0)[0], height=ax.c2p(0, 10)[1] - ax.c2p(0, 5)[1],
                          stroke_width=0, fill_color=BROKEN, fill_opacity=0.18).move_to(
            (ax.c2p(0, 10) + ax.c2p(3, 5)) / 2)
        valley = text("the valley", HEAD, BROKEN).move_to(ax.c2p(1.6, 2.6))
        cut = text("-40%", BODY, BROKEN).next_to(ax.c2p(1, 6), DOWN, buff=0.15).shift(LEFT * 0.45)
        pay = text("pay first: a quarter, a year, a budget cycle", 26, BROKEN)
        none_ = text("nothing to show for it", LABEL, BROKEN)
        rows = VGroup(*[text(f"{name}:  " + ", ".join(str(v) for v in vals), 30, MUTED)
                        for name, _, vals in G3_ROADS]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        orders = text("six orders", BODY, WHITE)
        side = VGroup(orders, rows, pay, none_).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        trav = Dot(ax.c2p(0, 10), color=FOCUS, radius=0.2)
        chart = VGroup(plot, below, valley, ten, ten_l, top_l, cut, trav, *roads)
        first = g3_place(st, VGroup(chart, side).arrange(RIGHT, buff=0.8))
        # the "nothing to show" line sits under the list
        mark = Circle(radius=0.28, color=FOCUS, stroke_width=5)

        b.step(first + [Create(ax), FadeIn(plot[1:]), Create(ten), FadeIn(ten_l), FadeIn(top_l),
                        *[Create(r) for r in roads], FadeIn(rows)], t=1.4)
        b.step([Indicate(VGroup(top_l, ten_l), color=FOCUS)], t=1.0, cue="Let us try every path")
        b.step([FadeIn(orders, scale=1.2)], t=0.8, cue="There are six orders")
        cues = ["J, then T, then S", "J, then S, then T", "T, then J, then S", "T, then S, then J",
                "S, then J, then T", "S, then T, then J"]
        for k in range(6):
            b.step([FadeToColor(rows[k], WHITE), roads[k].animate.set_color(BROKEN).set_stroke(width=10), FadeIn(trav), MoveAlongPath(trav, roads[k])], t=1.2, cue=cues[k])
        b.step([FadeIn(below)], t=1.0, cue="Every path dips below ten")
        b.step([Indicate(VGroup(roads[4], roads[5]), color=FOCUS)], t=1.0, cue="starting with suppliers")
        b.step([Indicate(VGroup(rows[4], rows[5]), color=FOCUS)], t=0.9, cue="still drops to nine")
        b.step([FadeIn(valley, scale=1.3)], t=1.0, cue="There is a valley between")
        b.step([Indicate(VGroup(*roads), color=FOCUS)], t=1.0, cue="every road crosses it")
        b.step([Indicate(VGroup(roads[0], roads[1]), color=FOCUS), FadeToColor(rows[0], FOCUS), FadeToColor(rows[1], FOCUS)],
               t=1.0, cue="The deepest road")
        b.step([FadeIn(cut, shift=UP * 0.2)], t=0.9, cue="a fall of forty per cent")
        b.step([Indicate(roads[4], color=KEEP), FadeToColor(rows[4], KEEP)], t=0.9,
               cue="like suppliers then just in time")
        b.step([Flash(ax.c2p(2, 10), color=KEEP, flash_radius=0.4)], t=1.0, cue="only climb back to exactly where")
        b.step([FadeIn(pay, shift=UP * 0.2)], t=1.0, cue="Every road asks the firm to pay first")
        b.step([Indicate(pay, color=FOCUS)], t=0.9, cue="a quarter, a year")
        b.step([FadeIn(none_)], t=0.9, cue="with nothing to show for it")

        # ---- 2. increasing differences: a practice is worth least where its complements are missing
        ax2 = Axes(x_range=[0, 4, 1], y_range=[-5, 8, 4], x_length=5.6, y_length=4.6,
                   axis_config={"include_tip": False, "color": GREY_B, "font_size": 22})
        gains = [-4, 0, 1, 7]
        names = ["Ford's\ncorner", "with T", "with S", "with T\nand S"]
        rects = [Rectangle(width=ax2.c2p(0.7, 0)[0] - ax2.c2p(0, 0)[0], height=max(abs(ax2.c2p(0, v)[1] - ax2.c2p(0, 0)[1]), 0.04),
                           stroke_width=0, fill_color=MUTED, fill_opacity=0.9) for v in gains]
        for k, (r_, v) in enumerate(zip(rects, gains)):
            r_.move_to(ax2.c2p(k + 0.5, 0), aligned_edge=DOWN if v >= 0 else UP)
        vals2 = [text(("+" if v > 0 else "") + str(v), BODY, MUTED).next_to(r_, UP if v >= 0 else DOWN, buff=0.1)
                 for r_, v in zip(rects, gains)]
        cats = [text(n, 26, MUTED, line_spacing=0.8).next_to(ax2.c2p(k + 0.5, -5), DOWN, buff=0.15)
                for k, n in enumerate(names)]
        ylab = text("gain from just in time", LABEL, GREY_B).rotate(PI / 2).next_to(ax2, LEFT, buff=0.3)
        panel = VGroup(ax2, ylab, *rects, *vals2, *cats)
        head = text("increasing differences", HEAD, OBJ)
        f1 = MathTex(r"\pi(x+e_i)-\pi(x)", r"\ \ge\ ", r"\pi(e_i)-\pi(0)", font_size=46)
        f1_note = text("gain next to complements   >=   stand-alone gain", LABEL, MUTED)
        smallest = text("the stand-alone gain is the smallest a practice ever has", LABEL, MUTED)
        old = text("the old corner: every complement is missing,\nthe one place each practice is worth least", LABEL, MUTED, line_spacing=0.85)
        verdict = text("Complementarity does not prevent the valley.\nIt creates it.", BODY, MUTED, line_spacing=0.85)
        topkis = text("Topkis: the best choices move together.\nNever promised: the road between is uphill.", LABEL, MUTED, line_spacing=0.85)
        right = VGroup(head, f1, f1_note, smallest, old, verdict, topkis).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        second = g3_place(st, VGroup(panel, right).arrange(RIGHT, buff=0.7))

        b.step(second + [Create(ax2), FadeIn(ylab), *[FadeIn(c) for c in cats], FadeIn(right)], t=1.3)
        b.step([FadeToColor(head, OBJ)] + [FadeToColor(f1_note, MUTED)], t=0.6, cue="Increasing differences says")
        b.step([GrowFromEdge(rects[0], UP), FadeIn(vals2[0]), GrowFromEdge(rects[1], DOWN), FadeIn(vals2[1]),
                GrowFromEdge(rects[2], DOWN), FadeIn(vals2[2]), GrowFromEdge(rects[3], DOWN), FadeIn(vals2[3])],
               t=1.6, cue="the gain from a practice can only grow")
        b.step([FadeToColor(f1, WHITE)], t=0.6, cue="Write it out")
        b.step([Indicate(f1[0], color=FOCUS), Indicate(VGroup(rects[1], rects[2], rects[3]), color=FOCUS)], t=1.0, cue="the gain from adding practice i")
        b.step([Indicate(f1[2], color=FOCUS), FadeToColor(f1_note, WHITE), Indicate(rects[0], color=FOCUS)], t=1.0, cue="is at least its gain when added to nothing")
        b.step([Indicate(rects[0], color=FOCUS), FadeToColor(smallest, WHITE)], t=1.0, cue="The stand-alone gain is the smallest")
        b.step([Indicate(rects[0], color=FOCUS)], t=1.0, cue="a firm stand when it evaluates")
        b.step([FadeToColor(rects[0], BROKEN), FadeToColor(vals2[0], BROKEN)], t=0.8, cue="At its old corner")
        b.step([FadeToColor(old, WHITE)], t=1.0, cue="where every complement")
        b.step([Indicate(old, color=FOCUS), Indicate(rects[0], color=BROKEN, scale_factor=1.2)], t=1.0, cue="At the one place")
        b.step([FadeToColor(verdict, BROKEN), FadeToColor(rects[3], KEEP), FadeToColor(vals2[3], KEEP)], t=1.2,
               cue="Complementarity does not prevent the valley")
        b.step([Indicate(verdict, color=FOCUS)], t=0.9, cue="It creates it")
        b.step([FadeToColor(topkis, WHITE)], t=1.1, cue="Topkis told us")
        b.step([Indicate(topkis, color=FOCUS)], t=1.0, cue="He never promised")
        b.run()


class BeatTwoPeaks(Scene):
    """Local and global optima on the cube, why marginal analysis cannot see the second peak, lumpy change. 4 pictures, 115 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoPeaks")

        # ---- 1. local and global optimum, checked at both corners
        c1 = g3_cube(1.0, 34)
        for lab in c1.lab.values():
            lab.set_opacity(1)
        loc = text("local optimum: no single change\n(adopt or drop one practice) raises profit", 28, MUTED, line_spacing=0.85)
        glo = text("global optimum: no organisation\nat all does better", 28, MUTED, line_spacing=0.85)
        ford_c = text("Ford 10:  neighbours 6, 8, 9, all below 10", 28, MUTED)
        toy_c = text("Toyota 16:  neighbours 9, 10, 8, all below 16", 28, MUTED)
        ford_v = text("a local optimum", BODY, MUTED)
        toy_v = text("local and global", BODY, MUTED)
        right = VGroup(loc, glo, VGroup(ford_c, ford_v).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                       VGroup(toy_c, toy_v).arrange(DOWN, buff=0.12, aligned_edge=LEFT)).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        first = g3_place(st, VGroup(c1, right).arrange(RIGHT, buff=0.7))
        ring_f = Circle(radius=0.3, color=KEEP, stroke_width=6).move_to(c1.dot[(0, 0, 0)])
        ring_t = Circle(radius=0.3, color=KEEP, stroke_width=6).move_to(c1.dot[(1, 1, 1)])
        g3_own(st, ring_f, ring_t)
        nf = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
        nt = [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]

        def nbrs(core, vs, colour):
            return [FadeToColor(c1.edge[(core, v)], colour) for v in vs]
        b.step(first + [Create(VGroup(*c1.edge.values())), FadeIn(VGroup(*c1.dot.values())),
                        FadeIn(VGroup(*c1.lab.values())), FadeIn(c1.ford), FadeIn(c1.toyota), FadeIn(c1.axis),
                        FadeIn(right)], t=1.3)
        b.step([FadeToColor(loc, WHITE)], t=0.9, cue="a local optimum if no single change")
        b.step([Indicate(loc, color=FOCUS)], t=1.0, cue="adopting or dropping one practice")
        b.step([FadeToColor(glo, WHITE)], t=1.0, cue="a global optimum if no organisation")
        b.step([Indicate(c1.dot[(0, 0, 0)], color=FOCUS, scale_factor=2.5), FadeToColor(ford_c, WHITE)], t=1.0,
               cue="Check Ford's corner")
        b.step(nbrs((0, 0, 0), nf[1:], FOCUS), t=1.0, cue="Its three neighbours")
        b.step([Indicate(VGroup(*[c1.lab[v] for v in nf[1:]]), color=FOCUS)], t=1.0, cue="All below ten")
        b.step([Create(ring_f), FadeToColor(ford_v, KEEP)], t=1.0, cue="Ford's corner is a local optimum")
        b.step([Indicate(c1.dot[(1, 1, 1)], color=FOCUS, scale_factor=2.5), FadeToColor(toy_c, WHITE)], t=1.0,
               cue="Check Toyota's corner")
        b.step(nbrs((1, 1, 1), nt[1:], FOCUS), t=1.0, cue="Its neighbours, dropping one practice")
        b.step([Indicate(VGroup(*[c1.lab[v] for v in nt[1:]]), color=FOCUS)], t=1.0, cue="All below sixteen")
        b.step([Create(ring_t), FadeToColor(toy_v, KEEP)], t=1.0, cue="A local optimum too")
        b.step([Indicate(ring_t, color=FOCUS, scale_factor=1.5)], t=0.9, cue="and the global one")
        b.step([Indicate(VGroup(ring_f, ring_t), color=FOCUS, scale_factor=1.4)], t=0.8, cue="Two peaks on one function")

        # ---- 2. the same two peaks as a landscape, and Milgrom and Roberts' three
        peaks = model("two-peaks", width=5.4, period=14)
        both = text("both coherent: each practice is the best\nresponse to the others", 28, MUTED, line_spacing=0.85)
        vall = text("between them, the valley", BODY, BROKEN)
        cap_t = text("Toyota: 16", BODY, KEEP)
        cap_f = text("Ford: 10", BODY, KEEP)
        left = Group(cap_t, peaks, cap_f).arrange(DOWN, buff=0.15)
        curve = ParametricFunction(
            lambda u: np.array([u, 0.75 * np.exp(-((u + 1.6) / 0.55) ** 2) + 1.05 * np.exp(-(u / 0.5) ** 2)
                                + 0.9 * np.exp(-((u - 1.7) / 0.6) ** 2), 0]),
            t_range=[-2.8, 2.8], color=MUTED, stroke_width=6)
        spots = [Dot(curve.get_point_from_function(u), color=MUTED, radius=0.12) for u in (-1.6, 0.0, 1.7)]
        mr = text("Milgrom and Roberts: a mountain\nwith three peaks, any might be the highest", 26, MUTED, line_spacing=0.85)
        right2 = VGroup(both, vall, VGroup(curve, *spots), mr).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        second = g3_place(st, Group(left, right2).arrange(RIGHT, buff=0.8))
        for sp, u in zip(spots, (-1.6, 0.0, 1.7)):
            sp.move_to(curve.get_point_from_function(u))
        b.step(second + [FadeIn(peaks), FadeIn(cap_t), FadeIn(cap_f), FadeIn(both), FadeIn(mr)], t=1.1)
        b.step([FadeToColor(both, WHITE), Circumscribe(peaks, color=FOCUS)], t=1.2, cue="Both coherent")
        b.step([FadeIn(vall, shift=UP * 0.2)], t=1.0, cue="And between them, the valley")
        b.step([FadeToColor(mr, WHITE)], t=0.9, cue="Milgrom and Roberts use the same image")
        b.step([Create(curve)], t=1.4, cue="a mountain with three peaks")
        b.step([Flash(spots[0], color=FOCUS, flash_radius=0.4), FadeIn(spots[0])], t=0.7, cue="any of which")
        b.step([Flash(spots[1], color=FOCUS, flash_radius=0.4), FadeIn(spots[1])], t=0.7, cue="might be the highest")
        b.step([Flash(spots[2], color=FOCUS, flash_radius=0.4), FadeIn(spots[2])], t=0.7, cue="Now think about the tool")

        # ---- 3. marginal analysis against the package
        c3 = g3_cube(1.0, 34)
        for lab in c3.lab.values():
            lab.set_opacity(1)
        marg = text("marginal analysis: judge each change\non its own, adopt it if it pays", 28, MUTED, line_spacing=0.85)
        nothing = text("at a local optimum, every time: change nothing", 28, MUTED)
        pack = MathTex("16", "-", "10", "=", "+6", font_size=64, color=MUTED)
        pack_l = text("the package", LABEL, MUTED)
        step_ = MathTex("9", "-", "10", "=", "-1", font_size=64, color=MUTED)
        step_l = text("best single step: suppliers alone", LABEL, MUTED)
        go = VGroup(icon("check", 0.8, MUTED), text("the package says go", BODY, MUTED)).arrange(RIGHT, buff=0.25)
        stop = VGroup(icon("hand-stop", 0.8, MUTED), text("every step says stop", BODY, MUTED)).arrange(RIGHT, buff=0.25)
        right3 = VGroup(marg, nothing, VGroup(pack, pack_l).arrange(RIGHT, buff=0.4, aligned_edge=DOWN),
                        VGroup(step_, step_l).arrange(RIGHT, buff=0.4, aligned_edge=DOWN), go, stop) \
            .arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        third = g3_place(st, VGroup(c3, right3).arrange(RIGHT, buff=0.7))
        jump = g3_jump(c3)
        g3_own(st, jump)
        b.step(third + [Create(VGroup(*c3.edge.values())), FadeIn(VGroup(*c3.dot.values())),
                        FadeIn(VGroup(*c3.lab.values())), FadeIn(c3.ford), FadeIn(c3.toyota), FadeIn(c3.axis),
                        FadeIn(right3)], t=1.3)
        b.step([FadeToColor(marg, WHITE)], t=1.0, cue="marginal analysis")
        b.step([FadeToColor(nothing, BROKEN)] + [FadeToColor(c3.edge[((0, 0, 0), v)], BROKEN) for v in nf[1:]],
               t=1.2, cue="At a local optimum that tool gives")
        b.step([Indicate(c3.dot[(0, 0, 0)], color=FOCUS, scale_factor=2.5),
                Indicate(c3.dot[(1, 1, 1)], color=FOCUS, scale_factor=2.5)], t=1.2,
               cue="Marginal analysis cannot tell a local peak")
        b.step([GrowArrow(jump)], t=1.0, cue="The right comparison is between packages")
        b.step([FadeToColor(pack_l, WHITE), FadeToColor(pack[0], KEEP)], t=0.9, cue="the profit of the whole Toyota corner")
        b.step([FadeToColor(pack[2], WHITE)], t=0.8, cue="minus the profit of the whole Ford corner")
        b.step([FadeToColor(pack, KEEP)], t=1.0, cue="Sixteen minus ten")
        b.step([FadeToColor(step_l, WHITE), FadeToColor(c3.edge[((0, 0, 0), (0, 0, 1))], FOCUS)], t=1.2,
               cue="the best single step, suppliers alone")
        b.step([FadeToColor(step_, BROKEN)], t=1.0, cue="nine minus ten")
        b.step([FadeToColor(go, KEEP), Indicate(jump, color=KEEP)], t=1.0, cue="The package says go")
        b.step([FadeToColor(stop, BROKEN)], t=1.0, cue="Every step says stop")

        # ---- 4. why change comes in lumps
        plant = actor("building-factory-2", "a new plant", 2.3, MUTED)
        leader = actor("user-star", "a new leader", 2.3, MUTED)
        crisis = actor("alert-triangle", "a crisis", 2.3, MUTED)
        partner = actor("heart-handshake", "a partner with\nthe whole system", 2.3, MUTED)
        top = VGroup(plant, leader, crisis, partner).arrange(RIGHT, buff=1.1)
        lump = text("change arrives in lumps", HEAD, WHITE).next_to(top, UP, buff=0.4)
        bench = actor("clipboard-check", "benchmarking\none practice at a time", 1.8, MUTED)
        marg2 = actor("trending-down", "marginal analysis on\na function with two peaks", 1.8, MUTED)
        whole = actor("arrow-big-up", "the change has to come whole", 1.8, MUTED)
        low = VGroup(bench, marg2, whole).arrange(RIGHT, buff=1.4)
        pic4 = VGroup(VGroup(lump, top), low).arrange(DOWN, buff=0.9)
        fourth = g3_place(st, pic4)
        mark_x = badge(bench.pic, "x", BROKEN)
        g3_own(st, mark_x)
        b.step(fourth + [Create(VGroup(*[a.pic for a in (plant, leader, crisis, partner, bench, marg2, whole)]),
                                lag_ratio=0.1),
                         *[FadeIn(a.cap) for a in (plant, leader, crisis, partner, bench, marg2, whole)], FadeIn(lump)],
               t=1.5)
        b.step([FadeToColor(plant, OBJ)], t=0.7, cue="a new plant")
        b.step([FadeToColor(leader, OBJ)], t=0.7, cue="a new leader")
        b.step([FadeToColor(crisis, OBJ)], t=0.7, cue="or a crisis")
        b.step([FadeToColor(bench, WHITE), Create(mark_x)], t=1.2,
               cue="Why benchmarking one practice at a time")
        b.step([Indicate(bench, color=FOCUS)], t=1.0, cue="Not because managers are foolish")
        b.step([FadeToColor(marg2, BROKEN)], t=1.1, cue="Because they are doing marginal analysis")
        b.step([Indicate(bench, color=FOCUS)], t=1.0, cue="A firm that judges every change")
        b.step([Indicate(marg2, color=FOCUS)], t=1.0, cue="never starts the climb")
        b.step([FadeToColor(whole, KEEP)], t=1.1, cue="The change has to come whole")
        b.step([FadeToColor(partner, KEEP), Indicate(partner, color=KEEP)], t=1.2, cue="Or from a partner")
        b.run()


class BeatNUMMI(Scene):
    """Fremont again: the whole system at once, the numbers, the failed spread, the jump, the end. 6 pictures, 122 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNUMMI")

        # ---- 1. the old Fremont crew, and what Toyota brought back with them
        plant = drift(photo("fremont-plant", width=6.6), zoom=1.05, seconds=26)
        quote = text("\"the worst workforce in the\nAmerican car industry\"", 34, MUTED, line_spacing=0.85)
        who = text("a union official who helped rehire them", LABEL, MUTED)
        jit = actor("clock", "just in time", 1.5, MUTED)
        teams = actor("users", "the teams", 1.5, MUTED)
        cord = actor("bell-ringing", "the cord", 1.5, MUTED)
        train = actor("school", "the training", 1.5, MUTED)
        four = VGroup(jit, teams, cord, train).arrange_in_grid(2, 2, buff=0.5)
        whole = text("the whole system, at once", BODY, MUTED)
        right = VGroup(VGroup(quote, who).arrange(DOWN, buff=0.2, aligned_edge=LEFT), whole, four) \
            .arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        first = g3_place(st, Group(plant, right).arrange(RIGHT, buff=0.7))

        b.step(first + [FadeIn(plant), FadeIn(right)], t=1.3)
        b.step([FadeToColor(quote, WHITE)], t=0.9, cue="Remember who these workers were")
        b.step([FadeToColor(who, WHITE)], t=0.9, cue="A union official who helped rehire them")
        b.step([FadeToColor(quote, BROKEN), Indicate(quote, color=BROKEN)], t=1.1, cue="the worst workforce in the American")
        b.step([Circumscribe(plant.frame, color=FOCUS)], t=1.2, cue="Those were the people Toyota hired back")
        b.step([Indicate(jit, color=BROKEN)], t=1.0, cue="to adopt one practice")
        b.step([Indicate(plant.frame, color=BROKEN)], t=1.0, cue="measure the result")
        b.step([Indicate(teams, color=BROKEN)], t=1.0, cue="and then consider the next")
        b.step([FadeToColor(whole, KEEP)], t=1.0, cue="It brought the whole system at once")
        b.step([FadeToColor(jit, OBJ)], t=0.6, cue="just in time")
        b.step([FadeToColor(teams, OBJ)], t=0.6, cue="the teams")
        b.step([FadeToColor(cord, OBJ)], t=0.6, cue="the cord")
        b.step([FadeToColor(train, OBJ)], t=0.6, cue="the training")

        # ---- 2. on the cube it is a jump; the numbers we started with
        c2 = g3_cube(0.85, 30)
        for lab in c2.lab.values():
            lab.set_opacity(1)
        h_head = text("assembly hours per car", LABEL, MUTED)
        d_head = text("defects per 100 cars", LABEL, MUTED)
        hours = bars([31, 19, 16], ["GM", "NUMMI", "Takaoka"], [BROKEN, KEEP, OBJ], height=3.4, width=1.0, gap=0.75)
        defects = bars([135, 45, 45], ["GM", "NUMMI", "Takaoka"], [BROKEN, KEEP, OBJ], height=3.4, width=1.0, gap=0.75)
        gh = VGroup(hours, h_head).arrange(DOWN, buff=0.35)
        gd = VGroup(defects, d_head).arrange(DOWN, buff=0.35)
        second = g3_place(st, VGroup(c2, gh, gd).arrange(RIGHT, buff=0.7, aligned_edge=DOWN))
        jump = g3_jump(c2)
        walk = [g3_path(c2, [0, 1, 2], MUTED, 4)]
        g3_own(st, jump, *walk)
        parts = lambda g: [x for k in range(3) for x in (g.bar[k], g.value[k], g.label[k])]
        b.step(second + [Create(VGroup(*c2.edge.values())), FadeIn(VGroup(*c2.dot.values())),
                         FadeIn(VGroup(*c2.lab.values())), FadeIn(c2.ford), FadeIn(c2.toyota), FadeIn(c2.axis),
                         Create(hours.base), Create(defects.base), FadeIn(h_head), FadeIn(d_head),
                         *[FadeIn(g.label[k]) for g in (hours, defects) for k in range(3)]], t=1.3)
        b.step([Create(walk[0])], t=1.2, cue="not a walk along the edges")
        b.step([FadeOut(walk[0]), GrowArrow(jump)], t=1.1, cue="It is a jump")
        b.step([Indicate(h_head, color=FOCUS)], t=0.8, cue="Assembly hours per car")
        b.step([GrowFromEdge(hours.bar[0], DOWN), FadeIn(hours.value[0])], t=0.9, cue="thirty-one at a comparable GM plant")
        b.step([GrowFromEdge(hours.bar[1], DOWN), FadeIn(hours.value[1])], t=0.9, cue="nineteen at NUMMI")
        b.step([GrowFromEdge(hours.bar[2], DOWN), FadeIn(hours.value[2])], t=0.9, cue="sixteen at Toyota's Takaoka plant")
        b.step([Indicate(d_head, color=FOCUS)], t=0.8, cue="Defects per hundred cars")
        b.step([GrowFromEdge(defects.bar[0], DOWN), FadeIn(defects.value[0])], t=0.9, cue="a hundred and thirty-five")
        b.step([GrowFromEdge(defects.bar[1], DOWN), FadeIn(defects.value[1]),
                GrowFromEdge(defects.bar[2], DOWN), FadeIn(defects.value[2])], t=1.1, cue="forty-five and forty-five")

        # ---- 3. GM tries to spread it
        nummi = actor("building-factory-2", "NUMMI", 2.8, KEEP)
        others = VGroup(*[actor("building-factory-2", f"GM plant", 1.6, MUTED) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.5)
        late = text("by the late 1990s: lean production still not in the rest of its US plants", 28, MUTED)
        learned = text("GM's managers learned a great deal at NUMMI", 30, MUTED)
        row3 = VGroup(nummi, others).arrange(RIGHT, buff=3.0)
        third = g3_place(st, VGroup(learned, row3, late).arrange(DOWN, buff=0.6))
        spread = [flow(nummi.pic, o.pic, colour=OBJ) for o in others]
        marks = [badge(o.pic, "x", BROKEN) for o in others]
        g3_own(st, *[s_.arrow for s_ in spread], *marks)
        b.step(third + [Create(nummi.pic), FadeIn(nummi.cap), *[Create(o.pic) for o in others],
                        *[FadeIn(o.cap) for o in others], FadeIn(learned), FadeIn(late)], t=1.3)
        b.step([FadeToColor(learned, WHITE), Indicate(nummi.pic, color=FOCUS)], t=1.1,
               cue="managers learned a great deal at NUMMI")
        b.step([GrowArrow(s_.arrow) for s_ in spread], t=1.3, cue="tried to spread the Toyota system")
        b.step([Create(m_) for m_ in marks], t=1.2, cue="proved largely unsuccessful")
        b.step([FadeToColor(late, BROKEN)], t=1.0, cue="By the late 1990s")
        b.step([Indicate(others, color=FOCUS)], t=0.8, cue="to the rest of its plants")

        # ---- 4. the red paths, and the jump in Brazil
        c4 = g3_cube(0.95, 32)
        for lab in c4.lab.values():
            lab.set_opacity(1)
        t1 = text("each plant adopts something,\nmeasures it, and finds itself\nin the valley", 28, MUTED, line_spacing=0.85)
        t2 = text("Brazil: GM managers trained at NUMMI,\nnew plants, new teams,\nthe whole system at once", 28, MUTED, line_spacing=0.85)
        t3 = text("a jump, not a walk", HEAD, MUTED)
        right4 = VGroup(t1, t2, t3).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fourth = g3_place(st, VGroup(c4, right4).arrange(RIGHT, buff=0.8))
        reds = [g3_path(c4, o) for o in ([0, 1], [1, 2], [2, 0])]
        jump4 = g3_jump(c4)
        g3_own(st, jump4, *reds)
        b.step(fourth + [Create(VGroup(*c4.edge.values())), FadeIn(VGroup(*c4.dot.values())),
                         FadeIn(VGroup(*c4.lab.values())), FadeIn(c4.ford), FadeIn(c4.toyota), FadeIn(c4.axis),
                         FadeIn(right4)], t=1.1)
        b.step([Create(r) for r in reds], t=1.6, cue="those are the red paths")
        b.step([FadeToColor(t1, WHITE)], t=1.0, cue="Each plant adopts something")
        b.step([Indicate(VGroup(*reds), color=FOCUS)], t=1.0, cue="finds itself in the valley")
        b.step([FadeToColor(t2, WHITE)], t=1.1, cue="GM managers who had been trained at NUMMI")
        b.step([Indicate(t2, color=FOCUS)], t=1.0, cue="unionised factories in Brazil")
        b.step([FadeToColor(t2, KEEP)], t=1.0, cue="New plants, new teams")
        b.step([GrowArrow(jump4), FadeToColor(t3, KEEP)], t=0.9, cue="A jump, not a walk")

        # ---- 5. the end of NUMMI
        plant5 = drift(photo("fremont-plant", width=7.0), zoom=1.05, seconds=14)
        e1 = VGroup(icon("flag", 0.9, MUTED), text("2009: GM pulled out of the venture", 32, MUTED)).arrange(RIGHT, buff=0.3)
        e2 = VGroup(icon("calendar-event", 0.9, MUTED), text("1 April 2010: the last car,\na red Toyota Corolla", 32, MUTED, line_spacing=0.85)).arrange(RIGHT, buff=0.3)
        e0 = text("NUMMI ended after GM's bankruptcy", 32, MUTED)
        car = icon("car", 1.2, BROKEN)
        ends = VGroup(e0, e1, e2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fifth = g3_place(st, Group(plant5, ends).arrange(RIGHT, buff=0.8))
        car.next_to(e2, RIGHT, buff=0.4)
        g3_own(st, car)
        b.step(fifth + [FadeIn(plant5), FadeIn(ends)], t=1.0)
        b.step([FadeToColor(e0, WHITE)], t=0.9, cue="NUMMI itself ended")
        b.step([FadeToColor(e1, WHITE), Indicate(e1[0], color=FOCUS)], t=1.0, cue="GM pulled out of the venture")
        b.step([FadeToColor(e2, WHITE), FadeIn(car, shift=LEFT * 0.4)], t=1.1, cue="on the first of April")
        b.step([FadeToColor(car, BROKEN), Indicate(car, color=BROKEN)], t=1.0, cue="a red Toyota Corolla")

        # ---- 6. causal ambiguity is real, but the cube says something stronger
        c6 = g3_cube(0.85, 30)
        for lab in c6.lab.values():
            lab.set_opacity(1)
        amb = VGroup(icon("question-mark", 1.4, MUTED), text("Cabral: causal ambiguity\ntoo many factors to know\nwhich ones matter", 30, MUTED, line_spacing=0.85)) \
            .arrange(RIGHT, buff=0.4)
        real = text("that is real", BODY, MUTED)
        strong = text("but the cube says something stronger:\neven a rival who knew every factor\nand the exact value of each", 28, MUTED, line_spacing=0.85)
        lose = text("would lose money adopting them one at a time", BODY, MUTED)
        right6 = VGroup(amb, real, strong, lose).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        sixth = g3_place(st, VGroup(right6, c6).arrange(RIGHT, buff=0.8))
        b.step(sixth + [Create(VGroup(*c6.edge.values())), FadeIn(VGroup(*c6.dot.values())),
                        FadeIn(VGroup(*c6.lab.values())), FadeIn(c6.ford), FadeIn(c6.toyota), FadeIn(c6.axis),
                        FadeIn(right6)], t=1.3)
        b.step([FadeToColor(amb, WHITE)], t=1.1, cue="Cabral explains the difficulty")
        b.step([Indicate(amb[1], color=FOCUS)], t=1.0, cue="too many factors")
        b.step([FadeToColor(real, KEEP)], t=0.8, cue="That is real")
        b.step([FadeToColor(strong, WHITE), Indicate(c6.dot[(1, 1, 1)], color=KEEP, scale_factor=2.5)], t=1.2,
               cue="But the cube says something stronger")
        b.step([Indicate(strong, color=FOCUS)], t=1.0, cue="Even a rival who knew every factor")
        b.step([FadeToColor(lose, BROKEN)] + [FadeToColor(c6.edge[((0, 0, 0), v)], BROKEN) for v in nf_[1:]],
               t=1.3, cue="would lose money")
        b.run()


nf_ = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]


class BeatClose(Scene):
    """The thesis restated: yes, organisation matters; five results; two lines; the cube; the homework. 5 pictures, 119 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatClose")

        # ---- 1. Fremont: yes, it matters
        plant = drift(photo("fremont-plant", width=6.6), zoom=1.05, seconds=14)
        q = text("Does organisation matter?", HEAD, MUTED)
        same = text("Fremont: the same people, two systems", 30, MUTED)
        hrs = VGroup(text("hours per car", 30, MUTED), text("31", NUMBER, MUTED), icon("arrow-right", 0.7, MUTED),
                     text("19", NUMBER, MUTED)).arrange(RIGHT, buff=0.4)
        dfx = VGroup(text("defects per 100 cars", 30, MUTED), text("135", NUMBER, MUTED), icon("arrow-right", 0.7, MUTED),
                     text("45", NUMBER, MUTED)).arrange(RIGHT, buff=0.4)
        yes = text("Yes. It matters.", NUMBER, MUTED)
        right = VGroup(q, same, hrs, dfx, yes).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        first = g3_place(st, Group(plant, right).arrange(RIGHT, buff=0.7))
        b.step(first + [FadeIn(plant), FadeIn(right), FadeToColor(q, WHITE)], t=1.2)
        b.step([FadeToColor(same, WHITE), Circumscribe(plant.frame, color=FOCUS)], t=1.2, cue="the same people, building cars under two systems")
        b.step([FadeToColor(hrs, OBJ), Circumscribe(hrs, color=FOCUS)], t=1.2, cue="more than half in hours")
        b.step([FadeToColor(dfx, OBJ), Circumscribe(dfx, color=FOCUS)], t=1.2, cue="three to one")
        b.step([FadeToColor(yes, KEEP), Indicate(yes, color=KEEP)], t=0.7, cue="Yes. It matters")

        # ---- 2. the five results of the lecture
        spec = [("building-factory-2", "a moving line pays", r"q>\frac{F_L-F_0}{c_0-c_L}"),
                ("coins", "an efficiency wage", r"\frac{e'(w)\,w}{e(w)}=1"),
                ("layout-grid", "number of models", r"n^*=\frac{a\,q}{F}"),
                ("arrows-shuffle", "a choice rises with its environment", r"\frac{dx^*}{dt}=-\frac{f_{xt}}{f_{xx}}"),
                ("trending-up", "two complements: the multiplier", r"\frac{1}{1-(b/c)^2}")]
        rows = []
        for n, lab, f in spec:
            rows.append(VGroup(icon(n, 0.8, MUTED), text(lab, 28, MUTED), MathTex(f, font_size=46, color=MUTED)))
        for k, r_ in enumerate(rows):          # three columns: icon, words, formula
            y = -1.25 * k                      # a fraction is 1.1 tall: at 1.1 apart they touched
            r_[0].move_to([0, y, 0])
            r_[1].move_to([0.7, y, 0], aligned_edge=LEFT)
            r_[2].move_to([7.4, y, 0], aligned_edge=LEFT)
        second = g3_place(st, VGroup(*rows))
        lit = [FOCUS, FOCUS, FOCUS, FOCUS, KEEP]
        cues = ["Today you derived five results", "A moving line pays above q bar", "An efficiency wage sets the elasticity",
                "The number of models", "A choice rises with its environment", "two complements respond with a multiplier"]
        b.step(second + [FadeIn(VGroup(*rows))], t=1.0)
        b.step([Indicate(VGroup(*rows), color=FOCUS, scale_factor=1.03)], t=1.0, cue=cues[0])
        for k in range(5):
            b.step([FadeToColor(rows[k], WHITE if k < 4 else KEEP), Indicate(rows[k][2], color=FOCUS)], t=1.0, cue=cues[k + 1])

        # ---- 3. why a good organisation is hard to copy: two lines
        px = actor("arrows-shuffle", "x", 1.5, MUTED)
        py = actor("users", "y", 1.5, MUTED)
        pair = VGroup(px, py).arrange(RIGHT, buff=2.0)
        link = DoubleArrow(px.pic.get_right(), py.pic.get_left(), buff=0.15, color=MUTED, stroke_width=5)
        ups = VGroup(Arrow(px.pic.get_top() + UP * 0.1, px.pic.get_top() + UP * 1.0, buff=0, color=MUTED, stroke_width=8),
                     Arrow(py.pic.get_top() + UP * 0.1, py.pic.get_top() + UP * 1.0, buff=0, color=MUTED, stroke_width=8))
        h1 = text("1. Complements move together", 32, MUTED)
        s1 = text("when the environment favours one practice,\nall its complements follow, and further\nthan any one of them would alone", 26, MUTED, line_spacing=0.85)
        leftp = VGroup(h1, VGroup(pair, link, ups), s1).arrange(DOWN, buff=0.5)
        curve = ParametricFunction(
            lambda u: np.array([u, 1.0 * np.exp(-((u + 1.7) / 0.7) ** 2) + 1.6 * np.exp(-((u - 1.7) / 0.7) ** 2), 0]),
            t_range=[-3.2, 3.2], color=MUTED, stroke_width=7)
        base = Line(curve.get_start(), curve.get_end(), color=GREY_D, stroke_width=3)
        fp = Dot(curve.get_point_from_function(-1.7), color=MUTED, radius=0.14)
        tp = Dot(curve.get_point_from_function(1.7), color=MUTED, radius=0.14)
        h2 = text("2. The road between runs through a valley", 32, MUTED)
        s2 = text("a practice is worth the least exactly\nwhere its complements are missing", 26, MUTED, line_spacing=0.85)
        rightp = VGroup(h2, VGroup(base, curve, fp, tp), s2).arrange(DOWN, buff=0.5)
        third = g3_place(st, VGroup(leftp, rightp).arrange(RIGHT, buff=1.0))
        walker = Dot(curve.get_point_from_function(-1.7), color=FOCUS, radius=0.16)
        g3_own(st, walker)
        b.step(third + [FadeIn(leftp), FadeIn(rightp), Create(curve)], t=1.3)
        b.step([Indicate(VGroup(leftp, rightp), color=FOCUS, scale_factor=1.02)], t=1.1, cue="why a good organisation is so hard")
        b.step([FadeToColor(h1, WHITE), FadeToColor(pair, OBJ)], t=1.0, cue="One. Complements move together")
        b.step([FadeToColor(ups[0], KEEP), Indicate(px.pic, color=FOCUS)], t=1.0, cue="When the environment favours one practice")
        b.step([FadeToColor(ups[1], KEEP), FadeToColor(link, KEEP), FadeToColor(s1, WHITE)], t=1.0, cue="all its complements follow")
        b.step([Indicate(ups, color=FOCUS, scale_factor=1.5)], t=1.0, cue="further than any one of them")
        b.step([FadeToColor(h2, WHITE), FadeToColor(curve, WHITE), FadeToColor(fp, MUTED)], t=1.0, cue="Two. The road between two coherent systems")
        b.step([FadeIn(walker), MoveAlongPath(walker, curve)], t=1.2, cue="runs through a valley")
        b.step([FadeToColor(s2, BROKEN), FadeToColor(tp, KEEP), FadeToColor(fp, KEEP)], t=1.0, cue="because a practice is worth the least")
        b.step([Flash(curve.get_point_from_function(0), color=BROKEN, flash_radius=0.5)], t=0.9, cue="exactly where its complements are missing")

        # ---- 4. the picture to keep
        c4 = g3_cube(1.1, 38)
        for lab in c4.lab.values():
            lab.set_opacity(1)
        leg1 = text("red: every road along the edges dips below ten", 28, MUTED)
        leg2 = text("green: one jump through the middle", 28, MUTED)
        leg = VGroup(leg1, leg2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fourth = g3_place(st, VGroup(c4, leg).arrange(RIGHT, buff=0.8))
        reds = [g3_path(c4, o) for o in ([0, 1, 2], [1, 0, 2], [2, 0, 1])]
        jump = g3_jump(c4)
        g3_own(st, jump, *reds)
        b.step(fourth + [Create(VGroup(*c4.edge.values())), FadeIn(VGroup(*c4.dot.values())),
                         FadeIn(VGroup(*c4.lab.values())), FadeIn(c4.ford), FadeIn(c4.toyota), FadeIn(c4.axis),
                         FadeIn(leg)], t=1.2)
        b.step([Indicate(c4.dot[(0, 0, 0)], color=FOCUS, scale_factor=2.5), Indicate(c4.lab[(0, 0, 0)], color=FOCUS)], t=1.0,
               cue="Ford's corner at the bottom")
        b.step([Indicate(c4.dot[(1, 1, 1)], color=FOCUS, scale_factor=2.5), Indicate(c4.lab[(1, 1, 1)], color=FOCUS)], t=1.0,
               cue="Toyota's at the top")
        b.step([Create(r_) for r_ in reds] + [FadeToColor(leg1, BROKEN)], t=1.4, cue="The red paths along the edges")
        b.step([Indicate(VGroup(*reds), color=FOCUS)], t=1.0, cue="every one dipping below ten")
        b.step([GrowArrow(jump), FadeToColor(leg2, KEEP)], t=1.1, cue="And one green arrow")

        # ---- 5. before next class, over the Fremont plant
        plant5 = drift(photo("fremont-plant", width=6.2), zoom=1.06, seconds=40)
        r1 = VGroup(icon("books", 0.7, MUTED), text("Milgrom and Roberts: ch. 1, pp. 2-18;\nch. 4, complementarities, pp. 108-113", 26, MUTED, line_spacing=0.85)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(icon("book-2", 0.7, MUTED), text("Cabral: section 3.5", 26, MUTED)).arrange(RIGHT, buff=0.3)
        r3 = VGroup(icon("pencil", 0.7, MUTED), text("M&R food for thought 1-3, p. 18;\nCabral exercises 1.1 and 3.14", 26, MUTED, line_spacing=0.85)).arrange(RIGHT, buff=0.3)
        warn = VGroup(icon("alert-triangle", 0.7, MUTED), text("a best practice: ask what it is a complement of.\nCopied without them, it is not the same practice.", 26, MUTED, line_spacing=0.85)).arrange(RIGHT, buff=0.3)
        nxt = VGroup(icon("scale", 0.7, MUTED), text("Next time: bargaining", 30, MUTED)).arrange(RIGHT, buff=0.3)
        deal = VGroup(icon("user", 0.8, MUTED), icon("coins", 0.8, MUTED), icon("user", 0.8, MUTED)).arrange(RIGHT, buff=0.5)
        reads = VGroup(r1, r2, r3, warn, nxt, deal).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        fifth = g3_place(st, Group(plant5, reads).arrange(RIGHT, buff=0.7))
        b.step(fifth + [FadeIn(plant5), FadeIn(reads)], t=1.2)
        b.step([FadeToColor(r1, WHITE)], t=0.9, cue="Before next class, read Milgrom")
        b.step([Indicate(r1, color=FOCUS)], t=1.0, cue="chapter one, pages two to eighteen")
        b.step([Indicate(r1[1], color=FOCUS)], t=1.0, cue="the section on complementarities")
        b.step([FadeToColor(r2, WHITE)], t=0.9, cue="Then Cabral, section three point five")
        b.step([FadeToColor(r3, WHITE)], t=0.9, cue="Try Milgrom and Roberts' food for thought")
        b.step([Indicate(r3, color=FOCUS)], t=1.0, cue="and Cabral's exercises")
        b.step([FadeToColor(warn, BROKEN)], t=1.0, cue="And keep the warning")
        b.step([Indicate(warn, color=FOCUS)], t=1.0, cue="Whenever someone shows you a best practice")
        b.step([Indicate(warn[1], color=FOCUS)], t=1.0, cue="A practice copied without its complements")
        b.step([FadeToColor(nxt, KEEP), Indicate(nxt, color=KEEP)], t=1.2, cue="Next time: bargaining")
        b.step([FadeToColor(deal, WHITE), Indicate(deal[0], color=FOCUS), Indicate(deal[2], color=FOCUS)], t=1.2,
               cue="two parties have to agree")
        b.step([FadeToColor(deal[1], FOCUS), Indicate(deal[1], color=FOCUS, scale_factor=1.5)], t=1.2,
               cue="they can only create together")
        b.run()
