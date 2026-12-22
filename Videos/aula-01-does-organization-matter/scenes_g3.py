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
        b.step([FadeOut(none), FadeToColor(must, KEEP), Later(lambda: turn(1.0))], t=1.4,
               cue="That is also what keeps")
        b.step([Indicate(for_x[-1][2][6:], color=FOCUS), Indicate(for_y[-1][2][6:], color=FOCUS),
                Indicate(det[2], color=FOCUS)], t=1.0, cue="the denominator of both formulas")
        b.run()
