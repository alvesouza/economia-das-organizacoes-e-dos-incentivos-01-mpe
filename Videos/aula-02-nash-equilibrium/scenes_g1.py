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


# ================================================================== Act I, the recap and the failure

def g1_board(rows, cols, pays, rp, cp, cell=(2.9, 1.6), size=44):
    return PayoffMatrix(rows, cols, pays, row_player=rp, col_player=cp, cell=cell, size=size)


def g1_bos(cell=(2.9, 1.6), size=44):
    """Battle of the Sexes, Alex (row) and Chris (column)."""
    return g1_board(["Opera", "Football"], ["Opera", "Football"],
                    [[(2, 1), (0, 0)], [(0, 0), (1, 2)]], "Alex", "Chris", cell, size)


def g1_pd(cell=(2.9, 1.6), size=44):
    """The prisoner's dilemma: years in prison as negative numbers."""
    return g1_board(["Mum", "Fink"], ["Mum", "Fink"],
                    [[(-2, -2), (-5, -1)], [(-1, -5), (-4, -4)]], "Player 1", "Player 2", cell, size)


def g1_duo(a, c, up, down, arc=0.8):
    """Two curved arrows between a and c, each captioned on its own outer side."""
    f1, f2 = flow(a, c, None, ROW, arc=arc), flow(c, a, None, COL, arc=arc)
    both = VGroup(f1.arrow, f2.arrow)   # f1 bows down, f2 bows up: each caption clears both arrows
    f1.cap = text(up, LABEL, ROW).next_to(both, DOWN, buff=0.2)
    f2.cap = text(down, LABEL, COL).next_to(both, UP, buff=0.2)
    f1.add(f1.cap)
    f2.add(f2.cap)
    return f1, f2


def g1_pair(art_a, name_a, art_b, name_b, size=1.9):
    return actor(art_a, name_a, size, MUTED), actor(art_b, name_b, size, MUTED)


def g1_lines(lines, size=36, colour=WHITE, buff=0.45):
    return VGroup(*[eq(t, size, colour) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def g1_col_box(m, c, colour):
    return SurroundingRectangle(VGroup(*[m.cells[(r, c)] for r in range(2)]), color=colour, buff=0.06)


def g1_row_box(m, r, colour):
    return SurroundingRectangle(VGroup(*[m.cells[(r, c)] for c in range(2)]), color=colour, buff=0.06)


class BeatRecap(Scene):
    """Lecture 1 in one board: the three ingredients, the prisoner's dilemma, the tower of common
    knowledge, the pharmacy street. Four pictures, 147.9 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatRecap")

        # ---- 1. a game in normal form: three ingredients and the payoff function
        ing = [actor("users", "a set of players", 1.9, MUTED),
               actor("list-details", "a set of strategies\nfor each player", 1.9, MUTED),
               actor("coins", "a payoff function\nfor each player", 1.9, MUTED)]
        top = VGroup(*ing).arrange(RIGHT, buff=1.8, aligned_edge=UP)
        gm = MathTex("G", "=", r"\langle", "I", ",", r"\{S_i\}", ",", r"\{u_i\}", r"\rangle", font_size=60)
        p1, p2 = icon("user", 1.1, ROW), icon("user", 1.1, COL)
        s1, s2 = eq("s_1", 40, ROW).next_to(p1, DOWN, buff=0.08), eq("s_2", 40, COL).next_to(p2, DOWN, buff=0.08)
        who = VGroup(VGroup(p1, s1), VGroup(p2, s2)).arrange(RIGHT, buff=0.5)
        coin = icon("coins", 1.2, FOCUS)
        pf = eq(r"u_i(s_1,s_2,\dots)", 44, FOCUS)
        tail = VGroup(coin, pf).arrange(RIGHT, buff=0.3)
        row = VGroup(who, tail).arrange(RIGHT, buff=2.4)
        arr = flow(who, coin, colour=WHITE)
        first = st.place("full", VGroup(top, gm, VGroup(row, arr)).arrange(DOWN, buff=0.5))

        b.step(first + [Create(VGroup(*[a.pic for a in ing]), lag_ratio=0.2)] + [FadeIn(a.cap) for a in ing],
               t=1.3)
        b.step([Indicate(VGroup(*[a.pic for a in ing]), color=FOCUS, scale_factor=1.06)], t=0.8,
               cue="three ingredients")
        b.step([FadeToColor(ing[0], WHITE)], t=0.6, cue="A set of players")
        b.step([FadeToColor(ing[1], WHITE)], t=0.6, cue="strategies for each player")
        b.step([FadeToColor(ing[2], WHITE)], t=0.6, cue="and a payoff function")
        b.step([Write(gm)], t=1.2, cue="We write it as G")
        b.step([Indicate(ing[2].pic, color=FOCUS), Indicate(gm[7], color=FOCUS)], t=0.8,
               cue="The payoff function is the key piece")
        b.step([Create(who, lag_ratio=0.3)], t=1.0, cue="It takes a whole profile")
        b.step([Indicate(s1, color=FOCUS), Indicate(s2, color=FOCUS)], t=0.8, cue="one strategy for every player")
        b.step([GrowArrow(arr.arrow), Create(coin), Write(pf)], t=1.0, cue="returns a number for player")
        b.step([Indicate(who, color=FOCUS)], t=0.8, cue="depends on what everybody does")
        b.step([Indicate(coin, color=FOCUS)], t=0.8, cue="makes it a game")

        # ---- 2. the prisoner's dilemma
        pd = g1_pd(cell=(3.2, 1.7), size=46)
        a1, a2 = g1_pair("user", "suspect 1", "user", "suspect 2", 1.7)
        l1 = text("Lesson 1: never play a strictly dominated strategy", LABEL, KEEP)
        l2 = text("Lesson 2: rational choices can add up to a bad outcome", LABEL, FOCUS)
        board = VGroup(a1, pd, a2).arrange(RIGHT, buff=0.5)
        second = st.place("full", VGroup(board, VGroup(l1, l2).arrange(DOWN, buff=0.12)).arrange(DOWN, buff=0.3))
        mk = lambda r, c, w: pd.mark(r, c, w)
        ring_nash, ring_pareto = pd.ring(1, 1), pd.ring(0, 0, FOCUS)
        m_a = [mk(1, 0, 0), mk(1, 1, 0)]
        m_b = [mk(0, 1, 1), mk(1, 1, 1)]

        b.step(second + [FadeIn(pd), Create(a1.pic), Create(a2.pic), FadeIn(a1.cap), FadeIn(a2.cap)], t=1.2,
               cue="prisoner's dilemma is the standard example")
        b.step([FadeToColor(a1, ROW), FadeToColor(a2, COL)], t=0.7, cue="Two suspects are questioned")
        b.step([Indicate(VGroup(*pd.row_labels[:1], *pd.col_labels[:1]), color=FOCUS)], t=0.7,
               cue="stay mum")
        b.step([Indicate(VGroup(pd.row_labels[1], pd.col_labels[1]), color=FOCUS)], t=0.7,
               cue="fink on the other")
        b.step([Indicate(pd.row_labels[0], color=ROW), Indicate(pd.row_player, color=ROW)], t=0.7,
               cue="Player one picks the row")
        b.step([Indicate(pd.col_labels[0], color=COL), Indicate(pd.col_player, color=COL)], t=0.7,
               cue="player two picks the column")
        b.step([Indicate(VGroup(*[pd.cells[k] for k in pd.cells]), color=FOCUS, scale_factor=1.03)], t=0.8,
               cue="Payoffs are years in prison")
        b.step([Indicate(a1, color=ROW)], t=0.6, cue="Look at player one")
        b.step([Indicate(pd.col_labels[0], color=COL)], t=0.5, cue="stays mum")
        b.step([Create(m_a[0])], t=0.6, cue="finking gives minus one")
        b.step([Indicate(pd.pay[(0, 0)][0], color=BROKEN)], t=0.6, cue="instead of minus two")
        b.step([Indicate(pd.col_labels[1], color=COL)], t=0.5, cue="If player two finks")
        b.step([Create(m_a[1])], t=0.6, cue="finking gives minus four")
        b.step([Indicate(pd.pay[(0, 1)][0], color=BROKEN)], t=0.6, cue="instead of minus five")
        b.step([Indicate(pd.row_labels[1], color=ROW)], t=0.7, cue="fink is better whatever")
        b.step([Circumscribe(pd.row_labels[1], color=KEEP)], t=0.7, cue="Fink strictly dominates mum")
        b.step([Indicate(a2, color=COL), Create(m_b[0]), Create(m_b[1])], t=1.0,
               cue="The same is true for player two")
        b.step([Indicate(pd.cells[(1, 1)], color=KEEP)], t=0.7, cue="So both fink")
        b.step([Create(ring_nash)], t=0.8, cue="strict dominant strategy equilibrium")
        b.step([FadeIn(l1, shift=UP * 0.2)], t=0.6, cue="Lesson one")
        b.step([Indicate(pd.cells[(0, 0)], color=FOCUS)], t=0.7, cue="But compare the cells")
        b.step([Indicate(pd.pay[(0, 0)][0], color=FOCUS), Indicate(pd.pay[(0, 0)][1], color=FOCUS)], t=0.7,
               cue="both stayed mum")
        b.step([Indicate(pd.pay[(1, 1)][0], color=BROKEN), Indicate(pd.pay[(1, 1)][1], color=BROKEN)], t=0.7,
               cue="minus four for both")
        b.step([Create(ring_pareto)], t=0.8, cue="Pareto dominates the equilibrium")
        b.step([FadeIn(l2, shift=UP * 0.2)], t=0.6, cue="Lesson two")

        # ---- 3. rounds of elimination and the tower of common knowledge
        sets = VGroup(*[RoundedRectangle(width=w, height=w * 0.78, corner_radius=0.25, color=MUTED, stroke_width=4)
                        for w in (4.6, 3.6, 2.6, 1.6)])
        for sq in sets[1:]:
            sq.align_to(sets[0], DOWN)
        sets.move_to(ORIGIN)
        round_tags = VGroup(*[eq(f"S_i^{k}", 36, MUTED).move_to(sq.get_top() + DOWN * 0.3)
                              for k, sq in enumerate(sets)])
        k_def = text("left after k rounds:\nrationality + (k − 1) levels\nof belief in rationality", LABEL, FOCUS,
                     line_spacing=0.8)
        left = VGroup(VGroup(sets, round_tags), k_def).arrange(DOWN, buff=0.35)
        tower = VGroup(*[VGroup(*[icon("brain", 0.7, MUTED) for _ in range(k + 1)]).arrange(RIGHT, buff=0.1)
                         for k in range(4)]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        says = ["everyone is rational", "everyone knows that", "everyone knows that everyone knows it",
                "and so on, without end"]
        tcap = [text(s, LABEL, MUTED) for s in says]
        for k, cp in enumerate(tcap):
            cp.next_to(tower[k], RIGHT, buff=0.3).align_to(tower[3].get_right() + RIGHT * 0.3, LEFT)
        tower_g = VGroup(tower, *tcap)
        third = st.place("full", VGroup(left, tower_g).arrange(RIGHT, buff=1.0))

        b.step(third + [FadeOut(x) for x in (*m_a, *m_b, ring_nash, ring_pareto)] + [Create(sets, lag_ratio=0.2), FadeIn(round_tags)], t=1.3, cue="Then we iterated")
        b.step([Create(tower, lag_ratio=0.2), FadeIn(VGroup(*tcap))], t=1.0, cue="rationality is common knowledge")
        b.step([FadeToColor(sets[0], FOCUS)], t=0.6, cue="dominated strategies can")
        b.step([FadeToColor(sets[0], MUTED), FadeToColor(sets[1], FOCUS)], t=0.6, cue="round after round")
        b.step([FadeToColor(sets[1], MUTED), FadeToColor(sets[2], FOCUS)], t=0.6, cue="The strategies left after k rounds")
        b.step([FadeIn(k_def)], t=0.8, cue="compatible with rationality")
        b.step([FadeToColor(sets[2], MUTED), FadeToColor(sets[3], KEEP)], t=0.6, cue="k minus one levels")
        b.step([FadeToColor(VGroup(tower[0], tcap[0]), WHITE)], t=0.6, cue="Common knowledge is stronger")
        b.step([FadeToColor(VGroup(tower[0], tcap[0]), FOCUS)], t=0.6, cue="everyone is rational")
        b.step([FadeToColor(VGroup(tower[1], tcap[1]), FOCUS)], t=0.6, cue="everyone knows that")
        b.step([FadeToColor(VGroup(tower[2], tcap[2]), FOCUS)], t=0.6, cue="knows that everyone knows it")
        b.step([FadeToColor(VGroup(tower[3], tcap[3]), FOCUS)], t=0.6, cue="and so on")
        b.step([Indicate(sets, color=FOCUS, scale_factor=1.05), Indicate(tower, color=FOCUS, scale_factor=1.05)],
               t=1.0, cue="Each round of elimination")

        # ---- 4. the pharmacy street: three rounds leave block four
        blocks = VGroup(*[Square(1.35, color=MUTED, stroke_width=4) for _ in range(7)]).arrange(RIGHT, buff=0.12)
        nums = VGroup(*[text(str(k + 1), 40, MUTED).move_to(blocks[k]) for k in range(7)])
        shops = VGroup(*[icon("building-store", 0.9, c).move_to(blocks[k].get_top() + UP * 0.8)
                         for k, c in ((0, ROW), (1, COL), (6, ROW), (5, COL))])
        lost = flow(shops[0], shops[1], "customers lost", BROKEN)
        lost.cap.next_to(VGroup(shops[0], shops[1]), UP, buff=0.15)
        chips = VGroup(*[VGroup(*[icon("brain", 0.6, MUTED) for _ in range(k + 1)]).arrange(RIGHT, buff=0.05)
                         for k in range(3)])
        chip_caps = VGroup(*[text(f"round {k + 1}", LABEL, MUTED).next_to(chips[k], DOWN, buff=0.1) for k in range(3)])
        rounds = VGroup(*[VGroup(chips[k], chip_caps[k]) for k in range(3)]).arrange(RIGHT, buff=1.6)
        qs = VGroup(*[text("?", 60, FOCUS).move_to(blocks[k]) for k in range(7)])
        fourth = st.place("full", VGroup(VGroup(blocks, nums, shops, lost), rounds).arrange(DOWN, buff=0.8))
        edge = lambda k: VGroup(blocks[k], nums[k])
        fade_round = lambda k: [FadeToColor(edge(k), GREY_D), FadeToColor(edge(6 - k), GREY_D)]

        b.step(fourth + [Create(blocks, lag_ratio=0.1), FadeIn(nums), Create(shops)], t=1.0,
               cue="In the pharmacy game")
        b.step(fade_round(0), t=0.6, cue="three rounds")
        b.step(fade_round(1), t=0.6, cue="single block")
        b.step(fade_round(2), t=0.6, cue="block four")
        b.step([FadeToColor(edge(3), KEEP)], t=0.6, cue="for both chains")
        b.step([Create(chips, lag_ratio=0.3), FadeIn(chip_caps)], t=1.0, cue="Each round needed one more level")
        b.step([Indicate(chips[2], color=FOCUS)], t=0.8, cue="I know that you know that I am rational")
        b.step([Indicate(VGroup(edge(0), edge(6)), color=BROKEN)], t=0.8, cue="the end blocks were dominated outright")
        b.step([GrowArrow(lost.arrow), FadeIn(lost.cap)], t=0.9, cue="loses customers to a neighbour")
        b.step([Indicate(VGroup(edge(1), edge(5)), color=FOCUS)], t=0.8, cue="the next blocks in")
        b.step([Indicate(rounds, color=FOCUS, scale_factor=1.05)], t=0.8, cue="every prediction came")
        b.step([Indicate(VGroup(*[edge(k) for k in (0, 1, 2, 4, 5, 6)]), color=BROKEN, scale_factor=1.04)], t=0.9,
               cue="a rational player would never do")
        b.step([FadeOut(nums), FadeIn(qs, lag_ratio=0.1)], t=1.0, cue="What if nothing is ever dominated")
        b.run()


class BeatBoS(Scene):
    """Alex and Chris, and the first answer that fails. Two pictures, 115.9 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBoS")

        # ---- 1. the board and the tempting answer
        m = g1_bos(cell=(2.8, 1.5), size=42)
        alex, chris = g1_pair("user", "Alex", "user", "Chris", 1.9)
        opera, ball = icon("masks-theater", 1.1, ROW), icon("ball-football", 1.1, COL)
        left = VGroup(alex, opera).arrange(DOWN, buff=0.35)
        right = VGroup(chris, ball).arrange(DOWN, buff=0.35)
        first = st.place("full", VGroup(left, m, right).arrange(RIGHT, buff=0.5))
        hint = text("iterated elimination removes nothing", LABEL, GREY_A).next_to(m, DOWN, buff=0.3)
        ring_a, ring_b = m.ring(0, 1, BROKEN), m.ring(1, 0, BROKEN)
        coop = VGroup(m.cells[(0, 0)], m.cells[(1, 1)])

        b.step(first + [FadeIn(m), Create(alex.pic), Create(chris.pic), FadeIn(alex.cap), FadeIn(chris.cap)],
               t=1.2)
        b.step([FadeToColor(alex, ROW), FadeToColor(chris, COL)], t=0.7, cue="Alex and Chris want to meet")
        b.step([Indicate(VGroup(alex, chris), color=FOCUS, scale_factor=1.05)], t=0.8, cue="cannot talk first")
        b.step([Create(opera)], t=0.8, cue="Alex prefers the opera")
        b.step([Create(ball)], t=0.8, cue="Chris prefers the football game")
        b.step([Indicate(coop, color=FOCUS, scale_factor=1.04)], t=0.9, cue="both want to be together")
        b.step([Indicate(m.row_player, color=ROW), Indicate(m.col_player, color=COL)], t=0.8,
               cue="Alex picks the row")
        b.step([Indicate(m.pay[(0, 0)][0], color=ROW)], t=0.6, cue="gives Alex two")
        b.step([Indicate(m.pay[(0, 0)][1], color=COL)], t=0.6, cue="Chris one")
        b.step([Indicate(m.pay[(1, 1)][0], color=ROW)], t=0.6, cue="gives Alex one")
        b.step([Indicate(m.pay[(1, 1)][1], color=COL)], t=0.6, cue="Chris two")
        b.step([Indicate(VGroup(m.cells[(0, 1)], m.cells[(1, 0)]), color=BROKEN, scale_factor=1.04)], t=0.9,
               cue="If they end up apart")
        b.step([FadeIn(hint)], t=0.6, cue="Is anything dominated")
        b.step([Indicate(alex, color=ROW)], t=0.6, cue="Take Alex")
        b.step([Indicate(m.pay[(0, 0)][0], color=ROW), Indicate(m.pay[(1, 0)][0], color=BROKEN)], t=0.8,
               cue="two against zero")
        b.step([Indicate(m.pay[(1, 1)][0], color=ROW), Indicate(m.pay[(0, 1)][0], color=BROKEN)], t=0.8,
               cue="one against zero")
        b.step([Indicate(VGroup(m.row_labels[0], m.row_labels[1]), color=FOCUS)], t=0.7,
               cue="neither strategy beats the other everywhere")
        b.step([Indicate(chris, color=COL)], t=0.6, cue="The same holds for Chris")
        b.step([Indicate(hint, color=FOCUS)], t=0.8, cue="removes nothing at all")
        b.step([Indicate(VGroup(alex, chris), color=FOCUS)], t=0.7, cue="a tempting first answer")
        b.step([Indicate(m.row_labels[0], color=ROW), Indicate(opera, color=ROW)], t=0.8, cue="Alex goes to the opera")
        b.step([Indicate(m.col_labels[1], color=COL), Indicate(ball, color=COL)], t=0.8,
               cue="Chris goes to the football")
        b.step([Create(ring_a)], t=0.8, cue="The top right cell")
        b.step([FadeToColor(m.pay[(0, 1)][0], BROKEN), FadeToColor(m.pay[(0, 1)][1], BROKEN)], t=0.7,
               cue="Zero for both")
        b.step([Indicate(ring_a, color=BROKEN)], t=0.7, cue="The worst cell in the game")
        b.step([Indicate(alex, color=ROW), Indicate(m.col_labels[0], color=COL)], t=0.8,
               cue="Alex chose the best action given a belief")
        b.step([Indicate(chris, color=COL), Indicate(m.row_labels[1], color=ROW)], t=0.8,
               cue="Chris did the same")
        b.step([Indicate(ring_a, color=BROKEN, scale_factor=1.08)], t=0.8, cue="Both beliefs were wrong")
        b.step([FadeOut(ring_a), FadeToColor(m.pay[(0, 1)][0], ROW), FadeToColor(m.pay[(0, 1)][1], COL)],
               t=0.7, cue="the polite version")
        b.step([Indicate(ball, color=COL)], t=0.7, cue="Chris loves football")
        b.step([Indicate(m.row_labels[1], color=ROW)], t=0.7, cue="goes to the football")
        b.step([Indicate(m.col_labels[0], color=COL)], t=0.7, cue="goes to the opera")
        b.step([Create(ring_b)], t=0.8, cue="bottom left cell")
        b.step([Indicate(ring_b, color=BROKEN)], t=0.7, cue="Kindness does not fix it either")

        # ---- 2. what is missing: agreement about what the other will do, a theory of beliefs
        a2, c2 = g1_pair("user", "Alex", "user", "Chris", 2.3)
        heart = icon("heart", 1.6, MUTED)
        wills = VGroup(heart, badge(heart, "x", BROKEN, 1.1))
        pair = VGroup(a2, c2).arrange(RIGHT, buff=4.8)
        will = VGroup(wills, text("good will", LABEL, MUTED).next_to(wills, DOWN, buff=0.1))
        idea = icon("bulb", 1.6, FOCUS)
        idea_cap = text("a theory of beliefs", LABEL, FOCUS).next_to(idea, DOWN, buff=0.1)
        theory = VGroup(idea, idea_cap)
        ask = text("?", NUMBER, FOCUS)
        pref = VGroup(icon("masks-theater", 1.2, ROW), text("a preference for the opera", LABEL, ROW)).arrange(DOWN, buff=0.1)
        row2 = VGroup(will, pair, theory).arrange(RIGHT, buff=1.2)
        agree = list(g1_duo(a2, c2, "belief about Chris", "belief about Alex"))
        ask.move_to(pair.get_center() + DOWN * 1.9)
        pref.next_to(row2, UP, buff=0.4)
        second = st.place("full", VGroup(row2, *agree, ask, pref))

        b.step(second + [FadeOut(ring_b), FadeOut(hint), Create(a2.pic), Create(c2.pic), FadeIn(a2.cap), FadeIn(c2.cap), Create(heart)], t=0.8,
               cue="What is missing")
        b.step([Create(wills[1]), FadeIn(will[1])], t=0.8, cue="is not good will")
        b.step([GrowArrow(agree[0].arrow), GrowArrow(agree[1].arrow), FadeIn(agree[0].cap), FadeIn(agree[1].cap)],
               t=1.0, cue="agreement about what the other will do")
        b.step([FadeToColor(a2, ROW), FadeToColor(c2, COL)], t=0.7, cue="the whole problem of this lecture")
        b.step([Indicate(agree[0].arrow, color=FOCUS)], t=0.8, cue="Rationality tells us what a player does")
        b.step([FadeIn(ask, scale=1.4)], t=0.7, cue="does not tell us which belief is right")
        b.step([FadeIn(pref)], t=0.8, cue="A preference for the opera")
        b.step([Indicate(c2, color=COL)], t=0.7, cue="not a prediction about Chris")
        b.step([Create(idea), FadeIn(idea_cap)], t=1.0, cue="we need a theory of beliefs")
        b.step([Indicate(idea, color=FOCUS)], t=0.8, cue="that is what the rest of this act")
        b.run()


# ================================================================== Act I, best responses; Act II, Nash

class BeatBestResponse(Scene):
    """The definition of a best response beside the Battle of the Sexes, ties, the marked board,
    the chain of beliefs, and last week's proposition. Five pictures, 148.5 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBestResponse")

        # ---- 1. the definition, each line answered on the board (two pictures)
        m = g1_bos(cell=(1.9, 1.1), size=36)
        alex, chris = g1_pair("user", "Alex", "user", "Chris", 1.5)
        la = g1_lines([r"s_{-i}=\text{what the others do}",
                       r"u_i(s_i,s_{-i})\ \ge\ u_i(s_i',s_{-i})",
                       r"\forall\, s_i'\in S_i"], size=40, buff=0.45)
        ineq = VGroup(la[1], la[2])
        board = VGroup(VGroup(alex, chris).arrange(DOWN, buff=0.8), m).arrange(RIGHT, buff=0.4)
        first = st.place("full", VGroup(board, la).arrange(RIGHT, buff=0.6))
        colbox = g1_col_box(m, 0, COL)

        b.step(first + [FadeIn(m), Create(alex.pic), Create(chris.pic), FadeIn(alex.cap), FadeIn(chris.cap)], t=1.2)
        b.step([Create(colbox), FadeToColor(chris, COL)], t=0.8, cue="Fix what the others do")
        b.step([Write(la[0])], t=0.9, cue="call it s minus i")
        b.step([FadeToColor(alex, ROW), Indicate(m.pay[(0, 0)][0], color=ROW), Indicate(m.pay[(1, 0)][0], color=ROW)],
               t=0.9, cue="pays at least as much as every")
        b.step([Write(la[1])], t=1.0, cue="written as an inequality")
        b.step([Indicate(m.pay[(0, 0)][0], color=FOCUS)], t=0.6, cue="greater than or equal to")
        b.step([Write(la[2]), Indicate(m.pay[(1, 0)][0], color=BROKEN)], t=0.8, cue="for every s i prime")

        # ---- 1b. the correspondence and never a best response
        m1 = g1_bos(cell=(1.9, 1.1), size=36)
        alex1, chris1 = g1_pair("user", "Alex", "user", "Chris", 1.5)
        lb = g1_lines([r"BR_i(s_{-i})=\{\text{best responses}\}",
                       r"BR_{\text{Alex}}(\text{Opera})=\{\text{Opera}\}",
                       r"s_i\notin BR_i(s_{-i})\ \ \forall\, s_{-i}"], size=40, buff=0.45)
        nonote = text("never a best response:\nnone in this game", HEAD, GREY_A, line_spacing=0.8)
        board1 = VGroup(VGroup(alex1, chris1).arrange(DOWN, buff=0.8), m1).arrange(RIGHT, buff=0.4)
        right1 = VGroup(lb, nonote).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        firstb = st.place("full", VGroup(board1, right1).arrange(RIGHT, buff=0.6))
        colbox1 = g1_col_box(m1, 0, COL)
        brset, extras1 = lb[1], [colbox1, lb, nonote]
        alex1.set_color(ROW)
        chris1.set_color(COL)

        b.step(firstb + [FadeIn(m1), Create(alex1.pic), Create(chris1.pic), FadeIn(alex1.cap), FadeIn(chris1.cap),
                         Create(colbox1)], t=1.0, cue="There may be more than one")
        b.step([Write(lb[0])], t=1.0, cue="The best response correspondence")
        b.step([Write(brset), Indicate(m1.pay[(0, 0)][0], color=ROW)], t=0.8, cue="is the set of all best responses")
        b.step([Write(lb[2])], t=1.0, cue="never in that set")
        b.step([FadeIn(nonote)], t=0.7, cue="whatever the belief")

        # ---- 2. why a correspondence: ties
        tie = bars([1, 1], ["strategy A", "strategy B"], [FOCUS, FOCUS], height=2.6, width=1.3, gap=1.0,
                   shown=["equal", "equal"])
        two = eq(r"BR_i(s_{-i})=\{A,\ B\}", 44, FOCUS)
        none = eq(r"BR_i(s_{-i})=\varnothing", 44, BROKEN)
        right2 = VGroup(two, none).arrange(DOWN, buff=0.7)
        why = text("a function, or a correspondence?", HEAD, GREY_A)
        second = st.place("full", VGroup(why, VGroup(tie, right2).arrange(RIGHT, buff=1.5)).arrange(DOWN, buff=0.5))

        b.step(second + [FadeOut(x) for x in extras1] + [Create(tie.base), FadeIn(tie.label[0]), FadeIn(tie.label[1]),
                                                   FadeIn(why)], t=1.0, cue="Why a correspondence")
        b.step([GrowFromEdge(tie.bar[0], DOWN), GrowFromEdge(tie.bar[1], DOWN), FadeIn(tie.label[0]),
                FadeIn(tie.label[1])], t=1.0, cue="If two strategies pay the same")
        b.step([FadeIn(tie.value[0]), FadeIn(tie.value[1])], t=0.6, cue="both are best responses")
        b.step([Write(two)], t=0.8, cue="the set has two elements")
        b.step([Write(none)], t=0.8, cue="it has none at all")

        # ---- 3. the marked board and rationalizability
        m3 = g1_bos()
        a3, c3 = g1_pair("user", "Alex", "user", "Chris", 2.0)
        tag = text("every strategy is rationalizable", LABEL, FOCUS)
        third = st.place("full", VGroup(VGroup(a3, m3, c3).arrange(RIGHT, buff=0.5), tag).arrange(DOWN, buff=0.4))
        mk = [m3.mark(0, 0, 0), m3.mark(1, 1, 0), m3.mark(0, 0, 1), m3.mark(1, 1, 1)]

        b.step(third + [FadeIn(m3), Create(a3.pic), Create(c3.pic), FadeIn(a3.cap), FadeIn(c3.cap)], t=1.0,
               cue="Now mark the best responses")
        b.step([FadeToColor(a3, ROW)], t=0.6, cue="A blue box for Alex")
        b.step([FadeToColor(c3, COL)], t=0.6, cue="an orange box for Chris")
        b.step([Indicate(m3.col_labels[0], color=COL)], t=0.6, cue="If Chris goes to the opera")
        b.step([Create(mk[0])], t=0.6, cue="Alex's best response is opera")
        b.step([Indicate(m3.col_labels[1], color=COL)], t=0.6, cue="If Chris goes to the football")
        b.step([Create(mk[1])], t=0.6, cue="Alex's best response is football")
        b.step([Indicate(c3, color=COL)], t=0.6, cue="Now Chris")
        b.step([Indicate(m3.row_labels[0], color=ROW), Create(mk[2])], t=0.9, cue="Chris's best response is opera")
        b.step([Indicate(m3.row_labels[1], color=ROW), Create(mk[3])], t=0.9, cue="Chris's best response is football")
        b.step([Indicate(VGroup(a3, c3), color=FOCUS)], t=0.8, cue="A rational player only plays")
        b.step([Indicate(VGroup(*mk), color=FOCUS)], t=0.8, cue="to some belief")
        b.step([Indicate(VGroup(a3, c3), color=FOCUS)], t=0.8, cue="common knowledge of rationality")
        b.step([Indicate(m3, color=BROKEN, scale_factor=1.03)], t=0.8, cue="removing every strategy")
        b.step([Indicate(VGroup(*m3.cells.values()), color=FOCUS, scale_factor=1.03)], t=0.8, cue="again and again")
        b.step([Indicate(VGroup(*mk), color=FOCUS)], t=0.8, cue="What survives are the rationalizable")
        b.step([Indicate(VGroup(*m3.row_labels, *m3.col_labels), color=FOCUS)], t=0.8,
               cue="every strategy is a best response to something")
        b.step([FadeIn(tag, shift=UP * 0.2)], t=0.7, cue="So every strategy is rationalizable")
        b.step([Indicate(VGroup(*m3.cells.values()), color=FOCUS, scale_factor=1.03)], t=0.9, cue="anything can happen")

        # ---- 4. the chain of beliefs for opera never breaks
        a4, c4 = g1_pair("user", "Alex", "user", "Chris", 2.4)
        pair = VGroup(a4, c4).arrange(RIGHT, buff=6.4)
        f1, f2 = g1_duo(a4, c4, "opera is a best response to opera", "opera is a best response to opera")
        both = VGroup(f1.arrow, f2.arrow)      # one caption above both arrows, one below
        f2.cap.next_to(both, UP, buff=0.45)
        f1.cap.next_to(both, DOWN, buff=0.45)
        fourth = st.place("full", VGroup(pair, f1, f2))
        s1 = stream(f1, n=2, colour=ROW, token=icon("masks-theater", 0.6, ROW), period=3.0)
        s2 = stream(f2, n=2, colour=COL, token=icon("masks-theater", 0.6, COL), period=3.0)
        s3 = stream(f1, n=2, colour=ROW, token=icon("ball-football", 0.6, ROW), period=3.0, phase=0.5)
        s4 = stream(f2, n=2, colour=COL, token=icon("ball-football", 0.6, COL), period=3.0, phase=0.5)

        b.step(fourth + [Create(a4.pic), Create(c4.pic), FadeIn(a4.cap), FadeIn(c4.cap)], t=1.0,
               cue="Check it for Alex's opera")
        b.step([FadeToColor(a4, ROW), GrowArrow(f1.arrow), FadeIn(f1.cap)] + st.add_to("full", s1), t=1.0,
               cue="to the belief that Chris goes to the opera")
        b.step([FadeToColor(c4, COL), GrowArrow(f2.arrow), FadeIn(f2.cap)] + st.add_to("full", s2), t=1.0,
               cue="best response to Alex going to the opera")
        b.step([Indicate(f1.arrow, color=FOCUS), Indicate(f2.arrow, color=FOCUS)], t=0.9,
               cue="never breaks")
        b.step(st.add_to("full", s3) + st.add_to("full", s4), t=0.9, cue="The same holds for football")
        b.step([Indicate(VGroup(a4, c4), color=FOCUS)], t=0.8, cue="for both players")

        # ---- 5. last week's proposition, and the answer of the act
        pd5 = g1_pd(cell=(2.1, 1.15), size=34)
        bos5 = g1_bos(cell=(2.1, 1.15), size=34)
        cap_pd, cap_bos = text("dominance solvable", LABEL, KEEP), text("Battle of the Sexes", LABEL, FOCUS)
        prop = eq(r"\{s^*\}=\text{IESDS}\ \Rightarrow\ s_i^*\in BR_i(s_{-i}^*)", 34)
        fifth = st.place("full", VGroup(VGroup(VGroup(pd5, cap_pd).arrange(DOWN, buff=0.3),
                                               VGroup(bos5, cap_bos).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=0.9),
                                        prop).arrange(DOWN, buff=0.5))
        rg = pd5.ring(1, 1)
        mk5 = [pd5.mark(1, 1, 0), pd5.mark(1, 1, 1)]
        no = VGroup(*[bos5.ring(r, c, FOCUS) for r in range(2) for c in range(2)])

        b.step(fifth + [FadeIn(pd5), FadeIn(cap_pd)] + [FadeOut(x) for x in (*mk, tag)], t=1.0,
               cue="One proposition connects this to last week")
        b.step([Create(rg)], t=0.8, cue="unique survivor of iterated elimination")
        b.step([Create(mk5[0]), Create(mk5[1]), Write(prop)], t=1.0, cue="best response to the others")
        b.step([FadeIn(bos5), FadeIn(cap_bos)], t=0.9, cue="So the act's answer is this")
        b.step([Indicate(pd5, color=KEEP, scale_factor=1.03)], t=0.8, cue="dominance solvable")
        b.step([Indicate(bos5, color=FOCUS, scale_factor=1.03)], t=0.8, cue="In the Battle of the Sexes")
        b.step([Create(no, lag_ratio=0.2)], t=1.0, cue="it predicts nothing")
        b.run()


class BeatNashDef(Scene):
    """Nash's one demand, the definition on the Battle of the Sexes, the underline method, and
    what the concept does and does not say. Five pictures, 154.5 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNashDef")

        # ---- 1. the extra assumption: correct beliefs
        nash = photo("john-nash", 3.4)
        a1, c1 = g1_pair("user", "Alex", "user", "Chris", 2.2)
        pair = VGroup(a1, c1).arrange(RIGHT, buff=3.6)
        q = text("?", NUMBER, FOCUS).move_to(pair.get_center() + UP * 0.2)
        b1, b2 = g1_duo(a1, c1, "belief about Chris", "belief about Alex")
        ok = VGroup(badge(a1.pic, "check", KEEP, 0.7), badge(c1.pic, "check", KEEP, 0.7))
        first = st.place("full", Group(nash, VGroup(pair, b1, b2, ok, q)).arrange(RIGHT, buff=0.8))

        b.step(first + [Create(a1.pic), Create(c1.pic), FadeIn(a1.cap), FadeIn(c1.cap), FadeIn(q)], t=1.0)
        b.step([Indicate(q, color=FOCUS)], t=0.8, cue="pin down a prediction")
        b.step([FadeIn(nash)], t=0.9, cue="Nash's answer")
        b.step([FadeToColor(a1, ROW), FadeToColor(c1, COL), FadeOut(q), GrowArrow(b1.arrow), GrowArrow(b2.arrow),
                FadeIn(b1.cap), FadeIn(b2.cap), Create(ok)], t=1.2, cue="The beliefs must be correct")

        # ---- 2. the definition and the board
        m = g1_bos(cell=(1.9, 1.1), size=36)
        alex, chris = g1_pair("user", "Alex", "user", "Chris", 1.4)
        defn = g1_lines([r"u_i(s_i^*,s_{-i}^*)\ \ge",
                         r"u_i(s_i,s_{-i}^*)",
                         r"\forall\, s_i\in S_i,\ \ \forall\, i\in I"], size=40, buff=0.4)
        d01 = VGroup(defn[0], defn[1])
        board = VGroup(VGroup(alex, chris).arrange(DOWN, buff=0.8), m).arrange(RIGHT, buff=0.4)
        second = st.place("full", VGroup(board, defn).arrange(RIGHT, buff=0.7))
        cell = lambda r, c: m.cells[(r, c)].get_center()
        dev = [Arrow(cell(0, 0), cell(1, 0), buff=0.3, color=ROW, stroke_width=6),
               Arrow(cell(0, 0), cell(0, 1), buff=0.3, color=COL, stroke_width=6)]
        chk = [Arrow(cell(0, 0), cell(1, 0), buff=0.3, color=BROKEN, stroke_width=6),
               Arrow(cell(0, 0), cell(0, 1), buff=0.3, color=BROKEN, stroke_width=6)]
        mks = [m.mark(0, 0, 0), m.mark(1, 1, 0), m.mark(0, 0, 1), m.mark(1, 1, 1)]
        rings = [m.ring(0, 0), m.ring(1, 1)]

        b.step(second + [FadeOut(x) for x in (nash, ok, b1, b2, a1, c1)] + [FadeIn(m), Create(alex.pic), Create(chris.pic),
                                                                    FadeIn(alex.cap), FadeIn(chris.cap)],
               t=1.0, cue="Here is the definition")
        b.step([Write(d01)], t=1.3, cue="A Nash equilibrium is a profile")
        b.step([Write(defn[2])], t=1.0, cue="and every strategy s i in S i")
        b.step([Indicate(m.pay[(0, 0)][0], color=ROW), Indicate(m.pay[(0, 0)][1], color=COL)], t=0.8,
               cue="is at least")
        b.step([Indicate(defn, color=FOCUS, scale_factor=1.04)], t=0.8, cue="Read it slowly")
        b.step([FadeToColor(alex, ROW), FadeToColor(chris, COL), Indicate(d01, color=FOCUS)], t=0.9,
               cue="best response to the others' equilibrium")
        b.step([Indicate(m, color=FOCUS, scale_factor=1.03)], t=0.8, cue="Nobody gains")
        b.step([GrowArrow(dev[0])], t=0.7, cue="moves one player at a time")
        b.step([GrowArrow(dev[1])], t=0.7, cue="holds everyone else fixed")
        b.step([FadeOut(dev[0]), FadeOut(dev[1])] + [Create(k) for k in mks], t=1.2,
               cue="a cell with both boxes in it")
        b.step([Create(rings[0])], t=0.7, cue="Opera, opera has both")
        b.step([Create(rings[1])], t=0.7, cue="So does football, football")
        b.step([Indicate(VGroup(*rings), color=KEEP)], t=0.8, cue="two Nash equilibria")
        b.step([GrowArrow(chk[0])], t=0.7, cue="Alex alone switches to football")
        b.step([Indicate(m.pay[(1, 0)][0], color=BROKEN), Indicate(m.pay[(0, 0)][0], color=ROW)], t=0.8,
               cue="zero instead of two")
        b.step([GrowArrow(chk[1])], t=0.7, cue="Suppose Chris alone switches")
        b.step([Indicate(m.pay[(0, 1)][1], color=BROKEN), Indicate(m.pay[(0, 0)][1], color=COL)], t=0.8,
               cue="zero instead of one")
        b.step([Indicate(rings[0], color=KEEP, scale_factor=1.1)], t=0.8, cue="Neither gains")

        # ---- 3. the tempting cell is not Nash; the underline method
        m3 = g1_bos()
        a3, c3 = g1_pair("user", "Alex", "user", "Chris", 2.0)
        third = st.place("full", VGroup(a3, m3, c3).arrange(RIGHT, buff=0.5))
        c31 = lambda r, c: m3.cells[(r, c)].get_center()
        swap = [Arrow(c31(0, 1), c31(1, 1), buff=0.3, color=ROW, stroke_width=6),
                Arrow(c31(0, 1), c31(0, 0), buff=0.3, color=COL, stroke_width=6)]
        rb = m3.ring(0, 1, BROKEN)
        mk3 = [m3.mark(0, 0, 0), m3.mark(1, 1, 0), m3.mark(0, 0, 1), m3.mark(1, 1, 1)]
        r3 = [m3.ring(0, 0), m3.ring(1, 1)]

        b.step(third + [FadeOut(x) for x in (*mks, *rings, *chk)] + [FadeIn(m3), Create(a3.pic), Create(c3.pic),
                                                                      FadeIn(a3.cap), FadeIn(c3.cap)], t=1.0,
               cue="the cell where our tempting answer landed")
        b.step([FadeToColor(a3, ROW), FadeToColor(c3, COL), Create(rb)], t=0.9, cue="opera for Alex and football for Chris")
        b.step([Indicate(rb, color=FOCUS)], t=0.7, cue="It is rationalizable")
        b.step([GrowArrow(swap[0])], t=0.8, cue="Alex would rather switch to football")
        b.step([GrowArrow(swap[1])], t=0.8, cue="Chris would rather switch to the opera")
        b.step([Indicate(VGroup(a3, c3), color=BROKEN)], t=0.8, cue="a belief that is false")
        b.step([FadeOut(swap[0]), FadeOut(swap[1]), FadeOut(rb)], t=0.7, cue="a practical recipe")
        b.step([Create(mk3[0]), Create(mk3[1])], t=1.0, cue="In each column, mark the row player's best payoff")
        b.step([Create(mk3[2]), Create(mk3[3])], t=1.0, cue="In each row, mark the column player's best payoff")
        b.step([Create(r3[0]), Create(r3[1])], t=1.0, cue="two marks are the pure Nash equilibria")

        # ---- 4. knowledge versus stability, and where correct beliefs come from
        outer = Ellipse(width=6.4, height=3.9, color=MUTED, stroke_width=5)
        mid = Ellipse(width=4.6, height=2.6, color=FOCUS, stroke_width=5).align_to(outer, DOWN).shift(UP * 0.1)
        inner = Ellipse(width=2.2, height=1.3, color=KEEP, stroke_width=5).align_to(outer, DOWN).shift(UP * 0.2)
        names = [text("iterated elimination", 26, MUTED).move_to(outer.get_top() + DOWN * 0.6),
                 text("rationalizable", 26, FOCUS).move_to(mid.get_top() + DOWN * 0.55),
                 text("Nash", 28, KEEP).move_to(inner)]
        nest = VGroup(outer, mid, inner, *names)
        know = VGroup(icon("brain", 1.1, FOCUS), text("knowledge:\ncommon knowledge\nof rationality", LABEL, FOCUS,
                                                      line_spacing=0.8)).arrange(RIGHT, buff=0.3)
        stab = VGroup(icon("lock", 1.1, KEEP), text("stability:\nbeliefs and actions\nagree", LABEL, KEEP,
                                                    line_spacing=0.8)).arrange(RIGHT, buff=0.3)
        srcs = VGroup(*[actor(art, words, 1.2, MUTED, 22) for art, words in (
            ("history", "experience of\nplaying before"), ("message-circle", "talking\nbeforehand"),
            ("users-group", "a convention\neveryone has learned"))]).arrange(RIGHT, buff=0.9)
        where = text("where do correct beliefs come from?", BODY, GREY_A)
        top4 = VGroup(nest, VGroup(know, stab).arrange(DOWN, buff=0.6, aligned_edge=LEFT)).arrange(RIGHT, buff=1.2)
        fourth = st.place("full", VGroup(top4, where, srcs).arrange(DOWN, buff=0.4))

        b.step(fourth + [FadeOut(x) for x in (*mk3, *r3)] + [Create(nest, lag_ratio=0.1)], t=1.2,
               cue="So iterated elimination and rationalizability")
        b.step([Create(know[0]), FadeIn(know[1]), Indicate(VGroup(outer, mid), color=FOCUS)], t=1.0,
               cue="are about knowledge")
        b.step([Create(stab[0]), FadeIn(stab[1]), Indicate(inner, color=KEEP)], t=1.0,
               cue="Nash equilibrium is about stability")
        b.step([Indicate(stab[1], color=KEEP)], t=0.8, cue="beliefs and actions agree")
        b.step([FadeIn(where)], t=0.8, cue="Where would correct beliefs come from")
        b.step([Create(srcs[0].pic), FadeIn(srcs[0].cap)], t=0.8, cue="From experience of playing before")
        b.step([Create(srcs[1].pic), FadeIn(srcs[1].cap)], t=0.8, cue="from talking beforehand")
        b.step([Create(srcs[2].pic), FadeIn(srcs[2].cap)], t=0.8, cue="a convention everyone has learned")
        b.step([Indicate(srcs, color=FOCUS)], t=0.8, cue="The definition does not say which")
        b.step([Indicate(inner, color=KEEP)], t=0.8, cue="once beliefs are right")

        # ---- 5. three readings of stability
        a5, c5 = g1_pair("user", "Alex", "user", "Chris", 1.4)
        read1 = VGroup(icon("bulb", 1.9, FOCUS), text("self-fulfilling\nexpectations", LABEL, FOCUS, line_spacing=0.8),
                       text("everyone expects it,\neveryone plays it", 22, GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.2)
        read2 = VGroup(icon("heart-handshake", 1.9, WHITE), text("self-enforcing\nagreement", LABEL, WHITE, line_spacing=0.8),
                       text("agreed on it,\nnobody wants to break it", 22, GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.2)
        read3 = VGroup(icon("users-group", 1.9, GREY_A), text("social\nconvention", LABEL, GREY_A, line_spacing=0.8),
                       text("everyone follows it\nbecause everyone else does", 22, GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.2)
        three = VGroup(read1, read2, read3).arrange(RIGHT, buff=1.1, aligned_edge=UP)
        road = VGroup(icon("route", 1.1, MUTED), icon("question-mark", 0.8, BROKEN)).arrange(RIGHT, buff=0.2)
        rest = VGroup(icon("map-pin", 1.1, KEEP), text("where play can rest", LABEL, KEEP)).arrange(RIGHT, buff=0.2)
        foot = VGroup(rest, text("not", LABEL, GREY_A), VGroup(road, text("the road that leads there", LABEL, MUTED))
                      .arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=0.5)
        fifth = st.place("full", VGroup(three, foot).arrange(DOWN, buff=0.7))

        b.step(fifth + [Create(read1[0]), Create(read2[0]), Create(read3[0])], t=1.0,
               cue="three ways to read that stability")
        b.step([FadeIn(read1[1:])], t=0.8, cue="Self-fulfilling expectations")
        b.step([FadeIn(read2[1:])], t=0.8, cue="A self-enforcing agreement")
        b.step([FadeIn(read3[1:])], t=0.8, cue="And a social convention")
        b.step([Indicate(three, color=FOCUS, scale_factor=1.03)], t=0.8, cue="None of these says how")
        b.step([FadeIn(rest, shift=UP * 0.2), FadeIn(foot[1])], t=0.9, cue="where play can rest")
        b.step([FadeIn(foot[2])], t=0.9, cue="the road that leads there")
        b.run()


class BeatNashIESDS(Scene):
    """Nash equilibrium survives iterated elimination: the proof on nested sets and two bars, ties,
    the converse, the dilemma, the chain of inclusions. Five pictures, 141.7 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNashIESDS")

        # ---- 1. proposition one, proved on the nested sets of survivors
        rects = VGroup(*[RoundedRectangle(width=w, height=w * 0.8, corner_radius=0.25, color=MUTED, stroke_width=4)
                         for w in (3.2, 2.4, 1.6)])
        for r in rects[1:]:
            r.align_to(rects[0], DOWN)
        tags = VGroup(*[eq(t, 30, MUTED).move_to(r.get_corner(UL) + RIGHT * 0.22 + DOWN * 0.34, aligned_edge=LEFT)
                        for t, r in zip((r"S^0", r"S^{k-1}", r"S^{k}"), rects)])
        star = Dot(color=KEEP, radius=0.14).move_to([rects[2].get_x(), (rects[2].get_top()[1] + rects[1].get_top()[1]) / 2, 0])
        star_tag = eq(r"s^*", 32, KEEP).next_to(star, RIGHT, buff=0.1)
        sets1 = VGroup(rects, tags, star, star_tag)
        duel = bars([3, 1.5], ["s_i'", "s_i*"], [FOCUS, BROKEN], height=2.2, width=0.8, gap=0.5,
                    shown=["greater", "smaller"], size=LABEL)
        proof = g1_lines([r"\begin{array}{l}\text{first eliminated in round } k:\\ s_i^*\notin S_i^{k}\end{array}",
                          r"\begin{array}{l}u_i(s_i',s_{-i})>u_i(s_i^*,s_{-i})\\ \forall\, s_{-i}\in S_{-i}^{k-1}\end{array}",
                          r"s_{-i}^*\in S_{-i}^{k-1}",
                          r"u_i(s_i',s_{-i}^*)>u_i(s_i^*,s_{-i}^*)",
                          r"s_i^*\notin BR_i(s_{-i}^*)"], size=36, buff=0.3)
        proof[4].set_color(BROKEN)
        first = st.place("full", VGroup(VGroup(sets1, duel).arrange(RIGHT, buff=0.6), proof).arrange(RIGHT, buff=0.6))

        b.step(first + [Create(rects, lag_ratio=0.2), FadeIn(tags), Create(duel.base)], t=1.2)
        b.step([Indicate(rects, color=FOCUS, scale_factor=1.03)], t=0.8, cue="Two propositions")
        b.step([Indicate(proof, color=FOCUS, scale_factor=1.03)], t=0.8, cue="line by line")
        b.step([FadeIn(star, scale=2), FadeIn(star_tag)], t=0.8, cue="is a Nash equilibrium")
        b.step([Indicate(rects, color=FOCUS, scale_factor=1.04)], t=0.8, cue="survives iterated elimination")
        b.step([FadeToColor(star, BROKEN), FadeToColor(star_tag, BROKEN), Flash(star, color=BROKEN)], t=0.8,
               cue="Proof by contradiction")
        b.step([Indicate(rects[2], color=BROKEN, scale_factor=1.08)], t=0.8, cue="Suppose not")
        b.step([Indicate(star_tag, color=BROKEN, scale_factor=1.6)], t=0.8, cue="some part of s star")
        b.step([Write(proof[0]), Indicate(star, color=BROKEN, scale_factor=2)], t=1.2, cue="we take the first round k")
        b.step([Flash(star, color=BROKEN), Indicate(star_tag, color=BROKEN)], t=0.8, cue="say to the strategy")
        b.step([Indicate(rects[2], color=FOCUS, scale_factor=1.08)], t=0.8, cue="Being eliminated in round k means")
        b.step([FadeToColor(rects[1], FOCUS)], t=0.7, cue="strictly dominated by some s i prime")
        b.step([Write(proof[1])], t=1.2, cue="against every profile of the others")
        b.step([Indicate(rects[1], color=FOCUS)], t=0.8, cue="still alive at round k minus one")
        b.step([FadeToColor(star, KEEP), FadeToColor(star_tag, KEEP)], t=0.6, cue="Now the key step")
        b.step([Write(proof[2])], t=1.0, cue="Nothing in s star was eliminated before round k")
        b.step([Flash(star, color=KEEP)], t=0.7, cue="is still alive")
        b.step([Write(proof[3])], t=1.0, cue="Apply the domination")
        b.step([GrowFromEdge(duel.bar[0], DOWN), FadeIn(duel.value[0]), FadeIn(duel.label[0])], t=0.8,
               cue="strictly greater than")
        b.step([GrowFromEdge(duel.bar[1], DOWN), FadeIn(duel.value[1]), FadeIn(duel.label[1])], t=0.8,
               cue="u i of s i star and s minus i star. But")
        b.step([Write(proof[4])], t=1.0, cue="is not a best response")
        b.step([Indicate(proof[4], color=BROKEN)], t=0.8, cue="That contradicts")
        b.step([FadeToColor(rects[1], MUTED), Flash(star, color=KEEP)], t=0.8, cue="no part of s star is ever eliminated")

        # ---- 2. why strictness: a tie proves nothing
        strict = bars([3, 1.5], ["s_i'", "s_i*"], [FOCUS, BROKEN], height=2.4, width=1.0, gap=0.6,
                      shown=["greater", "smaller"], size=LABEL)
        tie = bars([2, 2], ["s_i'", "s_i*"], [MUTED, MUTED], height=2.4, width=1.0, gap=0.6,
                   shown=["equal", "equal"], size=LABEL)
        strict_cap = text("strict: the deviation pays", BODY, FOCUS)
        tie_cap = text("a tie: nothing follows", BODY, GREY_A)
        second = st.place("full", VGroup(VGroup(strict, strict_cap).arrange(DOWN, buff=0.4),
                                         VGroup(tie, tie_cap).arrange(DOWN, buff=0.4)).arrange(RIGHT, buff=2.0))

        b.step(second + [Create(strict.base), Create(tie.base), FadeIn(strict_cap), FadeIn(tie_cap)], t=1.0,
               cue="Why does the proof need strict domination")
        b.step([GrowFromEdge(strict.bar[0], DOWN), GrowFromEdge(strict.bar[1], DOWN), FadeIn(strict.label[0]),
                FadeIn(strict.label[1]), FadeIn(strict.value[0]), FadeIn(strict.value[1])], t=1.0,
               cue="a strict inequality against every surviving profile")
        b.step([Indicate(strict.bar[0], color=FOCUS)], t=0.7, cue="strictly profitable")
        b.step([GrowFromEdge(tie.bar[0], DOWN), GrowFromEdge(tie.bar[1], DOWN), FadeIn(tie.label[0]),
                FadeIn(tie.label[1]), FadeIn(tie.value[0]), FadeIn(tie.value[1])], t=1.0, cue="A tie would prove nothing")

        # ---- 3. proposition two: a unique survivor is Nash
        sizes = (3.4, 2.5, 1.7, 0.9)
        chain = VGroup(*[RoundedRectangle(width=w, height=w * 0.8, corner_radius=0.2, color=MUTED, stroke_width=4)
                         for w in sizes]).arrange(RIGHT, buff=0.9)
        links = VGroup(*[Arrow(chain[k].get_right(), chain[k + 1].get_left(), buff=0.1, color=MUTED, stroke_width=5)
                         for k in range(3)])
        last = Dot(color=KEEP, radius=0.14).move_to(chain[3])
        last_tag = eq(r"s^*", 32, KEEP).next_to(chain[3], DOWN, buff=0.15)
        verdict = eq(r"\{s^*\}=\text{survivors}\ \Rightarrow\ s^*\ \text{is a NE, and the only one}", 40)
        third = st.place("full", VGroup(VGroup(chain, links, last, last_tag), verdict).arrange(DOWN, buff=0.8))
        ring3 = SurroundingRectangle(chain[3], color=KEEP, buff=0.1, corner_radius=0.2)

        b.step(third + [FadeOut(x) for x in (strict_cap, tie_cap)] + [Create(chain, lag_ratio=0.15)], t=1.2,
               cue="Proposition two goes the other way")
        b.step([Create(links, lag_ratio=0.3)], t=1.0, cue="In a finite game")
        b.step([FadeIn(last, scale=2), FadeIn(last_tag)], t=0.8, cue="a single profile survives")
        b.step([Write(verdict)], t=1.2, cue="that profile is a Nash equilibrium")
        b.step([Create(ring3)], t=0.8, cue="the only one")
        b.step([Indicate(links, color=FOCUS)], t=0.8, cue="follows the chain of strategies")
        b.step([Indicate(chain[3], color=KEEP)], t=0.8, cue="finiteness makes the chain end")

        # ---- 4. the dilemma as the example
        pd = g1_pd()
        s1, s2 = g1_pair("user", "suspect 1", "user", "suspect 2", 1.8)
        fourth = st.place("full", VGroup(s1, pd, s2).arrange(RIGHT, buff=0.5))
        dim = [pd.cells[(0, 0)], pd.cells[(0, 1)], pd.cells[(1, 0)]]
        rg = pd.ring(1, 1)

        b.step(fourth + [FadeOut(ring3), FadeOut(last), FadeOut(last_tag)] + [FadeIn(pd), Create(s1.pic), Create(s2.pic), FadeIn(s1.cap), FadeIn(s2.cap)], t=1.0,
               cue="The prisoner's dilemma is the example")
        b.step([FadeToColor(s1, ROW), FadeToColor(s2, COL), Indicate(pd.row_labels[0], color=BROKEN)], t=0.8,
               cue="Iterated elimination leaves only")
        b.step([FadeToColor(VGroup(*dim), GREY_D), Indicate(pd.cells[(1, 1)], color=KEEP)], t=0.9, cue="fink, fink")
        b.step([Create(rg)], t=0.8, cue="unique Nash equilibrium")
        b.step([Indicate(VGroup(s1, s2), color=FOCUS)], t=0.8, cue="The two theories agree")
        b.step([Indicate(rg, color=KEEP, scale_factor=1.1)], t=0.8, cue="whenever elimination is decisive")

        # ---- 5. the inclusions run one way
        outer = Ellipse(width=8.2, height=4.6, color=MUTED, stroke_width=5)
        mid = Ellipse(width=6.0, height=3.4, color=FOCUS, stroke_width=5).align_to(outer, DOWN).shift(UP * 0.15)
        inner = Ellipse(width=3.2, height=1.9, color=KEEP, stroke_width=5).align_to(outer, DOWN).shift(UP * 0.35)
        names = [text("survivors of iterated elimination", 24, MUTED).move_to(outer.get_top() + DOWN * 0.38),
                 text("rationalizable", 24, FOCUS).move_to(mid.get_top() + DOWN * 0.38),
                 text("Nash", 28, KEEP).move_to(inner.get_top() + DOWN * 0.38)]
        oo = Dot(color=KEEP, radius=0.12).move_to(inner.get_center() + DOWN * 0.3)
        oo_tag = text("(Opera, Opera)", 22, KEEP).next_to(oo, DOWN, buff=0.08)
        of = Dot(color=BROKEN, radius=0.12).move_to([mid.get_right()[0] - 0.9, mid.get_y() - 0.2, 0])
        of_tag = text("(Opera, Football)", 22, BROKEN).next_to(of, DOWN, buff=0.08)
        venn = VGroup(outer, mid, inner, *names, oo, oo_tag, of, of_tag)
        bert = photo("bertrand", 2.6)
        weak = text("a Nash equilibrium can use a\nweakly dominated strategy", LABEL, FOCUS, line_spacing=0.8)
        weak_cap = text("we meet one in the Bertrand model", LABEL, GREY_A)
        side = Group(bert, weak, weak_cap).arrange(DOWN, buff=0.3)
        fifth = st.place("full", Group(venn, side).arrange(RIGHT, buff=0.8))

        b.step(fifth + [FadeOut(x) for x in (rg, *dim)] + [Create(inner), FadeIn(names[2]), FadeIn(oo), FadeIn(oo_tag)],
               t=1.0, cue="Nash equilibria sit inside")
        b.step([Create(mid), FadeIn(names[1])], t=0.9, cue="the rationalizable profiles")
        b.step([Create(outer), FadeIn(names[0])], t=0.9, cue="survivors of iterated elimination")
        b.step([Indicate(venn, color=FOCUS, scale_factor=1.02)], t=0.8, cue="run one way only")
        b.step([FadeIn(of, scale=2), FadeIn(of_tag)], t=0.9, cue="a rationalizable profile that is not Nash")
        b.step([Indicate(names[0], color=FOCUS)], t=0.8, cue="One caution")
        b.step([FadeIn(weak, shift=UP * 0.2)], t=0.9, cue="A Nash equilibrium can use a weakly")
        b.step([FadeIn(bert), FadeIn(weak_cap)], t=1.0, cue="We will meet one in the Bertrand model")
        b.step([Indicate(weak, color=FOCUS)], t=0.8, cue="less plausible")
        b.run()


class BeatTwoGames(Scene):
    """Which side of the road, two peaks between people, focal points, and the dilemma again.
    Four pictures, 131.4 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoGames")

        # ---- 1. which side of the road
        road = g1_board(["Left", "Right"], ["Left", "Right"], [[(1, 1), (0, 0)], [(0, 0), (1, 1)]],
                        "Driver 1", "Driver 2")
        d1, d2 = g1_pair("car", "driver 1", "car", "driver 2", 1.9)
        hint = text("iterated elimination removes nothing", LABEL, GREY_A)
        first = st.place("full", VGroup(VGroup(d1, road, d2).arrange(RIGHT, buff=0.5), hint).arrange(DOWN, buff=0.35))
        mk = [road.mark(0, 0, 0), road.mark(1, 1, 0), road.mark(0, 0, 1), road.mark(1, 1, 1)]
        rings = [road.ring(0, 0), road.ring(1, 1)]
        same = VGroup(road.pay[(0, 0)][0], road.pay[(0, 0)][1], road.pay[(1, 1)][0], road.pay[(1, 1)][1])

        b.step(first + [FadeIn(road), Create(d1.pic), Create(d2.pic), FadeIn(d1.cap), FadeIn(d2.cap)], t=1.2)
        b.step([FadeToColor(d1, ROW), FadeToColor(d2, COL)], t=0.7, cue="which side of the road")
        b.step([Indicate(VGroup(*road.row_labels, *road.col_labels), color=FOCUS)], t=0.8,
               cue="Each driver chooses left or right")
        b.step([Indicate(VGroup(road.cells[(0, 0)], road.cells[(1, 1)]), color=FOCUS, scale_factor=1.04)], t=0.9,
               cue="Both left, or both right")
        b.step([Indicate(same, color=FOCUS)], t=0.7, cue="a payoff of one")
        b.step([Indicate(VGroup(road.cells[(0, 1)], road.cells[(1, 0)]), color=BROKEN, scale_factor=1.04)], t=0.8,
               cue="A mismatch gives zero")
        b.step([FadeIn(hint)], t=0.7, cue="Iterated elimination removes nothing here")
        b.step([Create(k) for k in mk], t=1.2, cue="mark the best responses")
        b.step([Indicate(VGroup(road.cells[(0, 0)], road.cells[(1, 1)]), color=KEEP, scale_factor=1.04)], t=0.8,
               cue="two cells get both boxes")
        b.step([Create(rings[0])], t=0.7, cue="Left, left")
        b.step([Create(rings[1])], t=0.7, cue="and right, right")
        b.step([Indicate(VGroup(*rings), color=KEEP)], t=0.8, cue="two conventions")
        b.step([Indicate(VGroup(d1, d2), color=FOCUS)], t=0.8, cue="which country drives")
        b.step([Indicate(road, color=FOCUS, scale_factor=1.03)], t=0.9, cue="holds itself up")
        b.step([Indicate(d1, color=ROW), Indicate(d2, color=COL)], t=0.9, cue="the only driver on the other side")
        b.step([Indicate(same, color=FOCUS)], t=0.8, cue="exactly the same payoffs")
        b.step([Indicate(road, color=GREY_A, scale_factor=1.03)], t=0.8, cue="Nothing in the game itself")

        # ---- 2. two peaks between people
        cube = model("two-peaks", width=4.6, period=16)
        one = text("Lecture 1: two peaks\ninside one firm", LABEL, KEEP, line_spacing=0.8).next_to(cube, UP, buff=0.12)
        left_c = actor("car", "drives on the left", 1.7, MUTED)
        right_c = actor("car", "drives on the right", 1.7, MUTED)
        both = VGroup(left_c, right_c).arrange(RIGHT, buff=1.0)
        shift = flow(left_c, right_c, "no single driver can move a country", BROKEN, arc=0.5)
        shift.cap.next_to(both, DOWN, buff=0.3)      # below the cars, clear of the header
        crowd = icon("users-group", 1.4, FOCUS)
        all_ = VGroup(crowd, text("everyone at once", LABEL, FOCUS)).arrange(DOWN, buff=0.1)
        between = VGroup(text("Now: two peaks between people", LABEL, KEEP), VGroup(both, shift), all_) \
            .arrange(DOWN, buff=0.4)
        second = st.place("full", Group(Group(cube, one), between).arrange(RIGHT, buff=1.0))

        b.step(second + [FadeOut(x) for x in (*mk, *rings, hint)] + [FadeIn(cube), FadeIn(one)], t=1.2,
               cue="This is last class's lesson")
        b.step([Flash(cube.get_top() + DOWN * 0.3, color=KEEP)], t=0.8, cue="two peaks inside one firm")
        b.step([Create(left_c.pic), Create(right_c.pic), FadeIn(left_c.cap), FadeIn(right_c.cap),
                FadeIn(between[0])], t=1.0, cue="Here the two peaks are between people")
        b.step([GrowArrow(shift.arrow), FadeIn(shift.cap)], t=0.9, cue="no single driver can move a country")
        b.step([Create(crowd), FadeIn(all_[1])], t=0.9, cue="takes everyone at once")

        # ---- 3. equilibrium selection: focal points
        good = VGroup(icon("trophy", 1.6, FOCUS), text("a good equilibrium", LABEL, FOCUS)).arrange(DOWN, buff=0.15)
        bad = VGroup(icon("trending-down", 1.6, GREY_A), text("a bad equilibrium", LABEL, GREY_A)).arrange(DOWN, buff=0.15)
        test = icon("check", 0.8, KEEP)
        cards = VGroup(good, bad).arrange(RIGHT, buff=2.2)
        ticks = VGroup(badge(good[0], "check", KEEP, 0.7), badge(bad[0], "check", KEEP, 0.7))
        same_test = text("the same test", LABEL, KEEP).move_to(cards.get_center() + DOWN * 0.1)
        ask = text("?", NUMBER, FOCUS)
        foc = VGroup(*[actor(art, words, 1.2, MUTED, 22) for art, words in (
            ("history", "history"), ("gavel", "a law"), ("map-pin", "a salient landmark"), ("repeat", "a habit"))]) \
            .arrange(RIGHT, buff=0.8)
        tgt = VGroup(icon("target", 1.4, FOCUS), text("focal points", LABEL, FOCUS)).arrange(DOWN, buff=0.1)
        third = st.place("full", VGroup(VGroup(cards, ticks, same_test), VGroup(foc, tgt).arrange(RIGHT, buff=1.0),
                                        ask).arrange(DOWN, buff=0.5))
        ask.next_to(cards, RIGHT, buff=0.6)

        b.step(third + [FadeOut(x) for x in (between, cube, one, shift)] + [Create(good[0]), Create(bad[0]), FadeIn(good[1]), FadeIn(bad[1])],
               t=1.2, cue="A common confusion")
        b.step([Indicate(good, color=FOCUS)], t=0.8, cue="the best equilibrium for everyone")
        b.step([Indicate(bad, color=GREY_A)], t=0.7, cue="Nothing in the definition says so")
        b.step([Create(ticks, lag_ratio=0.4)], t=0.8, cue="both would pass")
        b.step([FadeIn(same_test)], t=0.7, cue="the same test")
        b.step([FadeIn(ask, scale=1.4)], t=0.8, cue="how do people pick one")
        b.step([Create(foc[0].pic), FadeIn(foc[0].cap)], t=0.7, cue="History")
        b.step([Create(foc[1].pic), FadeIn(foc[1].cap)], t=0.7, cue="a law")
        b.step([Create(foc[2].pic), FadeIn(foc[2].cap)], t=0.7, cue="a salient landmark")
        b.step([Create(foc[3].pic), FadeIn(foc[3].cap)], t=0.7, cue="a habit everyone knows")
        b.step([Create(tgt[0]), FadeIn(tgt[1])], t=0.8, cue="focal points")
        b.step([Indicate(cards, color=FOCUS)], t=0.8, cue="which profiles can be focal")
        b.step([Flash(tgt[0], color=FOCUS)], t=0.8, cue="which one will be")

        # ---- 4. the dilemma again: Nash is not efficiency
        pd = g1_pd()
        s1, s2 = g1_pair("user", "suspect 1", "user", "suspect 2", 1.8)
        tests = VGroup(VGroup(icon("users", 0.9, FOCUS), text("Pareto: better off together?", LABEL, FOCUS)).arrange(RIGHT, buff=0.2),
                       VGroup(icon("user", 0.9, KEEP), text("Nash: better off alone?", LABEL, KEEP)).arrange(RIGHT, buff=0.2)) \
            .arrange(RIGHT, buff=1.0)
        fourth = st.place("full", VGroup(VGroup(s1, pd, s2).arrange(RIGHT, buff=0.5), tests).arrange(DOWN, buff=0.4))
        mp = [pd.mark(1, 0, 0), pd.mark(1, 1, 0), pd.mark(0, 1, 1), pd.mark(1, 1, 1)]
        ring_n, ring_p = pd.ring(1, 1), pd.ring(0, 0, FOCUS)
        c = lambda r, k: pd.cells[(r, k)].get_center()
        alone = Arrow(c(0, 0), c(1, 0), buff=0.3, color=BROKEN, stroke_width=6)

        b.step(fourth + [FadeOut(x) for x in (good, bad, ticks, same_test, ask, foc, tgt)] + [FadeIn(pd), Create(s1.pic), Create(s2.pic),
                                                                                              FadeIn(s1.cap), FadeIn(s2.cap)],
               t=1.2, cue="Second, the prisoner's dilemma again")
        b.step([FadeToColor(s1, ROW), FadeToColor(s2, COL), Create(mp[0]), Create(mp[1])], t=1.0,
               cue="For player one, fink in both columns")
        b.step([Create(mp[2]), Create(mp[3])], t=1.0, cue="For player two, fink in both rows")
        b.step([Create(ring_n)], t=0.8, cue="Only one cell has both boxes")
        b.step([Indicate(ring_n, color=KEEP)], t=0.8, cue="unique Nash equilibrium")
        b.step([Create(ring_p)], t=0.8, cue="mum, mum still sits there")
        b.step([Indicate(pd.cells[(0, 0)], color=FOCUS)], t=0.8, cue="need not be efficient")
        b.step([GrowArrow(alone), Indicate(s1, color=ROW)], t=0.9, cue="each suspect, alone, gains by finking")
        b.step([FadeIn(tests[0], shift=UP * 0.2), FadeOut(alone)], t=0.8, cue="Stability and efficiency are different questions")
        b.step([Indicate(VGroup(ring_n, ring_p), color=FOCUS)], t=0.8, cue="in the gap between them")
        b.step([Indicate(tests[0], color=FOCUS)], t=0.8, cue="Pareto asks")
        b.step([FadeIn(tests[1], shift=UP * 0.2)], t=0.8, cue="Nash asks")
        b.run()


class BeatSynergies(Scene):
    """Two division managers: the payoff, the best response on a curve, the crossing of two
    lines, the numbers, and the externality. Five pictures, 131.0 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatSynergies")

        # ---- 1. the two managers and the payoff
        m1, m2 = g1_pair("user-search", "manager 1", "user-search", "manager 2", 2.4)
        pair = VGroup(m1, m2).arrange(RIGHT, buff=5.0)
        tie = icon("heart-handshake", 1.6, MUTED).move_to(pair.get_center() + UP * 0.2)
        e1 = flow(m1, tie, "effort e1", ROW)
        e2 = flow(m2, tie, "effort e2", COL)
        cost = VGroup(icon("coins", 0.9, BROKEN), text("costly", LABEL, BROKEN)).arrange(RIGHT, buff=0.15)
        cost2 = cost.copy()
        cost.next_to(m1, DOWN, buff=0.3)
        cost2.next_to(m2, DOWN, buff=0.3)
        ref = text("Tadelis, exercise 5.10, p. 97", LABEL, GREY_A)
        pay = eq(r"v_i(e_i,e_j)=(a+e_j)\,e_i-e_i^2", 48)
        first = st.place("full", VGroup(ref, VGroup(pair, tie, e1, e2, cost, cost2), pay).arrange(DOWN, buff=0.5))

        b.step(first + [Create(m1.pic), Create(m2.pic), FadeIn(m1.cap), FadeIn(m2.cap)], t=1.2)
        b.step([FadeIn(ref)], t=0.7, cue="It is Tadelis exercise")
        b.step([FadeToColor(m1, ROW), FadeToColor(m2, COL)], t=0.7, cue="Two division managers")
        b.step([Create(tie), GrowArrow(e1.arrow), GrowArrow(e2.arrow), FadeIn(e1.cap), FadeIn(e2.cap)], t=1.2,
               cue="invest effort")
        b.step([FadeIn(cost), FadeIn(cost2)], t=0.8, cue="Investing is costly to each of them")
        b.step([Indicate(tie, color=FOCUS)], t=0.8, cue="gains more from his own effort")
        b.step([Indicate(e2.arrow, color=COL), Indicate(e1.arrow, color=ROW)], t=0.9, cue="when the other invests more")
        b.step([Write(pay)], t=1.4, cue="Manager i's payoff is")

        # ---- 2. the best response, on the payoff curve
        ax, plot = axes_panel([0, 4.4, 1], [0, 5, 1], "effort e_i", "payoff v_i", width=5.6, height=4.2)
        curve = ax.plot(lambda x: 4 * x - x * x, x_range=[0, 4], color=ROW, stroke_width=6)
        peak = Dot(ax.c2p(2, 4), color=KEEP, radius=0.13)
        flat = DashedLine(ax.c2p(1, 4), ax.c2p(3, 4), color=FOCUS)
        drop = DashedLine(ax.c2p(2, 4), ax.c2p(2, 0), color=KEEP)
        hold = text("the other manager's effort held fixed", LABEL, COL).next_to(plot, UP, buff=0.2)
        steps_ = g1_lines([r"\partial v_i/\partial e_i=a+e_j-2e_i=0", r"\partial^2 v_i/\partial e_i^2=-2<0",
                           r"e_i=\dfrac{a+e_j}{2}"], size=40, buff=0.6)
        second = st.place("full", VGroup(VGroup(plot, curve, peak, flat, drop, hold), steps_).arrange(RIGHT, buff=0.9))

        b.step(second + [FadeOut(x) for x in (ref, pay)] + [Create(ax), FadeIn(plot[1:])], t=1.0,
               cue="Find manager i's best response")
        b.step([Create(curve), FadeIn(hold)], t=1.2, cue="Hold e j fixed and differentiate")
        b.step([Write(steps_[0]), Create(flat)], t=1.2, cue="The first order condition")
        b.step([Write(steps_[1]), Indicate(curve, color=FOCUS)], t=1.2, cue="The second derivative is minus two")
        b.step([FadeIn(peak, scale=2), Create(drop)], t=0.9, cue="so this is a maximum")
        b.step([Write(steps_[2])], t=1.2, cue="The best response is")

        # ---- 3. the two best-response lines and the crossing
        ax3, plot3 = axes_panel([0, 5, 1], [0, 5, 1], "manager 1's effort", "manager 2's effort", width=5.4, height=4.6)
        br1 = Line(ax3.c2p(1, 0), ax3.c2p(3.5, 5), color=ROW, stroke_width=6)
        br2 = Line(ax3.c2p(0, 1), ax3.c2p(5, 3.5), color=COL, stroke_width=6)
        c1 = text("manager 1's\nbest response", LABEL, ROW, line_spacing=0.8).next_to(ax3.c2p(3.4, 4.5), RIGHT, buff=0.15)
        c2 = text("manager 2's\nbest response", LABEL, COL, line_spacing=0.8).next_to(ax3.c2p(4.3, 3.15), DOWN, buff=0.25)
        cross = Dot(ax3.c2p(2, 2), color=KEEP, radius=0.14)
        up = Arrow(ax3.c2p(1.6, 1.3), ax3.c2p(2.3, 2.9), buff=0, color=FOCUS, stroke_width=5)
        sym = g1_lines([r"e=\dfrac{a+e}{2}", r"e^*=a"], size=48, buff=0.5)
        third = st.place("full", VGroup(VGroup(plot3, br1, br2, c1, c2, cross, up), sym).arrange(RIGHT, buff=1.0))

        b.step(third + [FadeOut(x) for x in (plot, curve, peak, flat, drop, hold, steps_[0], steps_[1], steps_[2])]
               + [Create(ax3), FadeIn(plot3[1:])], t=1.0, cue="Notice the slope")
        b.step([Create(br1), FadeIn(c1)], t=1.0, cue="It is positive")
        b.step([GrowArrow(up)], t=0.8, cue="The more the other manager invests")
        b.step([Create(br2), FadeIn(c2)], t=1.0, cue="The efforts are complements")
        b.step([Indicate(VGroup(c1, c2), color=FOCUS)], t=0.8, cue="each manager chooses only his own")
        b.step([FadeIn(cross, scale=2.5), Flash(cross, color=KEEP)], t=0.8, cue="is the crossing of the two best responses")
        b.step([Indicate(cross, color=KEEP, scale_factor=2)], t=0.8, cue="By symmetry")
        b.step([Write(sym[0])], t=1.0, cue="Then e equals")
        b.step([Write(sym[1])], t=0.9, cue="So e equals a")
        b.step([Indicate(VGroup(br1, br2), color=FOCUS)], t=0.8, cue="each line has slope one half")
        b.step([Flash(cross, color=KEEP)], t=0.8, cue="The equilibrium is unique")

        # ---- 4. the numbers, a equal to two
        ax4, plot4 = axes_panel([0, 5, 1], [0, 5, 1], "manager 1's effort", "manager 2's effort", width=4.6, height=4.0)
        l1 = Line(ax4.c2p(1, 0), ax4.c2p(3.5, 5), color=ROW, stroke_width=4)
        l2 = Line(ax4.c2p(0, 1), ax4.c2p(5, 3.5), color=COL, stroke_width=4)
        pts = [Dot(ax4.c2p(2, 2), color=KEEP, radius=0.13), Dot(ax4.c2p(3, 3), color=FOCUS, radius=0.13),
               Dot(ax4.c2p(3, 2), color=BROKEN, radius=0.13)]
        mv = Arrow(ax4.c2p(2, 2), ax4.c2p(3, 2), buff=0.12, color=BROKEN, stroke_width=5)
        out = bars([4, 6, 3], ["both\nat 2", "both\nat 3", "one alone\nat 3"], [KEEP, FOCUS, BROKEN],
                   height=3.0, width=1.1, gap=0.9, size=LABEL)
        chk = eq(r"(2+2)\cdot 3-3^2=3", 40, BROKEN)
        a_eq = eq(r"a=2", 44, GREY_A)
        fourth = st.place("full", VGroup(VGroup(VGroup(plot4, l1, l2, *pts, mv), a_eq).arrange(DOWN, buff=0.2),
                                         VGroup(out, chk).arrange(DOWN, buff=0.4)).arrange(RIGHT, buff=1.0))

        b.step(fourth + [FadeOut(x) for x in (plot3, br1, br2, c1, c2, cross, up, sym)]
               + [Create(ax4), FadeIn(plot4[1:]), Create(l1), Create(l2), Create(out.base)], t=1.0,
               cue="Put a number on it")
        b.step([FadeIn(a_eq), FadeIn(pts[0], scale=2)], t=0.8, cue="Take a equal to two")
        b.step([GrowFromEdge(out.bar[0], DOWN), FadeIn(out.value[0]), FadeIn(out.label[0])], t=0.9,
               cue="Each manager invests two and earns four")
        b.step([FadeIn(pts[1], scale=2), GrowFromEdge(out.bar[1], DOWN), FadeIn(out.value[1]), FadeIn(out.label[1])],
               t=1.0, cue="If both invested three instead")
        b.step([GrowArrow(mv), FadeIn(pts[2], scale=2), GrowFromEdge(out.bar[2], DOWN), FadeIn(out.value[2]),
                FadeIn(out.label[2])], t=1.0, cue="if one manager alone moves to three")
        b.step([Write(chk)], t=1.2, cue="Check that number")
        b.step([Indicate(pts[0], color=KEEP, scale_factor=2)], t=0.8, cue="With the other at two")
        b.step([Indicate(out.bar[0], color=KEEP)], t=0.8, cue="which is four")
        b.step([Indicate(mv, color=BROKEN)], t=0.8, cue="Four times three")
        b.step([Indicate(chk, color=BROKEN)], t=0.8, cue="minus nine for the cost")
        b.step([Indicate(out.bar[2], color=BROKEN)], t=0.8, cue="leaves three")
        b.step([Indicate(out.bar[1], color=FOCUS), Indicate(pts[1], color=FOCUS)], t=0.8, cue="both would gain")
        b.step([Indicate(out.bar[2], color=BROKEN), Indicate(pts[2], color=BROKEN)], t=0.8, cue="neither gains from more effort alone")

        # ---- 5. the externality
        n1, n2 = g1_pair("user-search", "manager 1", "user-search", "manager 2", 2.4)
        pr = VGroup(n1, n2).arrange(RIGHT, buff=3.4)
        helps = flow(n1, n2, "helps the other", ROW, arc=0.5)
        wage = VGroup(icon("coins", 0.9, FOCUS), text("paid only for\nhis own outcome", LABEL, FOCUS, line_spacing=0.8)).arrange(RIGHT, buff=0.2)
        eff = bars([2, 3], ["each alone\n(equilibrium)", "agreed\ntogether"], [KEEP, FOCUS], height=2.4, width=1.2, gap=1.8,
                   size=LABEL)
        again = VGroup(icon("repeat", 1.0, GREY_A), text("repeated\nrelationships?", LABEL, GREY_A, line_spacing=0.8)).arrange(RIGHT, buff=0.2)
        lower = VGroup(eff, again).arrange(DOWN, buff=0.6)
        fifth = st.place("full", VGroup(VGroup(VGroup(pr, helps), wage).arrange(DOWN, buff=0.5), lower).arrange(RIGHT, buff=1.0))
        cross_out = badge(helps.arrow, "x", BROKEN, 0.9)

        b.step(fifth + [FadeOut(x) for x in (plot4, l1, l2, *pts, mv, out, chk, a_eq)]
               + [Create(n1.pic), Create(n2.pic), FadeIn(n1.cap), FadeIn(n2.cap), Create(eff.base)], t=1.0,
               cue="Each manager ignores the benefit")
        b.step([FadeToColor(n1, ROW), FadeToColor(n2, COL), GrowArrow(helps.arrow), FadeIn(helps.cap), Create(cross_out)],
               t=1.0, cue="his effort gives the other")
        b.step([Indicate(helps.arrow, color=FOCUS)], t=0.8, cue="Whenever my action helps you")
        b.step([FadeIn(wage[0]), FadeIn(wage[1])], t=0.9, cue="paid only for my own outcome")
        b.step([GrowFromEdge(eff.bar[0], DOWN), FadeIn(eff.value[0]), FadeIn(eff.label[0])], t=0.7,
               cue="I do less than")
        b.step([GrowFromEdge(eff.bar[1], DOWN), FadeIn(eff.value[1]), FadeIn(eff.label[1])], t=0.9,
               cue="we would agree on together")
        b.step([Create(again[0]), FadeIn(again[1])], t=0.9, cue="Later lectures ask")
        b.step([Indicate(eff.bar[1], color=FOCUS)], t=0.8, cue="the crossing need not be good")
        b.run()


# ================================================================== Act III, the Cournot set-up

def g1_demand(width, height, mc=True):
    """Axes for the Cournot market: quantity across (0 to 100), price up (0 to 100), the demand line
    P = 100 - Q and, optionally, marginal cost 10. Returns (ax, group, demand, cost)."""
    ax, plot = axes_panel([0, 100, 20], [0, 100, 20], "quantity Q", "price P", width=width, height=height)
    demand = Line(ax.c2p(0, 100), ax.c2p(100, 0), color=FOCUS, stroke_width=6)
    cost = Line(ax.c2p(0, 10), ax.c2p(100, 10), color=GREY_A, stroke_width=5)
    return ax, plot, demand, cost


class BeatCournotSetup(Scene):
    """Two firms choose quantities: the market, the three assumptions, the normal form read off
    the demand line, the two benchmarks, and the tempting guess. Five pictures, 106.6 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatCournotSetup")

        # ---- 1. two firms, one market, the demand line
        f1 = actor("building-factory-2", "firm 1", 1.9, MUTED)
        f2 = actor("building-factory-2", "firm 2", 1.9, MUTED)
        market = actor("building-store", "the market", 1.9, MUTED)
        firms = VGroup(f1, f2).arrange(DOWN, buff=0.7)
        ax, plot, demand, cost = g1_demand(5.0, 3.8)
        eq_d = eq(r"P(Q)=100-Q", 44, FOCUS).next_to(plot, UP, buff=0.15)
        tot = eq(r"Q=q_1+q_2", 40, WHITE).next_to(plot, DOWN, buff=0.2)
        cost_tag = text("marginal cost 10", LABEL, GREY_A).next_to(ax.c2p(100, 10), UP, buff=0.12).shift(LEFT * 1.0)
        left = VGroup(firms, market).arrange(RIGHT, buff=2.4)
        w1, w2 = flow(f1, market, "q1", ROW), flow(f2, market, "q2", COL)
        first = st.place("full", VGroup(VGroup(left, w1, w2), VGroup(eq_d, plot, demand, cost, cost_tag, tot))
                         .arrange(RIGHT, buff=1.0))
        goods = [stream(w, n=3, colour=c, token=icon("package", 0.4, c), period=2.5) for w, c in ((w1, ROW), (w2, COL))]

        b.step(first + [Create(VGroup(f1.pic, f2.pic, market.pic), lag_ratio=0.2), FadeIn(f1.cap), FadeIn(f2.cap),
                        FadeIn(market.cap)], t=1.3)
        b.step([FadeToColor(f1, ROW), FadeToColor(f2, COL)], t=0.7, cue="Where do two firms")
        b.step([Indicate(VGroup(f1, f2), color=FOCUS)], t=0.8, cue="that choose quantities")
        b.step([FadeToColor(market, WHITE), GrowArrow(w1.arrow), GrowArrow(w2.arrow), FadeIn(w1.cap), FadeIn(w2.cap)]
               + st.add_to("full", goods[0]) + st.add_to("full", goods[1]), t=1.0, cue="Two firms produce the same good")
        b.step([Indicate(VGroup(w1.arrow, w2.arrow), color=FOCUS)], t=0.8, cue="at the same time")
        b.step([Create(ax), FadeIn(plot[1:]), Create(demand), Write(eq_d)], t=1.2, cue="The inverse demand is")
        b.step([Write(tot)], t=0.9, cue="where Q is total output")
        b.step([Create(cost), FadeIn(cost_tag)], t=0.9, cue="marginal cost of ten")

        # ---- 2. the three assumptions
        three = VGroup(
            VGroup(VGroup(icon("package", 2.2, FOCUS), icon("package", 2.2, FOCUS)).arrange(RIGHT, buff=0.3),
                   text("the good is homogeneous:\nbuyers care only about\nthe price", BODY, FOCUS, line_spacing=0.8)).arrange(DOWN, buff=0.3),
            VGroup(icon("clock", 2.8, ROW), text("the firms move at\nthe same time", BODY, ROW, line_spacing=0.8)).arrange(DOWN, buff=0.3),
            VGroup(icon("scale", 2.8, KEEP), text("the price clears the market\nonce total output is known", BODY, KEEP,
                                                  line_spacing=0.8)).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=0.7, aligned_edge=UP)
        second = st.place("full", three)

        b.step(second + [FadeOut(x) for x in goods] + [Create(VGroup(*[t[0] for t in three]), lag_ratio=0.2)], t=1.2,
               cue="Three assumptions are hiding")
        b.step([FadeIn(three[0][1])], t=0.8, cue="The good is homogeneous")
        b.step([Indicate(three[0][0], color=FOCUS)], t=0.8, cue="buyers care only about the price")
        b.step([FadeIn(three[1][1])], t=0.8, cue="The firms move at the same time")
        b.step([FadeIn(three[2][1])], t=0.8, cue="the price is whatever clears the market")
        b.step([Indicate(three[2][0], color=KEEP)], t=0.8, cue="once total output is known")

        # ---- 3. the normal form, read off the demand line
        g1_, g2_ = (actor("building-factory-2", "firm 1", 1.5, ROW), actor("building-factory-2", "firm 2", 1.5, COL))
        ax3, plot3, dem3, cost3 = g1_demand(5.6, 4.4)
        qi, qj = 25, 20
        rect = Polygon(ax3.c2p(0, 10), ax3.c2p(qi, 10), ax3.c2p(qi, 100 - qi - qj), ax3.c2p(0, 100 - qi - qj),
                       color=ROW, fill_color=ROW, fill_opacity=0.35, stroke_width=3)
        ghost = Polygon(ax3.c2p(0, 10), ax3.c2p(qi, 10), ax3.c2p(qi, 100 - qi - 2 * qj), ax3.c2p(0, 100 - qi - 2 * qj),
                        color=BROKEN, fill_opacity=0, stroke_width=4)
        seg_i = Line(ax3.c2p(0, 0), ax3.c2p(qi, 0), color=ROW, stroke_width=10)
        seg_j = Line(ax3.c2p(qi, 0), ax3.c2p(qi + qj, 0), color=COL, stroke_width=10)
        p_now = DashedLine(ax3.c2p(0, 100 - qi - qj), ax3.c2p(qi + qj, 100 - qi - qj), color=FOCUS)
        p_low = DashedLine(ax3.c2p(0, 100 - qi - 2 * qj), ax3.c2p(qi + 2 * qj, 100 - qi - 2 * qj), color=BROKEN)
        nf = g1_lines([r"S_i=\{q_i\ge 0\}", r"\pi_i=(100-q_i-q_j)\,q_i-10\,q_i"], size=38, buff=0.5)
        who = VGroup(g1_, g2_).arrange(DOWN, buff=0.5)
        third = st.place("full", VGroup(who, VGroup(plot3, dem3, cost3, rect, ghost, seg_i, seg_j, p_now, p_low), nf)
                         .arrange(RIGHT, buff=0.7))

        b.step(third + [FadeOut(three), Create(VGroup(g1_.pic, g2_.pic)), FadeIn(g1_.cap), FadeIn(g2_.cap),
                        Create(ax3), FadeIn(plot3[1:]), Create(dem3), Create(cost3)], t=1.2,
               cue="The normal form is short")
        b.step([Indicate(VGroup(g1_, g2_), color=FOCUS)], t=0.8, cue="The players are the two firms")
        b.step([Write(nf[0]), Create(seg_i)], t=1.0, cue="A strategy is any output")
        b.step([Indicate(seg_i, color=FOCUS)], t=0.8, cue="greater than or equal to zero")
        b.step([Indicate(nf[1], color=FOCUS)], t=0.8, cue="And the payoff is profit")
        b.step([Create(p_now), Indicate(dem3, color=FOCUS)], t=0.9, cue="Firm i earns the price minus ten")
        b.step([FadeIn(rect)], t=0.9, cue="times its own output")
        b.step([Write(nf[1])], t=1.2, cue="Written out")
        b.step([Indicate(rect, color=ROW)], t=0.8, cue="Notice where the interaction sits")
        b.step([Create(seg_j)], t=0.8, cue="Firm j's output enters")
        b.step([Indicate(p_now, color=FOCUS)], t=0.8, cue="only through the price")
        b.step([Create(p_low), Create(ghost)], t=1.0, cue="Every unit my rival sells")
        b.step([Indicate(ghost, color=BROKEN)], t=0.8, cue="pushes my price down by one")

        # ---- 4. the two benchmarks
        ax4, plot4, dem4, cost4 = g1_demand(5.8, 4.6)
        mr = Line(ax4.c2p(0, 100), ax4.c2p(50, 0), color=COL, stroke_width=6)
        mr_tag = text("marginal\nrevenue", LABEL, COL, line_spacing=0.8).next_to(ax4.c2p(27, 46), LEFT, buff=0.1)
        dm = Dot(ax4.c2p(45, 55), color=KEEP, radius=0.14)
        mq = DashedLine(ax4.c2p(45, 55), ax4.c2p(45, 0), color=KEEP)
        mc_pt = Dot(ax4.c2p(45, 10), color=KEEP, radius=0.11)
        dc = Dot(ax4.c2p(90, 10), color=FOCUS, radius=0.14)
        cq = DashedLine(ax4.c2p(90, 10), ax4.c2p(90, 0), color=FOCUS)
        mon_tag = text("monopoly:\nQ = 45, P = 55", LABEL, KEEP, line_spacing=0.8).next_to(dm, UR, buff=0.15)
        com_tag = text("competition:\nQ = 90, P = 10", LABEL, FOCUS, line_spacing=0.8).next_to(dc, UP, buff=0.5).shift(LEFT * 0.3)
        derive = g1_lines([r"R(Q)=(100-Q)\,Q", r"MR=100-2Q", r"100-2Q=10\ \Rightarrow\ Q=45", r"P=55"], size=40, buff=0.5)
        fourth = st.place("full", VGroup(VGroup(plot4, dem4, cost4, mr, mr_tag, dm, mq, mc_pt, dc, cq, mon_tag, com_tag),
                                         derive).arrange(RIGHT, buff=0.9))

        b.step(fourth + [FadeOut(x) for x in (plot3, dem3, cost3, rect, ghost, seg_i, seg_j, p_now, p_low, who, nf)]
               + [Create(ax4), FadeIn(plot4[1:]), Create(dem4), Create(cost4)], t=1.2,
               cue="Two benchmarks frame the answer")
        b.step([Create(mr), FadeIn(mr_tag)], t=0.9, cue="A monopolist sets marginal revenue")
        b.step([FadeIn(mc_pt, scale=2), Indicate(cost4, color=KEEP)], t=0.8, cue="equal to marginal cost")
        b.step([Create(mq), FadeIn(dm, scale=2), FadeIn(mon_tag)], t=1.0, cue="and produces forty-five")
        b.step([FadeIn(dc, scale=2), Create(cq)], t=0.9, cue="Perfect competition drives the price down")
        b.step([Indicate(cost4, color=FOCUS)], t=0.7, cue="to marginal cost")
        b.step([FadeIn(com_tag)], t=0.8, cue="so total output is ninety")
        b.step([Indicate(VGroup(mq, cq), color=FOCUS)], t=0.8, cue="Twice the monopoly output")
        b.step([Indicate(dm, color=KEEP, scale_factor=2)], t=0.7, cue="Where does forty-five come from")
        b.step([Write(derive[0])], t=1.0, cue="Revenue is one hundred minus Q")
        b.step([Write(derive[1])], t=1.0, cue="Marginal revenue is one hundred minus two Q")
        b.step([Write(derive[2])], t=1.1, cue="Set it equal to ten")
        b.step([Indicate(mq, color=KEEP)], t=0.7, cue="and Q is forty-five")
        b.step([Write(derive[3])], t=0.9, cue="at a price of fifty-five")

        # ---- 5. the tempting guess: half the monopoly output each
        mono = actor("building-factory-2", "one monopolist", 3.2, MUTED)
        big = text("45", NUMBER, KEEP).next_to(mono, UP, buff=0.2)
        h1 = actor("building-factory-2", "firm 1", 2.4, MUTED)
        h2 = actor("building-factory-2", "firm 2", 2.4, MUTED)
        n1 = text("22.5", NUMBER, ROW).next_to(h1, RIGHT, buff=0.3)
        n2 = text("22.5", NUMBER, COL).next_to(h2, RIGHT, buff=0.3)
        halves = VGroup(VGroup(h1, n1), VGroup(h2, n2)).arrange(DOWN, buff=0.7)
        left5 = VGroup(big, mono).arrange(DOWN, buff=0.2)
        row5 = VGroup(left5, halves).arrange(RIGHT, buff=3.2)
        split1, split2 = flow(mono, h1, None, ROW), flow(mono, h2, None, COL)
        guess = text("a guess to test against the definition", BODY, BROKEN)
        guess.next_to(row5, DOWN, buff=0.5)
        fifth = st.place("full", VGroup(row5, split1, split2, guess))

        b.step(fifth + [FadeOut(x) for x in (plot4, dem4, cost4, mr, mr_tag, dm, mq, mc_pt, dc, cq, mon_tag, com_tag, *derive)]
               + [Create(h1.pic), Create(h2.pic), FadeIn(h1.cap), FadeIn(h2.cap), Create(mono.pic), FadeIn(mono.cap)], t=1.2,
               cue="where does a duopoly fall")
        b.step([FadeToColor(h1, ROW), FadeToColor(h2, COL)], t=0.8, cue="The two firms are identical")
        b.step([FadeToColor(mono, KEEP), FadeIn(big)], t=0.9, cue="the monopoly output maximises total profit")
        b.step([GrowArrow(split1.arrow), GrowArrow(split2.arrow)], t=0.9, cue="So each produces half of it")
        b.step([FadeIn(n1, scale=1.3), FadeIn(n2, scale=1.3)], t=0.9, cue="twenty-two and a half")
        b.step([FadeIn(guess)], t=0.8, cue="Keep that guess in mind")
        b.step([Indicate(guess, color=BROKEN)], t=0.8, cue="test it against the definition")
        b.run()
