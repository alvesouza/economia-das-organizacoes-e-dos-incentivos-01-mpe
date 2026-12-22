"""Lecture 2, group 1: the opening, Act I (what rationality alone predicts), Act II (Nash
equilibrium) and the Cournot set-up.

Walk:    layoutcheck . --file scenes_g1.py --scene BeatOpen
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g1.py BeatOpen
"""
from scenes_common import *

# ---- scenes ----


def g1_arrive(*actors):
    """Each actor is drawn and named in the same gesture."""
    return [anim for a in actors for anim in (Create(a.pic), FadeIn(a.cap))]


def g1_home():
    """One employee working from home: the house, the clock-in record and the computer."""
    house, clock, laptop = icon("home", 1.6, ROW), icon("clock", 0.85, ROW), icon("device-laptop", 0.85, ROW)
    unit = VGroup(house, VGroup(clock, laptop).arrange(RIGHT, buff=0.62)).arrange(DOWN, buff=0.1)
    unit.house, unit.clock, unit.laptop = house, clock, laptop
    return unit


class BeatOpen(Scene):
    """A bank, its remote employees and a question about monitoring; then the thesis and the
    road. Seven pictures, 115.9 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")

        # ---- 1. the bank, the employees at home, and the software that watches them
        bank = actor("building-bank", "Itaú", 2.4, COL)
        eye = icon("eye", 2.2, COL)
        eye_cap = text("monitoring software", LABEL, COL).next_to(eye, UP, buff=0.12)
        record = actor("clock", "clock-in records", 1.8, ROW)
        active = actor("device-laptop", "computer activity", 1.8, ROW)
        legend = VGroup(record, active).arrange(RIGHT, buff=1.2, aligned_edge=DOWN)
        differ = text("≠", NUMBER, BROKEN).move_to((record.pic.get_right() + active.pic.get_left()) / 2)
        top = VGroup(bank, VGroup(eye, eye_cap), VGroup(legend, differ)) \
            .arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        homes = VGroup(*[g1_home() for _ in range(5)]).arrange(RIGHT, buff=0.32)
        union = VGroup(icon("users-group", 0.9, GREY_A),
                       text("estimated by the\nbank workers' union", LABEL, GREY_A, line_spacing=0.8)) \
            .arrange(RIGHT, buff=0.2)
        count = VGroup(text("about 1,000", NUMBER, BROKEN), text("dismissals", 44, BROKEN), union) \
            .arrange(RIGHT, buff=0.35)
        VGroup(top, homes, count).arrange(DOWN, buff=0.45)
        bus = (top.get_bottom()[1] + homes.get_top()[1]) / 2
        wires = VGroup(*[VMobject(color=COL, stroke_width=2.5).set_points_as_corners(
            [h.house.get_top() + UP * 0.06, [h.get_x(), bus, 0], [eye.get_x(), bus, 0],
             eye.get_bottom() + DOWN * 0.06]) for h in homes])
        flagged = [homes[1], homes[3]]
        idle = VGroup(*[text("≠", 40, BROKEN).move_to((h.clock.get_right() + h.laptop.get_left()) / 2)
                        for h in flagged])
        sacked = VGroup(*[badge(h.house, "x", BROKEN, 1.1) for h in flagged])
        opening = st.place("full", VGroup(top, homes, count, wires, idle, sacked))
        pings = [stream(w, n=2, period=3.2, colour=ROW, phase=k / 5) for k, w in enumerate(wires)]

        b.step(opening + st.show("title", title("September 2025")) + [Create(bank.pic)], t=1.2)
        b.step([Create(VGroup(*[h.house for h in homes]), lag_ratio=0.15)], t=1.2,
               cue="a large Brazilian bank")
        b.step([FadeIn(bank.cap)], t=0.5, cue="Itaú")
        b.step([Indicate(VGroup(*[h.house for h in homes]), color=FOCUS, scale_factor=1.08)], t=0.8,
               cue="employees who were working from home")
        b.step([Create(eye), FadeIn(eye_cap)], t=0.8, cue="Its monitoring software")
        b.step([Create(wires, lag_ratio=0.1)] + [a for p in pings for a in st.add_to("full", p)], t=0.5,
               cue="had found")
        b.step(g1_arrive(record) + [Create(VGroup(*[h.clock for h in homes]), lag_ratio=0.1)], t=0.9,
               cue="their clock-in records")
        b.step([FadeIn(differ, scale=1.5)], t=0.5, cue="did not match")
        b.step(g1_arrive(active) + [Create(VGroup(*[h.laptop for h in homes]), lag_ratio=0.1)], t=0.8,
               cue="the activity on their computers")
        b.step([FadeIn(idle), FadeToColor(VGroup(*[h.laptop for h in flagged]), BROKEN)], t=0.6)
        b.step([Create(union[0]), FadeIn(union[1])], t=0.8, cue="The bank workers' union")
        b.step([FadeIn(count[0], scale=1.2), FadeIn(count[1]), Create(sacked),
                FadeToColor(VGroup(*[h.house for h in flagged]), BROKEN)], t=0.9,
               cue="about a thousand dismissals")

        # ---- 2. the question: the software gets cheaper. More monitoring?
        tool = actor("eye", "monitoring software", 3.0, COL)
        tag = badge(tool.pic, "tag", FOCUS, 1.3)
        price = bars([2, 1], ["today", "cheaper"], [MUTED, FOCUS], height=3.2, width=1.3, gap=0.9,
                     shown=["the price", "half the price"])
        bank2 = actor("building-bank", "the bank", 2.6, COL)
        checks = VGroup(*[icon("eye", 1.1, COL if k == 0 else MUTED) for k in range(4)]) \
            .arrange(RIGHT, buff=0.15)
        ask = text("?", NUMBER, FOCUS)
        more = VGroup(VGroup(checks, ask).arrange(RIGHT, buff=0.3), bank2).arrange(DOWN, buff=0.45)
        question = st.place("full", VGroup(VGroup(tool, tag), price, more).arrange(RIGHT, buff=1.0))

        b.step(question + st.clear("title") + g1_arrive(tool, bank2)
               + [Create(checks[0]), Create(price.base)], t=1.2,
               cue="Here is a question")
        b.step([Create(tag), GrowFromEdge(price.bar[0], DOWN), FadeIn(price.value[0]),
                FadeIn(price.label[0])], t=1.0, cue="Suppose monitoring software")
        b.step([GrowFromEdge(price.bar[1], DOWN), FadeIn(price.label[1])], t=0.8, cue="gets cheaper")
        b.step([FadeIn(price.value[1], shift=UP * 0.2)], t=0.6, cue="Half the price")
        b.step([Create(checks[1:], lag_ratio=0.2), FadeIn(ask, scale=1.4)], t=1.0,
               cue="Does the bank now monitor more")
        b.step([FadeToColor(checks[1:], FOCUS)], t=0.8, cue="It seems obvious")
        b.step([Indicate(price.bar[1], color=FOCUS)], t=0.6, cue="Cheaper checking")
        b.step([Indicate(checks[1:], color=FOCUS)], t=0.7, cue="more checking")

        # ---- 3. in equilibrium: monitoring as often as before, shirking halved
        def often():
            return VGroup(*[icon("eye", 1.0, MUTED) for _ in range(5)]).arrange(RIGHT, buff=0.1)

        def crowd():
            return VGroup(*[icon("user", 0.76, MUTED) for _ in range(20)]).arrange_in_grid(rows=2, buff=0.05)

        watch = [often(), often()]
        shirk = [crowd(), crowd()]
        rate = [text("1 in 5", 50, COL), text("1 in 5", 50, COL), text("1 in 10", 50, ROW),
                text("1 in 20", 50, ROW)]
        heads = [text("today", BODY, GREY_A), text("software at half price", BODY, GREY_A)]
        cols = VGroup(*[VGroup(heads[k], VGroup(watch[k], rate[k]).arrange(DOWN, buff=0.15),
                               VGroup(shirk[k], rate[2 + k]).arrange(DOWN, buff=0.15))
                        .arrange(DOWN, buff=0.42) for k in range(2)]).arrange(RIGHT, buff=1.7)
        names = VGroup(text("the bank\nmonitors", LABEL, COL, line_spacing=0.8).next_to(cols[0][1], LEFT, buff=0.5),
                       text("workers\nshirk", LABEL, ROW, line_spacing=0.8).next_to(cols[0][2], LEFT, buff=0.5))
        same = text("=", NUMBER, KEEP).move_to((cols[0][1].get_right() + cols[1][1].get_left()) / 2)
        falls = icon("trending-down", 1.3, KEEP).move_to((cols[0][2].get_right() + cols[1][2].get_left()) / 2)
        proof = VGroup(*[Line(ORIGIN, RIGHT * w) for w in (4.8, 3.9, 4.4, 2.7)]) \
            .arrange(DOWN, buff=0.17, aligned_edge=LEFT).set_stroke(KEEP, 6)
        pencil = icon("pencil", 1.0, KEEP).next_to(proof, RIGHT, buff=0.3)
        answer = st.place("full", VGroup(VGroup(cols, names, same, falls), VGroup(proof, pencil))
                          .arrange(DOWN, buff=0.4))

        b.step(answer + [FadeIn(heads[0]), FadeIn(heads[1]), FadeIn(names),
                         Create(VGroup(*watch), lag_ratio=0.05), Create(VGroup(*shirk), lag_ratio=0.02)],
               t=1.2, cue="But in equilibrium")
        b.step([FadeToColor(watch[0][0], COL), FadeToColor(watch[1][0], COL)], t=0.7,
               cue="the bank monitors")
        b.step([FadeIn(same, scale=1.5)], t=0.6, cue="exactly as often as before")
        b.step([FadeIn(rate[0]), FadeIn(rate[1])], t=0.7, cue="one time in five")
        b.step([Create(falls), Indicate(names[1], color=FOCUS)], t=0.8, cue="What falls is shirking")
        b.step([FadeToColor(shirk[0][:2], ROW), FadeIn(rate[2])], t=0.8, cue="from one worker in ten")
        b.step([FadeToColor(shirk[1][:1], ROW), FadeIn(rate[3])], t=0.8, cue="to one in twenty")
        b.step([FadeIn(pencil), Create(proof[0])], t=0.8, cue="By the end of this lecture")
        b.step([Create(proof[1:], lag_ratio=0.4)], t=1.2, cue="derive that in four lines")
        b.step([Indicate(same, color=FOCUS), Indicate(falls, color=FOCUS)], t=0.8,
               cue="why it has to be so")

        # ---- 4. Lecture 1: one firm on a cube with two peaks
        cube = model("two-peaks", width=5.3, period=16)
        peak = lambda share: cube.get_top() + DOWN * share * cube.height      # on the cube's axis
        toyota = text("Toyota's system", LABEL, KEEP).next_to(cube, UP, buff=0.12)
        ford = text("Ford's system", LABEL, KEEP).next_to(peak(0.69), DOWN, buff=0.42)
        foot = peak(0.69) + RIGHT * (cube.width / 2 + 0.25)
        stairs = VMobject(color=MUTED, stroke_width=5).set_points_as_corners(
            [foot + RIGHT * 0.8 * (k // 2 + k % 2) + UP * 0.95 * (k // 2) for k in range(7)])
        walker = icon("walk", 1.2, WHITE).next_to(foot + RIGHT * 0.4, UP, buff=0.1)
        no = icon("x", 1.2, BROKEN).move_to(foot + RIGHT * 1.2 + UP * 1.55)
        gm = actor("building-skyscraper", "General Motors", 2.8, WHITE)
        choices = VGroup(*[icon(n, 0.85, MUTED) for n in ("toggle-left", "toggle-right", "toggle-left")]) \
            .arrange(RIGHT, buff=0.12)
        many = VGroup(choices, text("many choices", LABEL, GREY_A)).arrange(RIGHT, buff=0.2) \
            .next_to(gm, DOWN, buff=0.3)
        VGroup(gm, many).next_to(stairs, RIGHT, buff=0.8).align_to(cube, DOWN)
        sees = icon("eye", 1.4, FOCUS).move_to([gm.get_x(), peak(0.04)[1], 0])
        sight = flow(sees, peak(0.04) + RIGHT * 0.5, colour=FOCUS)
        last_class = st.place("full", Group(cube, toyota, ford, stairs, walker, no, gm, sees, sight,
                                            many))

        b.step(last_class + [FadeIn(cube)], t=1.0, cue="Last class ended on a cube")
        b.step([Flash(peak(0.04), color=KEEP), Flash(peak(0.69), color=KEEP)], t=0.7,
               cue="with two peaks")
        b.step([FadeIn(ford, shift=UP * 0.2)], t=0.6, cue="Ford's system sat on one peak")
        b.step([FadeIn(toyota, shift=DOWN * 0.2)], t=0.6, cue="Toyota's on the other")
        b.step(g1_arrive(gm), t=0.9, cue="General Motors could see")
        b.step([Create(sees), GrowArrow(sight.arrow)], t=0.8, cue="the better peak every day")
        b.step([Create(stairs), FadeIn(walker)], t=0.9, cue="could not walk there")
        b.step([Create(no)], t=0.5, cue="one practice at a time")
        b.step([Indicate(gm.pic, color=FOCUS)], t=0.7, cue="That was one firm")
        b.step([Create(choices, lag_ratio=0.2), FadeIn(many[1])], t=0.8, cue="making many choices")

        # ---- 5. today: two people, each guessing the other
        worker, boss = actor("user", "the worker", 3.0, MUTED), actor("user-search", "the manager", 3.0, MUTED)

        def either(first, second):
            return VGroup(actor(*first, 1.5, MUTED), actor(*second, 1.5, MUTED)).arrange(RIGHT, buff=0.5)

        does = either(("briefcase", "work"), ("zzz", "shirk"))
        checks_ = either(("eye", "check"), ("eye-off", "not"))
        duo = VGroup(VGroup(worker, does).arrange(DOWN, buff=0.45),
                     VGroup(boss, checks_).arrange(DOWN, buff=0.45)).arrange(RIGHT, buff=4.4)
        guess = [flow(worker, boss, colour=ROW, arc=-0.9), flow(boss, worker, colour=COL, arc=-0.9)]
        idea = icon("bulb", 2.6, MUTED).move_to([duo.get_x(), does.get_y() + 0.3, 0])
        picks = [SurroundingRectangle(does[0], color=ROW, buff=0.12, corner_radius=0.12),
                 SurroundingRectangle(checks_[1], color=COL, buff=0.12, corner_radius=0.12)]
        turns = [SurroundingRectangle(does[1], color=ROW, buff=0.12, corner_radius=0.12),
                 SurroundingRectangle(checks_[0], color=COL, buff=0.12, corner_radius=0.12)]
        people = st.place("full", VGroup(duo, *guess, idea, *picks, *turns))
        doubts = [stream(g, n=2, period=3.0, token=icon("question-mark", 0.6, tone))
                  for g, tone in zip(guess, (ROW, COL))]

        b.step(people + g1_arrive(worker, boss, *does, *checks_), t=1.3,
               cue="Today the choices belong")
        b.step([FadeToColor(worker, ROW), FadeToColor(does, ROW)], t=0.7, cue="The worker decides")
        b.step([Create(picks[0])], t=0.5, cue="whether to work")
        b.step([FadeToColor(boss, COL), FadeToColor(checks_, COL)], t=0.7, cue="The manager decides")
        b.step([Create(picks[1])], t=0.5, cue="whether to check")
        b.step([GrowArrow(guess[0].arrow), GrowArrow(guess[1].arrow)]
               + st.add_to("full", doubts[0]) + st.add_to("full", doubts[1]), t=0.9,
               cue="Each one is guessing")
        b.step([Transform(picks[0], turns[0])], t=0.7, cue="each guess changes")
        b.step([Transform(picks[1], turns[1])], t=0.7, cue="the best thing to do")
        b.step([Create(idea)], t=0.8, cue="To predict anything")
        b.step([FadeToColor(idea, FOCUS), Flash(idea, color=FOCUS, flash_radius=1.3)], t=0.7,
               cue="we need one new idea")
        b.step([Indicate(idea, color=FOCUS)], t=0.8, cue="Here it is")

        # ---- 6. the idea: best responses that cross, or a mix when they cannot
        ax, plot = axes_panel([0, 95, 95], [0, 95, 95], "what player 1 does", "what player 2 does",
                              width=5.2, height=4.6)
        br = [Line(ax.c2p(45, 0), ax.c2p(0, 90), color=ROW, stroke_width=6),
              Line(ax.c2p(0, 45), ax.c2p(90, 0), color=COL, stroke_width=6)]
        br_cap = [text("player 1's\nbest response", LABEL, ROW, line_spacing=0.8).next_to(ax.c2p(15, 72), RIGHT, buff=0.2),
                  text("player 2's\nbest response", LABEL, COL, line_spacing=0.8).next_to(ax.c2p(56, 17), UR, buff=0.12)]
        cross = Dot(ax.c2p(30, 30), color=KEEP, radius=0.13)
        right_ = VGroup(DashedLine(ax.c2p(30, 30), ax.c2p(30, 0), color=KEEP),
                        DashedLine(ax.c2p(30, 30), ax.c2p(0, 30), color=KEEP))
        alone = VGroup(Arrow(ax.c2p(30, 30), ax.c2p(52, 30), buff=0.12, color=BROKEN, stroke_width=5),
                       Arrow(ax.c2p(30, 30), ax.c2p(30, 52), buff=0.12, color=BROKEN, stroke_width=5))
        chart = VGroup(plot, *br, *br_cap, cross, right_, alone)

        cells = VGroup(*[Square(1.8, color=GREY_B, stroke_width=2.5) for _ in range(4)]) \
            .arrange_in_grid(rows=2, buff=0)
        at = [cells[k].get_center() for k in (0, 2, 3, 1)]              # down, across, up, back
        chase = VGroup(*[Arrow(at[k], at[(k + 1) % 4], buff=0.28, stroke_width=5,
                               color=ROW if k % 2 == 0 else COL) for k in range(4)])
        lap = Polygon(*at, stroke_width=0)
        dice = VGroup(icon("dice-3", 1.4, ROW).next_to(cells, LEFT, buff=0.4),
                      icon("dice-3", 1.4, COL).next_to(cells, UP, buff=0.4))
        pays = VGroup(icon("coins", 1.2, COL).next_to(dice[0], DOWN, buff=1.0),
                      icon("coins", 1.2, ROW).next_to(dice[1], RIGHT, buff=1.0))
        sets = VGroup(flow(pays[0], dice[0], colour=COL), flow(pays[1], dice[1], colour=ROW))
        mix = VGroup(cells, chase, lap, dice, pays, sets)
        thesis = st.place("full", VGroup(chart, mix).arrange(RIGHT, buff=1.1))
        runner = stream(lap, n=1, period=4.0, colour=FOCUS)

        b.step(thesis + st.show("title", title("Nash equilibrium: best responses cross", KEEP))
               + [Create(ax), FadeIn(plot[1:]), Create(br[0]), FadeIn(br_cap[0])], t=1.2,
               cue="A Nash equilibrium is where")
        b.step([Create(br[1]), FadeIn(br_cap[1])], t=0.8, cue="the best responses")
        b.step([FadeIn(cross, scale=2.5), Flash(cross, color=KEEP)], t=0.6, cue="cross")
        b.step([Create(right_)], t=0.8, cue="Everyone is right about everyone else")
        b.step([GrowArrow(alone[0]), GrowArrow(alone[1])], t=0.8, cue="so nobody gains")
        b.step([FadeOut(alone)], t=0.5, cue="moving alone")
        b.step([Create(cells), GrowArrow(chase[0]), GrowArrow(chase[1]), GrowArrow(chase[2]),
                GrowArrow(chase[3])] + st.add_to("full", runner), t=1.2,
               cue="And when no such crossing exists")
        b.step([Create(dice)], t=0.8, cue="the players mix")
        b.step([Create(pays), GrowArrow(sets[0].arrow), GrowArrow(sets[1].arrow)], t=0.9,
               cue="and each player's mix is set")
        b.step([Indicate(pays, color=FOCUS)], t=0.8, cue="by the other player's payoffs")

        # ---- 7. the road through the lecture
        stops = [actor(art, words, 1.5, MUTED) for art, words in (
            ("brain", "what rationality\nalone predicts"), ("bulb", "Nash's idea"),
            ("packages", "firms that\nchoose quantities"), ("tag", "firms that\nchoose prices"),
            ("dice-3", "players who\nrandomise"), ("building-bank", "back to\nthe bank"))]
        way = Line(LEFT * 6.3, RIGHT * 6.3, color=MUTED, stroke_width=6)
        posts = VGroup()
        for k, stop in enumerate(stops):
            spot = way.point_from_proportion((k + 0.5) / 6)
            stop.next_to(spot, UP if k % 2 == 0 else DOWN, buff=0.45)
            posts.add(Dot(spot, radius=0.11, color=MUTED))
        road = st.place("full", VGroup(way, posts, *stops))
        traveller = stream(way, n=1, period=13.0, token=Dot(radius=0.16, color=FOCUS))

        b.step(road + st.clear("title") + [Create(way), FadeIn(posts)] + g1_arrive(*stops)
               + st.add_to("full", traveller), t=1.4, cue="Here is the road")
        said = ("First, what rationality alone", "Then Nash's idea", "Then firms that choose quantities",
                "and firms that choose prices", "Then players who randomise", "And finally")
        for k, cue in enumerate(said):
            b.step([FadeToColor(stops[k], FOCUS), FadeToColor(posts[k], FOCUS)]
                   + ([FadeToColor(stops[k - 1], WHITE)] if k else []), t=0.7, cue=cue)
            if k == 0:
                b.step([Indicate(stops[0].pic, color=FOCUS)], t=0.7, cue="can and cannot predict")
            if k == 1:
                b.step([Indicate(stops[1].pic, color=FOCUS)], t=0.7, cue="and what it delivers")
        b.step([Indicate(stops[5].pic, color=COL)], t=0.8, cue="back to the bank")
        b.run()
