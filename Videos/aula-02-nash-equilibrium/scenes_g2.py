"""Lecture 2, group 2: Cournot and Bertrand, from best responses to the mixed-strategy set-up.

Walk:    layoutcheck . --file scenes_g2.py --scene BeatCournotBR
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g2.py BeatCournotBR
Models:  explainer-art model models/cournot-response.sculta --into . --no-base
         (the g2 clips draw their own floor; g2_clip() refuses frames rendered with the plate)
"""
from scenes_common import *

# ---- scenes ----


def g2_clip(name, width):
    """A Sculta clip whose script draws its own floor, so it is rendered with --no-base.

    name:  the model's name under build/models/.   width: scene units.
    Raises ValueError if the frames were rebuilt with the round plate: the picture would be
    a small model on a large disc, and every label placed with g2_under() would be off.
    """
    clip = model(name, width=width, loop=False)
    if clip.width < 2.4 * clip.height:
        raise ValueError(f"{name}: frames were rendered with the plate. Rebuild them with: "
                         f"explainer-art model models/{name}.sculta --into . --no-base")
    return clip


def g2_under(clip, share, below=0.0):
    """The point `below` units under a g2 clip, at `share` (0-1) of its width.

    The clip's floor spans the picture's whole width, so a part built at x on a floor from
    -L to L sits at share (x + L) / 2L: measured from the model, not judged by eye.
    """
    return clip.get_corner(DL) + RIGHT * share * clip.width + DOWN * below


def g2_counter(value, colour, size=NUMBER):
    """A whole number that can count (see g2_count) and stays centred as it changes width."""
    return DecimalNumber(value, num_decimal_places=0, font_size=size, color=colour,
                         edge_to_fix=ORIGIN)


def g2_count(number, a, b):
    """Count a g2_counter from a to b over one step, at the constant speed of a Run."""
    return ChangingDecimal(number, lambda s: a + (b - a) * s, rate_func=linear)


def g2_cournot(size=5.0):
    """The Cournot chart of the old scenes: firm 1's output across, firm 2's up, 0 to 95.

    Returns (ax, chart). chart.xlab and chart.ylab are the axis titles and chart.tick[axis,
    value] the tick numbers (45 and 90 on "x" and "y"), so each lights up on its own cue.
    """
    ax, chart = axes_panel([0, 95, 15], [0, 95, 15], width=size, height=size)
    chart.tick = {}
    for v in (45, 90):
        chart.tick["x", v] = text(str(v), LABEL, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.18)
        chart.tick["y", v] = text(str(v), LABEL, GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.18)
    chart.xlab = VGroup(text("firm 1's output", LABEL, ROW), eq("q_1", 38, ROW)) \
        .arrange(RIGHT, buff=0.15).next_to(ax.x_axis, DOWN, buff=0.62)
    chart.ylab = VGroup(text("firm 2's output", LABEL, COL), eq("q_2", 38, COL)) \
        .arrange(RIGHT, buff=0.15).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.78)
    chart.add(*chart.tick.values(), chart.xlab, chart.ylab)
    return ax, chart


class BeatCournotBR(Scene):
    """Firm i's best response: derived beside the two firms, checked in 3D, then drawn.
    Three pictures, 117 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotBR")

        # ---- 1. two firms ship to one market: the general case, derived beside them
        firm_i = actor("building-factory-2", "firm i", 2.3, MUTED)
        firm_j = actor("building-factory-2", "firm j", 2.3, MUTED)
        cost = VGroup(text("marginal cost", BODY, GREY_A), eq("c", 46, GREY_A)) \
            .arrange(RIGHT, buff=0.15)
        firms = VGroup(firm_i, cost, firm_j).arrange(DOWN, buff=0.45)
        market = actor("building-store", "the market", 2.6, WHITE)
        sellers = VGroup(firms, market).arrange(RIGHT, buff=2.2)
        price = eq("P = a - bQ", 52, FOCUS).next_to(market.pic, UP, buff=0.35)
        ship_i, ship_j = flow(firm_i, market, colour=MUTED), flow(firm_j, market, colour=MUTED)
        q_i = eq("q_i", 50, ROW).next_to(ship_i.arrow.point_from_proportion(0.3), UR, buff=0.3)
        q_j = eq("q_j", 50, COL).next_to(ship_j.arrow.point_from_proportion(0.3), DR, buff=0.3)

        profit = MathTex(r"\pi_i", "=", r"\big(a-c-b\,(", "q_i", "+", "q_j", r")\big)", r"\,q_i",
                         font_size=50)
        foc = MathTex("a-c", "-", "2b", "q_i", "-", "b", "q_j", "=", "0", font_size=52)
        solved = MathTex("q_i", "=", r"\frac{a-c}{2b}", "-", r"\tfrac12", "q_j", font_size=52)
        best = MathTex("q_i", "=", "q^m", "-", r"\tfrac12", "q_j", font_size=60)
        hax, hill = axes_panel([0, 4, 4], [0, 3, 3], width=3.7, height=2.0)
        hump = hax.plot(lambda q: 2.6 - 0.62 * (q - 2) ** 2, x_range=[0.05, 3.95], color=ROW,
                        stroke_width=5)
        peak = Dot(hax.c2p(2, 2.6), color=FOCUS, radius=0.09)
        drop = DashedLine(hax.c2p(2, 0), hax.c2p(2, 2.6), color=FOCUS)
        hx = eq("q_i", 40, ROW).next_to(hax.x_axis, RIGHT, buff=0.12)
        hy = eq(r"\pi_i", 40).next_to(hax.y_axis, UP, buff=0.1)
        curved = MathTex(r"\frac{\partial^2\pi_i}{\partial q_i^2}", "=", "-2b", "<", "0",
                         font_size=44).next_to(hill, RIGHT, buff=0.7)
        hill_all = VGroup(hill, hump, peak, drop, hx, hy, curved)
        whole = Rectangle(width=6.2, height=0.7, color=GREY_B, stroke_width=3)
        rival = Rectangle(width=2.4, height=0.7, stroke_width=0, fill_color=COL,
                          fill_opacity=0.9).align_to(whole, RIGHT)
        mine = Rectangle(width=1.9, height=0.7, stroke_width=0, fill_color=ROW,
                         fill_opacity=0.9).align_to(whole, LEFT)
        left_over = Brace(Line(whole.get_corner(DL), whole.get_corner(DL) + RIGHT * 3.8), DOWN)
        over_cap = text("the demand the rival leaves over", LABEL, GREY_A) \
            .next_to(left_over, DOWN, buff=0.12)
        bar = VGroup(whole, rival, mine, left_over, over_cap,
                     eq("q_j", 44, COL).next_to(rival, UP, buff=0.14),
                     eq("q_i", 44, ROW).next_to(mine, UP, buff=0.14))
        algebra = VGroup(profit, foc, hill_all).arrange(DOWN, buff=0.55)
        solved.move_to(foc)
        best.move_to(foc)
        bar.move_to(hill_all)
        first = st.place("full", VGroup(VGroup(sellers, price, ship_i, ship_j, q_i, q_j),
                                        VGroup(algebra, solved, best, bar))
                         .arrange(RIGHT, buff=0.9))
        crates_i = stream(ship_i, n=3, period=4.5, token=icon("package", 0.6, ROW))
        crates_j = stream(ship_j, n=3, period=4.5, token=icon("package", 0.6, COL), phase=1 / 6)

        b.step(first + [Create(firm_i.pic), Create(firm_j.pic), Create(market.pic),
                        FadeIn(firm_i.cap), FadeIn(firm_j.cap), FadeIn(market.cap),
                        GrowArrow(ship_i.arrow), GrowArrow(ship_j.arrow)], t=1.4)
        b.step(st.add_to("full", crates_i) + st.add_to("full", crates_j), t=0.6,
               cue="first find each firm's")
        b.step(st.show("title", title("Firm i's best response"))
               + [Indicate(firm_i.pic, color=FOCUS)], t=0.8, cue="best response")
        b.step([Write(price)], t=1.0, cue="inverse demand")
        b.step([FadeIn(cost, shift=UP * 0.2)], t=0.7, cue="marginal cost c")
        b.step([FadeToColor(firm_j, COL), FadeToColor(ship_j, COL), Write(q_j)], t=0.8,
               cue="Given q j")
        b.step([FadeToColor(firm_i, ROW), FadeToColor(ship_i, ROW), Write(q_i)], t=0.8,
               cue="chooses q i")
        b.step([Write(profit[:7])], t=1.6, cue="to maximise")
        b.step([Write(profit[7])], t=0.6, cue="all times q i")
        b.step([Indicate(profit[3], color=FOCUS), Indicate(profit[7], color=FOCUS)], t=1.0,
               cue="Differentiate with respect to")
        b.step([Write(foc[0])], t=0.8, cue="a minus c")
        b.step([Write(foc[1:4])], t=0.8, cue="two b q i")
        b.step([Write(foc[4:7])], t=0.8, cue="minus b q j")
        b.step([Write(foc[7:])], t=0.6, cue="equals zero")
        b.step([Create(hax), Create(hump), FadeIn(hx), FadeIn(hy)], t=1.2,
               cue="The second derivative")
        b.step([Write(curved)], t=1.0, cue="minus two b")
        b.step([FadeIn(peak, scale=2.5), Create(drop)], t=0.8, cue="finds a maximum")
        b.step([Indicate(foc[3], color=FOCUS)], t=0.8, cue="Solve for q i")
        b.step([Later(lambda: [TransformMatchingTex(foc, solved)])], t=1.4,
               cue="q i equals a minus c over two b")
        b.step([Indicate(solved[2], color=FOCUS)], t=0.9, cue="And a minus c over two b")
        b.step([Later(lambda: [TransformMatchingTex(solved, best)])], t=1.2,
               cue="exactly the monopoly output")
        b.step([FadeToColor(best, KEEP), Circumscribe(best, color=KEEP)], t=1.0,
               cue="So the best response is")
        b.step([Indicate(firm_j.pic, color=FOCUS), Indicate(best[3:], color=COL)], t=0.8,
               cue="half of q j")
        b.step([FadeOut(hill_all), FadeIn(whole), GrowFromEdge(rival, RIGHT), FadeIn(bar[5])],
               t=1.0, cue="A firm facing a rival")
        b.step([GrowFromCenter(left_over), FadeIn(over_cap)], t=0.8,
               cue="monopolist on the demand")
        b.step([GrowFromEdge(mine, LEFT), FadeIn(bar[6])], t=0.8, cue="leaves over")

        # ---- 2. the example, checked at its two ends: firm 2's stack grows, firm 1's falls
        clip = g2_clip("cournot-response", 11.0)
        reads = MathTex("90", "-", "2", "q_1", "-", "q_2", "=", "0", font_size=50)
        rule = MathTex("q_1", "=", "45", "-", r"\tfrac12", "q_2", font_size=50)
        corner = MathTex("q_1", "=", "0", r"\ \text{if}\ ", "q_2", r"\ge", "90", font_size=50,
                         color=FOCUS)
        nonneg = MathTex("q_1", r"\ge", "0", font_size=50, color=FOCUS)
        lines = VGroup(reads, corner).arrange(RIGHT, buff=1.6)
        rule.move_to(reads)
        nonneg.move_to(corner)
        body = Group(VGroup(lines, rule, nonneg), clip).arrange(DOWN, buff=0.35)
        n1 = g2_counter(45, ROW).move_to(g2_under(clip, 2.2 / 6.0, 0.65))
        n2 = g2_counter(0, COL).move_to(g2_under(clip, 3.8 / 6.0, 0.65))
        cap1 = text("firm 1's best response", LABEL, ROW)
        tag = text("the monopoly output", LABEL, FOCUS)
        VGroup(cap1, tag).arrange(DOWN, buff=0.08, aligned_edge=RIGHT) \
            .next_to(n1.get_center(), LEFT, buff=0.85)
        calc = eq("45 - 30 = 15", 38, ROW).move_to(tag, aligned_edge=RIGHT)
        cap2 = text("firm 2 produces", LABEL, COL).next_to(n2.get_center(), RIGHT, buff=0.85)
        second = st.place("full", Group(body, n1, n2, cap1, tag, calc, cap2))

        b.step(second + st.show("title", title("In our example: P = 100 \u2212 Q, c = 10"))
               + [FadeIn(clip)], t=0.9, cue="In our example")
        b.step([Write(reads)], t=1.4, cue="reads ninety")
        b.step([Later(lambda: [TransformMatchingTex(reads, rule)])], t=1.4,
               cue="So firm one's best response")
        b.step([Indicate(rule[3:], color=COL)], t=0.8, cue="half of q two")
        b.step([FadeIn(cap1), FadeIn(cap2)], t=0.7, cue="Check the two ends")
        b.step([FadeIn(n2, scale=1.5)], t=0.6, cue="produces nothing")
        b.step([FadeIn(n1, scale=1.5)], t=0.6, cue="is forty-five")
        b.step([FadeIn(tag)], t=0.6, cue="the monopoly output")
        b.step([Indicate(n2, color=FOCUS)], t=0.8, cue="With no rival")
        b.step([Run(clip, 0.0, 2 / 3), g2_count(n2, 0, 60), g2_count(n1, 45, 15), FadeOut(tag)],
               t=2.6, cue="produces sixty")
        b.step([Write(calc)], t=0.9, cue="forty-five minus thirty")
        b.step([Indicate(n1, color=FOCUS)], t=0.7, cue="fifteen")
        b.step([Write(nonneg)], t=0.8, cue="Output cannot be negative")
        b.step([Run(clip, 2 / 3, 1.0), g2_count(n2, 60, 90), g2_count(n1, 15, 0), FadeOut(calc)],
               t=2.0, cue="Once the rival produces")
        b.step([Indicate(rule[2:], color=BROKEN)], t=0.9, cue="would go below zero")
        b.step([Later(lambda: [TransformMatchingTex(nonneg, corner)])], t=1.2,
               cue="is the corner")

        # ---- 3. drawn: the line falls from 45 to 0 as the rival goes from 0 to 90
        ax, chart = g2_cournot(5.3)
        br1 = Line(ax.c2p(45, 0), ax.c2p(0, 90), color=ROW, stroke_width=7)
        walker = Dot(ax.c2p(45, 0), color=FOCUS, radius=0.11)
        law = MathTex("q_1", "=", "45", "-", r"\tfrac12", "q_2", font_size=40, color=ROW) \
            .next_to(ax.c2p(36, 18), RIGHT, buff=0.25)
        up = Arrow(ax.c2p(30, 30), ax.c2p(30, 60), buff=0, color=COL, stroke_width=6)
        back = Arrow(ax.c2p(30, 60), ax.c2p(15, 60), buff=0, color=ROW, stroke_width=6)
        more = text("my rival: more", LABEL, COL).next_to(up, RIGHT, buff=0.15)
        less = text("me: less", LABEL, ROW).next_to(back.get_start(), UR, buff=0.12)
        subs = text("strategic substitutes", BODY, FOCUS).next_to(ax.c2p(95, 95), DL, buff=0.05)
        small = g2_clip("cournot-response", 5.6)
        mx, managers = axes_panel([0, 5, 1], [0, 5, 1], width=3.5, height=3.5)
        m1 = Line(mx.c2p(1, 0), mx.c2p(3.5, 5), color=ROW, stroke_width=6)
        m2 = Line(mx.c2p(0, 1), mx.c2p(5, 3.5), color=COL, stroke_width=6)
        managers.add(text("manager 1's effort", LABEL, ROW).next_to(mx.x_axis, DOWN, buff=0.25),
                     text("manager 2's effort", LABEL, COL).rotate(PI / 2)
                     .next_to(mx.y_axis, LEFT, buff=0.25))
        comp = text("strategic complements", BODY, FOCUS).next_to(managers, UP, buff=0.3)
        then = VGroup(managers, m1, m2, comp)
        then.move_to(small)
        third = st.place("full", Group(VGroup(chart, br1, walker, law, up, back, more, less, subs),
                                       Group(small, then)).arrange(RIGHT, buff=0.9))

        b.step(third + st.clear("title") + [Create(ax), FadeIn(small)], t=1.2,
               cue="Now draw it")
        b.step([FadeIn(chart.xlab, shift=UP * 0.2)], t=0.7, cue="output on the horizontal axis")
        b.step([FadeIn(chart.ylab, shift=RIGHT * 0.2)], t=0.7, cue="on the vertical")
        b.step([FadeIn(walker, scale=2.5), FadeIn(chart.tick["x", 45])], t=0.8,
               cue="starts at forty-five")
        b.step([Create(br1), MoveAlongPath(walker, br1), Run(small, 0.0, 1.0),
                FadeIn(chart.tick["y", 90])], t=2.6, cue="and falls to zero")
        b.step([Write(law)], t=0.9, cue="The slope is negative")
        b.step([GrowArrow(up), FadeIn(more)], t=0.8, cue="The more my rival")
        b.step([GrowArrow(back), FadeIn(less)], t=0.8, cue="the less I")
        b.step([FadeOut(small), Create(mx), FadeIn(managers[1:])], t=1.2,
               cue="Compare the two managers")
        b.step([Create(m1), Create(m2)], t=1.2, cue="best responses sloped up")
        b.step([FadeIn(subs, shift=UP * 0.2), Indicate(br1, color=FOCUS)], t=0.9,
               cue="Quantities here")
        b.step([FadeIn(comp, shift=UP * 0.2), Indicate(VGroup(m1, m2), color=FOCUS)], t=0.9,
               cue="Their efforts were")
        b.run()


def g2_nashchart(size):
    """The crossing chart: (ax, chart, br1, br2, cross). The lines are 45 - q_j / 2, so they
    cross at (30, 30); the lines and the dot are returned apart so each lands on its cue."""
    ax, chart = g2_cournot(size)
    br1 = Line(ax.c2p(45, 0), ax.c2p(0, 90), color=ROW, stroke_width=7)
    br2 = Line(ax.c2p(0, 45), ax.c2p(90, 0), color=COL, stroke_width=7)
    cross = Dot(ax.c2p(30, 30), color=KEEP, radius=0.12)
    return ax, chart, br1, br2, cross


def g2_scale(width, hi, marks):
    """A horizontal number line from 0 to `hi`; marks = [(value, label, colour)].

    Returns a VGroup with .line, .pos(v) (the point at value v), .tick[v] and .name[v]
    (the little bar and its label), so each mark can be lit on its own cue.
    """
    line = Line(LEFT * width / 2, RIGHT * width / 2, color=GREY_B, stroke_width=4)
    group = VGroup(line)
    group.line = line
    group.pos = lambda v: line.get_left() + RIGHT * width * v / hi
    group.tick, group.name = {}, {}
    for v, label, colour in marks:
        tick = Line(UP * 0.14, DOWN * 0.14, color=colour, stroke_width=5).move_to(group.pos(v))
        name = text(label, LABEL, colour, line_spacing=0.8).next_to(
            tick, UP if colour == KEEP else DOWN, buff=0.14)
        group.tick[v], group.name[v] = tick, name
        group.add(tick, name)
    return group


class BeatCournotNash(Scene):
    """Firm 2's line, the crossing, the check at 30 each read off the market, and the box
    of outputs closing in on it. Three pictures, 121 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotNash")

        # ---- 1. the two lines cross: the conditions are written beside the chart
        ax, chart, br1, br2, cross = g2_nashchart(4.7)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(75, 75), color=FOCUS, stroke_width=3)
        off = Dot(ax.c2p(15, 60), color=BROKEN, radius=0.1)
        off_t = text("wants to move", LABEL, BROKEN).next_to(off, RIGHT, buff=0.15)
        fix = Arrow(ax.c2p(15, 60), ax.c2p(15, 37.5), buff=0.08, color=BROKEN, stroke_width=5)
        head = text("a pair of mutual best responses", BODY, KEEP)
        c1 = MathTex("q_1", "=", "45", "-", r"\tfrac12", "q_2", font_size=52)
        c2 = MathTex("q_2", "=", "45", "-", r"\tfrac12", "q_1", font_size=52)
        c1.set_color_by_tex("q_1", ROW).set_color_by_tex("q_2", COL)
        c2.set_color_by_tex("q_1", ROW).set_color_by_tex("q_2", COL)
        sym = MathTex("q_1", "=", "q_2", "=", "q", font_size=52)
        s1 = MathTex("q", "=", "45", "-", r"\tfrac12", "q", font_size=56)
        s2 = MathTex(r"\tfrac32", "q", "=", "45", font_size=56)
        s3 = MathTex("q^*", "=", "30", "=", r"\tfrac23", "q^m", font_size=56, color=KEEP)
        words = VGroup(head, c1, c2, sym, s1).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        s2.align_to(s1, LEFT).align_to(s1, UP)
        s3.align_to(s1, LEFT).align_to(s1, UP)
        first = st.place("full", VGroup(VGroup(chart, br1, br2, cross, diag, off, off_t, fix),
                                        VGroup(words, s2, s3)).arrange(RIGHT, buff=0.9))

        b.step(first + [Create(chart), Create(br1)], t=1.4)
        b.step([Create(br2)], t=1.0, cue="mirror image")
        b.step([Write(head)], t=1.0, cue="A Nash equilibrium")
        b.step([FadeIn(cross, scale=3), Flash(cross, color=KEEP)], t=1.0,
               cue="the two lines cross")
        b.step([FadeIn(off, scale=2.5), FadeIn(off_t)], t=0.8, cue="Anywhere else")
        b.step([GrowArrow(fix)], t=0.8, cue="so it wants to move")
        b.step([FadeOut(VGroup(off, off_t, fix))], t=0.5, cue="Write the two conditions")
        b.step([Write(c1), Indicate(br1, color=FOCUS)], t=1.2, cue="q one equals forty-five minus")
        b.step([Write(c2), Indicate(br2, color=FOCUS)], t=1.2, cue="q two equals forty-five minus")
        b.step([Create(diag), Write(sym[:3])], t=1.2, cue="By symmetry")
        b.step([Write(sym[3:]), Indicate(cross, color=FOCUS)], t=0.9, cue="Call the common value")
        b.step([Write(s1)], t=1.2, cue="Then q equals")
        b.step([Indicate(s1[4:], color=FOCUS)], t=0.8, cue="Add half of q to both sides")
        b.step([Later(lambda: [TransformMatchingTex(s1, s2)])], t=1.2,
               cue="Three halves of q equals")
        b.step([Later(lambda: [TransformMatchingTex(s2, s3)]), Indicate(cross, color=KEEP)],
               t=1.2, cue="So q equals thirty")
        b.step([Indicate(s3[4:], color=FOCUS)], t=0.9, cue="In general")

        # ---- 2. checked, then read off the market
        f1 = actor("building-factory-2", "firm 1", 2.0, MUTED)
        f2 = actor("building-factory-2", "firm 2", 2.0, MUTED)
        chk = MathTex(r"BR_1(30)", "=", "45", "-", "15", "=", "30", font_size=46)
        chk.set_color_by_tex("BR_1", ROW)
        col = VGroup(f1, f2).arrange(DOWN, buff=0.6)
        market = actor("building-store", "the market", 2.4, MUTED)
        res = VGroup(eq("Q = 60", 48), eq("P = 100 - 60 = 40", 48),
                     eq(r"\pi_i = (40-10)\times 30 = 900", 48, KEEP)) \
            .arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        nl = g2_scale(5.6, 90, [(45, "monopoly\n45", GREY_A), (60, "Cournot", KEEP),
                                (90, "competition\n90", GREY_A)])
        right = VGroup(chk, res, nl).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        scene2 = VGroup(VGroup(col, market).arrange(RIGHT, buff=3.0), right) \
            .arrange(RIGHT, buff=0.8)
        nl_dot = Dot(nl.pos(60), color=KEEP, radius=0.13)
        ship1, ship2 = flow(f1, market, colour=MUTED), flow(f2, market, colour=MUTED)
        q1t = eq("q_1 = 30", 42, ROW).next_to(ship1.arrow.point_from_proportion(0.35), UP, buff=0.36)   # clear of the crates
        q2t = eq("q_2 = 30", 42, COL).next_to(ship2.arrow.point_from_proportion(0.35), DOWN,
                                              buff=0.36)
        second = st.place("full", VGroup(scene2, ship1, ship2, q1t, q2t, nl_dot))
        crates1 = stream(ship1, n=3, period=4.5, token=icon("package", 0.5, ROW))
        crates2 = stream(ship2, n=3, period=4.5, token=icon("package", 0.5, COL), phase=1 / 6)

        b.step(second + [Create(VGroup(f1.pic, f2.pic, market.pic)), FadeIn(f1.cap),
                         FadeIn(f2.cap), FadeIn(market.cap), GrowArrow(ship1.arrow),
                         GrowArrow(ship2.arrow)], t=1.4, cue="of the monopoly output")
        b.step([FadeToColor(f2, COL), FadeToColor(ship2, COL), Write(q2t)], t=0.8,
               cue="If firm two produces thirty")
        b.step([FadeToColor(f1, ROW), FadeToColor(ship1, ROW), Write(chk[:2])]
               + st.add_to("full", crates1) + st.add_to("full", crates2), t=0.9,
               cue="firm one's best response is")
        b.step([Write(chk[2:5])], t=0.8, cue="forty-five minus fifteen")
        b.step([Write(chk[5:]), Write(q1t)], t=0.8, cue="which is thirty")
        b.step([Circumscribe(chk, color=KEEP)], t=1.0, cue="It is a fixed point")
        b.step([FadeToColor(market, WHITE), Indicate(market.pic, color=FOCUS)], t=0.8,
               cue="Read off the market")
        b.step([Write(res[0])], t=0.8, cue="Total output is sixty")
        b.step([Write(res[1])], t=1.0, cue="The price is one hundred minus sixty")
        b.step([Write(res[2])], t=1.2, cue="Each firm earns")
        b.step([Indicate(res[2], color=FOCUS)], t=0.8, cue="nine hundred")
        b.step([Create(nl.line), FadeIn(nl_dot, scale=2)], t=1.0,
               cue="And sixty sits between the benchmarks")
        b.step([FadeIn(nl.tick[45]), FadeIn(nl.name[45]), Indicate(nl.tick[45], color=FOCUS)],
               t=0.8, cue="More than the monopoly's forty-five")
        b.step([FadeIn(nl.tick[90]), FadeIn(nl.name[90]), FadeIn(nl.tick[60]),
                FadeIn(nl.name[60])], t=0.8, cue="less than competition's ninety")

        # ---- 3. the second road: the box of outputs closes in on (30, 30)
        ax3, chart3, l1, l2, cross3 = g2_nashchart(4.9)
        for line in (l1, l2):
            line.set_stroke(opacity=0.45)

        def corners(lo, hi):
            return Polygon(*[ax3.c2p(x, y) for x, y in ((lo, lo), (hi, lo), (hi, hi), (lo, hi))],
                           color=FOCUS, stroke_width=5)

        box = corners(0, 45)
        rounds = VGroup(eq(r"q \le 45 = BR(0)", 44), eq(r"q \ge 22.5 = BR(45)", 44),
                        eq(r"q \le 33.75 = BR(22.5)", 44), eq(r"q \ge 28.125 = BR(33.75)", 44)) \
            .arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        agree = text("rationalizable = Nash: 30 each", BODY, KEEP)
        halve = eq(r"\text{width: } 45 \to 22.5 \to 11.25 \to \dots", 40, FOCUS)
        flat = text("flat best responses squeeze beliefs", LABEL, GREY_A)
        why = text("why did elimination work here?", LABEL, FOCUS)
        side = VGroup(rounds, agree, why, halve, flat).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        third = st.place("full", VGroup(VGroup(chart3, l1, l2, cross3, box), side)
                         .arrange(RIGHT, buff=0.9))
        p45 = Dot(ax3.c2p(45, 0), color=FOCUS, radius=0.1)
        p225 = Dot(ax3.c2p(45, 22.5), color=FOCUS, radius=0.1)

        b.step(third + [Create(chart3), Create(l1), Create(l2), FadeIn(cross3)], t=1.4,
               cue="There is a second road")
        b.step([Write(rounds[0])], t=1.0, cue="No firm ever produces more than")
        b.step([FadeIn(p45, scale=2.5), Indicate(l1, color=FOCUS)], t=0.8,
               cue="even to a rival who produces nothing")
        b.step([Create(box)], t=0.9, cue="So the box shrinks to between zero and")
        b.step([Transform(box, corners(22.5, 45)), Write(rounds[1]), FadeOut(p45)], t=1.2,
               cue="Knowing that")
        b.step([FadeIn(p225, scale=2.5), Indicate(l2, color=FOCUS)], t=0.8,
               cue="the best response to forty-five")
        b.step([Transform(box, corners(22.5, 33.75)), Write(rounds[2]), FadeOut(p225)], t=1.2,
               cue="Then no more than")
        b.step([Transform(box, corners(28.125, 33.75)), Write(rounds[3])], t=1.2,
               cue="Then no less than")
        b.step([Flash(cross3, color=KEEP), Indicate(box, color=KEEP)], t=1.0,
               cue="The boxes close in")
        b.step([Write(agree)], t=1.0, cue="So in this game the two theories agree")
        b.step([Flash(cross3, color=KEEP)], t=0.8, cue="are the same point")
        b.step([Indicate(agree, color=FOCUS)], t=0.8, cue="thirty each")
        b.step([FadeIn(why)], t=0.8, cue="Why did elimination work")
        b.step([Indicate(box, color=FOCUS)], t=0.8, cue="Because each round")
        b.step([Write(halve)], t=1.2, cue="cuts the box by half its width")
        b.step([FadeIn(flat), Indicate(VGroup(l1, l2), color=FOCUS)], t=1.0, cue="flat enough")
        b.run()


class BeatCartel(Scene):
    """The cartel split, tested against firm 1's best response, then the two-choice board.
    Three pictures, 108 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCartel")

        # ---- 1. the cartel: two firms, half the monopoly output each
        f1 = actor("building-factory-2", "firm 1", 2.0, MUTED)
        f2 = actor("building-factory-2", "firm 2", 2.0, MUTED)
        col = VGroup(f1, f2).arrange(DOWN, buff=0.6)
        market = actor("building-store", "the market", 2.4, MUTED)
        sums = VGroup(eq("Q = 45,\\ P = 55", 50), eq(r"\pi_i = 45 \times 22.5 = 1012.5", 50),
                      eq("1012.5 > 900", 54, KEEP)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        scene1 = VGroup(VGroup(col, market).arrange(RIGHT, buff=3.2), sums).arrange(RIGHT, buff=0.9)
        ship1, ship2 = flow(f1, market, colour=MUTED), flow(f2, market, colour=MUTED)
        q1t = eq("22.5", 46, ROW).next_to(ship1.arrow.point_from_proportion(0.4), UP, buff=0.36)     # clear of the crates
        q2t = eq("22.5", 46, COL).next_to(ship2.arrow.point_from_proportion(0.4), DOWN, buff=0.36)
        first = st.place("full", VGroup(scene1, ship1, ship2, q1t, q2t))
        crates1 = stream(ship1, n=3, period=4.5, token=icon("package", 0.5, ROW))
        crates2 = stream(ship2, n=3, period=4.5, token=icon("package", 0.5, COL), phase=1 / 6)

        b.step(first + [Create(VGroup(f1.pic, f2.pic, market.pic)), FadeIn(f1.cap),
                        FadeIn(f2.cap), FadeIn(market.cap), GrowArrow(ship1.arrow),
                        GrowArrow(ship2.arrow)], t=1.4)
        b.step([FadeToColor(f1, ROW), FadeToColor(f2, COL), FadeToColor(ship1, ROW),
                FadeToColor(ship2, COL)] + st.add_to("full", crates1) + st.add_to("full", crates2),
               t=0.9, cue="form a cartel")
        b.step([Write(q1t), Write(q2t)], t=1.0, cue="each produces half the monopoly output")
        b.step([FadeToColor(market, WHITE), Write(sums[0])], t=1.0, cue="Total output is forty-five")
        b.step([Write(sums[1])], t=1.2, cue="Each firm earns")
        b.step([Indicate(sums[1], color=FOCUS)], t=0.8, cue="one thousand and twelve")
        b.step([Write(sums[2])], t=1.0, cue="That beats the nine hundred")

        # ---- 2. is it self-enforcing? firm 1's best response to 22.5, on the chart
        ax, chart, br1, br2, cross = g2_nashchart(4.8)
        cartel = Dot(ax.c2p(22.5, 22.5), color=BROKEN, radius=0.12)
        go = Arrow(ax.c2p(22.5, 22.5), ax.c2p(33.75, 22.5), buff=0.1, color=BROKEN, stroke_width=6)
        rows = VGroup(eq(r"BR_1(22.5) = 45 - 11.25 = 33.75", 44, ROW),
                      eq("P = 43.75", 44),
                      eq(r"\pi_1 \approx 1139,\ \ \pi_2 \approx 759", 44),
                      MathTex("(43.75 - 10)", r"\times", "33.75", r"\approx", "1139", font_size=44, color=BROKEN),
                      text("the cartel split is not a mutual best response", LABEL, BROKEN)) \
            .arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        second = st.place("full", VGroup(VGroup(chart, br1, br2, cross, cartel, go), rows)
                          .arrange(RIGHT, buff=0.8))
        b.step(second + [Create(chart), Create(br1), Create(br2), FadeIn(cross),
                         FadeIn(cartel, scale=2.5)], t=1.4, cue="But is it self-enforcing")
        b.step([Indicate(br1, color=FOCUS)], t=0.8, cue="Ask what firm one's best response")
        b.step([Write(rows[0])], t=1.4, cue="It is forty-five minus")
        b.step([GrowArrow(go)], t=0.9, cue="thirty-three and three quarters")
        b.step([Write(rows[1])], t=0.9, cue="At that output the price falls")
        b.step([Write(rows[2])], t=1.2, cue="The deviator earns")
        b.step([Indicate(rows[2], color=BROKEN)], t=0.8, cue="The loyal firm drops")
        b.step([Indicate(go, color=FOCUS)], t=0.8, cue="Think it through for the deviator")
        b.step([Write(rows[3][0])], t=1.0, cue="Its margin is")
        b.step([Write(rows[3][1:3])], t=1.0, cue="Times its output")
        b.step([Write(rows[3][3:])], t=1.0, cue="that is about eleven hundred")
        b.step([Write(rows[4]), Indicate(cartel, color=BROKEN)], t=1.2,
               cue="So the cartel split is not")
        b.step([Circumscribe(rows[4], color=BROKEN)], t=1.0, cue="fails the definition")

        # ---- 3. the two-choice board: thirty is better whatever the rival does
        cell = (3.1, 1.4)
        board = PayoffMatrix(["22.5", "30"], ["22.5", "30"],
                             [[(1012.5, 1012.5), (843.75, 1125)], [(1125, 843.75), (900, 900)]],
                             cell=(3.4, 1.4), size=38, row_colour=ROW, col_colour=COL)
        pairs = {(r, c): board[2 * (r * 2 + c) + 1] for r in range(2) for c in range(2)}
        boxes = [board[2 * k] for k in range(4)]
        names = VGroup(*board.row_labels, *board.col_labels)
        a1 = actor("building-factory-2", "firm 1", 1.4, MUTED).next_to(board, LEFT, buff=0.5)
        a2 = actor("building-factory-2", "firm 2", 1.4, MUTED).next_to(board, UP, buff=0.35)
        side = VGroup(text("a prisoner's dilemma,\nwith firms", BODY, FOCUS, line_spacing=0.8),
                      text("Gibbons problem 1.5\n(p. 49)", LABEL, GREY_A, line_spacing=0.8),
                      text("repeated games:\nlater lectures", LABEL, GREY_A, line_spacing=0.8)) \
            .arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        third = st.place("full", Group(a1, board, a2, side).arrange(RIGHT, buff=0.7))
        b.step(third + [FadeOut(VGroup()), FadeIn(a1), FadeIn(a2)] + [Create(VGroup(*boxes))]
               + [FadeIn(names)], t=1.2, cue="Now shrink the game to two choices")
        b.step([Indicate(board.row_labels[0], color=FOCUS)], t=0.8, cue="Each firm can produce")
        b.step([Indicate(board.row_labels[1], color=FOCUS)], t=0.8, cue="or the Cournot output")
        b.step([FadeIn(pairs[0, 0])], t=0.8, cue="Both at the cartel share")
        b.step([FadeIn(pairs[1, 1])], t=0.8, cue="Both at thirty")
        b.step([FadeIn(pairs[1, 0])], t=0.8, cue="One at thirty against a loyal rival")
        b.step([FadeIn(pairs[0, 1])], t=0.8, cue="while the loyal rival gets")
        b.step([Create(board.mark(1, 0, 0)), Create(board.mark(1, 1, 0)),
                Create(board.mark(0, 1, 1)), Create(board.mark(1, 1, 1))], t=1.4,
               cue="Thirty is better whatever")
        b.step([Create(board.ring(1, 1))], t=0.9, cue="It is the prisoner's dilemma")
        b.step([Write(side[0]), Indicate(boxes[0], color=BROKEN)], t=1.0, cue="with firms instead of suspects")
        b.step([Write(side[1])], t=0.9, cue="Gibbons problem one point five")
        b.step([Indicate(board.cells[(0, 0)], color=FOCUS)], t=0.9, cue="asks you to build exactly")
        b.step([Circumscribe(boxes[0], color=BROKEN)], t=0.9, cue="In a game played once")
        b.step([Create(VGroup(Line(boxes[0].get_corner(UL), boxes[0].get_corner(DR), color=BROKEN),
                              Line(boxes[0].get_corner(UR), boxes[0].get_corner(DL), color=BROKEN)))],
               t=1.0, cue="the cartel collapses")
        b.step([Write(side[2])], t=0.9, cue="Whether repetition can hold it")
        b.run()


class BeatNFirms(Scene):
    """n identical firms: the sum trick beside the firms, the totals as bars, and why the
    price worry vanishes on the demand line. Three pictures, 105 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNFirms")

        # ---- 1. n firms: the derivation sits under the row of firms it is about
        names = ["firm 1", "firm 2", "firm i", "firm n"]
        firms = [actor("building-factory-2", n, 1.5, MUTED) for n in names]
        dots = text("...", HEAD, MUTED)
        row = VGroup(firms[0], firms[1], firms[2], dots, firms[3]).arrange(RIGHT, buff=0.8)
        dots.align_to(firms[0].pic, DOWN)
        every = VGroup(*firms)
        brace = Brace(row, UP, color=GREY_B)
        n_cap = text("n identical firms", BODY, GREY_A).next_to(brace, UP, buff=0.1)
        total = text("Q", BODY, FOCUS)
        L1 = MathTex("q_i", "=", "q^m", "-", r"\tfrac12", r"\sum_{j\ne i} q_j", font_size=46)
        L2 = MathTex("q_i", "=", "2", "q^m", "-", r"\sum_{j\ne i} q_j", "-", "q_i", font_size=46)
        L3 = MathTex("q_i", "=", "2", "q^m", "-", "Q", font_size=46)
        L4 = MathTex("Q", "=", "2", "n", "q^m", "-", "n", "Q", font_size=46)
        L5 = MathTex(r"Q^* = \frac{2n}{n+1}\,q^m", font_size=50, color=KEEP)
        L6 = MathTex(r"q_i^* = \frac{2\,q^m}{n+1}", font_size=50, color=KEEP)
        left = VGroup(L1, L2, L3).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        mid = VGroup(L4, L5, L6).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        math = VGroup(left, mid).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        total.next_to(brace, RIGHT, buff=0.15)
        first = st.place("full", VGroup(VGroup(n_cap, brace, row, total), math)
                         .arrange(DOWN, buff=0.7))
        others = VGroup(firms[0], firms[1], firms[3])

        b.step(first + [Create(VGroup(*[f.pic for f in firms])),
                        *[FadeIn(f.cap) for f in firms], FadeIn(dots)], t=1.2)
        b.step([FadeToColor(every, WHITE), GrowFromCenter(brace), FadeIn(n_cap)], t=0.9,
               cue="n identical firms")
        b.step([FadeToColor(firms[2], ROW), Write(L1[:3])], t=1.0,
               cue="Each firm's best response is")
        b.step([Write(L1[3:5])], t=0.8, cue="minus half of the sum")
        b.step([Write(L1[5]), FadeToColor(others, COL)], t=1.0, cue="of all the other")
        b.step([Indicate(every, color=FOCUS)], t=0.9, cue="that holds for every firm")
        b.step([Indicate(L1[0], color=FOCUS)], t=0.8, cue="Add half of q")
        b.step([Write(L2)], t=1.4, cue="q i equals two q m minus the sum")
        b.step([Write(L3)], t=1.2, cue="That is, q i equals")
        b.step([FadeIn(total), Indicate(brace, color=FOCUS)], t=0.8, cue="total output Q")
        b.step([FadeToColor(every, WHITE), Indicate(every, color=FOCUS)], t=0.9,
               cue="Now add this up")
        b.step([Write(L4[:2])], t=0.8, cue="The left side becomes")
        b.step([Write(L4[2:])], t=1.2, cue="The right side becomes")
        b.step([Write(L5)], t=1.2, cue="Solve")
        b.step([Write(L6), Indicate(firms[2], color=FOCUS)], t=1.2, cue="And each firm produces")

        # ---- 2. our numbers: total output climbs toward ninety
        kinds = ["1 firm\nP = 55", "2 firms\nP = 40", "3 firms\nP = 32.5", "9 firms\nP = 19",
                 "many\nP \u2192 10"]
        shown = ["45", "60", "67.5", "81", "\u2192 90"]
        cols = [GREY_A, ROW, GREY_A, GREY_A, KEEP]
        chart = bars([45, 60, 67.5, 81, 90], kinds, cols, height=3.9, width=1.3, gap=0.55,
                     shown=shown)
        cap = text("total output Q", LABEL, GREY_A)
        ninety = DashedLine(chart.bar[4].get_corner(UL) + LEFT * 8.2, chart.bar[4].get_corner(UL),
                            color=KEEP, stroke_width=3)
        compete = text("competitive output", LABEL, KEEP).next_to(ninety, UP, buff=0.1,
                                                                  aligned_edge=LEFT)
        verify = VGroup(eq(r"Q^* = \frac{2n}{n+1}\,q^m", 44),
                        eq(r"2 \times \tfrac23 \times 45 = 60", 44, ROW),
                        text("Cournot competition\nbecomes perfect competition", BODY, KEEP,
                             line_spacing=0.8),
                        text("Tadelis exercise 5.8\n(pp. 96-97)", LABEL, GREY_A, line_spacing=0.8)) \
            .arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        second = st.place("full", Group(VGroup(chart, ninety, compete), verify)
                          .arrange(RIGHT, buff=0.8))
        hide = [chart.value[i] for i in range(5)]

        b.step(second + [Create(chart.base)] + [FadeIn(x) for x in chart.label], t=1.2,
               cue="Put in our numbers")
        b.step([GrowFromEdge(chart.bar[0], DOWN), FadeIn(chart.value[0])], t=0.8,
               cue="One firm produces")
        b.step([GrowFromEdge(chart.bar[1], DOWN), FadeIn(chart.value[1])], t=0.8,
               cue="Two firms produce")
        b.step([GrowFromEdge(chart.bar[2], DOWN), FadeIn(chart.value[2])], t=0.8,
               cue="Three firms produce")
        b.step([GrowFromEdge(chart.bar[3], DOWN), FadeIn(chart.value[3])], t=0.8,
               cue="Nine firms produce")
        b.step([Write(verify[0])], t=0.9, cue="Check the formula against the duopoly")
        b.step([Write(verify[1]), Indicate(chart.bar[1], color=FOCUS)], t=1.2, cue="Two times two over three")
        b.step([Circumscribe(verify[1], color=KEEP)], t=0.9, cue="It matches")
        b.step([Create(ninety), FadeIn(compete)], t=0.9, cue="As n grows")
        b.step([GrowFromEdge(chart.bar[4], DOWN), FadeIn(chart.value[4])], t=1.2,
               cue="approaches ninety")
        b.step([Indicate(VGroup(*chart.label[4:]), color=FOCUS)], t=0.9, cue="the price approaches")
        b.step([Write(verify[2])], t=1.2, cue="With many firms")
        b.step([Write(verify[3])], t=0.9, cue="Tadelis exercise five point eight")

        # ---- 3. why: the price worry shrinks with the firm's own output
        ax, chart3 = axes_panel([0, 100, 25], [0, 100, 25], width=5.4, height=4.4)
        demand = Line(ax.c2p(0, 100), ax.c2p(100, 0), color=GREY_A, stroke_width=5)
        big = Polygon(ax.c2p(30, 70), ax.c2p(60, 70), ax.c2p(60, 40), color=ROW,
                      fill_color=ROW, fill_opacity=0.5, stroke_width=3)
        small = Polygon(ax.c2p(72, 28), ax.c2p(81, 28), ax.c2p(81, 19), color=KEEP,
                        fill_color=KEEP, fill_opacity=0.6, stroke_width=3)
        big_t = text("n = 2: own output 30", LABEL, ROW).next_to(ax.c2p(60, 70), UP, buff=0.12)
        small_t = text("n = 9: own output 9", LABEL, KEEP).next_to(ax.c2p(81, 28), UR, buff=0.12)
        axl = VGroup(text("total output Q", LABEL, GREY_B).next_to(ax.x_axis, DOWN, buff=0.3),
                     text("price P", LABEL, GREY_B).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.3))
        why = VGroup(text("a firm worries only about\nthe price drop on its own output", BODY,
                          WHITE, line_spacing=0.8),
                     text("many firms: each output is small,\nthe worry almost vanishes", BODY,
                          KEEP, line_spacing=0.8),
                     text("almost a price taker", HEAD, KEEP),
                     text("Quantities: the crossing lies between\nmonopoly and competition", BODY,
                          FOCUS, line_spacing=0.8)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        third = st.place("full", Group(VGroup(chart3, axl, demand, big, small, big_t, small_t),
                                       why).arrange(RIGHT, buff=0.9))
        b.step(third + [Create(chart3), FadeIn(axl), Create(demand)], t=1.2, cue="The reason is simple")
        b.step([FadeIn(big), FadeIn(big_t), Write(why[0])], t=1.2, cue="Each firm worries only")
        b.step([FadeIn(small), FadeIn(small_t)], t=1.0, cue="With many firms")
        b.step([Write(why[1])], t=1.0, cue="so that worry almost vanishes")
        b.step([Write(why[2])], t=1.0, cue="almost like a price taker")
        b.step([Write(why[3])], t=1.2, cue="With quantities as strategies")
        b.step([Indicate(big, color=FOCUS), Indicate(small, color=FOCUS)], t=1.0,
               cue="equilibrium is the crossing")
        b.step([Circumscribe(why[3], color=KEEP)], t=1.0, cue="between monopoly and competition")
        b.run()


def g2_bchart(rival, width=6.2, height=4.4):
    """Firm i's profit against its own price (the old Bertrand chart: 0-100 across, 0-2100 up).

    Returns (ax, chart, profit). chart holds the axes, their titles and the tick numbers 10,
    `rival` and 100 across, 900 and 1800 up, and the rival's dashed line with its tag.
    profit(p) = (p - 10)(100 - p), the whole-market profit.
    """
    ax, chart = axes_panel([0, 100, 10], [0, 2100, 300], width=width, height=height)
    for v in (10, rival, 100):
        chart.add(text(str(v), LABEL, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.14))
    for v in (900, 1800):
        chart.add(text(str(v), LABEL, GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.14))
    chart.add(text("own price", LABEL, ROW).next_to(ax.x_axis, DOWN, buff=0.55),
              text("profit of firm i", LABEL, ROW).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.85))
    chart.add(DashedLine(ax.c2p(rival, 0), ax.c2p(rival, 2050), color=COL, stroke_width=3),
              text(f"rival at {rival}", LABEL, COL).next_to(ax.c2p(rival, 2050), UP, buff=0.08))
    return ax, chart, lambda p: (p - 10) * (100 - p)


class BeatBertrandSetup(Scene):
    """Two firms name prices; the monopoly price on the profit curve; the cliff at the
    rival's price. Two pictures, 118 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandSetup")

        # ---- 1. the market: consumers go to the cheaper firm
        f1 = actor("building-factory-2", "firm 1", 2.1, MUTED)
        f2 = actor("building-factory-2", "firm 2", 2.1, MUTED)
        chips = [text("c = 10", BODY, GREY_A) for _ in (f1, f2)]
        tags = [VGroup(RoundedRectangle(width=1.2, height=0.7, corner_radius=0.15, color=c,
                                        stroke_width=4), eq(t, 40, c))
                for t, c in (("p_1", ROW), ("p_2", COL))]
        tops = VGroup(VGroup(tags[0], f1).arrange(DOWN, buff=0.2),
                      VGroup(tags[1], f2).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=4.6)
        chips[0].next_to(f1.pic, LEFT, buff=0.3)
        chips[1].next_to(f2.pic, RIGHT, buff=0.3)
        buyers = actor("users", "consumers", 2.1, MUTED)
        demand = eq("Q(p) = 100 - p", 46, FOCUS)
        rels = [eq(r, 46, FOCUS) for r in ("p_1 < p_2", "p_1 = p_2", "p_1 > p_2")]
        bottom = VGroup(buyers, demand).arrange(RIGHT, buff=0.8)
        scene1 = VGroup(tops, bottom).arrange(DOWN, buff=0.9)
        a1, a2 = flow(buyers, f1, colour=MUTED), flow(buyers, f2, colour=MUTED)
        for r in rels:
            r.move_to(tops).shift(UP * 0.6)

        def at(arrow, text_, colour, side):
            return text(text_, BODY, colour).next_to(arrow.arrow.point_from_proportion(0.6),
                                                     side, buff=0.15)

        c1_all, c1_half, c2_half, c2_all = (
            at(a1, "all", ROW, LEFT), at(a1, "half", ROW, LEFT),
            at(a2, "half", COL, RIGHT), at(a2, "all", COL, RIGHT))
        c1_none = text("sells nothing", LABEL, BROKEN).next_to(f1.pic, LEFT, buff=0.15)
        whole = text("each can serve the whole market", LABEL, FOCUS).next_to(scene1, DOWN, buff=0.2)
        share = text("the even split is a convenience:\nany share below the whole\nmarket works", LABEL,
                     GREY_A, line_spacing=0.8).next_to(bottom, RIGHT, buff=0.6)
        first = st.place("full", VGroup(scene1, a1, a2, *chips, *rels, c1_all, c1_half, c2_half, c2_all,
                                        c1_none, whole, share))

        b.step(first + [Create(VGroup(f1.pic, f2.pic, buyers.pic)), FadeIn(f1.cap), FadeIn(f2.cap),
                        FadeIn(buyers.cap), GrowArrow(a1.arrow), GrowArrow(a2.arrow)], t=1.4)
        b.step([FadeToColor(f1, ROW), FadeToColor(f2, COL), FadeIn(tags[0]), FadeIn(tags[1])],
               t=1.0, cue="They choose prices")
        b.step([FadeToColor(buyers, WHITE), Write(demand)], t=1.0, cue="Demand at price p")
        b.step([FadeIn(chips[0]), FadeIn(chips[1])], t=0.8, cue="marginal cost ten")
        b.step([Indicate(tags[0], color=FOCUS), Indicate(tags[1], color=FOCUS)], t=0.8,
               cue="each firm names a price")
        b.step([Indicate(buyers, color=FOCUS)], t=0.8, cue="Consumers care only")
        b.step([FadeIn(rels[0]), FadeToColor(a1, ROW), FadeIn(c1_all)], t=1.0,
               cue="buy from the cheaper firm")
        b.step([FadeOut(rels[0]), FadeOut(c1_all), FadeIn(rels[1]), FadeToColor(a2, COL),
                FadeIn(c1_half), FadeIn(c2_half)], t=1.0, cue="If the two prices are equal")
        b.step([FadeOut(rels[1]), FadeOut(c1_half), FadeOut(c2_half), FadeIn(rels[2]),
                FadeToColor(a1, MUTED), FadeIn(c1_none), FadeIn(c2_all)], t=1.0,
               cue="The firm with the higher price")
        b.step([FadeIn(whole), Indicate(f2.pic, color=FOCUS)], t=1.0, cue="each firm can serve")
        b.step([FadeIn(share)], t=1.0, cue="The even split is a convenient")
        b.step([Indicate(share, color=FOCUS)], t=0.8, cue="Nothing important hangs")
        b.step([Circumscribe(whole, color=FOCUS)], t=0.9, cue="less than the whole market")

        # ---- 2. the monopoly price on the profit curve, then the cliff at the rival's price
        ax, chart, profit = g2_bchart(40, 6.3, 4.5)
        hump = ax.plot(profit, x_range=[10, 100], color=GREY_B, stroke_width=5)
        low = ax.plot(profit, x_range=[10, 39.5], color=ROW, stroke_width=7)
        peak = Dot(ax.c2p(55, 2025), color=KEEP, radius=0.11)
        drop = DashedLine(ax.c2p(55, 0), ax.c2p(55, 2025), color=KEEP, stroke_width=3)
        peak_t = text("55", LABEL, KEEP).next_to(ax.c2p(55, 0), DOWN, buff=0.14)
        walker = Dot(ax.c2p(10, 0), color=FOCUS, radius=0.1)
        open_c = Circle(radius=0.09, color=ROW, stroke_width=4).move_to(ax.c2p(40, 1800))
        tie = Dot(ax.c2p(40, 900), color=ROW, radius=0.11)
        zero = Line(ax.c2p(40.6, 0), ax.c2p(100, 0), color=ROW, stroke_width=8)
        cliff = Arrow(ax.c2p(42, 1800), ax.c2p(42, 100), buff=0, color=BROKEN, stroke_width=5)
        m1 = MathTex(r"\max_p\ (p-10)(100-p)", font_size=46)
        m2 = MathTex("p^m", "=", "55", font_size=50, color=KEEP)
        m3 = MathTex("q", "=", "45", font_size=50, color=KEEP)
        m4 = MathTex(r"\pi^m", "=", "2025", font_size=50, color=KEEP)
        m5 = MathTex(r"\tfrac{d}{dp}:\ 110 - 2p = 0", font_size=46)
        mlines = VGroup(m1, m2, m3, m4, m5).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        k1 = eq(r"\text{tie: } \tfrac12 \times 1800 = 900", 42, ROW)
        k2 = text("above 40: sells nothing", BODY, ROW)
        k3 = text("a tiny cut wins the whole market", BODY, BROKEN)
        k4 = text("Cournot: smooth, differentiate", BODY, GREY_A)
        k5 = text("Bertrand: profit jumps,\nreason with cases", BODY, FOCUS, line_spacing=0.8)
        klines = VGroup(k1, k2, k3, k4, k5).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        right = VGroup(mlines, klines)
        klines.move_to(mlines)
        second = st.place("full", VGroup(VGroup(chart, hump, low, peak, drop, peak_t, open_c, tie,
                                                zero, cliff, walker), right).arrange(RIGHT, buff=0.7))
        klines.align_to(mlines, UP)
        rival_stuff = chart[-2:]

        b.step(second + [Create(chart[:-2]), Create(hump)], t=1.4, cue="A monopolist here would charge")
        b.step([Write(m1)], t=1.2, cue="the price that maximises")
        b.step([FadeIn(peak, scale=2.5), Create(drop), FadeIn(peak_t), Write(m2)], t=1.0,
               cue="That is fifty-five")
        b.step([Write(m3)], t=0.8, cue="which sells forty-five units")
        b.step([Write(m4)], t=0.8, cue="earns two thousand")
        b.step([Indicate(m3, color=FOCUS)], t=0.8, cue="The same forty-five")
        b.step([Indicate(peak, color=FOCUS)], t=0.8, cue="as it must be")
        b.step([Indicate(peak_t, color=FOCUS)], t=0.8, cue="where fifty-five comes from")
        b.step([Write(m5[0])], t=0.8, cue="differentiate")
        b.step([Indicate(m1, color=FOCUS)], t=0.9, cue="The derivative of")
        b.step([Indicate(hump, color=FOCUS)], t=0.9, cue="times one hundred minus p")
        b.step([Write(m5[1:])], t=1.0, cue="one hundred and ten minus two p")
        b.step([Indicate(peak, color=FOCUS)], t=0.8, cue="It is zero at fifty-five")
        b.step([FadeOut(VGroup(mlines, peak, drop, peak_t)), Create(rival_stuff)], t=1.0,
               cue="Now draw firm")
        b.step([Indicate(rival_stuff, color=FOCUS)], t=0.9, cue="holding the rival's price fixed")
        b.step([Create(low), FadeIn(walker)], t=1.4, cue="Below forty, firm i takes")
        b.step([Indicate(low, color=FOCUS)], t=0.8, cue="earns the full profit curve")
        b.step([MoveAlongPath(walker, low)], t=1.4, cue="rises all the way")
        b.step([FadeIn(open_c, scale=2)], t=0.8, cue="one thousand eight hundred")
        b.step([FadeIn(tie, scale=2.5)], t=1.0, cue="Exactly at forty, the firms tie")
        b.step([Write(k1)], t=1.0, cue="Firm i earns half")
        b.step([Indicate(tie, color=FOCUS)], t=0.8, cue="single point")
        b.step([Create(zero), Write(k2)], t=1.0, cue="Above forty, firm i sells nothing")
        b.step([Indicate(zero, color=FOCUS)], t=0.8, cue="and stays there")
        b.step([GrowArrow(cliff), Write(k3)], t=1.0, cue="the payoff has a cliff")
        b.step([Indicate(cliff, color=FOCUS)], t=0.8, cue="A tiny price cut")
        b.step([Write(k4)], t=1.0, cue="Compare it with Cournot")
        b.step([Indicate(k4, color=FOCUS)], t=0.8, cue="profit changed smoothly")
        b.step([Write(k5), Indicate(cliff, color=BROKEN)], t=1.0, cue="Here, profit jumps")
        b.step([Circumscribe(k5, color=FOCUS)], t=0.9, cue="Calculus will not find")
        b.step([Indicate(cliff, color=BROKEN), Indicate(tie, color=BROKEN)], t=0.9,
               cue="Everything in this act")
        b.run()


class BeatBertrandBR(Scene):
    """Firm i's best response, one rival price at a time: on a price line (cases one and
    two), on the profit chart (cases three and four), then as a set against Cournot's line.
    Four pictures, 123 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandBR")

        # ---- 1. cases one and two on the price line
        rival = actor("building-factory-2", "the rival", 1.9, COL)
        mine = actor("building-factory-2", "firm i", 1.9, ROW)
        head = VGroup(rival, mine).arrange(RIGHT, buff=5.0)
        line = g2_scale(11.0, 100, [(10, "cost\n10", FOCUS), (55, "monopoly\n55", GREY_A)])
        line.line.set_stroke(width=6)
        below = lambda v: Line(line.pos(0), line.pos(v), color=BROKEN, stroke_width=14)
        above = lambda v: Line(line.pos(v), line.pos(100), color=KEEP, stroke_width=14)
        loss1, ok1, loss2, ok2 = below(5), above(5), below(10), above(10)
        mark1 = Dot(line.pos(5), color=COL, radius=0.17)
        mark2 = Dot(line.pos(10), color=COL, radius=0.17)
        tag1 = VGroup(RoundedRectangle(width=0.9, height=0.7, corner_radius=0.15, color=COL,
                                       stroke_width=4), eq("5", 40, COL))
        tag2 = VGroup(RoundedRectangle(width=0.9, height=0.7, corner_radius=0.15, color=COL,
                                       stroke_width=4), eq("10", 40, COL))
        lab = lambda s, c: text(s, LABEL, c, line_spacing=0.8)
        lossl, okl = lab("loss", BROKEN), lab("sells nothing, loses nothing", KEEP)
        loss2l, ok2l = lab("undercut: a loss", BROKEN), lab("match or price above: zero", KEEP)
        scene1 = VGroup(head, line).arrange(DOWN, buff=2.9)
        tag1.next_to(rival.pic, UP, buff=0.25)
        tag2.move_to(tag1)
        lossl.next_to(loss1, UP, buff=0.5)
        okl.next_to(ok1, UP, buff=0.5).shift(RIGHT * 1.0)
        loss2l.next_to(loss2, UP, buff=0.5).align_to(loss1, LEFT)
        ok2l.next_to(ok2, UP, buff=0.5).shift(RIGHT * 1.0)
        case_t = VGroup(text("case 1: rival below cost", BODY, FOCUS),
                        text("case 2: rival at cost", BODY, FOCUS))
        for c in case_t:
            c.next_to(line, DOWN, buff=0.9)
        first = st.place("full", VGroup(scene1, tag1, tag2, mark1, mark2, loss1, ok1, loss2, ok2,
                                        lossl, okl, loss2l, ok2l, case_t))

        b.step(first + [Create(VGroup(rival.pic, mine.pic)), FadeIn(rival.cap), FadeIn(mine.cap),
                        Create(line.line)], t=1.4)
        b.step([FadeIn(case_t[0]), FadeIn(tag1), FadeIn(mark1, scale=2.5), FadeIn(line.tick[10]),
                FadeIn(line.name[10])], t=1.0, cue="Case one")
        b.step([Create(loss1), FadeIn(lossl)], t=1.0, cue="matches or undercuts it")
        b.step([Create(ok1), FadeIn(okl), FadeToColor(mine, ROW)], t=1.2,
               cue="Firm i is better off pricing above")
        b.step([Indicate(ok1, color=FOCUS)], t=0.8, cue="every price above the rival's")
        b.step([Indicate(tag1, color=FOCUS), Indicate(loss1, color=FOCUS)], t=0.9,
               cue="The rival charges five")
        b.step([Indicate(loss1, color=BROKEN), Indicate(lossl, color=BROKEN)], t=0.9,
               cue="five or less")
        b.step([Indicate(ok1, color=FOCUS)], t=0.8, cue="anything above five")
        b.step([Indicate(okl, color=FOCUS)], t=0.8, cue="it sells nothing and loses nothing")
        b.step([Circumscribe(okl, color=KEEP)], t=0.9, cue="Zero beats a loss")
        b.step([FadeOut(VGroup(loss1, ok1, lossl, okl, mark1, tag1, case_t[0])), FadeIn(case_t[1]),
                FadeIn(tag2), FadeIn(mark2, scale=2.5)], t=1.0, cue="Case two")
        b.step([Create(loss2), FadeIn(loss2l)], t=1.0, cue="Undercutting means a loss")
        b.step([Create(ok2), FadeIn(ok2l)], t=1.0, cue="Matching or pricing above earns zero")
        b.step([Indicate(ok2, color=FOCUS)], t=0.9, cue="So every price of ten or more")

        # ---- 2. case three: no best response
        ax, chart, profit = g2_bchart(40, 6.0, 4.3)
        curve = ax.plot(profit, x_range=[10, 39.5], color=ROW, stroke_width=7)
        approach = VGroup(*[Dot(ax.c2p(p, profit(p)), color=FOCUS, radius=0.09)
                            for p in (38, 39, 39.9)])
        open_c = Circle(radius=0.09, color=ROW, stroke_width=4).move_to(ax.c2p(40, 1800))
        lim = DashedLine(ax.c2p(0, 1800), ax.c2p(40, 1800), color=BROKEN, stroke_width=3)
        why3 = VGroup(text("case 3: rival between\ncost and monopoly price", BODY, FOCUS,
                           line_spacing=0.8),
                      text("undercut by as little as possible", BODY),
                      eq(r"\pi(38) < \pi(39) < \pi(39.9) < 1800", 42),
                      text("there is always a higher price", BODY, FOCUS),
                      eq(r"BR_i(40) = \varnothing", 52, BROKEN)) \
            .arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        second = st.place("full", Group(VGroup(chart, curve, approach, open_c, lim), why3)
                          .arrange(RIGHT, buff=0.7))
        b.step(second + [Create(chart), Create(curve)], t=1.4, cue="Case three, the strange one")
        b.step([Write(why3[0])], t=1.0, cue="between cost and the monopoly price")
        b.step([Write(why3[1])], t=1.0, cue="Firm i wants to undercut")
        b.step([FadeIn(approach[0], scale=2.5), Write(why3[2][:5])], t=0.9, cue="Thirty-nine earns more")
        b.step([FadeIn(approach[1], scale=2.5)], t=0.8, cue="Thirty-nine point nine earns")
        b.step([FadeIn(approach[2], scale=2.5), Write(why3[2][5:])], t=0.9,
               cue="There is always a higher price")
        b.step([Write(why3[3])], t=0.8, cue="that earns more")
        b.step([Create(lim), FadeIn(open_c, scale=2)], t=1.0, cue="closer and closer to one thousand")
        b.step([Indicate(open_c, color=BROKEN)], t=0.8, cue="never reaches it")
        b.step([Write(why3[4])], t=1.0, cue="There is no best response at all")
        b.step([Circumscribe(why3[4], color=BROKEN)], t=0.9, cue="The best response correspondence")

        # ---- 3. case four: a unique best response, 55
        ax4, chart4, _ = g2_bchart(70, 6.0, 4.3)
        curve4 = ax4.plot(profit, x_range=[10, 69.5], color=ROW, stroke_width=7)
        peak = Dot(ax4.c2p(55, 2025), color=KEEP, radius=0.12)
        drop = DashedLine(ax4.c2p(55, 0), ax4.c2p(55, 2025), color=KEEP, stroke_width=3)
        peak_t = text("55", LABEL, KEEP).next_to(ax4.c2p(55, 0), DOWN, buff=0.14)
        why4 = VGroup(text("case 4: rival above the\nmonopoly price", BODY, FOCUS, line_spacing=0.8),
                      text("charge the monopoly price,\nstill undercut", BODY, line_spacing=0.8),
                      eq(r"BR_i(70) = \{55\}", 52, KEEP)) \
            .arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        third = st.place("full", Group(VGroup(chart4, curve4, peak, drop, peak_t), why4)
                         .arrange(RIGHT, buff=0.7))
        b.step(third + [Create(chart4), Create(curve4), Write(why4[0])], t=1.4,
               cue="Case four")
        b.step([FadeIn(peak, scale=2.5), Create(drop), FadeIn(peak_t), Write(why4[1])], t=1.2,
               cue="Now firm i can charge")
        b.step([Write(why4[2]), Indicate(peak, color=FOCUS)], t=1.0, cue="So the unique best response")

        # ---- 4. a set, not a line: against Cournot's smooth falling line
        cax, cch = axes_panel([0, 95, 15], [0, 95, 15], width=3.6, height=3.6)
        cline = Line(cax.c2p(45, 0), cax.c2p(0, 90), color=ROW, stroke_width=6)
        walk = Dot(cax.c2p(45, 0), color=FOCUS, radius=0.1)
        ctext = VGroup(text("Cournot: a small change,\na small response", LABEL, GREY_A,
                            line_spacing=0.8),
                       text("rival's output", LABEL, COL).next_to(cax.x_axis, DOWN, buff=0.25))
        cwhole = VGroup(cch, cline, walk, ctext[1])
        ctext[0].next_to(cwhole, UP, buff=0.3)
        bax, bch = axes_panel([0, 100, 10], [0, 100, 10], width=5.4, height=4.6)
        region = Polygon(bax.c2p(0, 0), bax.c2p(10, 10), bax.c2p(10, 100), bax.c2p(0, 100),
                         color=KEEP, fill_color=KEEP, fill_opacity=0.35, stroke_width=3)
        gap = DashedLine(bax.c2p(10, 10), bax.c2p(55, 55), color=BROKEN, stroke_width=6)
        flat = Line(bax.c2p(55, 55), bax.c2p(100, 55), color=KEEP, stroke_width=7)
        edge = Line(bax.c2p(10, 10), bax.c2p(10, 100), color=FOCUS, stroke_width=7)
        jump = Dot(bax.c2p(40, 40), color=FOCUS, radius=0.12)
        blab = VGroup(text("rival's price", LABEL, COL).next_to(bax.x_axis, DOWN, buff=0.25),
                      text("firm i's best prices", LABEL, ROW).rotate(PI / 2)
                      .next_to(bax.y_axis, LEFT, buff=0.25),
                      text("any price above", LABEL, KEEP).move_to(bax.c2p(5, 70)).rotate(PI / 2),
                      text("none", LABEL, BROKEN).next_to(bax.c2p(32, 36), DR, buff=0.1),
                      text("55", LABEL, KEEP).next_to(bax.c2p(100, 55), UP, buff=0.1))
        btitle = text("Bertrand: a set, and it can be empty", LABEL, GREY_A) \
            .next_to(bch, UP, buff=0.3)
        fourth = st.place("full", Group(VGroup(ctext[0], cwhole), VGroup(btitle, bch, region, gap,
                                                                         flat, edge, jump, blab))
                          .arrange(RIGHT, buff=1.0))
        b.step(fourth + [Create(cch), Create(cline), FadeIn(walk), FadeIn(ctext[0]), FadeIn(ctext[1]),
                         Create(bch), FadeIn(btitle)], t=1.4, cue="Notice how different this is")
        b.step([MoveAlongPath(walk, cline)], t=1.6, cue="a small change in the rival's choice")
        b.step([FadeIn(region), FadeIn(blab[0]), FadeIn(blab[1]), FadeIn(blab[2])], t=1.0,
               cue="Here, a rival price of forty")
        b.step([FadeIn(jump, scale=2.5), Flash(jump, color=FOCUS), Create(flat), FadeIn(blab[4])],
               t=0.9, cue="just below it")
        b.step([Create(edge)], t=1.0, cue="a rival price at cost")
        b.step([Flash(bax.c2p(10, 10), color=FOCUS)], t=0.8, cue="changes everything")
        b.step([Indicate(edge, color=FOCUS)], t=0.9, cue="need not be unique")
        b.step([Circumscribe(edge, color=FOCUS)], t=0.9, cue="as in case two")
        b.step([Create(gap), FadeIn(blab[3])], t=1.0, cue="need not even exist")
        b.step([Circumscribe(gap, color=BROKEN)], t=0.9, cue="as in case three")
        b.step([Indicate(region, color=FOCUS)], t=0.9, cue="A best response is a set")
        b.step([Indicate(gap, color=BROKEN)], t=0.9, cue="the set can be empty")
        b.step([Indicate(VGroup(cline, region), color=FOCUS)], t=0.9, cue="two lines and look for a crossing")
        b.step([Circumscribe(btitle, color=FOCUS)], t=1.0, cue="case by case")
        b.run()


def g2_ladder(start, places=0, height=4.4, top=65):
    """A vertical price scale from 0 to `top` with firm 1's tag on its left and firm 2's on
    its right, each placed at its price in `start` = (p1, p2); the cost line sits at 10.

    Returns a VGroup with .tags[i] (box + .num, a DecimalNumber), .at(i, p) (where tag i
    sits at price p) and .cost (the dashed marginal-cost line). Move a tag with g2_move().
    """
    axis = Line(DOWN * height / 2, UP * height / 2, color=GREY_B, stroke_width=4)
    group = VGroup(axis)
    # read the axis's current height so positions survive st.place() scaling the group
    y = lambda p: axis.get_bottom() + UP * axis.height * p / top
    group.at = lambda i, p: y(p) + RIGHT * (-1.25 if i == 0 else 1.25) * axis.height / height
    group.cost = DashedLine(y(10) + LEFT * 2.2, y(10) + RIGHT * 2.2, color=FOCUS, stroke_width=3)
    group.cost_t = text("marginal cost 10", LABEL, FOCUS).next_to(axis, DOWN, buff=0.25)
    group.tags = []
    for i, colour in enumerate((ROW, COL)):
        num = DecimalNumber(start[i], num_decimal_places=places, font_size=40, color=colour)
        box = RoundedRectangle(width=1.5, height=0.72, corner_radius=0.15, color=colour,
                               stroke_width=4)
        tag = VGroup(box, num).move_to(group.at(i, start[i]))
        tag.num, tag.box = num, box
        num.add_updater(lambda m, box=box: m.move_to(box))
        group.tags.append(tag)
    group.add(group.cost, group.cost_t, *group.tags)
    return group


def g2_move(lad, i, p0, p1):
    """Animations that slide tag i of a g2_ladder from price p0 to p1, its number counting."""
    return [lad.tags[i].box.animate.move_to(lad.at(i, p1)),
            ChangingDecimal(lad.tags[i].num, lambda s: p0 + (p1 - p0) * s, rate_func=linear)]


class BeatBertrandUnique(Scene):
    """(10, 10) on a price ladder, the two-step uniqueness proof with tags stepping to cost,
    and the three assumptions with the capacity fix. Four pictures, 173 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBertrandUnique")

        def tagrow(lad, f1, f2):
            f1.next_to(lad.tags[0], LEFT, buff=0.5)
            f2.next_to(lad.tags[1], RIGHT, buff=0.5)

        # ---- 1. the candidate (10, 10)
        lad = g2_ladder((10, 10))
        f1 = actor("building-factory-2", "firm 1", 1.6, MUTED)
        f2 = actor("building-factory-2", "firm 2", 1.6, MUTED)
        tagrow(lad, f1, f2)
        t1 = MathTex("p_2 = 10", r"\Rightarrow", r"BR_1 = \{p_1 \ge 10\}", r"\ni 10",
                     font_size=46)
        t2 = VGroup(eq("(10, 10) \\text{ is a Nash equilibrium}", 46, KEEP),
                    eq(r"\pi_1 = \pi_2 = 0", 46, KEEP))
        t3 = VGroup(text("pricing at cost is weakly dominated", BODY, FOCUS),
                    text("any higher price with demand does at least as well,\nstrictly better "
                         "against some rival prices", LABEL, GREY_A, line_spacing=0.8),
                    text("the equilibrium promised earlier", BODY, KEEP))
        words = VGroup(t1, *t2, *t3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        first = st.place("full", VGroup(VGroup(f1, lad, f2), words).arrange(RIGHT, buff=0.9))
        up1 = Arrow(lad.at(0, 12), lad.at(0, 40), buff=0, color=KEEP, stroke_width=6)
        up2 = Arrow(lad.at(1, 12), lad.at(1, 40), buff=0, color=KEEP, stroke_width=6)

        b.step(first + [Create(lad), Create(VGroup(f1.pic, f2.pic)), FadeIn(f1.cap), FadeIn(f2.cap)],
               t=1.4)
        b.step([FadeToColor(f1, ROW), FadeToColor(f2, COL), Indicate(lad.cost, color=FOCUS)], t=1.0,
               cue="Both firms charge marginal cost")
        b.step([Indicate(lad.tags[1], color=FOCUS)], t=0.8, cue="Suppose firm two charges ten")
        b.step([Write(t1[:2])], t=0.9, cue="By case two")
        b.step([Write(t1[2]), GrowArrow(up1)], t=1.2, cue="any price of ten or more")
        b.step([Write(t1[3]), Indicate(lad.tags[0], color=FOCUS)], t=0.8, cue="In particular, ten is")
        b.step([GrowArrow(up2)], t=0.9, cue="The same argument holds")
        b.step([Write(t2[0]), Circumscribe(VGroup(lad.tags[0], lad.tags[1]), color=KEEP)], t=1.2,
               cue="So ten, ten is a Nash equilibrium")
        b.step([Write(t2[1])], t=0.9, cue="Each firm earns zero")
        b.step([Write(t3[0])], t=1.0, cue="weakly dominated")
        b.step([Write(t3[1])], t=1.2, cue="Any higher price at which demand")
        b.step([Indicate(up1, color=FOCUS), Indicate(up2, color=FOCUS)], t=0.9,
               cue="strictly better against some")
        b.step([Write(t3[2])], t=1.0, cue="promised earlier")

        # ---- 2. step one: with p1 > p2 somebody deviates (the three cases, then numbers)
        lad2 = g2_ladder((50, 5))
        g1 = actor("building-factory-2", "firm 1", 1.6, MUTED)
        g2 = actor("building-factory-2", "firm 2", 1.6, MUTED)
        tagrow(lad2, g1, g2)
        s1 = text("Step 1: p_1 > p_2 is impossible", BODY, FOCUS)
        c1 = MathTex(r"p_2 < c:\ \text{loses; above } p_1 \text{ earns } 0", font_size=40)
        c2 = MathTex(r"p_2 = c:\ \text{earns } 0;\ \text{matching } p_1 \text{ earns more}",
                     font_size=40)
        c3 = MathTex(r"p_2 > c:\ p_1 \text{ sells nothing; } p_1 \in (c, p_2) \text{ earns more}",
                     font_size=40)
        n1 = MathTex(r"p_1 = 39:\ 100 - 39 = 61 \text{ units},\ \text{margin } 29", font_size=40,
                     color=KEEP)
        x1 = text("(50, 40) cannot be an equilibrium", BODY, BROKEN)
        words2 = VGroup(s1, c1, c2, c3, n1, x1).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        second = st.place("full", VGroup(VGroup(g1, lad2, g2), words2).arrange(RIGHT, buff=0.7))
        gap = Line(lad2.at(0, 10) + RIGHT * 1.25, lad2.at(0, 40) + RIGHT * 1.25, color=KEEP,
                   stroke_width=12)
        b.step(second + [Create(lad2), Create(VGroup(g1.pic, g2.pic)), FadeIn(g1.cap), FadeIn(g2.cap)],
               t=1.4, cue="Is it the only one")
        b.step([Write(s1), FadeToColor(g1, ROW), FadeToColor(g2, COL)], t=0.8, cue="Step one")
        b.step([Indicate(lad2.tags[0], color=FOCUS)], t=0.8, cue="Suppose firm one charges more")
        b.step([Write(c1), Indicate(lad2.tags[1], color=BROKEN)], t=1.2, cue="below cost")
        b.step(g2_move(lad2, 1, 5, 60), t=0.8, cue="above firm one")
        b.step(g2_move(lad2, 1, 60, 10) + [Write(c2)], t=0.8, cue="If firm two prices at cost")
        b.step(g2_move(lad2, 1, 10, 50), t=0.8, cue="matching firm one")
        b.step(g2_move(lad2, 1, 50, 40) + [Write(c3)], t=0.8, cue="If firm two prices above cost")
        b.step([Indicate(lad2.tags[0], color=BROKEN)], t=0.8, cue="firm one sells nothing")
        b.step([Create(gap)], t=0.9, cue="between cost and firm two's price")
        b.step([Indicate(lad2.tags[0], color=FOCUS), Indicate(lad2.tags[1], color=FOCUS)], t=0.9,
               cue="Firm one at fifty")
        b.step(g2_move(lad2, 0, 50, 39) + [Write(n1)], t=1.4, cue="If it moved to thirty-nine")
        b.step([Write(x1), Indicate(n1, color=KEEP)], t=1.0, cue="So fifty, forty cannot")

        # ---- 3. step two: the common price is undercut down to cost (3a: the argument)
        lad3a = g2_ladder((40, 40), places=2)
        h1a = actor("building-factory-2", "firm 1", 1.5, MUTED)
        h2a = actor("building-factory-2", "firm 2", 1.5, MUTED)
        tagrow(lad3a, h1a, h2a)
        s2 = text("Step 2: the common price is cost", BODY, FOCUS)
        d1 = text("same price above cost: shade it just\nbelow, take the whole market", LABEL, WHITE,
                  line_spacing=0.8)
        d2 = text("both below cost: both lose; price\nhigher, sell nothing", LABEL, WHITE,
                  line_spacing=0.8)
        words3a = VGroup(s2, d1, d2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        third = st.place("full", VGroup(VGroup(h1a, lad3a, h2a), words3a).arrange(RIGHT, buff=0.9))
        b.step(third + [Create(lad3a), Create(VGroup(h1a.pic, h2a.pic)), FadeIn(h1a.cap), FadeIn(h2a.cap)],
               t=0.9, cue="Step two")
        b.step([Write(s2), FadeToColor(h1a, ROW), FadeToColor(h2a, COL)], t=0.8, cue="The common price equals cost")
        b.step([Write(d1)] + g2_move(lad3a, 0, 40, 39.99), t=1.2, cue="firm one could shade its price")
        b.step(g2_move(lad3a, 0, 39.99, 40) + [Write(d2)], t=1.0, cue="If both charge below cost")
        b.step(g2_move(lad3a, 0, 40, 5) + g2_move(lad3a, 1, 40, 5), t=1.2, cue="both lose money")
        b.step(g2_move(lad3a, 0, 5, 40) + g2_move(lad3a, 1, 5, 40), t=0.8, cue="With numbers again")

        # ---- 3b. the numbers, the undercutting down to cost
        lad3 = g2_ladder((40, 40), places=2)
        h1 = actor("building-factory-2", "firm 1", 1.5, ROW)
        h2 = actor("building-factory-2", "firm 2", 1.5, COL)
        tagrow(lad3, h1, h2)
        bar = bars([900, 900], ["firm 1", "firm 2"], [ROW, COL], height=1.9, width=0.8, gap=0.4,
                   shown=["900", "900"])
        dev_val = [text("almost 1800", LABEL, ROW), text("0", LABEL, COL)]
        d3 = text("undercutting stops where\nthere is no margin left", BODY, KEEP, line_spacing=0.8)
        d4 = VGroup(eq("(10, 10)", 56, KEEP), text("the unique\nNash equilibrium", BODY, KEEP, line_spacing=0.8)) \
            .arrange(RIGHT, buff=0.3)
        d5 = text("two firms are enough:\nP = MC, profit zero", BODY, FOCUS, line_spacing=0.8)
        words3 = VGroup(d3, d4, d5).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        third_b = st.place("full", VGroup(VGroup(h1, lad3, h2), bar, words3).arrange(RIGHT, buff=0.6))
        new_a = bar.bar[0].copy().stretch_to_fit_height(2 * bar.bar[0].height).align_to(bar.base, DOWN)
        new_b = bar.bar[1].copy().stretch_to_fit_height(0.03).align_to(bar.base, DOWN)
        dev_val[0].next_to(new_a, UP, buff=0.14)
        dev_val[1].next_to(new_b, UP, buff=0.14)
        b.step(third_b + [Create(lad3), Create(VGroup(h1.pic, h2.pic)), FadeIn(h1.cap), FadeIn(h2.cap),
                          FadeIn(bar)], t=1.0, cue="Both at forty")
        b.step(g2_move(lad3, 0, 40, 39.99), t=0.9, cue="Firm one moves to thirty-nine point")
        b.step([Transform(bar.bar[0], new_a), Transform(bar.bar[1], new_b),
                FadeOut(bar.value[0]), FadeOut(bar.value[1]), FadeIn(dev_val[0]),
                FadeIn(dev_val[1])], t=1.2, cue="and earns almost eighteen hundred")
        b.step([Indicate(bar.bar[0], color=FOCUS)], t=0.8, cue="Nearly double")
        b.step(g2_move(lad3, 1, 40, 30) + g2_move(lad3, 0, 39.99, 29.99), t=1.0, cue="So any common price")
        b.step(g2_move(lad3, 0, 29.99, 20) + g2_move(lad3, 1, 30, 19.99), t=1.0, cue="above cost is undercut")
        b.step(g2_move(lad3, 0, 20, 10) + g2_move(lad3, 1, 19.99, 10) + [Write(d3)], t=1.2,
               cue="the undercutting only stops")
        b.step([Write(d4), Circumscribe(VGroup(lad3.tags[0], lad3.tags[1]), color=KEEP)], t=1.2,
               cue="So ten, ten is the unique")
        b.step([Write(d5)], t=1.0, cue="Two firms are enough")
        b.step([Circumscribe(d5, color=FOCUS), Indicate(lad3.cost, color=FOCUS)], t=1.0,
               cue="Price equals marginal cost")

        # ---- 4. the paradox rests on three assumptions
        cards = [actor("copy", "identical\nproducts", 1.5, MUTED),
                 actor("clock", "simultaneous\nchoices", 1.5, MUTED),
                 actor("building-factory-2", "each firm can serve\nthe whole market", 1.5, MUTED)]
        row = VGroup(*cards).arrange(RIGHT, buff=1.2)
        market = Rectangle(width=8.0, height=0.6, color=GREY_B, stroke_width=3)
        cheap = Rectangle(width=5.0, height=0.6, stroke_width=0, fill_color=ROW, fill_opacity=0.9) \
            .align_to(market, LEFT)
        left = Rectangle(width=3.0, height=0.6, stroke_width=0, fill_color=COL, fill_opacity=0.9) \
            .align_to(market, RIGHT)
        cap_t = VGroup(text("the cheap firm can serve", LABEL, ROW).next_to(cheap, UP, buff=0.12),
                       text("the rival keeps the rest", LABEL, COL).next_to(left, UP, buff=0.12))
        cap_h = text("capacity: undercutting no longer wins everything", BODY, FOCUS)
        note = VGroup(text("the price war stops before cost", BODY, KEEP),
                      text("Gibbons problem 1.7 (pp. 49-50): prove the uniqueness", LABEL, GREY_A),
                      text("positive margins in a duopoly? ask which assumption failed", BODY, FOCUS)) \
            .arrange(DOWN, buff=0.3)
        head = text("the Bertrand paradox: P = MC with two firms", BODY, FOCUS)
        market_g = VGroup(cap_h, VGroup(market, cheap, left, cap_t)).arrange(DOWN, buff=0.5)
        fourth = st.place("full", VGroup(head, row, market_g, note).arrange(DOWN, buff=0.3))
        b.step(fourth + [Write(head), Create(VGroup(*[c.pic for c in cards])),
                         *[FadeIn(c.cap) for c in cards]], t=1.4, cue="This is the Bertrand paradox")
        b.step([FadeToColor(cards[0], WHITE), Indicate(cards[0].pic, color=FOCUS)], t=0.8,
               cue="The products are identical")
        b.step([FadeToColor(cards[1], WHITE), Indicate(cards[1].pic, color=FOCUS)], t=0.8,
               cue="The choices are simultaneous")
        b.step([FadeToColor(cards[2], WHITE), Indicate(cards[2].pic, color=FOCUS)], t=0.8,
               cue="And each firm can serve")
        b.step([Indicate(VGroup(*cards), color=FOCUS)], t=1.0, cue="Relax any one of them")
        b.step([Create(market), FadeIn(cap_h)], t=1.0, cue="Think about the last one")
        b.step([FadeIn(cheap), FadeIn(cap_t[0])], t=1.0, cue="can serve only part")
        b.step([FadeIn(left), FadeIn(cap_t[1])], t=1.0, cue="The rival keeps the customers")
        b.step([Write(note[0])], t=1.0, cue="so the price war stops")
        b.step([Write(note[1])], t=1.0, cue="Gibbons problem one point seven")
        b.step([Indicate(note[1], color=FOCUS)], t=0.9, cue="prove this uniqueness")
        b.step([Indicate(head, color=FOCUS)], t=0.9, cue="two firms usually do earn profits")
        b.step([Indicate(cards[0], color=FOCUS)], t=0.9, cue="The paradox is a lesson")
        b.step([Circumscribe(VGroup(*cards), color=FOCUS)], t=1.0, cue="not a forecast")
        b.step([Write(note[2])], t=0.8, cue="When you see positive margins")
        b.step([Indicate(cards[0], color=FOCUS), Indicate(cards[1], color=FOCUS),
                Indicate(cards[2], color=FOCUS)], t=0.8, cue="which of the three")
        b.run()


class BeatCournotOrBertrand(Scene):
    """The same market under three games as bars, the one idea behind two names, which
    variable is hard to adjust, and the price staircase against the cartel temptation.
    Four pictures, 124 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotOrBertrand")

        # ---- 1. the same market, three outcomes
        names = ["monopoly\nor cartel", "Cournot\nduopoly", "Bertrand\nduopoly"]
        cols = [GREY_A, FOCUS, KEEP]
        price = bars([55, 40, 10], names, cols, height=3.0, width=1.1, gap=0.5)
        output = bars([45, 60, 90], names, cols, height=3.0, width=1.1, gap=0.5)
        profit = [text(s, LABEL, c).next_to(output.label[i], DOWN, buff=0.15)
                  for i, (s, c) in enumerate((("2,025 in all", GREY_A), ("900 each", FOCUS),
                                              ("0 each", KEEP)))]
        ptitle = text("price", BODY, WHITE).next_to(price, UP, buff=0.35)
        otitle = text("total output", BODY, WHITE).next_to(output, UP, buff=0.35)
        pair = VGroup(VGroup(ptitle, price), VGroup(otitle, output, *profit)).arrange(RIGHT, buff=1.2,
                                                                                    aligned_edge=DOWN)
        first = st.place("full", pair)
        b.step(first + [Create(price.base), Create(output.base)]
               + [FadeIn(x) for x in (*price.label, *output.label, ptitle, otitle)], t=1.4)
        b.step([GrowFromEdge(price.bar[0], DOWN), FadeIn(price.value[0])], t=0.8,
               cue="charges fifty-five")
        b.step([GrowFromEdge(output.bar[0], DOWN), FadeIn(output.value[0])], t=0.8,
               cue="sells forty-five")
        b.step([FadeIn(profit[0])], t=0.8, cue="earns two thousand")
        b.step([GrowFromEdge(price.bar[1], DOWN), FadeIn(price.value[1])], t=0.8,
               cue="Cournot duopoly charges")
        b.step([GrowFromEdge(output.bar[1], DOWN), FadeIn(output.value[1])], t=0.8, cue="sells sixty")
        b.step([FadeIn(profit[1])], t=0.8, cue="each firm earns nine hundred")
        b.step([GrowFromEdge(price.bar[2], DOWN), FadeIn(price.value[2])], t=0.8,
               cue="Bertrand duopoly charges")
        b.step([GrowFromEdge(output.bar[2], DOWN), FadeIn(output.value[2])], t=0.8, cue="sells ninety")
        b.step([FadeIn(profit[2])], t=0.8, cue="each firm earns zero")
        b.step([Circumscribe(VGroup(price.bar[2], output.bar[2]), color=KEEP)], t=1.0,
               cue="Exactly the competitive outcome")

        # ---- 2. one idea, two games: the three names and the two slopes
        pn = photo("john-nash", 1.5)
        pc = photo("cournot", 1.7)
        pb = photo("bertrand", 1.7)
        idea = VGroup(text("Nash equilibrium", HEAD, KEEP),
                      text("one idea, applied to two games", BODY, KEEP)) \
            .arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        top = Group(pn, idea).arrange(RIGHT, buff=0.7)
        cx, cch = axes_panel([0, 95, 15], [0, 95, 15], width=2.8, height=2.0)
        cl = Line(cx.c2p(45, 0), cx.c2p(0, 90), color=ROW, stroke_width=6)
        cw = Dot(cx.c2p(45, 0), color=FOCUS, radius=0.09)
        cdesc = VGroup(text("Cournot: a game of quantities", LABEL, FOCUS),
                       text("falls with the rival's output", LABEL, ROW)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        bx, bch = axes_panel([0, 100, 10], [0, 100, 10], width=2.8, height=2.0)
        bl = DashedLine(bx.c2p(10, 10), bx.c2p(55, 55), color=ROW, stroke_width=6)
        bw = Dot(bx.c2p(10, 10), color=FOCUS, radius=0.09)
        bdesc = VGroup(text("Bertrand: a game of prices", LABEL, KEEP),
                       text("rises with the rival's price", LABEL, ROW)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left = Group(pc, VGroup(cdesc, VGroup(cch, cl, cw)).arrange(DOWN, buff=0.25)) \
            .arrange(RIGHT, buff=0.4)
        right = Group(pb, VGroup(bdesc, VGroup(bch, bl, bw)).arrange(DOWN, buff=0.25)) \
            .arrange(RIGHT, buff=0.4)
        second = st.place("full", Group(top, Group(left, right).arrange(RIGHT, buff=0.8))
                          .arrange(DOWN, buff=0.5))
        b.step(second + [FadeIn(pn), FadeIn(pc), FadeIn(pb)], t=1.4,
               cue="These are not two solution concepts")
        b.step([Write(idea[0])], t=0.9, cue="Both are Nash equilibria")
        b.step([FadeIn(cdesc[0]), FadeIn(bdesc[0])], t=1.0, cue="What differs is the game")
        b.step([Indicate(cdesc[0], color=FOCUS), Indicate(bdesc[0], color=FOCUS)], t=0.9,
               cue="the variable each firm commits to")
        b.step([Indicate(pc.image, color=FOCUS)], t=0.8, cue="a Cournot equilibrium")
        b.step([Indicate(pb.image, color=FOCUS)], t=0.8, cue="a Bertrand equilibrium")
        b.step([Write(idea[1]), Circumscribe(idea, color=KEEP)], t=1.2, cue="They are one idea")
        b.step([Create(cch), Create(bch)], t=1.0, cue="the slopes differ too")
        b.step([Create(cl), FadeIn(cw), MoveAlongPath(cw, cl), FadeIn(cdesc[1])], t=1.6,
               cue="A Cournot best response falls")
        b.step([Create(bl), FadeIn(bw), MoveAlongPath(bw, Line(bx.c2p(10, 10), bx.c2p(55, 55))), FadeIn(bdesc[1])], t=1.6,
               cue="A Bertrand best response, where")

        # ---- 3. which variable is hard to adjust, and the hidden step
        slow = VGroup(icon("car", 1.5, MUTED), icon("building-factory-2", 1.5, MUTED),
                      icon("packages", 1.5, MUTED)).arrange(RIGHT, buff=0.4)
        fast = VGroup(icon("device-laptop", 1.5, MUTED), icon("apps", 1.5, MUTED)) \
            .arrange(RIGHT, buff=0.4)
        slow_t = text("capacity is hard to change", BODY, GREY_A)
        fast_t = text("output expands at almost no cost", BODY, GREY_A)
        slow_n = text("cars, cement, steel, commodities", LABEL, GREY_A)
        fast_n = text("software, digital goods", LABEL, GREY_A)
        slow_a = text("quantity is the choice: Cournot", BODY, FOCUS)
        fast_a = text("price is the choice: Bertrand", BODY, KEEP)
        fq = actor("building-factory-2", "firms", 1.0, MUTED)
        fm = actor("building-store", "market", 1.0, MUTED)
        fp1 = actor("building-factory-2", "firms", 1.0, MUTED)
        fc = actor("users", "buyers", 1.0, MUTED)
        crow = VGroup(fq, fm).arrange(RIGHT, buff=2.6)
        brow = VGroup(fp1, fc).arrange(RIGHT, buff=2.6)
        w1, w2 = flow(fq, fm, "quantities", FOCUS), flow(fp1, fc, "prices", KEEP)
        step_t = text("then the price clears the market", LABEL, FOCUS)
        none_t = text("no such step: serve whoever comes", LABEL, KEEP)
        lcol = VGroup(slow_t, slow, slow_n, slow_a, crow).arrange(DOWN, buff=0.4)
        rcol = VGroup(fast_t, fast, fast_n, fast_a, brow).arrange(DOWN, buff=0.4)
        two = VGroup(lcol, rcol).arrange(RIGHT, buff=1.2, aligned_edge=UP)
        step_t.next_to(crow, DOWN, buff=0.35)
        none_t.next_to(brow, DOWN, buff=0.35)
        w1, w2 = flow(fq, fm, "quantities", FOCUS), flow(fp1, fc, "prices", KEEP)
        third = st.place("full", VGroup(two, w1, w2, step_t, none_t))
        slow_icons, fast_icons = list(slow), list(fast)
        b.step(third + [Create(VGroup(*slow_icons)), Create(VGroup(*fast_icons)), FadeIn(slow_t), FadeIn(fast_t)],
               t=1.4, cue="So which model fits a market")
        b.step([FadeToColor(VGroup(*slow_icons), WHITE), FadeIn(slow_n)], t=1.0,
               cue="When capacity is hard to change")
        b.step([Write(slow_a)], t=1.0, cue="quantity is the strategic choice")
        b.step([FadeToColor(VGroup(*fast_icons), WHITE), FadeIn(fast_n)], t=1.0,
               cue="When output can expand at almost no cost")
        b.step([Write(fast_a)], t=1.0, cue="the price is the strategic choice")
        b.step([Create(VGroup(fq.pic, fm.pic)), FadeIn(fq.cap), FadeIn(fm.cap), GrowArrow(w1.arrow),
                FadeIn(w1.cap)], t=1.2, cue="Cournot hides a step here")
        b.step([Write(step_t)], t=1.0, cue="then the price is whatever sells")
        b.step([Create(VGroup(fp1.pic, fc.pic)), FadeIn(fp1.cap), FadeIn(fc.cap), GrowArrow(w2.arrow),
                FadeIn(w2.cap)], t=1.2, cue="Bertrand has no such step")
        b.step([Write(none_t)], t=1.0, cue="then serve whoever comes")

        # ---- 4. the price staircase and the temptation to break the cartel
        scale = Line(DOWN * 2.2, UP * 2.2, color=GREY_B, stroke_width=4)
        y = lambda p: scale.get_bottom() + UP * 4.4 * p / 60
        steps = []
        for i, (p, label, c) in enumerate(((55, "monopoly or cartel", GREY_A), (40, "Cournot", FOCUS),
                                           (10, "Bertrand", KEEP))):
            inner = VGroup(eq(str(p), 40, c), text(label, LABEL, c)).arrange(RIGHT, buff=0.2)
            tag = VGroup(RoundedRectangle(width=max(3.2, inner.width + 0.6), height=0.7,   # holds its words
                                          corner_radius=0.15, color=c, stroke_width=4), inner)
            inner.move_to(tag[0])
            tag.next_to(y(p) + RIGHT * (0.3 + 0.5 * i), RIGHT, buff=0)
            steps.append(tag)
        downs = [Arrow(steps[0].get_bottom(), steps[1].get_top(), buff=0.1, color=BROKEN, stroke_width=5),
                 Arrow(steps[1].get_bottom(), steps[2].get_top(), buff=0.1, color=BROKEN, stroke_width=5)]
        ptext = text("price", LABEL, GREY_A).next_to(scale, UP, buff=0.15)
        only = text("only the variable\nthe firms choose changed", LABEL, FOCUS, line_spacing=0.8) \
            .next_to(downs[1], RIGHT, buff=0.3)
        stairs = VGroup(scale, ptext, *steps, *downs, only)
        board = PayoffMatrix(["22.5", "30"], ["22.5", "30"],
                             [[(1012.5, 1012.5), (843.75, 1125)], [(1125, 843.75), (900, 900)]],
                             cell=(2.9, 1.1), size=36, row_colour=ROW, col_colour=COL)
        btext = text("the cartel temptation", LABEL, GREY_A).next_to(board, UP, buff=0.35)
        final = text("Same concept, different game, very different market", BODY, KEEP)
        fourth = st.place("full", VGroup(VGroup(stairs, VGroup(btext, board).arrange(DOWN, buff=0.2))
                                         .arrange(RIGHT, buff=0.9), final).arrange(DOWN, buff=0.45))
        b.step(fourth + [Create(scale), FadeIn(ptext)] + [FadeIn(t_) for t_ in steps], t=1.2,
               cue="In both models")
        b.step([Indicate(steps[0], color=FOCUS)], t=0.8, cue="more than a cartel would")
        b.step([Indicate(steps[2], color=FOCUS)], t=0.8, cue="far more extreme")
        b.step([Indicate(steps[0], color=FOCUS)], t=0.8, cue="Read the table down the price column")
        b.step([Succession(Indicate(steps[1], color=FOCUS), GrowArrow(downs[0]),
                           Indicate(steps[2], color=FOCUS), GrowArrow(downs[1]))], t=1.2, cue="Fifty-five")
        b.step([Indicate(VGroup(*downs), color=FOCUS)], t=0.9, cue="a step away from the cartel")
        b.step([Write(only)], t=1.0, cue="the only thing that changed")
        b.step([FadeIn(btext), FadeIn(board)], t=1.2, cue="the cartel row")
        # on the cell's own border: these payoffs fill the cell, and board.ring() would touch them
        hold_ring = board.cells[(0, 0)].copy().set_fill(opacity=0).set_stroke(FOCUS, 7)
        b.step([Create(hold_ring)], t=1.0, cue="Each firm would like the cartel to hold")
        b.step([Create(board.mark(1, 0, 0)), Create(board.mark(0, 1, 1))], t=1.0,
               cue="gains by breaking it")
        b.step([Write(final)], t=1.4, cue="Same concept, different game")
        b.run()


def g2_bos(cell, size, players=True):
    """The battle of the sexes as a PayoffMatrix (Alex picks the row, Chris the column)."""
    return PayoffMatrix(["opera", "football"], ["opera", "football"],
                        [[(2, 1), (0, 0)], [(0, 0), (1, 2)]],
                        row_player="Alex" if players else None,
                        col_player="Chris" if players else None, cell=cell, size=size,
                        row_colour=ROW, col_colour=COL)


class BeatMixedDef(Scene):
    """Mixed strategies: what they are, why players mix, the expected-payoff sum on the board,
    and Alex's two payoff lines against Chris's q. Four pictures, 106 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMixedDef")

        # ---- 1. two equilibria, each knowing the other's move; then a distribution over actions
        board = g2_bos((3.0, 1.6), 40)
        quest = icon("question-mark", 1.3, FOCUS)
        dist = bars([0.6, 0.4], ["opera", "football"], [COL, COL], height=1.9, width=0.9, gap=0.5,
                    shown=[eq("q", 38, COL), eq("1-q", 38, COL)])
        pure = bars([1.0, 0.0], ["opera", "football"], [COL, COL], height=1.9, width=0.9, gap=0.5,
                    shown=[text("1", BODY, COL), text("0", BODY, COL)])
        pure.move_to(dist)
        knows = text("each knows what\nthe other does", LABEL, GREY_A, line_spacing=0.8)
        defs = VGroup(MathTex(r"\sigma_i", r"\in", r"\Sigma_i", "=", r"\Delta(S_i)", font_size=52),
                      text("a probability distribution\nover the pure strategies", LABEL, GREY_A,
                           line_spacing=0.8),
                      text("a pure strategy: probability one on one action", LABEL, FOCUS)) \
            .arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        right = VGroup(quest, dist, defs).arrange(DOWN, buff=0.4)
        pure.move_to(dist)
        knows.next_to(board, DOWN, buff=0.3)
        first = st.place("full", VGroup(VGroup(board, knows), VGroup(right, pure))
                         .arrange(RIGHT, buff=0.9))
        right_g = VGroup(quest, dist, defs)
        b.step(first + [FadeIn(board)], t=1.4)
        rings = [board.ring(0, 0), board.ring(1, 1)]
        b.step([Create(r_) for r_ in rings], t=1.0, cue="two equilibria")
        b.step([FadeIn(knows)], t=0.9, cue="each player knows exactly")
        b.step([FadeIn(quest, scale=1.5)], t=0.9, cue="nobody is sure")
        b.step([FadeIn(dist)], t=1.2, cue="we let players randomise")
        b.step([Write(defs[0][:1]), Write(defs[1])], t=1.2,
               cue="A mixed strategy for player i")
        b.step([Write(defs[0][1:3])], t=0.9, cue="We write it sigma")
        b.step([Write(defs[0][3:])], t=1.0, cue="called delta of")
        b.step([FadeOut(dist), FadeIn(pure), Write(defs[2])], t=1.2,
               cue="A pure strategy is just the special mix")
        b.step([Indicate(pure.bar[0], color=FOCUS)], t=0.9, cue="probability one")
        b.step([Circumscribe(VGroup(board, defs[0]), color=KEEP)], t=1.2, cue="a corner of something larger")

        # ---- 2. why mix: be hard to predict
        keeper = actor("user", "goalkeeper", 2.0, MUTED)
        ball = icon("ball-football", 1.1, MUTED)
        left_v = VGroup(VGroup(ball, keeper).arrange(LEFT, buff=1.9),
                        text("always dives left", BODY, GREY_A)).arrange(DOWN, buff=0.5)
        boss = actor("user", "manager", 2.0, MUTED)
        cal = icon("calendar", 1.6, MUTED)
        right_v = VGroup(VGroup(boss, cal).arrange(RIGHT, buff=0.9),
                         text("always checks on Mondays", BODY, GREY_A)).arrange(DOWN, buff=0.5)
        why = text("to avoid being predictable", HEAD, KEEP)
        body = VGroup(VGroup(left_v, right_v).arrange(RIGHT, buff=1.4), why).arrange(DOWN, buff=0.8)
        dive = Arrow(keeper.pic.get_left() + LEFT * 0.1, keeper.pic.get_left() + LEFT * 1.3,
                     buff=0, color=BROKEN, stroke_width=7)
        beat_it = Arrow(ball.get_bottom() + DOWN * 0.15, ball.get_bottom() + RIGHT * 2.2 + DOWN * 0.15,
                        buff=0, color=KEEP, stroke_width=7)
        second = st.place("full", VGroup(body, dive, beat_it))
        b.step(second + [FadeOut(VGroup(*rings)), Create(VGroup(keeper.pic, ball, boss.pic, cal)), FadeIn(keeper.cap),
                         FadeIn(boss.cap), FadeIn(left_v[1]), FadeIn(right_v[1])], t=1.4,
               cue="Why would anyone randomise")
        b.step([Write(why)], t=1.0, cue="To avoid being predictable")
        b.step([FadeToColor(keeper, WHITE), FadeToColor(ball, WHITE), GrowArrow(dive)], t=1.0,
               cue="A goalkeeper who always dives left")
        b.step([GrowArrow(beat_it)], t=0.9, cue="is easy to beat")
        b.step([FadeToColor(boss, WHITE), FadeToColor(cal, WHITE), Indicate(cal, color=FOCUS)], t=1.0,
               cue="a manager who always checks")

        # ---- 3. expected payoffs: the profiles weighted by products of probabilities
        grid = g2_bos((3.1, 1.8), 40)
        # inside the cell, from its left edge: centred on a point near the corner, the long ones
        # ran across the cell's border
        weights = [eq(w, 36, FOCUS).move_to(grid.cells[(r, c)].get_corner(UL) + RIGHT * 0.15 + DOWN * 0.32,
                                            aligned_edge=LEFT)
                   for (r, c), w in (((0, 0), "pq"), ((0, 1), "p(1-q)"), ((1, 0), "(1-p)q"),
                                     ((1, 1), "(1-p)(1-q)"))]
        formula = MathTex(r"u_i(\sigma)", "=", r"\sum_{s \in S}", r"\sigma_1(s_1) \cdots \sigma_n(s_n)",
                          r"\,u_i(s)", font_size=44)
        indep = text("players randomise independently:\nthe probabilities multiply", LABEL, GREY_A,
                     line_spacing=0.8)
        third = st.place("full", VGroup(VGroup(grid, *weights), VGroup(formula, indep)
                                        .arrange(DOWN, buff=0.5, aligned_edge=LEFT))
                         .arrange(RIGHT, buff=0.7))
        b.step(third + [FadeIn(grid)], t=1.2, cue="With mixed strategies")
        b.step([FadeIn(w) for w in weights], t=1.2, cue="Each pure profile is weighted")
        b.step([Write(formula[:2])], t=1.0, cue="In symbols")
        b.step([Write(formula[2]), Indicate(grid, color=FOCUS)], t=1.2, cue="a sum over all pure profiles")
        b.step([Write(formula[3]), *[Indicate(w, color=FOCUS) for w in weights]], t=1.2,
               cue="the product of the probabilities")
        b.step([Write(formula[4]), Indicate(grid.pay[(0, 0)][0], color=FOCUS)], t=1.0,
               cue="of that pure profile")
        b.step([Write(indep), Circumscribe(VGroup(*weights), color=KEEP)], t=1.2,
               cue="Players randomise independently")

        # ---- 4. Alex's two payoff lines against Chris's q
        small = g2_bos((2.4, 1.1), 34)
        q_l = [eq("q", 34, COL), eq("1-q", 34, COL)]
        ax, panel = axes_panel([0, 1, 0.5], [0, 2, 1], width=5.2, height=4.0)
        panel.add(text("q = Chris at the opera", LABEL, COL).next_to(ax.x_axis, DOWN, buff=0.5),
                  text("Alex's expected payoff", LABEL, ROW).rotate(PI / 2)
                  .next_to(ax.y_axis, LEFT, buff=0.75))
        for v, s_ in ((0.5, "1/2"), (1.0, "1")):
            panel.add(text(s_, LABEL, GREY_A).next_to(ax.c2p(v, 0), DOWN, buff=0.14))
        for v in (1, 2):
            panel.add(text(str(v), LABEL, GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.14))
        opera_line = Line(ax.c2p(0, 0), ax.c2p(1, 2), color=ROW, stroke_width=7)
        foot_line = Line(ax.c2p(0, 1), ax.c2p(1, 0), color=WHITE, stroke_width=7)
        opera_t = eq("2q", 40, ROW).next_to(ax.c2p(0.9, 1.8), UL, buff=0.1)
        foot_t = eq("1-q", 40).next_to(ax.c2p(0.12, 0.88), UR, buff=0.1)
        half = DashedLine(ax.c2p(0.5, 0), ax.c2p(0.5, 2), color=GREY_B, stroke_width=3)
        d1 = Dot(ax.c2p(0.5, 1), color=ROW, radius=0.12)
        d2 = Dot(ax.c2p(0.5, 0.5), color=WHITE, radius=0.12)
        v1 = text("opera: 1", LABEL, ROW).next_to(d1, RIGHT, buff=0.15)
        v2 = text("football: 1/2", LABEL, WHITE).next_to(d2, RIGHT, buff=0.15)
        cross = Dot(ax.c2p(1 / 3, 2 / 3), color=FOCUS, radius=0.11)
        calc1 = MathTex("u_A(O, q)", "=", "2", "q", "+", "0", r"\,(1-q)", "=", "2q", font_size=40)
        calc2 = MathTex("u_A(F, q)", "=", "0", r"\cdot q", "+", "1", r"\,(1-q)", "=", "1-q",
                        font_size=40)
        goes = text("against a fair coin, Alex goes to the opera", LABEL, KEEP)
        leftc = VGroup(small, calc1, calc2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        goes.next_to(panel, DOWN, buff=0.25)
        q_l[0].next_to(small.cells[(1, 0)], DOWN, buff=0.15)
        q_l[1].next_to(small.cells[(1, 1)], DOWN, buff=0.15)
        fourth = st.place("full", VGroup(VGroup(leftc, *q_l), VGroup(panel, opera_line, foot_line, opera_t, foot_t,
                                                       half, d1, d2, v1, v2, cross, goes))
                          .arrange(RIGHT, buff=0.7))
        b.step(fourth + [FadeIn(small), Create(panel)], t=1.4, cue="Make it concrete")
        b.step([FadeIn(q_l[0])], t=0.8, cue="Chris go to the opera with probability")
        b.step([FadeIn(q_l[1])], t=0.8, cue="to the football with probability one minus")
        b.step([Indicate(small.pay[(0, 0)][0], color=FOCUS)], t=0.8, cue="she gets two when Chris is there")
        b.step([Indicate(small.pay[(0, 1)][0], color=FOCUS)], t=0.8, cue="and zero otherwise")
        b.step([Write(calc1), Create(opera_line), FadeIn(opera_t)], t=1.4,
               cue="Her expected payoff is two")
        b.step([Indicate(small.pay[(1, 0)][0], color=FOCUS)], t=0.8, cue="she gets zero when Chris is at")
        b.step([Indicate(small.pay[(1, 1)][0], color=FOCUS)], t=0.8, cue="one when Chris is at the football")
        b.step([Write(calc2), Create(foot_line), FadeIn(foot_t)], t=1.4, cue="Her expected payoff is one minus")
        b.step([Indicate(opera_line, color=FOCUS), Indicate(foot_line, color=FOCUS)], t=1.0,
               cue="Two straight lines")
        b.step([FadeIn(cross, scale=2.5), Flash(cross, color=FOCUS)], t=1.0, cue="Their crossing decides")
        b.step([Create(half)], t=0.8, cue="Try one value")
        b.step([FadeIn(d1, scale=2.5), FadeIn(v1)], t=0.9, cue="the opera gives Alex one")
        b.step([FadeIn(d2, scale=2.5), FadeIn(v2)], t=0.9, cue="the football gives one half")
        b.step([Write(goes), Circumscribe(d1, color=KEEP)], t=1.2, cue="So against a fair coin")
        b.run()
