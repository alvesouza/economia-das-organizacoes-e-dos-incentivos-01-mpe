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
