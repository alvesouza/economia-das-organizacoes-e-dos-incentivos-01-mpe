"""Lecture 3, group 3: the leader's output, what the equilibrium is, who gains, and October 1962.

Walk:    layoutcheck . --file scenes_g3.py --scene BeatLeader --min-text 20 --min-math 28
"""
from scenes_common import *

# ---- scenes ----


def g3_tex(rows, size=38):
    """Equations stacked, left-aligned, one per line of a derivation."""
    return VGroup(*[eq(r, size) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.42)


class BeatLeader(Scene):
    """Firm 1 builds first; firm 2's answer is a whole line; the derivation; the payoffs.
    Four pictures, 102 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatLeader")

        # ---- 1. the two plants and last week's market
        f1 = actor("building-factory-2", "firm 1", 3.4, MUTED)
        f2 = actor("building-factory-2", "firm 2", 3.4, MUTED)
        row = VGroup(f1, f2).arrange(RIGHT, buff=4.8)
        sees = flow(f2, f1, None, FOCUS).shift(UP * 0.7)
        eye = icon("eye", 0.9, FOCUS).next_to(sees.arrow, UP, buff=0.12)
        q1, q2 = eq("q_1", 48, ROW).next_to(f1.pic, UP, buff=0.25), eq("q_2", 48, COL).next_to(f2.pic, UP, buff=0.25)
        same = [text("makes 30", BODY, MUTED).next_to(f, DOWN, buff=0.2) for f in (f1, f2)]
        earn = [text("earns 900", BODY, MUTED).next_to(s, DOWN, buff=0.12) for s in same]
        who = text("Stackelberg, 1934", LABEL, GREY_A).next_to(VGroup(q1, q2), UP, buff=0.3).set_x(0)
        market = VGroup(eq("P = 100 - q_1 - q_2", 46), text("unit cost 10", BODY)).arrange(DOWN, buff=0.35)
        market.next_to(sees.arrow, DOWN, buff=0.45)
        first = st.place("full", VGroup(who, row, sees, eye, q1, q2, *same, *earn, market))

        b.step(first + [Create(f1.pic), Create(f2.pic), FadeIn(f1.cap), FadeIn(f2.cap)], t=1.2)
        b.step([FadeToColor(f1, ROW)], t=0.6, cue="let one firm move first")
        b.step([FadeIn(q1, shift=UP * 0.2)] + st.show("title", title("The leader builds first")),
               t=0.8, cue="Firm one builds its plant")
        b.step([FadeToColor(f2, COL), GrowArrow(sees.arrow), Create(eye)], t=0.9, cue="Firm two looks at it")
        b.step([FadeIn(q2, shift=UP * 0.2)], t=0.7, cue="and then decides")
        b.step([FadeIn(who)], t=0.7, cue="Heinrich von Stackelberg")
        b.step([FadeIn(market[0])], t=0.8, cue="The price is one hundred minus total output")
        b.step([FadeIn(market[1])], t=0.7, cue="a unit costs ten")
        b.step([FadeIn(same[0]), FadeIn(same[1])], t=0.7, cue="each made thirty")
        b.step([FadeIn(earn[0]), FadeIn(earn[1])], t=0.7, cue="earned nine hundred")

        # ---- 2-4. the plane: firm 2's answer is a line, firm 1 sits on it, the derivation
        ax, plot = axes_panel([0, 90, 30], [0, 50, 10], None, None, width=7.0, height=4.6)
        xq, yq = eq("q_1", 40, ROW).next_to(ax.c2p(90, 0), RIGHT, buff=0.25), \
            eq("q_2", 40, COL).next_to(ax.c2p(0, 50), UP, buff=0.2)

        def on(x):
            return ax.c2p(x, (90 - x) / 2)

        line = Line(on(0), on(90), color=COL, stroke_width=6)
        n45, n90 = text("45", LABEL, GREY_A).next_to(ax.c2p(0, 45), LEFT, buff=0.12), \
            text("90", LABEL, GREY_A).next_to(ax.c2p(90, 0), DOWN, buff=0.12)
        old = VGroup(Dot(ax.c2p(30, 30), radius=0.12, color=MUTED), text("30, 30", LABEL, MUTED).next_to(ax.c2p(30, 30), UR, buff=0.1))
        tell = text("firm 2's answer", LABEL, COL).next_to(on(62), UR, buff=0.12)
        stop = [DashedLine(ax.c2p(x, 0), ax.c2p(x, (90 - x) / 2), color=ROW, stroke_width=3) for x in (15, 60, 75)]
        pts = [Dot(on(x), radius=0.11, color=COL) for x in (15, 60, 75)]
        guess = Dot(ax.c2p(60, 40), radius=0.14, color=ROW)
        nope = icon("x", 0.7, BROKEN).next_to(guess, RIGHT, buff=0.1)
        leader = Dot(on(60), radius=0.15, color=ROW)
        stand = Dot(on(45), radius=0.17, color=KEEP)
        marks = VGroup(DashedLine(on(45), ax.c2p(45, 0), color=KEEP, stroke_width=4),
                       DashedLine(on(45), ax.c2p(0, 22.5), color=KEEP, stroke_width=4),
                       text("45", LABEL, KEEP).next_to(ax.c2p(45, 0), DOWN, buff=0.12),
                       text("22.5", LABEL, KEEP).next_to(ax.c2p(0, 22.5), LEFT, buff=0.12))
        chart = VGroup(plot, xq, yq, n45, n90, line, old, tell, *stop, *pts, guess, nope, leader, stand, marks)

        slot = Rectangle(width=5.2, height=5.0, stroke_width=0)             # the right column, shared in turn
        VGroup(chart, slot).arrange(RIGHT, buff=1.4)
        card = Letter("firm 2", [("sees q\u2081 = 15", "37.5"), ("sees q\u2081 = 60", "15"),
                                 ("sees q\u2081 = 75", "7.5")], COL, width=5.2, size=LABEL + 2).move_to(slot)
        rows = g3_tex([r"\pi_1 = (90 - q_1 - q_2)\,q_1",
                       r"q_2 = \tfrac{90 - q_1}{2}",
                       r"\pi_1 = \left(45 - \tfrac{q_1}{2}\right) q_1",
                       r"\pi_1 = 45\,q_1 - \tfrac{q_1^2}{2}",
                       r"45 - q_1 = 0",
                       r"q_1 = 45"], 44).move_to(slot)
        # one scale for both firms: the same 900 must not stand at two heights
        won = [bars([900, v], ["same\nmoment", who_], [MUTED, c], height=3.0 * max(900, v) / 1012.5, width=0.8, gap=0.5,
                    fmt="{:,g}", size=26) for v, who_, c in ((1012.5, "first", ROW), (506.25, "second", COL))]
        result = VGroup(*won).arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        heads = VGroup(text("firm 1", LABEL + 2, ROW).next_to(won[0], UP, buff=0.5),
                       text("firm 2", LABEL + 2, COL).next_to(won[1], UP, buff=0.5))
        heads[1].match_y(heads[0])
        price = text("price 32.5", BODY, WHITE).next_to(heads, UP, buff=0.3)
        out = VGroup(result, heads, price).move_to(slot)
        second = st.place("full", VGroup(chart, slot, card, rows, out))
        tied = [chart, card, rows, out]

        b.step(second + [Create(ax), FadeIn(xq), FadeIn(yq),
                         FadeIn(n45), FadeIn(n90), FadeIn(card.paper), FadeIn(card.rule), FadeIn(card.head)], t=1.0, cue="Start at the end")
        b.step([Create(stop[0]), FadeIn(card.ask[0])], t=0.7, cue="Firm two has seen q one")
        b.step([FadeIn(pts[0], scale=2.0), FadeIn(card.say[0])], t=0.8, cue="Its best response is ninety minus q one")
        b.step([FadeIn(old)], t=0.7, cue="We know that formula")
        b.step([Create(stop[1]), FadeIn(pts[1], scale=2.0), FadeIn(card.ask[1]), FadeIn(card.say[1])], t=0.8, cue="It is not a number")
        b.step([Create(line), FadeIn(tell), Create(stop[2]), FadeIn(pts[2], scale=2.0), FadeIn(card.ask[2]), FadeIn(card.say[2])], t=1.2, cue="It is a whole line")
        b.step([Indicate(line, color=FOCUS)], t=0.8, cue="one answer for every")
        b.step([Indicate(card, color=FOCUS, scale_factor=1.04)], t=1.0, cue="The line is the letter")
        b.step([FadeIn(guess, scale=2.0)], t=0.8, cue="So it does not choose a point")
        b.step([Create(nope)], t=0.6, cue="anywhere in the picture")
        b.step([FadeOut(nope), guess.animate.move_to(on(60)).set_color(ROW)], t=1.0,
               cue="It chooses a point on the line")
        b.step([FadeOut(guess), FadeOut(card), FadeIn(leader), FadeIn(rows[0])], t=0.9, cue="Write the profit of firm one")
        b.step([Indicate(leader, color=FOCUS)], t=0.7, cue="The margin, times q one")
        b.step([Indicate(rows[0], color=FOCUS)], t=0.7, cue="The margin is the price minus the cost")
        b.step([FadeIn(rows[1]), Indicate(line, color=FOCUS)], t=0.9, cue="Now put the line")
        b.step([FadeIn(rows[2]), leader.animate.move_to(on(30))], t=1.0, cue="Half of the ninety goes away")
        b.step([FadeIn(rows[3]), leader.animate.move_to(on(75))], t=1.0, cue="Multiply it out")
        b.step([FadeIn(rows[4]), leader.animate.move_to(on(52))], t=1.0, cue="Take the derivative")
        b.step([FadeIn(rows[5], scale=1.2), leader.animate.move_to(on(45)).set_color(KEEP), FadeIn(marks[0]),
                FadeIn(marks[2])], t=0.9, cue="So firm one makes forty-five")
        b.step([FadeIn(marks[1]), FadeIn(marks[3])], t=0.8, cue="And firm two answers with")

        b.step([FadeOut(rows), FadeIn(price), FadeIn(heads)], t=0.8, cue="The price is thirty-two and a half")
        b.step([GrowFromEdge(won[0].bar[1], DOWN), FadeIn(won[0].value[1]), FadeIn(won[0].base), FadeIn(won[0].label[1])],
               t=0.9, cue="Firm one earns one thousand and twelve")
        b.step([GrowFromEdge(won[1].bar[1], DOWN), FadeIn(won[1].value[1]), FadeIn(won[1].base), FadeIn(won[1].label[1])],
               t=0.9, cue="Firm two earns about five hundred and six")
        b.step([GrowFromEdge(won[0].bar[0], DOWN), FadeIn(won[0].value[0]), FadeIn(won[0].label[0]),
                GrowFromEdge(won[1].bar[0], DOWN), FadeIn(won[1].value[0]), FadeIn(won[1].label[0])],
               t=1.0, cue="Compare that with nine hundred each")
        b.step([Indicate(VGroup(won[0].bar[0], won[1].bar[0]), color=FOCUS)], t=0.8,
               cue="The same firms, the same buyers")
        b.step([Indicate(won[0].bar[1], color=FOCUS), Indicate(won[0].value[1], color=FOCUS)], t=0.8,
               cue="Firm one gained by moving first")
        b.step([Indicate(line, color=FOCUS)], t=0.8, cue="and by being seen")
        b.run()


def g3_plane(width=7.0, height=4.6):
    """The (q1, q2) plane with firm 2's line. Returns ax, the drawn group, a function on(x) for the line."""
    ax, plot = axes_panel([0, 90, 30], [0, 50, 10], None, None, width=width, height=height)
    xq = eq("q_1", 40, ROW).next_to(ax.c2p(90, 0), RIGHT, buff=0.25)
    yq = eq("q_2", 40, COL).next_to(ax.c2p(0, 50), UP, buff=0.2)
    return ax, VGroup(plot, xq, yq)


class BeatWriteItWhole(Scene):
    """The equilibrium is a number and a whole line. Four pictures, 85.5 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWriteItWhole")

        # ---- 1. the empty answer sheet
        sheet = Letter("the equilibrium", [("firm 1", "45"), ("firm 2", "22.5")], WHITE, width=8.4, size=46)
        pen = icon("pencil", 2.4, MUTED).next_to(sheet, RIGHT, buff=0.7)
        ask = text("?", 140, FOCUS).next_to(sheet, LEFT, buff=0.8)
        no = icon("x", 2.0, BROKEN).move_to(sheet.paper.get_corner(UR))
        first = st.place("full", VGroup(ask, sheet, pen).arrange(RIGHT, buff=0.8))
        no.move_to(sheet.paper.get_corner(UR))

        b.step(first + [FadeIn(sheet.paper), FadeIn(sheet.rule), FadeIn(sheet.head), Create(pen)], t=1.2)
        b.step([FadeIn(sheet.ask[0]), FadeIn(sheet.ask[1])], t=0.8, cue="Write it down before I do")
        b.step([FadeIn(sheet.say[0], scale=1.3)] + st.show("title", title("What is the equilibrium?")),
               t=0.8, cue="It is tempting to write forty-five")
        b.step([FadeIn(sheet.say[1], scale=1.3), FadeIn(ask, scale=1.4)], t=0.8, cue="and twenty-two and a half")
        b.step([Indicate(VGroup(sheet.say[0], sheet.say[1]), color=FOCUS)], t=0.8, cue="where the market ends up")
        b.step([Create(no)], t=0.8, cue="They are not the equilibrium")

        # ---- 2. two profit hills: against a number, along the line
        ax, plot = axes_panel([0, 90, 30], [0, 1200, 400], None, None, width=8.6, height=4.6)
        xq = eq("q_1", 40, ROW).next_to(ax.c2p(90, 0), RIGHT, buff=0.25)
        yq = text("firm 1's profit", LABEL, ROW).next_to(ax.c2p(0, 1200), UP, buff=0.2).align_to(ax.c2p(0, 0), LEFT)
        red = ax.plot(lambda q: (67.5 - q) * q, x_range=[0, 67.5], color=BROKEN, stroke_width=6)
        grn = ax.plot(lambda q: (45 - q / 2) * q, x_range=[0, 90], color=KEEP, stroke_width=6)
        red_cap = text("firm 2 stuck at 22.5", LABEL, BROKEN).move_to(ax.c2p(76, 1060))
        grn_cap = text("firm 2\non its line", LABEL, KEEP, line_spacing=0.8).move_to(ax.c2p(76, 150))
        top = Dot(ax.c2p(33.75, 1139.06), radius=0.14, color=BROKEN)
        top_v = DashedLine(ax.c2p(33.75, 1139.06), ax.c2p(33.75, 0), color=BROKEN, stroke_width=3)
        top_h = DashedLine(ax.c2p(33.75, 1139.06), ax.c2p(0, 1139.06), color=BROKEN, stroke_width=3)
        t_n = [text("33.75", LABEL, BROKEN).next_to(ax.c2p(33.75, 0), DOWN, buff=0.12),
               text("1,139", LABEL, BROKEN).next_to(ax.c2p(0, 1139.06), LEFT, buff=0.12)]
        at45 = Dot(ax.c2p(45, 1012.5), radius=0.17, color=FOCUS)
        v45 = DashedLine(ax.c2p(45, 1012.5), ax.c2p(45, 0), color=FOCUS, stroke_width=3)
        n45 = text("45", LABEL, FOCUS).next_to(ax.c2p(45, 0), DOWN, buff=0.12)
        h45 = text("1,012.5", LABEL, FOCUS).next_to(ax.c2p(0, 1012.5), LEFT, buff=0.12)
        h45_l = DashedLine(ax.c2p(45, 1012.5), ax.c2p(0, 1012.5), color=FOCUS, stroke_width=3)
        cross45 = icon("x", 0.8, BROKEN).next_to(at45, UR, buff=0.0)
        chart = VGroup(plot, xq, yq, red, grn, red_cap, grn_cap, top, top_v, top_h, *t_n, v45, at45, n45, h45, h45_l, cross45)
        second = st.place("full", chart)

        b.step(second + [Create(ax), FadeIn(xq), FadeIn(yq)], t=1.0, cue="Test them")
        b.step([Create(red), FadeIn(red_cap)], t=1.2, cue="If firm two were fixed")
        b.step([FadeIn(top, scale=2.0), Create(top_v), FadeIn(t_n[0])], t=0.9,
               cue="best response of firm one would be thirty-three")
        b.step([Create(top_h), FadeIn(t_n[1])], t=0.8, cue="about one thousand one hundred and thirty-nine")
        b.step([FadeIn(at45, scale=2.0), Create(v45), FadeIn(n45), FadeIn(h45), Create(h45_l)], t=0.9, cue="which is more")
        b.step([Create(cross45)], t=0.7, cue="not a best response to the number")
        b.step([Create(grn), FadeIn(grn_cap), FadeToColor(at45, KEEP)], t=1.2, cue="It is a best response to the line")

        # ---- 3. the equilibrium as two letters, the second a whole line
        l1 = Letter("firm 1", [("builds", "45")], ROW, width=5.2, size=44)
        mx, mp = axes_panel([0, 90, 30], [0, 50, 10], None, None, width=5.4, height=3.6)
        mline = Line(mx.c2p(0, 45), mx.c2p(90, 0), color=COL, stroke_width=5)
        mdot = Dot(mx.c2p(45, 22.5), radius=0.12, color=ROW)
        mup = Arrow(mx.c2p(30, 22.5), mx.c2p(30, 30), buff=0, color=BROKEN, stroke_width=5)
        mq = eq("q_1", 34, ROW).next_to(mx.c2p(90, 0), RIGHT, buff=0.2)
        mr = eq("q_2", 34, COL).next_to(mx.c2p(0, 50), UP, buff=0.15)
        mini = VGroup(mp, mq, mr, mline, mdot, mup)
        paper = Rectangle(width=mini.width + 0.8, height=mini.height + 1.3, color=GREY_A, stroke_width=3,
                          fill_color=GREY_E, fill_opacity=0.55)
        mini.move_to(paper).shift(DOWN * 0.3)
        head = text("firm 2", 44, COL).next_to(paper.get_top(), DOWN, buff=0.2)
        l2 = VGroup(paper, head, mini)
        keep = text("keeps firm 1 in place", LABEL, KEEP)
        third = st.place("full", VGroup(VGroup(l1, l2).arrange(RIGHT, buff=1.0)))
        mdot_far = Dot(mx.c2p(30, 30), radius=0.12, color=ROW)

        b.step(third + [FadeIn(l1.paper), FadeIn(l1.rule), FadeIn(l1.head), FadeIn(paper), FadeIn(head)], t=1.0,
               cue="The equilibrium is this")
        b.step([FadeIn(l1.ask[0]), FadeIn(l1.say[0], scale=1.3)], t=0.8, cue="Firm one makes forty-five")
        b.step([FadeIn(mp), FadeIn(mq), FadeIn(mr)], t=0.8, cue="Firm two makes ninety minus")
        b.step([Create(mline)], t=1.0, cue="for every q one")
        b.step([FadeIn(mdot, scale=2.0), Indicate(mline, color=FOCUS)], t=0.9, cue="It is the rest")
        b.step([mdot.animate.move_to(mx.c2p(30, 30)), GrowArrow(mup)], t=1.0, cue="If it cut back")
        b.step([Indicate(mup, color=BROKEN)], t=0.8, cue="firm two would expand")

        # ---- 4. the bluff, the plant, the regret, commitment
        ax4, g4 = g3_plane(8.4, 5.2)

        def on(x):
            return ax4.c2p(x, (90 - x) / 2)

        gline = Line(on(0), on(90), color=MUTED, stroke_width=5)
        say30 = Line(ax4.c2p(0, 30), ax4.c2p(90, 30), color=COL, stroke_width=6)
        c30 = text("firm 2: 30, whatever you do", LABEL, COL).next_to(ax4.c2p(90, 30), UL, buff=0.12).shift(UP * 0.25)
        cour = VGroup(Dot(ax4.c2p(30, 30), radius=0.15, color=KEEP), text("Cournot", LABEL, KEEP).next_to(ax4.c2p(30, 30), DL, buff=0.12))
        bl = Dot(ax4.c2p(45, 30), radius=0.15, color=ROW)
        v45b = DashedLine(ax4.c2p(45, 0), ax4.c2p(45, 30), color=ROW, stroke_width=4)
        n45b = text("45", LABEL, ROW).next_to(ax4.c2p(45, 0), DOWN, buff=0.12)
        regret = Arrow(ax4.c2p(45, 22.5), ax4.c2p(33.75, 22.5), buff=0.1, color=BROKEN, stroke_width=6)
        r_n = text("33.75", LABEL, BROKEN).next_to(ax4.c2p(33.75, 22.5), DOWN, buff=0.2)
        plant = actor("building-factory-2", "firm 1", 2.2, ROW)
        lock, hid = icon("lock", 1.2, FOCUS), icon("eye-off", 1.3, MUTED)
        g_cap = text("firm 2's best answers", LABEL, GREY_A).next_to(on(72), UR, buff=0.18)
        plane = VGroup(g4, gline, g_cap, say30, c30, *cour, bl, v45b, n45b, regret, r_n)
        fourth = st.place("full", VGroup(plane, plant).arrange(RIGHT, buff=0.8))
        lock.next_to(plant.pic, UP, buff=0.35)
        hid.next_to(plant.pic, UP, buff=0.35)
        cour.set_opacity(0)

        b.step(fourth + [Create(ax4), FadeIn(g4[1:]), Create(gline), FadeIn(g_cap), Create(plant.pic), FadeIn(plant.cap)], t=1.2,
               cue="There are other Nash equilibria here")
        b.step([Create(say30), FadeIn(c30)], t=1.0, cue="Let firm two announce")
        b.step([FadeIn(cour[0].set_opacity(1), scale=2.0)], t=0.8, cue="best response of firm one is thirty")
        b.step([FadeIn(cour[1].set_opacity(1))], t=0.7, cue="We are back at Cournot")
        b.step([Indicate(cour[0], color=FOCUS)], t=0.8, cue="nobody gains by moving alone")
        b.step([FadeToColor(say30, BROKEN), FadeToColor(c30, BROKEN)], t=0.8, cue="But it is the football bluff again")
        b.step([FadeIn(bl, scale=2.0), Create(v45b), FadeIn(n45b), FadeToColor(plant, ROW)], t=1.0,
               cue="Show firm two a plant of forty-five")
        b.step([Indicate(say30, color=BROKEN)], t=0.8, cue="it will not make thirty")
        b.step([bl.animate.move_to(ax4.c2p(45, 22.5)).set_color(KEEP), FadeOut(say30), FadeOut(c30), FadeOut(cour)],
               t=1.0, cue="It will make twenty-two and a half")
        b.step([GrowArrow(regret), FadeIn(r_n)], t=1.0, cue="firm one does have a regret")
        b.step([Indicate(plant.pic, color=BROKEN)], t=0.8, cue="It would like to shrink its plant")
        b.step([FadeIn(lock)], t=0.9, cue="it cannot")
        b.step([Indicate(lock, color=FOCUS, scale_factor=1.3)], t=0.8, cue="That is commitment")
        b.step([FadeOut(regret), FadeOut(r_n), FadeOut(lock), FadeIn(hid)], t=0.9,
               cue="Hide the plant")
        b.step([bl.animate.move_to(ax4.c2p(30, 30)).set_color(KEEP)], t=1.2, cue="back at thirty each")
        b.run()


class BeatWhoGains(Scene):
    """Two markets compared, then the totals, then three separate questions. Three pictures, 69 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWhoGains")

        # ---- 1. two demand charts: together, with a leader
        def market(q, p, split):
            ax, plot = axes_panel([0, 100, 20], [0, 100, 20], None, None, width=5.2, height=3.9)
            xq, yp = text("Q", LABEL, GREY_A).next_to(ax.c2p(100, 0), RIGHT, buff=0.2), \
                text("P", LABEL, GREY_A).next_to(ax.c2p(0, 100), UP, buff=0.15)
            dem = Line(ax.c2p(0, 100), ax.c2p(100, 0), color=FOCUS, stroke_width=6)
            cost = DashedLine(ax.c2p(0, 10), ax.c2p(100, 10), color=MUTED, stroke_width=3)
            cost_n = text("cost 10", LABEL, MUTED).next_to(ax.c2p(0, 10), LEFT, buff=0.12)
            dot = Dot(ax.c2p(q, p), radius=0.13, color=WHITE)
            down = DashedLine(ax.c2p(q, p), ax.c2p(q, 0), color=WHITE, stroke_width=3)
            side = DashedLine(ax.c2p(q, p), ax.c2p(0, p), color=WHITE, stroke_width=3)
            qn = text(f"{q:g}", LABEL, WHITE).next_to(ax.c2p(q, 0), DOWN, buff=0.1)
            pn = text(f"{p:g}", LABEL, WHITE).next_to(ax.c2p(0, p), LEFT, buff=0.1)
            tri = Polygon(ax.c2p(0, 100), ax.c2p(0, p), ax.c2p(q, p), stroke_width=0, fill_color=WHITE, fill_opacity=0.22)
            rects = [Rectangle(width=ax.c2p(w, 0)[0] - ax.c2p(0, 0)[0], height=ax.c2p(0, p - 10)[1] - ax.c2p(0, 0)[1],
                               stroke_width=0, fill_color=c, fill_opacity=0.75)
                     .move_to(ax.c2p(x0, 10), aligned_edge=DL) for (x0, w, c, _) in split]
            pays = [text(f"{v:,g}", 24, BLACK).move_to(r) for r, v in zip(rects, (split[0][3], split[1][3]))]
            g = VGroup(plot, xq, yp, cost, cost_n, dem, tri, *rects, *pays, down, side, dot, qn, pn)
            g.parts = dict(ax=ax, plot=plot, dem=dem, cost=VGroup(cost, cost_n), dot=VGroup(dot, down, side, qn, pn),
                           rects=rects, pays=pays, tri=tri, xy=VGroup(xq, yp))
            return g

        left = market(60, 40, [(0, 30, ROW, 900), (30, 30, COL, 900)])
        right = market(67.5, 32.5, [(0, 45, ROW, 1012.5), (45, 22.5, COL, 506.25)])
        for g, who in ((left, "same moment"), (right, "a leader")):
            g.head = text(who, HEAD, WHITE).next_to(g.parts["plot"], UP, buff=0.25)
        buy = [text("1,800", 28, WHITE).move_to(left.parts["ax"].c2p(17, 61)),
               text("2,278", 28, WHITE).move_to(right.parts["ax"].c2p(19, 57))]
        gain = [text("+112.5", 30, ROW).move_to(right.parts["ax"].c2p(82, 80)),
                text("\u2212393.75", 30, COL).move_to(right.parts["ax"].c2p(82, 64))]
        panel = VGroup(VGroup(left, left.head).arrange(DOWN, buff=0.2), VGroup(right, right.head).arrange(DOWN, buff=0.2)) \
            .arrange(RIGHT, buff=1.1)
        right.shift(UP * (left.parts["ax"].c2p(0, 0) - right.parts["ax"].c2p(0, 0))[1])      # one ground line
        for g in (left, right):
            g.head.next_to(g.parts["plot"], UP, buff=0.3)
        # re-seat the labels that were placed before the arrangement moved the charts
        buy[0].move_to(left.parts["ax"].c2p(17, 61)), buy[1].move_to(right.parts["ax"].c2p(19, 57))
        gain[0].move_to(right.parts["ax"].c2p(82, 80)), gain[1].move_to(right.parts["ax"].c2p(82, 64))
        first = st.place("full", VGroup(panel, *buy, *gain))
        L, R = left.parts, right.parts

        b.step(first + [Create(L["ax"]), FadeIn(L["xy"]), Create(L["dem"]), Create(R["ax"]), FadeIn(R["xy"]), Create(R["dem"])], t=1.2)
        b.step(st.show("title", title("Better for whom?")), t=0.6, cue="Ask it separately")
        b.step([FadeIn(L["cost"]), FadeIn(R["cost"])], t=0.8, cue="An equilibrium says that nobody gains")
        b.step([Indicate(L["dem"], color=FOCUS), Indicate(R["dem"], color=FOCUS)], t=0.8,
               cue="It does not say that the result is good")
        b.step([FadeIn(left.head), FadeIn(right.head)], t=0.8, cue="Put the two markets side by side")
        b.step([FadeIn(L["dot"], scale=1.5)], t=0.9, cue="When they move together, sixty units")
        b.step([FadeIn(L["rects"][0]), FadeIn(L["rects"][1]), FadeIn(L["pays"][0]), FadeIn(L["pays"][1])], t=0.9,
               cue="at a price of forty")
        b.step([FadeIn(R["dot"], scale=1.5)], t=0.9, cue="With a leader")
        b.step([FadeIn(R["rects"][0]), FadeIn(R["rects"][1]), FadeIn(R["pays"][0]), FadeIn(R["pays"][1])], t=0.9,
               cue="thirty-two and a half")
        b.step([FadeIn(gain[0], scale=1.3), Indicate(R["rects"][0], color=FOCUS)], t=0.9,
               cue="Firm one gains a little more")
        b.step([FadeIn(gain[1], scale=1.3), Indicate(R["rects"][1], color=FOCUS)], t=0.9, cue="Firm two loses")
        b.step([FadeIn(L["tri"]), FadeIn(R["tri"])], t=0.9, cue="And the buyers gain")
        b.step([FadeIn(buy[0]), FadeIn(buy[1])], t=0.9, cue="Their surplus goes from one thousand eight hundred")

        # ---- 2. totals
        pie = bars([3600, 3797, 4050], ["same\nmoment", "a leader", "price =\ncost"], [MUTED, WHITE, MUTED],
                   height=4.6, width=1.9, gap=0.8, fmt="{:,g}", size=40)
        sad = icon("mood-sad", 3.0, COL)
        less = text("\u2212393.75", 44, COL)
        side_ = VGroup(sad, less, text("not a Pareto\nimprovement", 38, BROKEN, line_spacing=0.8)).arrange(DOWN, buff=0.3)
        nope = icon("x", 1.0, BROKEN).next_to(side_[2], LEFT, buff=0.2)
        second = st.place("full", VGroup(pie, VGroup(side_, nope)).arrange(RIGHT, buff=1.3))
        nope.next_to(side_[2], LEFT, buff=0.2)

        b.step(second + [FadeIn(pie.base), GrowFromEdge(pie.bar[0], DOWN), FadeIn(pie.value[0]), FadeIn(pie.label[0])],
               t=1.0, cue="Add everything up")
        b.step([GrowFromEdge(pie.bar[1], DOWN), FadeIn(pie.value[1]), FadeIn(pie.label[1])], t=1.0,
               cue="about three thousand eight hundred")
        b.step([Indicate(pie.bar[1], color=FOCUS)], t=0.8, cue="The pie is bigger")
        b.step([FadeIn(sad), FadeIn(less)], t=0.9, cue="But firm two has less")
        b.step([FadeIn(side_[2]), Create(nope)], t=0.9, cue="not a Pareto improvement")
        b.step([GrowFromEdge(pie.bar[2], DOWN), FadeIn(pie.value[2]), FadeIn(pie.label[2]), FadeToColor(pie.bar[2], FOCUS)],
               t=1.1, cue="With the price equal to the cost")

        # ---- 3. three questions, three lamps
        lamps = [actor("bulb", w, 4.6, MUTED, 38) for w in ("an equilibrium?", "who gains,\nwho loses?", "anything\nwasted?")]
        row = VGroup(*lamps).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        third = st.place("full", row)
        stop = icon("x", 1.0, BROKEN).move_to((lamps[0].pic.get_center() + lamps[1].pic.get_center()) / 2)
        stop2 = icon("x", 1.0, BROKEN).move_to((lamps[1].pic.get_center() + lamps[2].pic.get_center()) / 2)

        b.step(third + [Create(l.pic) for l in lamps] + [FadeIn(l.cap) for l in lamps], t=1.2, cue="Three questions")
        b.step([FadeToColor(lamps[0], FOCUS)], t=0.7, cue="Is it an equilibrium")
        b.step([FadeToColor(lamps[1], WHITE)], t=0.7, cue="Who gains, and who loses")
        b.step([FadeToColor(lamps[2], WHITE)], t=0.7, cue="And is anything wasted")
        b.step([FadeToColor(lamps[1], MUTED), FadeToColor(lamps[2], MUTED), Create(stop), Create(stop2)], t=0.9,
               cue="The first one never answers")
        plant = icon("building-factory-2", 3.0, ROW)
        see = VGroup(plant.copy(), icon("eye", 1.9, FOCUS), icon("cash", 2.4, KEEP)).arrange(RIGHT, buff=0.4)
        hide = VGroup(plant.copy(), icon("eye-off", 1.9, MUTED), icon("x", 2.2, BROKEN)).arrange(RIGHT, buff=0.4)
        see_n, hide_n = text("seen: it pays", HEAD, KEEP).next_to(see, DOWN, buff=0.3), \
            text("hidden: it does not", HEAD, MUTED).next_to(hide, DOWN, buff=0.3)
        both = st.place("full", VGroup(VGroup(see, see_n), VGroup(hide, hide_n)).arrange(DOWN, buff=0.9))
        b.step(both + [Create(see), FadeIn(see_n)], t=1.0, cue="Between firms")
        b.step([Create(hide), FadeIn(hide_n)], t=1.0, cue="but only when the other side")
        b.run()


def g3_oct(width=10.4, height=5.8, **kw):
    """The October tree, growing right, whole words, the last stage's oval."""
    t = GameTree(CUBA, names=("US", "USSR"), words=CUBA_WORDS, grow=RIGHT, width=width, height=height,
                 sets=[("ENR", "END")], size=28, pay_size=38, name_size=28, **kw)
    t.who["E"].shift(DOWN * 0.55 + LEFT * 0.35)
    t.act["E"].shift(UP * 0.4 + LEFT * 0.6)             # clear of the word on the line into E
    return t


G3_ROWS, G3_COLS = ["ir", "id", "er", "ed"], ["br", "bd", "gr", "gd"]
G3_BOARD = [[(0, 0)] * 4, [(0, 0)] * 4,
            [(10, -10), (10, -10), (-5, -5), (-100, -100)],
            [(10, -10), (10, -10), (-100, -100), (-100, -100)]]
G3_SIX = [(0, 2), (0, 3), (1, 2), (1, 3), (3, 0), (3, 1)]


def g3_best(board):
    """(row, col, who) of every best response of the board, ties included."""
    out = []
    for c in range(4):
        top = max(board[r][c][0] for r in range(4))
        out += [(r, c, 0) for r in range(4) if board[r][c][0] == top]
    for r in range(4):
        top = max(board[r][c][1] for c in range(4))
        out += [(r, c, 1) for c in range(4) if board[r][c][1] == top]
    return out


class BeatMissiles(Scene):
    """October 1962 as a game: the tree, the order of the endings, the 4 x 4 board, the three frames.
    Five pictures, 80.7 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMissiles")

        # ---- 1. the question, then the tree built on its words
        ph = drift(photo("excomm", 8.4))
        t = g3_oct()
        t3 = g3_oct()
        b.step(st.place("full", ph) + [FadeIn(ph)], t=1.2)
        b.step(st.show("title", title("October 1962 as a game")), t=0.6, cue="Was the threat of October credible")
        tree = st.place("full", t)
        bone = VGroup(*t.edge.values(), *t.node.values())
        b.step(tree + [Create(bone), FadeIn(t.who[""])], t=1.2, cue="The United States moves first")
        b.step([FadeIn(t.act["I"]), Indicate(t.edge["I"], color=FOCUS)], t=0.8, cue="Ignore the missiles")
        b.step([FadeIn(t.pay["I"])], t=0.7, cue="Zero and zero")
        b.step([FadeIn(t.act["E"]), Indicate(t.edge["E"], color=FOCUS)], t=0.8, cue="Or escalate")
        b.step([FadeIn(t.who["E"])], t=0.6, cue="Then the Soviet Union moves")
        b.step([FadeIn(t.act["EB"]), Indicate(t.edge["EB"], color=FOCUS)], t=0.8, cue="Back down")
        b.step([FadeIn(t.pay["EB"])], t=0.8, cue="Ten for the United States")
        b.step([FadeIn(t.act["EN"]), Indicate(t.edge["EN"], color=FOCUS)], t=0.8, cue="Or go on")
        b.step([FadeIn(t.who["EN"]), Indicate(t.node["EN"], color=FOCUS)], t=0.8, cue="Then comes the last stage")
        b.step([FadeIn(t.act["ENR"]), FadeIn(t.act["END"]), Indicate(t.edge["ENR"], color=FOCUS),
                Indicate(t.edge["END"], color=FOCUS)], t=1.0, cue="Both choose at the same moment")
        b.step([Create(t.oval[0]), FadeIn(t.who["ENR"])], t=0.9, cue="neither sees the other")
        b.step([FadeIn(t.act["ENRr"]), FadeIn(t.act["ENRd"]), FadeIn(t.act["ENDr"]), FadeIn(t.act["ENDd"])],
               t=1.2, cue="Retreat, or doomsday")
        b.step([FadeIn(t.pay["ENRr"])], t=0.8, cue="If both retreat")
        b.step([Indicate(t.pay["ENRr"], color=FOCUS)], t=0.7, cue="Minus five each")
        b.step([FadeIn(t.pay["ENRd"]), FadeIn(t.pay["ENDr"]), FadeIn(t.pay["ENDd"])] + t.walk(["ENRd", "ENDr", "ENDd"], BROKEN, 7),
               t=1.1, cue="If either one chooses doomsday")
        b.step([Indicate(VGroup(t.pay["ENRd"], t.pay["ENDr"], t.pay["ENDd"]), color=BROKEN)], t=0.8,
               cue="Minus one hundred each")

        # ---- 2. the endings in order, best to worst
        def ladder(vals, name):
            rungs = VGroup(*[text(v, 72, MUTED) for v in vals]).arrange(DOWN, buff=0.55)
            return VGroup(text(name, HEAD + 6, MUTED), rungs).arrange(DOWN, buff=0.45), rungs
        us, us_r = ladder(["10", "0", "\u22125", "\u2212100"], "US")
        ru, ru_r = ladder(["0", "\u22125", "\u221210", "\u2212100"], "USSR")
        best, worst = text("best", HEAD, KEEP), text("worst", HEAD, BROKEN)
        mid = VGroup(best, worst)
        both = VGroup(us, mid, ru).arrange(RIGHT, buff=1.6)
        mid.arrange(DOWN, buff=3.2).move_to(both.get_center())
        second = st.place("full", both)
        best.move_to([mid.get_x(), us_r[0].get_y(), 0]), worst.move_to([mid.get_x(), us_r[3].get_y(), 0])

        b.step(second + [FadeIn(us), FadeIn(ru)], t=0.8, cue="The numbers are not history")
        b.step([FadeToColor(us, ROW), FadeToColor(ru, COL)], t=1.0, cue="put the endings in order")
        b.step([FadeIn(best), FadeIn(worst), Indicate(us_r[0], color=KEEP), Indicate(ru_r[0], color=KEEP)], t=1.0, cue="from best to worst")

        # ---- 3. the letters, then the 4 x 4 board with its six equilibria
        la = Letter("US", [("at the start", "ignore: i"), ("in the war", "retreat: r")], ROW, width=6.2, size=LABEL + 10)
        lb = Letter("USSR", [("if escalated", "back down: b"), ("in the war", "retreat: r")], COL, width=6.2,
                    size=LABEL + 10)
        names_a = text("ir   id   er   ed", 54, ROW).next_to(la, DOWN, buff=0.4)
        names_b = text("br   bd   gr   gd", 54, COL).next_to(lb, DOWN, buff=0.4)
        letters = VGroup(VGroup(la, names_a), VGroup(lb, names_b)).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        third = st.place("full", letters)

        b.step(third + [FadeIn(la.paper), FadeIn(la.rule), FadeIn(la.head), FadeIn(lb.paper), FadeIn(lb.rule),
                        FadeIn(lb.head)], t=1.0, cue="First, count the letters")
        b.step([FadeIn(la.ask[0]), FadeIn(la.ask[1]), FadeIn(lb.ask[0]), FadeIn(lb.ask[1])], t=0.9,
               cue="Each side has two places")
        b.step([FadeIn(la.say[0]), FadeIn(la.say[1]), FadeIn(lb.say[0]), FadeIn(lb.say[1])], t=0.9,
               cue="two actions at each")
        b.step([FadeIn(names_a), FadeIn(names_b)], t=0.9, cue="Four strategies against four")

        m = PayoffMatrix(G3_ROWS, G3_COLS, G3_BOARD, row_player="US", col_player="USSR", cell=(2.7, 1.18), size=38)
        fourth = st.place("full", m)
        pays = [m.submobjects[2 * k + 1] for k in range(16)]
        boxes = [m.submobjects[2 * k] for k in range(16)]
        labels = VGroup(*m.row_labels, *m.col_labels, m.row_player, m.col_player)
        marks = [m.mark(r, c, w) for r, c, w in g3_best(G3_BOARD)]
        rings = [m.ring(r, c) for r, c in G3_SIX]
        bluff = [rings[k] for k in (1, 2, 3, 4)]

        b.step(fourth + [Create(VGroup(*boxes)), FadeIn(labels)], t=0.9, cue="Sixteen cells")
        b.step([FadeIn(VGroup(*pays))], t=0.8, cue="If you fill them in")
        b.step([Create(VGroup(*marks))], t=0.8, cue="mark the best responses")
        b.step([Create(VGroup(*rings))], t=1.4, cue="six Nash equilibria")
        b.step([FadeToColor(VGroup(*bluff), BROKEN), Flash(rings[1], color=BROKEN)], t=1.0, cue="some of the six are bluffs")

        # ---- 4. the three frames
        full = st.place("full", t3)
        t3.scale(0.95)                                             # room for three frames, one inside the other
        f_last, f_sov, f_all = t3.frame("EN", buff=0.12), t3.frame("E", buff=0.26), t3.frame("", buff=0.4)

        b.step(full + [FadeIn(VGroup(*t3.submobjects))], t=1.0, cue="Second, find the cuts")
        b.step([Create(f_last)], t=1.0, cue="The last stage is one subgame")
        b.step([Indicate(t3.oval[0], color=FOCUS)], t=0.8, cue="the oval stays whole")
        b.step([FadeToColor(f_last, MUTED), Create(f_sov)], t=1.0, cue="The Soviet decision")
        b.step([FadeToColor(f_sov, MUTED), Create(f_all)], t=1.0, cue="the whole tree is the third")
        b.step([Indicate(f_all, color=FOCUS, scale_factor=1.02)], t=0.8, cue="Three subgames")
        b.step([FadeToColor(f_last, FOCUS), FadeToColor(f_all, MUTED)], t=1.0, cue="start with the smallest one")
        b.run()


def g3_hop(a, b, colour):
    """An arrow from one cell's numbers to a neighbour's: one player's switch."""
    d = b.get_center() - a.get_center()
    side = RIGHT if abs(d[1]) < 0.1 else UP * np.sign(d[1])
    return Arrow(a.get_edge_center(side), b.get_edge_center(-side), buff=0.12, color=colour, stroke_width=7)


class BeatWarStage(Scene):
    """The last stage as a 2 x 2 board with a button at each side: two equilibria. Three pictures, 70.5 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWarStage")

        # ---- 1. the board and its two equilibria
        m = PayoffMatrix(["retreat", "doomsday"], ["retreat", "doomsday"],
                         [[(-5, -5), (-100, -100)], [(-100, -100), (-100, -100)]], cell=(3.4, 1.65), size=42)
        pay = {k: m.submobjects[2 * i + 1] for i, k in enumerate(m.cells)}
        one, two = m.col_labels                                                  # both names on one baseline
        two.shift(UP * (one[0].get_bottom() - two[0].get_bottom())[1])
        pads = [model("button", 2.3, loop=False), model("button", 2.3, loop=False)]
        left = Group(pads[0], text("US", BODY, ROW)).arrange(DOWN, buff=0.1)
        right = Group(pads[1], text("USSR", BODY, COL)).arrange(RIGHT, buff=0.25)
        left.next_to(VGroup(*m.row_labels), LEFT, buff=0.25)
        right.next_to(VGroup(*m.col_labels), UP, buff=0.05)
        same = text("gain: 0", BODY, FOCUS).next_to(m.cells[(0, 1)].get_corner(DR), RIGHT, buff=0.2)
        first = st.place("full", Group(m, left, right, same))
        us_hop, ru_hop = g3_hop(pay[(0, 0)], pay[(1, 0)], ROW), g3_hop(pay[(0, 0)], pay[(0, 1)], COL)
        no = [icon("x", 0.7, BROKEN).move_to(h.get_center()) for h in (us_hop, ru_hop)]
        ring_good = m.ring(0, 0)
        ring_mad = m.ring(1, 1)
        edge_mad = m.ring(1, 1, BROKEN).scale(1.1)
        up_hop = g3_hop(pay[(1, 1)], pay[(0, 1)], ROW)
        ring_col = RoundedRectangle(width=m.cells[(0, 1)].width + 0.1, height=2 * m.cells[(0, 1)].height + 0.1, corner_radius=0.2,
                                    color=FOCUS, stroke_width=7).move_to(VGroup(m.cells[(0, 1)], m.cells[(1, 1)]))

        b.step(first + [Create(VGroup(*m.cells.values())), FadeIn(VGroup(*[m.submobjects[2 * i + 1] for i in range(4)])),
                        FadeIn(VGroup(*m.row_labels, *m.col_labels)), FadeIn(left), FadeIn(right)], t=1.0)
        b.step(st.show("title", title("The last stage, on its own")), t=0.6, cue="Two rows and two")
        b.step([FadeToColor(pay[(0, 1)], BROKEN), FadeToColor(pay[(1, 0)], BROKEN), FadeToColor(pay[(1, 1)], BROKEN)],
               t=0.9, cue="Three of the cells say minus one hundred")
        b.step([Indicate(m.cells[(0, 0)], color=FOCUS, scale_factor=1.06)], t=0.8, cue="One cell says minus five")
        b.step([Create(ring_good)], t=0.8, cue="Take the good cell")
        b.step([GrowArrow(us_hop), GrowArrow(ru_hop)], t=0.9, cue="Would anyone switch to doomsday")
        b.step([Indicate(pay[(1, 0)], color=BROKEN), Indicate(pay[(0, 1)], color=BROKEN)], t=0.8,
               cue="minus five into minus one hundred")
        b.step([Create(no[0]), Create(no[1])], t=0.7, cue="No")
        b.step([Indicate(ring_good, color=KEEP, scale_factor=1.06)], t=0.8, cue="So this is an equilibrium")
        b.step([FadeOut(us_hop), FadeOut(ru_hop), FadeOut(no[0]), FadeOut(no[1]), FadeOut(ring_good),
                Indicate(m.cells[(1, 1)], color=FOCUS, scale_factor=1.06)], t=0.9, cue="Now the opposite corner")
        b.step([GrowArrow(up_hop)], t=0.9, cue="Suppose I retreat")
        b.step([Run(pads[1], 0.0, 1.0)], t=1.4, cue="still presses the button")
        b.step([Indicate(pay[(0, 1)], color=BROKEN)], t=0.8, cue="just as before")
        b.step([FadeIn(same)], t=0.8, cue="I gain nothing by changing")
        b.step([Create(ring_mad), Create(edge_mad)], t=0.9, cue="an equilibrium too")
        b.step([FadeOut(up_hop), FadeOut(same), Indicate(edge_mad, color=BROKEN)], t=0.8, cue="It sounds mad")
        b.step([Indicate(left[1], color=ROW), Indicate(right[1], color=COL)], t=0.9, cue="does not say that anyone wants")
        b.step([Create(ring_col)], t=1.0, cue="my own choice no longer matters")
        b.step([FadeOut(ring_col), Indicate(ring_mad, color=KEEP, scale_factor=1.05)], t=0.9, cue="nobody gains by moving alone")

        # ---- 2. the two cells compared: bars hanging below zero
        def hang(v, colour, name):
            h = abs(v) / 100 * 3.4
            bar = Rectangle(width=1.3, height=max(h, 0.05), stroke_width=0, fill_color=colour, fill_opacity=0.9)
            bar.move_to(ORIGIN, aligned_edge=UP)
            num = text(f"\u2212{abs(v):g}", 40, colour).next_to(bar, DOWN, buff=0.15)
            tag = text(name, LABEL + 2, colour).next_to(bar, UP, buff=0.2)
            return VGroup(bar, num, tag)
        safe = VGroup(hang(-5, ROW, "US"), hang(-5, COL, "USSR")).arrange(RIGHT, buff=0.4, aligned_edge=UP)
        mad = VGroup(hang(-100, ROW, "US"), hang(-100, COL, "USSR")).arrange(RIGHT, buff=0.4, aligned_edge=UP)
        zero = Line(LEFT * 7, RIGHT * 7, color=GREY_B, stroke_width=3)
        groups = VGroup(safe, mad).arrange(RIGHT, buff=2.0, aligned_edge=UP)
        n1, n2 = text("both retreat", BODY, WHITE).next_to(safe, UP, buff=0.5), text("both doomsday", BODY, WHITE).next_to(mad, UP, buff=0.5)
        zero.move_to([groups.get_center()[0], safe[0][0].get_top()[1], 0]).set_width(groups.width + 1.2)
        n2.align_to(n1, UP)                                                      # one baseline for both names
        tick, cross = icon("check", 1.2, KEEP).next_to(n1, RIGHT, buff=0.2), icon("x", 1.2, BROKEN).next_to(n2, RIGHT, buff=0.2)
        better = text("Pareto dominates", BODY, KEEP).next_to(VGroup(n1), UP, buff=0.25)
        other = text("a different question", BODY, FOCUS).next_to(zero, DOWN, buff=0.0).shift(DOWN * 4.5)
        second = st.place("full", VGroup(groups, zero, n1, n2, tick, cross, better, other))

        b.step(second + [Create(zero), FadeIn(n1), FadeIn(n2)], t=1.0, cue="compare the two cells")
        b.step([GrowFromEdge(safe[0][0], UP), FadeIn(safe[0][1]), FadeIn(safe[0][2]), GrowFromEdge(safe[1][0], UP),
                FadeIn(safe[1][1]), FadeIn(safe[1][2])], t=1.0, cue="Minus five each")
        b.step([GrowFromEdge(mad[0][0], UP), FadeIn(mad[0][1]), FadeIn(mad[0][2]), GrowFromEdge(mad[1][0], UP),
                FadeIn(mad[1][1]), FadeIn(mad[1][2])], t=1.1, cue="or minus one hundred each")
        b.step([Create(tick)], t=0.7, cue="The first one is better for both")
        b.step([FadeIn(better), Indicate(safe, color=KEEP)], t=0.9, cue="It Pareto dominates")
        b.step([Create(cross), FadeIn(other)], t=0.9, cue="But that is a different question")
        b.step([Indicate(other, color=FOCUS)], t=0.8, cue="Nash does not ask it")

        # ---- 3. two answers, two histories
        piece = VGroup(Rectangle(width=3.4, height=2.4, color=GREY_B, stroke_width=4),
                       text("the last\nstage", 44, WHITE, line_spacing=0.8))
        piece[1].move_to(piece[0])
        good_end, bad_end = pair(-5, -5, 64), pair(-100, -100, 64)
        ends = VGroup(good_end, bad_end).arrange(DOWN, buff=1.6, aligned_edge=LEFT)
        row = VGroup(piece, ends).arrange(RIGHT, buff=3.6)
        road_a = flow(piece, good_end, "sensible", KEEP, side=UP)
        road_b = flow(piece, bad_end, "terrible", BROKEN, side=DOWN)
        third = st.place("full", VGroup(row, road_a, road_b))

        b.step(third + [Create(piece[0]), FadeIn(piece[1]), FadeIn(ends)], t=1.0, cue="So the smallest piece has two answers")
        b.step([GrowArrow(road_a.arrow), FadeIn(road_a.cap)], t=0.9, cue="One is sensible")
        b.step([GrowArrow(road_b.arrow), FadeIn(road_b.cap)], t=0.9, cue="and one is terrible")
        b.step([Indicate(ends, color=FOCUS)], t=0.8, cue="Each one leads to its own history")
        b.step([Indicate(good_end, color=KEEP)], t=0.8, cue="Follow them one at a time")
        b.run()


def g3_fold(t, a, b):
    """The last stage of an October tree as one thing: (what leaves, the payoff that replaces it)."""
    sub = VGroup(*[m for d in (t.edge, t.act, t.node, t.who, t.pay) for k, m in d.items()
                   if k.startswith("EN") and k != "EN"], *t.oval)
    return sub, pair(a, b, 44).next_to(t.node["EN"], RIGHT, buff=0.35)


def g3_grow(t, gone, worth):
    """After the fold: what is left of the tree, with the payoff that closed it, grows to fill the frame."""
    return Later(lambda: [VGroup(*[m for m in t.submobjects if m not in gone], worth)
                          .animate.scale(1.3).move_to(DOWN * 0.4)])


class BeatBrink(Scene):
    """The tree solved twice, both equilibria written whole. Six pictures, 100.6 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBrink")

        # ---- 1. first history: both would retreat
        t = g3_oct()
        sub, p1 = g3_fold(t, -5, -5)
        tiger = model("button", 2.4, loop=False)
        tiger.set_opacity(0.0)
        first = st.place("full", Group(t, tiger))
        tiger.move_to(t.get_corner(DL) + RIGHT * 1.5 + UP * 1.0)
        q = text("?", 120, FOCUS)

        b.step(first + [FadeIn(VGroup(*t.submobjects))], t=1.2)
        b.step([Indicate(t.pay["ENRr"], color=FOCUS)] + st.show("title", title("Two histories")), t=0.8,
               cue="both sides would retreat")
        b.step([FadeOut(sub), FadeIn(p1)], t=1.0, cue="So the last stage is worth")
        b.step([g3_grow(t, sub, p1)], t=0.8)
        b.step([Indicate(t.node["E"], color=COL, scale_factor=2.2)], t=0.8, cue="Step back to the Soviet Union")
        b.step([Indicate(t.pay["EB"], color=COL)], t=0.8, cue="Back down")
        b.step([Indicate(p1, color=FOCUS)], t=0.8, cue="Go on, and retreat together")
        b.step(t.walk(["EN"], KEEP, 9) + t.fade("EB"), t=1.0, cue="Losing face is worse")
        b.step([Indicate(t.node[""], color=ROW, scale_factor=2.2)], t=0.8, cue="Step back to the United States")
        b.step([Indicate(t.pay["I"], color=FOCUS)], t=0.8, cue="Ignore")
        b.step([Indicate(p1, color=BROKEN)], t=0.8, cue="Escalate, and end up at minus five")
        b.step(t.walk(["I"], KEEP, 9) + t.fade("E", but=sub) + [p1.animate.set_opacity(0.16)], t=1.0,
               cue="So it ignores the missiles")
        b.step([tiger.animate.set_opacity(0.3)], t=0.9, cue="makes the threat worthless")
        b.step([Indicate(tiger, color=MUTED)], t=0.8, cue="Nobody fears a war")

        # ---- 2. second history: both would press the button
        t2 = g3_oct()
        sub2, p2 = g3_fold(t2, -100, -100)
        second = st.place("full", t2)

        b.step(second + [FadeIn(VGroup(*t2.submobjects))], t=1.2, cue="Second history")
        b.step([Indicate(VGroup(t2.pay["ENRd"], t2.pay["ENDr"], t2.pay["ENDd"]), color=BROKEN)], t=0.8,
               cue="both sides would press the button")
        b.step([FadeOut(sub2), FadeIn(p2)], t=1.0, cue="The last stage is worth minus one hundred")
        b.step([g3_grow(t2, sub2, p2)], t=0.8)
        b.step([Indicate(t2.node["E"], color=COL, scale_factor=2.2), Indicate(t2.pay["EB"], color=COL)], t=0.9,
               cue="Step back to the Soviet Union")
        b.step([Indicate(p2, color=BROKEN)], t=0.8, cue="Go on, minus one hundred")
        b.step(t2.walk(["EB"], KEEP, 9) + t2.fade("EN", but=sub2) + [p2.animate.set_opacity(0.16)], t=1.0,
               cue="It backs down")
        b.step([Indicate(t2.node[""], color=ROW, scale_factor=2.2), Indicate(t2.pay["I"], color=FOCUS)], t=0.9,
               cue="Step back to the United States")
        b.step([Indicate(t2.pay["EB"], color=KEEP)], t=0.8, cue="the other side backs down")
        b.step(t2.walk(["E"], KEEP, 9), t=0.9, cue="So it escalates")

        # ---- 3. October: the ships and the missiles
        ph = photo("quarantine", 7.4)
        ship = actor("ship", "warships", 2.6, WHITE)
        rocket = actor("rocket", "missiles", 2.6, WHITE)
        gone = VGroup(text("the last stage", BODY, MUTED), icon("x", 1.0, BROKEN)).arrange(RIGHT, buff=0.3)
        go_out = flow(ship.pic, rocket.pic, None, MUTED)
        side = VGroup(ship, rocket, gone).arrange(DOWN, buff=0.7)
        third = st.place("full", Group(ph, side).arrange(RIGHT, buff=0.8))
        away = Arrow(rocket.pic.get_right() + RIGHT * 0.3, rocket.pic.get_right() + RIGHT * 1.6, buff=0, color=KEEP, stroke_width=7)
        back = Arrow(rocket.pic.get_left() + LEFT * 0.3, rocket.pic.get_left() + LEFT * 1.4, buff=0, color=KEEP, stroke_width=7)
        sail = Arrow(ship.pic.get_right() + RIGHT * 0.3, ship.pic.get_right() + RIGHT * 1.6, buff=0, color=WHITE, stroke_width=7)

        b.step(third + [FadeIn(ph.image), FadeIn(ph.frame), FadeIn(ph.credit)], t=1.2, cue="And that is October")
        b.step([Create(ship.pic), FadeIn(ship.cap), GrowArrow(sail)], t=1.0, cue="The warships go out")
        b.step([Create(rocket.pic), FadeIn(rocket.cap), GrowArrow(back)], t=1.0, cue="the missiles go home")
        b.step([FadeIn(gone)], t=0.9, cue="nobody ever reaches")

        # ---- 4. the two letters, whole
        us = Letter("US", [("at the start", "escalate"), ("in the war", "doomsday")], ROW, width=6.2, size=LABEL + 10)
        ru = Letter("USSR", [("if escalated", "back down"), ("in the war", "doomsday")], COL, width=6.2,
                    size=LABEL + 10)
        letters = VGroup(us, ru).arrange(RIGHT, buff=1.0)
        fourth = st.place("full", letters)

        b.step(fourth + [FadeIn(us.paper), FadeIn(us.rule), FadeIn(us.head), FadeIn(ru.paper), FadeIn(ru.rule),
                         FadeIn(ru.head), FadeIn(us.ask[0]), FadeIn(us.ask[1]), FadeIn(ru.ask[0]), FadeIn(ru.ask[1])],
               t=1.0, cue="Now write the equilibrium, whole")
        b.step([FadeIn(us.say[0]), FadeIn(us.say[1], scale=1.2)], t=0.9, cue="Escalate, and then doomsday")
        b.step([FadeIn(ru.say[0]), FadeIn(ru.say[1], scale=1.2)], t=0.9, cue="Back down, and then doomsday")
        b.step([Indicate(VGroup(us.ask[1], us.say[1]), color=FOCUS), Indicate(VGroup(ru.ask[1], ru.say[1]), color=FOCUS)],
               t=1.0, cue="the end of the world")
        b.step([FadeOut(VGroup(us.ask[1], us.say[1], ru.ask[1], ru.say[1]))], t=0.9, cue="Take those lines out")

        # ---- 5. the tree without its far end
        t4 = g3_oct()
        far, _ = g3_fold(t4, 0, 0)
        qm = text("?", 80, FOCUS)
        fifth = st.place("full", Group(t4))
        qm.next_to(t4.node["E"], UP, buff=0.2).shift(LEFT * 0.25)

        near = [m for m in t4.submobjects if m not in far.submobjects]
        b.step(fifth + [FadeIn(VGroup(*near)), FadeIn(qm, scale=1.5)], t=1.6,
               cue="and the story makes no sense")

        # ---- 6. six rings, two stay
        m = PayoffMatrix(G3_ROWS, G3_COLS, G3_BOARD, row_player="US", col_player="USSR", cell=(2.7, 1.18), size=38)
        sixth = st.place("full", m)
        rings = [m.ring(r, c) for r, c in G3_SIX]
        stay = (0, 5)

        b.step(sixth + [FadeIn(m)] + [Create(r_) for r_ in rings], t=1.2, cue="There were six Nash equilibria")
        b.step([Indicate(rings[0], color=KEEP, scale_factor=1.08), Indicate(rings[5], color=KEEP, scale_factor=1.08)],
               t=0.9, cue="these two survive")
        b.step([FadeOut(rings[k]) for k in (1, 2, 3, 4)], t=1.0, cue="Each of the other four")

        # ---- 7. believed, or not
        yes = actor("check", "second history", 4.2, KEEP, 40)
        no = actor("x", "first history", 4.2, BROKEN, 40)
        yes_n, no_n = text("believed", HEAD + 8, KEEP), text("not believed", HEAD + 8, BROKEN)
        sev = VGroup(VGroup(no, no_n).arrange(DOWN, buff=0.3), VGroup(yes, yes_n).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=2.5)
        level(no.cap, yes.cap), level(no_n, yes_n)              # the cross and the tick differ in height
        seventh = st.place("full", sev)
        tree_ = text("the theory sorts the histories", BODY, GREY_A).next_to(sev, DOWN, buff=0.5)

        b.step(seventh + [FadeIn(no.cap), FadeIn(yes.cap)], t=1.0, cue="So was the threat credible")
        b.step([Create(yes.pic), FadeIn(yes_n)], t=0.9, cue="In the second history, yes")
        b.step([Create(no.pic), FadeIn(no_n)], t=0.9, cue="In the first, no")
        b.step([Indicate(VGroup(yes, no), color=FOCUS, scale_factor=1.04)], t=0.9, cue="which histories hold together")
        b.step([Indicate(no_n, color=FOCUS), Indicate(yes_n, color=FOCUS)], t=0.9, cue="which one those two men believed")
        b.run()


class BeatTwoParts(Scene):
    """Severity and credibility, side by side, one by one, then on a map. Four pictures, 48.3 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoParts")

        # ---- 0. the two things of the question, side by side
        hurt, dare = icon("bomb", 4.4, GREY_D), icon("hand-finger", 4.4, GREY_D)
        bad = text("how bad is it?", 48, WHITE)
        VGroup(hurt, dare).arrange(RIGHT, buff=3.0)
        bad.next_to(hurt, DOWN, buff=0.35)
        differ = icon("equal-not", 1.7, FOCUS).move_to(VGroup(hurt, dare).get_center())
        zeroth = st.place("full", VGroup(hurt, dare, bad, differ))
        b.step(zeroth + [Create(hurt), Create(dare)], t=1.0)
        b.step(st.show("title", title("What makes a threat work?")) + [FadeToColor(hurt, WHITE), FadeToColor(dare, WHITE)],
               t=0.7, cue="Two things")
        b.step([FadeIn(differ)], t=0.6, cue="easy to confuse")
        b.step([FadeToColor(hurt, BROKEN), FadeIn(bad), FadeToColor(dare, GREY_D), FadeToColor(differ, GREY_D)], t=0.8,
               cue="how bad it is")

        # ---- 1. how much is left for the other side
        def hang(v, colour):
            bar = Rectangle(width=3.0, height=abs(v) / 100 * 4.3 + 0.05, stroke_width=0, fill_color=colour,
                            fill_opacity=0.9).move_to(ORIGIN, aligned_edge=UP)
            return bar, text(f"\u2212{abs(v):g}", 64, colour).next_to(bar, DOWN, buff=0.15)
        small, big = hang(-5, MUTED), hang(-100, BROKEN)
        zero = Line(LEFT * 3.6, RIGHT * 3.6, color=GREY_B, stroke_width=4)
        head_s, head_b = text("a last stage worth", BODY, GREY_A), text("a last stage worth", BODY, GREY_A)
        cols = VGroup(small[0], big[0]).arrange(RIGHT, buff=3.6, aligned_edge=UP)
        zero.move_to([cols.get_center()[0], small[0].get_top()[1], 0]).set_width(cols.width + 1.4)
        heads = VGroup(text("worth \u22125", 56, GREY_A).next_to(zero, UP, buff=0.35).align_to(small[0], LEFT),
                       text("worth \u2212100", 56, BROKEN).next_to(zero, UP, buff=0.35).align_to(big[0], LEFT))
        left = text("left for the other side", HEAD, WHITE).next_to(cols, DOWN, buff=0.4)
        ghosts = VGroup(*[Rectangle(width=3.0, height=abs(v) / 100 * 4.3 + 0.05, color=GREY_D, stroke_width=3)
                          .move_to(m[0].get_center()) for v, m in ((5, small), (100, big))])
        first = st.place("full", VGroup(cols, zero, heads, ghosts, left))
        ghosts.move_to(cols)
        for g, m in zip(ghosts, (small, big)):
            g.move_to(m[0].get_center())

        b.step(first + [Create(zero), Create(ghosts)], t=0.7, cue="A last stage worth")
        b.step([GrowFromEdge(small[0], UP), FadeIn(heads[0])], t=0.8, cue="minus five")
        b.step([GrowFromEdge(big[0], UP), FadeIn(heads[1])], t=1.0, cue="A last stage worth minus one hundred")
        b.step([Indicate(big[0], color=FOCUS), FadeIn(left)], t=0.8, cue="What counts is how much is left")
        b.step([Indicate(left, color=FOCUS)], t=0.8, cue="who crosses the line")

        # ---- 2. would you do it when the moment comes
        btn = model("button", 5.0, loop=False)
        hand = icon("hand-finger", 1.8, FOCUS)
        paper = Letter("Chris", [("opera calls", "football"), ("stadium calls", "football")], COL, width=6.6, size=LABEL + 12)
        cap_a, cap_b = text("press it", HEAD, FOCUS), text("always football", HEAD, BROKEN)
        pair_ = Group(Group(btn, cap_a).arrange(DOWN, buff=0.2), VGroup(paper, cap_b).arrange(DOWN, buff=0.4)).arrange(RIGHT, buff=2.0)
        second = st.place("full", Group(pair_))
        hand.move_to(btn.get_center() + UP * 0.55 + RIGHT * 0.15)
        cut = Line(paper.get_corner(UR) + UP * 0.2, paper.get_corner(DL) + DOWN * 0.2, color=BROKEN, stroke_width=8)

        b.step(second + [FadeIn(btn), FadeIn(cap_a), FadeIn(paper.paper), FadeIn(paper.rule), FadeIn(paper.head),
                         FadeIn(paper.ask[0]), FadeIn(paper.ask[1]), FadeIn(paper.say[0]), FadeIn(paper.say[1]),
                         FadeIn(cap_b)], t=1.2, cue="The second is whether you would really do it")
        b.step([FadeIn(hand), Run(btn, 0.0, 1.0)], t=1.4, cue="when the moment comes")
        b.step([Create(cut)], t=0.8, cue="it does not matter how bad it sounds")
        b.step([VGroup(paper, cut).animate.rotate(-0.08).shift(LEFT * 0.15), Indicate(cap_b, color=BROKEN)], t=0.9,
               cue="Always football")

        # ---- 3. the map
        ax, plot = axes_panel([0, 10, 5], [0, 10, 5], "how much it hurts", "would you really do it?", width=11.6, height=5.1)
        zone = Rectangle(width=ax.c2p(10, 0)[0] - ax.c2p(5, 0)[0], height=ax.c2p(0, 10)[1] - ax.c2p(0, 5)[1],
                         stroke_width=0, fill_color=KEEP, fill_opacity=0.18).move_to(ax.c2p(7.5, 7.5))
        d_bluff, d_ret, d_far = (Dot(ax.c2p(8.3, 1.8), radius=0.2, color=BROKEN), Dot(ax.c2p(1.6, 8.2), radius=0.2, color=MUTED),
                                 Dot(ax.c2p(8.3, 8.3), radius=0.24, color=KEEP))
        n_bluff = text("Chris's bluff", BODY, BROKEN).next_to(d_bluff, UP, buff=0.2)
        n_ret = text("retreat together", BODY, GREY_A).next_to(d_ret, RIGHT, buff=0.25)
        n_far = text("it works", BODY, KEEP).next_to(d_far, DOWN, buff=0.2)
        mid = VGroup(DashedLine(ax.c2p(5, 0), ax.c2p(5, 10), color=GREY_D, stroke_width=3),
                     DashedLine(ax.c2p(0, 5), ax.c2p(10, 5), color=GREY_D, stroke_width=3))
        third = st.place("full", VGroup(plot, mid, zone, d_bluff, d_ret, d_far, n_bluff, n_ret, n_far))

        b.step(third + [Create(ax), FadeIn(plot[1:]), Create(mid)], t=1.2, cue="Put both on one picture")
        b.step([Indicate(plot[1], color=FOCUS)], t=0.8, cue="Across")
        b.step([Indicate(plot[2], color=FOCUS)], t=0.8, cue="Upwards")
        b.step([FadeIn(d_bluff, scale=2.0), FadeIn(n_bluff)], t=0.9, cue="The bluff of Chris")
        b.step([FadeIn(d_ret, scale=2.0), FadeIn(n_ret)], t=0.9, cue="Retreating together would be carried out")
        b.step([FadeIn(zone), FadeIn(d_far, scale=2.0), FadeIn(n_far)], t=1.0, cue="Only the far corner works")
        b.step([Indicate(d_far, color=FOCUS, scale_factor=1.6)], t=0.8, cue="you would do it")
        b.run()


class BeatEveryMonth(Scene):
    """The same check on a cartel that meets every month. Five pictures, 78.3 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatEveryMonth")

        # ---- 1. the cartel, month after month
        cal = VGroup(*[icon("calendar-month", 1.0, MUTED) for _ in range(5)]).arrange(DOWN, buff=0.22)
        dots = text("...", HEAD, MUTED).next_to(cal, DOWN, buff=0.15)
        f1, f2 = actor("building-factory-2", "firm 1", 2.6, MUTED), actor("building-factory-2", "firm 2", 2.6, MUTED)
        n1, n2 = text("22.5", HEAD, ROW), text("22.5", HEAD, COL)
        l1 = Letter("firm 1", [("all quiet", "22.5"), ("after a cheat", "30, for ever")], ROW, width=5.8, size=LABEL + 4)
        l2 = Letter("firm 2", [("all quiet", "22.5"), ("after a cheat", "30, for ever")], COL, width=5.8, size=LABEL + 4)
        col1 = VGroup(n1, f1, l1).arrange(DOWN, buff=0.35)
        col2 = VGroup(n2, f2, l2).arrange(DOWN, buff=0.35)
        first = st.place("full", VGroup(col1, VGroup(cal, dots), col2).arrange(RIGHT, buff=0.9))

        b.step(first + [Create(cal, lag_ratio=0.2), FadeIn(dots), Create(f1.pic), Create(f2.pic), FadeIn(f1.cap),
                        FadeIn(f2.cap)], t=1.4)
        b.step([FadeToColor(f1, ROW), FadeToColor(f2, COL)] + st.show("title", title("The same two firms, every month")), t=0.8, cue="Take the two firms of last week")
        b.step([FadeToColor(cal[k], WHITE) for k in range(5)], t=1.0, cue="they meet every month")
        b.step([FadeIn(n1, scale=1.3), FadeIn(n2, scale=1.3)], t=0.9, cue="They share a cartel")
        b.step([FadeIn(l1.paper), FadeIn(l1.rule), FadeIn(l1.head), FadeIn(l2.paper), FadeIn(l2.rule), FadeIn(l2.head),
                FadeIn(l1.ask[0]), FadeIn(l1.ask[1]), FadeIn(l2.ask[0]), FadeIn(l2.ask[1])], t=0.6, cue="each one says")
        b.step([FadeIn(l1.say[0]), FadeIn(l2.say[0])], t=0.5, cue="cheat once")
        b.step([FadeIn(l1.say[1]), FadeIn(l2.say[1])], t=0.9, cue="thirty each")

        # ---- 2. infinitely many subgames, two kinds
        cloud = VGroup(*[Dot(radius=0.17, color=MUTED).move_to([(k % 8) * 1.5 - 5.25, (k // 8) * 0.8 + 1.4, 0])
                         for k in range(24)])
        room_a = RoundedRectangle(width=6.0, height=3.3, corner_radius=0.25, color=MUTED, stroke_width=5)
        room_b = RoundedRectangle(width=6.0, height=3.3, corner_radius=0.25, color=MUTED, stroke_width=5)
        rooms = VGroup(room_a, room_b).arrange(RIGHT, buff=1.0).shift(DOWN * 0.85)
        name_a = text("nobody has cheated", BODY, KEEP).next_to(room_a, DOWN, buff=0.2)
        name_b = text("somebody has", BODY, BROKEN).next_to(room_b, DOWN, buff=0.2)
        many = eq(r"\infty", 90, FOCUS).next_to(cloud, RIGHT, buff=0.5)
        second = st.place("full", VGroup(cloud, many, rooms, name_a, name_b))
        spots = [room.get_center() + np.array([(k % 4 - 1.5) * 1.2, (k // 4 % 3 - 1) * 0.8, 0])
                 for room in (room_a, room_b) for k in range(12)]

        b.step(second + [FadeIn(cloud, lag_ratio=0.05), Create(room_a), Create(room_b)], t=1.2, cue="Is that an equilibrium")
        b.step([Indicate(cloud, color=FOCUS)], t=0.8, cue="List the subgames")
        b.step([FadeIn(many, scale=1.4)], t=0.8, cue="infinitely many")
        b.step([FadeToColor(room_a, KEEP), FadeToColor(room_b, BROKEN)], t=1.0, cue="only two kinds")
        b.step([FadeIn(name_a)], t=0.5, cue="Either nobody")
        b.step([d.animate.move_to(spots[k]) for k, d in enumerate(cloud[:12])], t=1.1, cue="has cheated yet")
        b.step([FadeIn(name_b)], t=0.5, cue="or somebody")
        b.step([d.animate.move_to(spots[12 + k]) for k, d in enumerate(cloud[12:])], t=1.0, cue="has")

        # ---- 3. first kind: the cheat pays once, then costs every month
        gain = Rectangle(width=1.6, height=2.6, stroke_width=0, fill_color=KEEP, fill_opacity=0.9)
        loss = [Rectangle(width=1.6, height=112.5 / 127 * 2.6, stroke_width=0, fill_color=BROKEN, fill_opacity=0.9)
                for _ in range(5)]
        months = VGroup(gain, *loss).arrange(RIGHT, buff=0.5, aligned_edge=UP)
        axis = Line(months.get_left() + LEFT * 0.4, months.get_right() + RIGHT * 1.2, color=GREY_B, stroke_width=4)
        # gain stands above the line, losses hang below it
        axis.move_to(months.get_center())
        axis.set_y(0)
        gain.move_to([gain.get_x(), axis.get_y() + gain.height / 2, 0])
        for r_ in loss:
            r_.move_to([r_.get_x(), axis.get_y() - r_.height / 2, 0])
        v_gain = text("+127", 72, KEEP).next_to(gain, UP, buff=0.2)
        v_loss = text("\u2212112.5", 64, BROKEN).next_to(loss[0], DOWN, buff=0.2)
        more = text("every month", HEAD, BROKEN).next_to(v_loss, RIGHT, buff=0.6)
        tail = text("...", 64, BROKEN).next_to(loss[4], RIGHT, buff=0.35).set_y(loss[4].get_y())
        once = text("once", HEAD, KEEP).next_to(v_gain, RIGHT, buff=0.3)
        tag = text("nobody has cheated", BODY, KEEP).next_to(v_gain, UP, buff=0.5).align_to(gain, LEFT)
        ghosts = VGroup(*[Rectangle(width=r_.width, height=r_.height, color=GREY_D, stroke_width=3).move_to(r_)
                          for r_ in (gain, *loss)])
        third = st.place("full", VGroup(tag, months, axis, v_gain, v_loss, more, tail, once, ghosts))
        for g, r_ in zip(ghosts, (gain, *loss)):
            g.move_to(r_)

        b.step(third + [Create(axis), FadeIn(tag), Create(ghosts)], t=1.0, cue="In the first kind")
        b.step([GrowFromEdge(gain, DOWN), FadeIn(v_gain)], t=0.9, cue="A cheater gains about")
        b.step([FadeIn(once)], t=0.7, cue="once")
        b.step([GrowFromEdge(loss[0], UP), FadeIn(v_loss)], t=0.9, cue="and then loses")
        b.step([GrowFromEdge(l_, UP) for l_ in loss[1:]] + [FadeIn(tail), FadeIn(more)], t=1.0, cue="every month")
        b.step([Indicate(VGroup(*loss), color=FOCUS, scale_factor=1.02)], t=0.9, cue="If the future matters enough")

        # ---- 4. second kind: thirty is the best response to thirty
        ax, g4 = g3_plane(8.6, 5.0)
        line = Line(ax.c2p(0, 45), ax.c2p(90, 0), color=COL, stroke_width=6)
        at30 = Dot(ax.c2p(30, 30), radius=0.17, color=KEEP)
        d30 = VGroup(DashedLine(ax.c2p(30, 30), ax.c2p(30, 0), color=KEEP, stroke_width=4),
                     DashedLine(ax.c2p(30, 30), ax.c2p(0, 30), color=KEEP, stroke_width=4),
                     text("30", LABEL, KEEP).next_to(ax.c2p(30, 0), DOWN, buff=0.1),
                     text("30", LABEL, KEEP).next_to(ax.c2p(0, 30), LEFT, buff=0.1))
        plane4 = VGroup(g4, line, at30, d30)
        box_a, box_b = Square(0.9, color=KEEP, stroke_width=5), Square(0.9, color=BROKEN, stroke_width=5)
        names = VGroup(VGroup(box_a, text("nobody has cheated", BODY, KEEP)).arrange(RIGHT, buff=0.3),
                       VGroup(box_b, text("somebody has", BODY, BROKEN)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        tick_a = icon("check", 1.1, KEEP).move_to(box_a)
        tick_b = icon("check", 1.1, KEEP).move_to(box_b)
        fourth = st.place("full", VGroup(plane4, names).arrange(RIGHT, buff=1.0))
        tick_a.move_to(box_a), tick_b.move_to(box_b)

        b.step(fourth + [Create(ax), FadeIn(g4[1:]), Create(line), FadeIn(names), FadeIn(tick_a)], t=1.2,
               cue="In the second kind")
        b.step([FadeIn(at30, scale=2.0)], t=0.8, cue="Would you really make thirty")
        b.step([Create(d30)], t=0.9, cue="Thirty is the best response to thirty")
        b.step([FadeIn(tick_b, scale=1.3)], t=0.8, cue="So yes")
        b.step([FadeOut(tick_b), Indicate(box_b, color=BROKEN, scale_factor=1.2)], t=0.9, cue="Leave out that second check")

        # ---- 5. short is not light: 127 and 112.5 stand tall until the price war arrives
        fin = bars([127, 112.5, 450], ["gain from\ncheating", "one month,\n30 each", "one month,\n37.5 each"],
                   [KEEP, BROKEN, BROKEN], height=4.4, width=2.0, gap=1.1, fmt="{:,g}", size=44)
        fin.label[0].set_color(KEEP)
        fin.value[1].set_color(BLACK).move_to(fin.bar[1])
        times4 = text("4 \u00d7 as heavy", HEAD, BROKEN).next_to(fin.bar[2], LEFT, buff=0.3)
        fifth = st.place("full", VGroup(fin, times4))
        times4.next_to(fin.bar[2], LEFT, buff=0.3).align_to(fin.bar[2], UP).shift(DOWN * 0.1)
        grow = fin.bar[2].height / fin.bar[0].height * 127 / 450 * 450 / 127          # 450's height over 127's, as drawn
        k = fin.bar[2].height / (fin.bar[0].height * 450 / 127)                        # tall state: 127 as high as the 450 bar
        ini = []
        for i, v in ((0, 127), (1, 112.5)):
            tall = fin.bar[i].copy().stretch_to_fit_height(fin.bar[2].height * v / 127)
            tall.move_to(fin.bar[i].get_bottom(), aligned_edge=DOWN)
            val = fin.value[i].copy()
            val.next_to(tall, UP, buff=0.14) if i == 0 else val.move_to(tall)
            val.set_z_index(3)
            ini.append((tall, val))
        level = DashedLine(ini[0][0].get_corner(UR), [fin.bar[1].get_right()[0] + 0.5, ini[0][0].get_top()[1], 0],
                           color=FOCUS, stroke_width=4)

        b.step(fifth + [FadeIn(fin.base), GrowFromEdge(ini[0][0], DOWN), FadeIn(ini[0][1]), FadeIn(fin.label[0])],
               t=1.0, cue="And do not confuse short with light")
        b.step([GrowFromEdge(ini[1][0], DOWN), FadeIn(ini[1][1]), FadeIn(fin.label[1])], t=1.0,
               cue="One single month of thirty each")
        b.step([Create(level)], t=0.8, cue="That is less than the gain")
        b.step([Indicate(ini[0][0], color=KEEP), Indicate(ini[1][0], color=BROKEN)], t=0.8, cue="however patient")
        b.step([FadeIn(fin.label[2])], t=0.7, cue="Now take one month of price war")
        b.step([FadeOut(level), Transform(ini[0][0], fin.bar[0].copy()), Transform(ini[1][0], fin.bar[1].copy()),
                Transform(ini[0][1], fin.value[0].copy()), Transform(ini[1][1], fin.value[1].copy()),
                GrowFromEdge(fin.bar[2], DOWN), FadeIn(fin.value[2])], t=1.6, cue="It costs four hundred and fifty")
        b.step([Indicate(VGroup(ini[1][0], fin.bar[2]), color=FOCUS, scale_factor=1.03)], t=0.8, cue="Just as short")
        b.step([FadeIn(times4, scale=1.2)], t=0.8, cue="four times as heavy")
        b.step([Indicate(fin.bar[2], color=BROKEN)], t=0.8, cue="what it leaves behind")
        b.run()


def g3_mini(width=3.2, height=2.0, oval=False, **kw):
    """A small copy of the phone tree, for the recap cards; the oval only where the card is about it."""
    return GameTree(PHONE, sets=[("O", "F")] if oval else [], width=width, height=height, pays=False, size=28,
                    name_size=28, dot=0.1, **kw)


def g3_frame(tree, h, buff=0.24):
    """A dashed frame around the subgame at h, built from the visible dots and lines only (no name labels)."""
    parts = [m for k, m in tree.node.items() if k.startswith(h)] + \
        [m for k, m in tree.edge.items() if k.startswith(h) and k != h]
    box = SurroundingRectangle(VGroup(*parts), buff=buff, corner_radius=0.18, color=FOCUS, stroke_width=4)
    return DashedVMobject(box, num_dashes=60)


def g3_card(drawing, words, colour=WHITE):
    """A drawing with its name under it."""
    return VGroup(drawing, text(words, LABEL + 2, colour)).arrange(DOWN, buff=0.35)


class BeatClose(Scene):
    """The recap, the picture to keep, four habits, the reading, the door. Five pictures, 85.8 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatClose")

        # ---- 1. the recap as the objects themselves
        t1, t3, t4, t5 = g3_mini(oval=True), g3_mini(), g3_mini(), g3_mini()
        let = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=5.2, size=30)
        seek = icon("search", 1.1, FOCUS)
        c1, c2 = g3_card(t1, "who moves, who knows"), g3_card(let, "a complete letter")
        c3, c4, c5 = g3_card(t3, "Nash: only the path"), g3_card(t4, "every piece"), g3_card(t5, "from the end")
        c4[1].shift(DOWN * 0.3)
        row = VGroup(VGroup(c1, c2, c3).arrange(RIGHT, buff=0.9, aligned_edge=UP),
                     VGroup(c4, c5).arrange(RIGHT, buff=2.2, aligned_edge=UP)).arrange(DOWN, buff=0.7)
        let.match_y(t3)
        level(c1[1], c2[1], c3[1]), level(c4[1], c5[1])
        first = st.place("full", row)
        f_o, f_f = g3_frame(t4, "O"), g3_frame(t4, "F")
        back = Arrow(t5.edge["Oo"].get_end() + LEFT * 0.4, t5.node[""].get_center() + LEFT * 0.4 + UP * 0.05,
                     buff=0.0, color=FOCUS, stroke_width=6, path_arc=-0.9)
        seek.next_to(t3.edge["Oo"], RIGHT, buff=0.05)

        b.step(first + [Create(VGroup(*t1.edge.values(), *t1.node.values())), Create(VGroup(*t3.edge.values(), *t3.node.values())),
                        Create(VGroup(*t4.edge.values(), *t4.node.values())), Create(VGroup(*t5.edge.values(), *t5.node.values()))],
               t=1.2)
        b.step([FadeIn(t1.who[""]), FadeIn(t1.who["O"]), FadeIn(c1[1])], t=0.9, cue="A tree shows who moves when")
        b.step([Create(t1.oval[0])], t=0.9, cue="an oval shows who knows what")
        b.step([FadeIn(let.paper), FadeIn(let.rule), FadeIn(let.head), FadeIn(c2[1])], t=0.9, cue="A strategy is a complete letter")
        b.step([FadeIn(let.ask[0]), FadeIn(let.ask[1]), FadeIn(let.say[0]), FadeIn(let.say[1])], t=1.0,
               cue="one line for every place")
        b.step(t3.walk("Oo") + [FadeIn(c3[1]), Create(seek)], t=1.0, cue="Nash checks only against the path")
        b.step([Create(f_o), Create(f_f), FadeIn(c4[1])], t=1.0, cue="Subgame perfection checks every piece")
        b.step([GrowArrow(back), FadeIn(c5[1])], t=1.0, cue="starting at the end")

        # ---- 2. the picture to keep
        t = g3_oct(height=5.2)
        bone = VGroup(*t.edge.values(), *t.node.values())
        labels = VGroup(*t.act.values(), *t.who.values(), *t.pay.values(), *t.oval)
        second = st.place("full", t)
        far = t.pay["ENDd"]
        E, root, EN = t.node["E"].get_center(), t.node[""].get_center(), t.node["EN"].get_center()
        t.who[""].next_to(t.node[""], LEFT, buff=0.15)                          # the name left of its dot
        t.act["EN"].move_to((E + EN) / 2 + UP * 0.45 + RIGHT * 0.1)             # inside the wedge, above its branch
        t.who["E"].shift(DOWN * 0.3 + LEFT * 0.3)
        t.who["ENR"].shift(LEFT * 0.2)                                          # clear of the frame round the last ending
        glow = DashedVMobject(SurroundingRectangle(VGroup(far, t.act["ENDd"]), color=FOCUS, buff=0.18, corner_radius=0.15,
                                                   stroke_width=5), num_dashes=40)
        low = min(glow.get_bottom()[1], t.who["ENR"].get_bottom()[1], t.act["ENDd"].get_bottom()[1]) - 0.3
        corner = np.array([glow.get_left()[0] + 0.35, glow.get_bottom()[1], 0])
        up1 = VGroup(VMobject(color=FOCUS, stroke_width=7).set_points_as_corners(
            [corner, [corner[0], low, 0], [E[0], low, 0]]),
            Arrow([E[0], low, 0], E + DOWN * 0.2, buff=0, color=FOCUS, stroke_width=7))
        up2 = CurvedArrow(E + UP * 0.2 + LEFT * 0.1, root + RIGHT * 0.3 + UP * 0.1, angle=0.8, color=FOCUS, stroke_width=7)

        b.step(second + [Create(bone)], t=1.2, cue="Here is the picture to keep")
        b.step([FadeIn(labels)], t=1.0, cue="The tree of October")
        b.step(t.walk(["E"], KEEP, 11), t=0.9, cue="In green, the path that was taken")
        b.step(t.walk(["EB"], KEEP, 11), t=0.9, cue="and back down")
        b.step(t.walk(["EN", "END", "ENDd"], FOCUS, 7), t=1.0, cue="a branch that nobody ever walked")
        b.step([Create(glow)], t=0.8, cue="Doomsday, doomsday")
        b.step([Create(up1)], t=1.2, cue="an arrow climbs back up")
        b.step([Create(up2)], t=1.0, cue="And from there to the American one")
        b.step([Wait(1.0)], t=1.0, cue="The branch nobody took")

        # ---- 3. four habits
        h_letter = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=6.0, size=40, row=0.95)
        t_f = g3_mini(4.6, 2.0)
        h_list = VGroup(*[VGroup(icon("file-text", 0.9, WHITE), text(f"plan {k}", BODY, WHITE)).arrange(RIGHT, buff=0.25)
                          for k in (1, 2, 3)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        h_scale = icon("scale", 2.4, WHITE)
        d1, d2, d3, d4 = (g3_card(h_letter, "the whole strategy"), g3_card(t_f, "every subgame"),
                          g3_card(h_list, "a list of plans"), g3_card(h_scale, "good, for whom?"))
        d2[1].shift(DOWN * 0.45)                                   # room for the ticks under the frames
        habits = VGroup(VGroup(d1, d2).arrange(RIGHT, buff=1.2, aligned_edge=UP),
                        VGroup(d3, d4).arrange(RIGHT, buff=1.2, aligned_edge=UP)).arrange(DOWN, buff=0.6)
        h_letter.match_y(t_f), h_scale.match_y(h_list)
        level(d1[1], d2[1]), level(d3[1], d4[1])
        third = st.place("full", habits)
        fr = [g3_frame(t_f, "O"), g3_frame(t_f, "F")]
        ticks = [icon("check", 0.8, KEEP).next_to(f, DOWN, buff=0.12) for f in fr]

        b.step(third + [Create(VGroup(*t_f.edge.values(), *t_f.node.values())), FadeIn(h_letter.paper), FadeIn(h_letter.rule),
                        FadeIn(h_letter.head), Create(h_list, lag_ratio=0.3), Create(h_scale)], t=1.2,
               cue="Take four habits with you")
        b.step([FadeIn(d1[1]), FadeIn(h_letter.ask[0]), FadeIn(h_letter.ask[1]), FadeIn(h_letter.say[0]),
                FadeIn(h_letter.say[1])], t=1.0, cue="Write the whole strategy")
        b.step([FadeIn(d2[1]), Create(fr[0]), Create(fr[1])] + [FadeIn(k) for k in ticks], t=1.0,
               cue="Check every subgame")
        b.step([Indicate(VGroup(*fr), color=FOCUS)], t=0.8, cue="reached or not")
        b.step([FadeIn(d3[1]), Indicate(h_list, color=FOCUS)], t=1.0, cue="Give the equilibrium as a list of plans")
        b.step([FadeIn(d4[1])], t=0.9, cue="whether the result is good")
        b.step([Indicate(h_scale, color=FOCUS)], t=0.9, cue="and for whom")

        # ---- 4. the books
        def spine(name, colour):
            body = Rectangle(width=1.5, height=4.6, color=colour, stroke_width=4, fill_color=GREY_E, fill_opacity=0.6)
            return VGroup(body, text(name, 48, colour).rotate(PI / 2).move_to(body))
        sp1, sp2 = spine("Tadelis", ROW), spine("Gibbons", COL)
        r1 = VGroup(text("chapter 7", 44, WHITE), text("chapter 8, up to page 166", 44, WHITE)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        r2 = VGroup(text("sections 2.1 and 2.4", 44, WHITE))
        read1, read2 = VGroup(sp1, r1).arrange(RIGHT, buff=0.6), VGroup(sp2, r2).arrange(RIGHT, buff=0.6)
        shelf = VGroup(read1, read2).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        chips = VGroup(*[VGroup(RoundedRectangle(width=2.0, height=0.95, corner_radius=0.2, color=KEEP, stroke_width=4),
                                text(n, 44, WHITE)) for n in ("7.2", "7.6", "8.5", "8.10")])
        for c in chips:
            c[1].move_to(c[0])
        chips.arrange(RIGHT, buff=0.4)
        prac = VGroup(text("Tadelis exercises", 44, ROW), chips).arrange(RIGHT, buff=0.6)
        fourth = st.place("full", VGroup(shelf, prac).arrange(DOWN, buff=0.9))

        b.step(fourth + [FadeIn(sp1), FadeIn(sp2)], t=1.0, cue="Before next class, read Tadelis")
        b.step([FadeIn(r1[0])], t=0.8, cue="chapter seven")
        b.step([FadeIn(r1[1])], t=0.9, cue="chapter eight up to page")
        b.step([FadeIn(r2)], t=0.9, cue="Then Gibbons")
        b.step([FadeIn(prac[0])], t=0.8, cue="For practice")
        b.step([FadeIn(chips[0]), FadeIn(chips[1])], t=0.9, cue="seven point two and seven point six")
        b.step([FadeIn(chips[2]), FadeIn(chips[3])], t=0.9, cue="eight point five and eight point ten")

        # ---- 5. the door and the five billion pounds
        pm = actor("user-circle", "a prime minister", 3.0, WHITE, 34)
        talk = icon("messages", 1.8, MUTED)
        door = icon("door", 4.4, MUTED)
        money = VGroup(icon("coins", 1.6, FOCUS), text("\u00a35bn", 72, FOCUS)).arrange(RIGHT, buff=0.3)
        scene5 = VGroup(VGroup(pm, talk).arrange(DOWN, buff=0.4), VGroup(money, door).arrange(DOWN, buff=0.5)).arrange(RIGHT, buff=2.0)
        fifth = st.place("full", scene5)
        shut = icon("lock", 1.0, BROKEN).move_to(door.get_center() + LEFT * 0.42 + DOWN * 0.3)    # clear of the knob

        b.step(fifth + [Create(pm.pic), FadeIn(pm.cap)], t=1.0, cue="Next time")
        b.step([Create(talk), FadeToColor(talk, WHITE)], t=0.9, cue="a negotiation")
        b.step([Create(money[0]), FadeIn(money[1])], t=1.0, cue="five billion pounds")
        b.step([Create(door)], t=0.7, cue="a door")
        b.step([FadeIn(shut, scale=1.3)], t=0.5, cue="hopes never to use")
        b.run()
