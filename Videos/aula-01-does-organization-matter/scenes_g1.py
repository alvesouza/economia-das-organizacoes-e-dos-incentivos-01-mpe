"""Lecture 1, group 1: the opening and Act I (Ford).

Walk:    layoutcheck . --file scenes_g1.py --scene BeatOpen
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g1.py BeatOpen
"""
from scenes_common import *

# ---- scenes ----


class BeatOpen(Scene):
    """Fremont: same building, same people, two outcomes. Five pictures, 82.6 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")

        # ---- 1. the plant in 1982, and its line
        plant = drift(photo("fremont-plant", width=10.6), zoom=1.05, seconds=20)
        year = text("1982", NUMBER, BROKEN)
        lock = icon("lock", 1.2, BROKEN)
        line = Line(ORIGIN, RIGHT * 6.4, color=MUTED, stroke_width=6)
        crew = VGroup(*[icon("man", 0.95, WHITE) for _ in range(8)]).arrange(RIGHT, buff=0.3)
        crew.next_to(line, DOWN, buff=0.5)
        fix = actor("tool", "fix it later", 0.95, MUTED).next_to(line, RIGHT, buff=0.35)
        floor = VGroup(VGroup(year, lock).arrange(RIGHT, buff=0.25),
                       VGroup(line, crew, fix)).arrange(RIGHT, buff=0.8)
        opening = st.place("full", Group(plant, floor).arrange(DOWN, buff=0.45))
        good = stream(line, n=3, period=7, token=icon("car", 0.85, OBJ))
        bad = stream(line, n=3, period=7, token=icon("car", 0.85, BROKEN), phase=1 / 6)

        b.step(opening + [FadeIn(plant)], t=1.0)
        b.step(st.show("title", title("Fremont, California")), t=0.6, cue="A car plant")
        b.step([FadeIn(year, shift=UP * 0.2)], t=0.6, cue="In 1982")
        b.step([Create(lock)], t=0.7, cue="closed it")
        b.step([Create(line), Create(crew, lag_ratio=0.15)], t=1.2, cue="one of the worst")
        b.step(st.add_to("full", good) + st.add_to("full", bad), t=0.6, cue="Cars with defects")
        b.step([Create(fix.pic), FadeIn(fix.cap)], t=0.8, cue="somebody would fix")
        b.step([FadeToColor(VGroup(*crew[1:3], *crew[4:7]), GREY_E)], t=0.8, cue="stayed home")
        b.step([Halt(good), Halt(bad), FadeToColor(line, BROKEN)], t=0.6,
               cue="could not even be started")
        # 1984: the same photograph, the same crew, and the line runs again
        again = stream(line, n=4, period=6, token=icon("car", 0.85, KEEP))
        b.step(st.show("title", title("1984: the plant reopens"))
               + [Transform(year, text("1984", NUMBER, KEEP).move_to(year)),
                  Transform(lock, icon("lock-open", 1.2, KEEP).move_to(lock))],
               t=0.9, cue="Two years later")
        b.step([FadeOut(good), FadeOut(bad), FadeOut(fix), FadeToColor(crew, WHITE),
                FadeToColor(line, MUTED)] + st.add_to("full", again), t=0.9,
               cue="the plant reopened")
        b.step([Circumscribe(plant.frame, color=FOCUS)], t=1.0, cue="Same building")

        # ---- 2. who owns it now, and who works in it
        nummi = actor("building-factory-2", "NUMMI", 2.5, KEEP)
        gm = actor("building-skyscraper", "General Motors", 1.7)
        toyota = actor("building-skyscraper", "Toyota", 1.7)
        owners = VGroup(gm, nummi, toyota).arrange(RIGHT, buff=2.0, aligned_edge=DOWN)
        stake = VGroup(flow(gm, nummi), flow(toyota, nummi))
        crowd = VGroup(*[icon("user", 0.72, MUTED) for _ in range(20)]) \
            .arrange_in_grid(rows=2, buff=0.1)
        share = text("85%", NUMBER, KEEP)
        who = text("of the first workforce:\nthe people GM had laid off", LABEL, GREY_A,
                   line_spacing=0.8)
        staff = VGroup(crowd, share, who).arrange(RIGHT, buff=0.5)
        reopening = st.place("full", VGroup(VGroup(owners, stake), staff).arrange(DOWN, buff=0.6))

        b.step(reopening + [Create(nummi.pic), FadeIn(nummi.cap), Create(gm.pic), FadeIn(gm.cap)],
               t=1.2, cue="a joint venture")
        b.step([Create(toyota.pic), FadeIn(toyota.cap)], t=0.7, cue="and Toyota")
        b.step([GrowArrow(stake[0].arrow), GrowArrow(stake[1].arrow)], t=0.8, cue="called NUMMI")
        b.step([Create(crowd, lag_ratio=0.05), FadeIn(share, scale=1.3)], t=1.2,
               cue="eighty-five per cent")
        b.step([FadeToColor(VGroup(*crowd[:17]), KEEP), FadeIn(who)], t=0.9,
               cue="the very people")

        # ---- 3. 1987: the two plants, measured
        tones, names = [MUTED, KEEP], ["a comparable\nGM plant", "NUMMI"]
        hours, defects = bars([31, 19], names, tones, height=2.9), bars([135, 45], names, tones, height=2.9)
        heads = [text("assembly hours per car", BODY).next_to(hours, UP, buff=0.45),
                 text("defects per 100 cars", BODY).next_to(defects, UP, buff=0.45)]
        level = DashedLine(defects.bar[1].get_corner(UL) + LEFT * 0.25,
                           defects.bar[1].get_corner(UR) + RIGHT * 0.9, color=FOCUS)
        best = text("Toyota's best\nplant in Japan", LABEL, FOCUS, line_spacing=0.8) \
            .next_to(level, RIGHT, buff=0.15)
        measured = st.place("full", VGroup(VGroup(hours, heads[0]),
                                           VGroup(defects, heads[1], level, best))
                            .arrange(RIGHT, buff=1.5, aligned_edge=DOWN))

        def rise(chart, i):
            return [GrowFromEdge(chart.bar[i], DOWN), FadeIn(chart.value[i]),
                    FadeIn(chart.label[i])]

        b.step(measured + st.show("title", title("By 1987"))
               + [Create(hours.base), Create(defects.base), FadeIn(heads[0]), FadeIn(heads[1])],
               t=1.0, cue="By 1987")
        b.step(rise(hours, 0), t=1.0, cue="thirty-one hours")
        b.step(rise(hours, 1), t=1.0, cue="needed nineteen")
        b.step(rise(defects, 0), t=1.0, cue="a hundred and thirty-five")
        b.step(rise(defects, 1), t=1.0, cue="forty-five")
        b.step([Create(level), FadeIn(best)], t=0.8, cue="The same as Toyota's")

        # ---- 4. what did not change, and who was watching
        same = [actor("building-factory-2", "same building", 1.8),
                actor("users", "same people", 1.8),
                actor("heart-handshake", "same union", 1.8)]
        other = VGroup(text("?", 120, FOCUS), text("something else", LABEL, FOCUS)) \
            .arrange(DOWN, buff=0.12)
        row = VGroup(*same, other).arrange(RIGHT, buff=1.1, aligned_edge=DOWN)
        ticks = [badge(a.pic) for a in same]
        half = VGroup(Circle(radius=0.75, color=WHITE, stroke_width=4),
                      Sector(radius=0.75, start_angle=PI / 2, angle=PI, color=OBJ,
                             fill_opacity=0.9, stroke_width=0))
        owned = VGroup(half, text("GM owned half", LABEL, OBJ)).arrange(DOWN, buff=0.18)
        walk_line = Line(ORIGIN, RIGHT * 3.4, color=MUTED, stroke_width=5)
        walked = VGroup(walk_line, text("its managers walked\nthe floor every day", LABEL,
                                        GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.55)
        plants = VGroup(*[icon("building-factory", 1.2, MUTED) for _ in range(3)]) \
            .arrange(RIGHT, buff=0.25)
        crosses = VGroup(*[icon("x", 0.9, BROKEN).move_to(p) for p in plants])
        own = VGroup(VGroup(plants, crosses), text("GM's own factories", LABEL, GREY_A)) \
            .arrange(DOWN, buff=0.18)
        lower = VGroup(owned, walked, own).arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        unchanged = st.place("full", VGroup(VGroup(row, *ticks), lower).arrange(DOWN, buff=0.5))
        walker = stream(walk_line, n=1, period=5, token=icon("walk", 0.9, OBJ))

        def arrive(i):
            return [Create(same[i].pic), FadeIn(same[i].cap), Create(ticks[i])]

        b.step(unchanged + st.clear("title") + arrive(0), t=0.9, cue="Same building")
        b.step(arrive(1), t=0.9, cue="Same people")
        b.step(arrive(2), t=0.7, cue="Same union")
        b.step([Indicate(same[1].pic, color=FOCUS)], t=0.8, cue="Nothing about the workers")
        b.step([FadeIn(other, scale=1.4)], t=0.7, cue="Something else had")
        b.step([Create(half[0]), FadeIn(half[1]), FadeIn(owned[1])], t=0.9,
               cue="General Motors owned half")
        b.step([Create(walk_line), FadeIn(walked[1])] + st.add_to("full", walker), t=0.8,
               cue="Its managers")
        b.step([Create(plants, lag_ratio=0.2), FadeIn(own[1])], t=0.9, cue="for years")
        b.step([Create(crosses, lag_ratio=0.2)], t=0.8, cue="in its own")

        # ---- 5. the question of the class
        eye, copy = icon("eye", 2.8, FOCUS), icon("copy", 2.8, FOCUS)
        pair = VGroup(eye, copy).arrange(RIGHT, buff=3.4)
        link = flow(eye, copy, colour=FOCUS)
        no = icon("x", 1.5, BROKEN).move_to(link.arrow)
        maths = VGroup(Line(ORIGIN, RIGHT * 5.2), Line(ORIGIN, RIGHT * 3.6)) \
            .arrange(DOWN, buff=0.45, aligned_edge=LEFT).set_stroke(KEEP, 8)
        pencil = icon("pencil", 1.3, KEEP).next_to(maths, RIGHT, buff=0.3)
        question = st.place("full", VGroup(VGroup(pair, link, no), VGroup(maths, pencil))
                            .arrange(DOWN, buff=0.7))

        b.step(question + st.show("title", title("If you can see it, why can't you copy it?",
                                                 FOCUS)) + [Create(eye)], t=0.9,
               cue="If you can see it")
        b.step([GrowArrow(link.arrow), Create(copy)], t=0.8, cue="why can't you copy")
        b.step([Create(no)], t=0.6, cue="That is the question")
        b.step([FadeIn(pencil), Create(maths[0])], t=0.9, cue="by the end of it")
        b.step([Create(maths[1])], t=0.9, cue="two lines of mathematics")
        b.run()


class BeatFordFacts(Scene):
    """What the moving line did to Ford's numbers, and what kind of thing it is. 104 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFordFacts")

        # ---- 1. 1908 and 1913: the car and the plant
        car = photo("model-t-1908", width=5.0)
        tag08 = VGroup(text("1908", NUMBER, OBJ), text("the Model T", BODY)).arrange(DOWN, buff=0.1)
        price08 = text("850 dollars", 46, OBJ)
        left = Group(car, tag08, price08).arrange(DOWN, buff=0.25)
        plant = drift(photo("ford-line-1913", width=5.6), zoom=1.05, seconds=14)
        tag13 = VGroup(text("1913", NUMBER, FOCUS), text("Highland Park, Detroit", BODY)) \
            .arrange(DOWN, buff=0.1)
        work, hand = icon("package", 1.1, KEEP), icon("man", 1.1, WHITE)
        moves = VGroup(work, hand).arrange(RIGHT, buff=1.6)
        to_worker = flow(work, hand, colour=KEEP)
        right = Group(plant, tag13, VGroup(moves, to_worker)).arrange(DOWN, buff=0.25)
        first = st.place("full", Group(left, right).arrange(RIGHT, buff=0.9, aligned_edge=UP))

        b.step(first + [FadeIn(car)], t=1.0)
        b.step([FadeIn(tag08, shift=UP * 0.2)], t=0.7, cue="In 1908")
        b.step([FadeIn(price08, scale=1.2)], t=0.6, cue="eight hundred and fifty")
        b.step([FadeIn(plant), FadeIn(tag13[0])], t=0.9, cue="In 1913")
        b.step([FadeIn(tag13[1])], t=0.6, cue="Highland Park")
        b.step([Create(work), Create(hand), GrowArrow(to_worker.arrow)], t=1.0,
               cue="moving the work to the worker")

        # ---- 2. the line itself, in three dimensions: the chassis travels, the men stand
        line = model("assembly-line", width=11.0, loop=False)
        stages = VGroup(*[text(w, BODY, MUTED) for w in
                          ("small parts", "engines", "the whole chassis")]).arrange(RIGHT, buff=1.3)
        second = st.place("full", Group(stages, line).arrange(DOWN, buff=0.3))

        b.step(second + st.show("title", title("1913: the work moves to the worker"))
               + [FadeIn(line), FadeIn(stages)], t=1.0, cue="First small parts")
        b.step([FadeToColor(stages[0], FOCUS)], t=0.5)
        b.step([FadeToColor(stages[0], MUTED), FadeToColor(stages[1], FOCUS)], t=0.5,
               cue="then engines")
        b.step([FadeToColor(stages[1], MUTED), FadeToColor(stages[2], FOCUS)], t=0.5,
               cue="the whole chassis")
        b.step([Run(line, 0.0, 0.36)], t=2.4, cue="carried along a line")
        b.step([Run(line, 0.36, 0.64)], t=1.8, cue="each doing one small task")
        b.step([Run(line, 0.64, 1.0)], t=2.2, cue="as it went by")

        # ---- 3. what that did: hours per chassis, then the price
        hours = bars([12.5, 1.55], ["standing still", "on the moving line\n(early 1914)"],
                     [MUTED, KEEP], height=3.5, width=1.5, gap=1.7,
                     shown=["12.5 hours", "93 minutes"])
        price = bars([850, 260], ["1908", "mid-1920s"], [MUTED, KEEP], height=3.5, width=1.5,
                     gap=1.3, shown=["850 dollars", "260 dollars"])
        heads = [text("work to build one chassis", BODY).next_to(hours, UP, buff=0.45),
                 text("price of a Model T", BODY).next_to(price, UP, buff=0.45)]
        eighth = text("8 times\nless labour", BODY, FOCUS, line_spacing=0.8) \
            .next_to(hours.value[1], UP, buff=0.3)
        third_of = text("under\na third", BODY, FOCUS, line_spacing=0.8) \
            .next_to(price.value[1], UP, buff=0.3)
        did = st.place("full", VGroup(VGroup(hours, heads[0], eighth),
                                      VGroup(price, heads[1], third_of))
                       .arrange(RIGHT, buff=1.0, aligned_edge=DOWN))

        def rise(chart, i):
            return [GrowFromEdge(chart.bar[i], DOWN), FadeIn(chart.value[i]),
                    FadeIn(chart.label[i])]

        b.step(did + st.clear("title") + [Create(hours.base), Create(price.base),
                                          FadeIn(heads[0]), FadeIn(heads[1])], t=0.9,
               cue="Here is what that did")
        b.step(rise(hours, 0), t=1.0, cue="Under the old method")
        b.step([Indicate(hours.value[0], color=FOCUS)], t=0.7, cue="twelve and a half hours")
        b.step(rise(hours, 1), t=1.0, cue="on the moving line")
        b.step([Indicate(hours.value[1], color=FOCUS)], t=0.7, cue="ninety-three minutes")
        b.step([FadeIn(eighth, shift=UP * 0.2)], t=0.7, cue="Roughly eight times less")
        b.step(rise(price, 0), t=1.0, cue="And the price followed")
        b.step(rise(price, 1), t=1.0, cue="two hundred and sixty")
        b.step([FadeIn(third_of, shift=UP * 0.2)], t=0.7, cue="Less than a third")

        # ---- 4. filed under technology? A line is not a machine you buy
        machine = actor("settings", "a better machine?", 3.6, MUTED)
        shop = photo("ford-line-1913", width=5.4)
        tag = icon("tag", 1.6, FOCUS).next_to(shop, RIGHT, buff=0.3)
        tempting = st.place("full", Group(machine, Group(shop, tag)).arrange(RIGHT, buff=1.3))
        noes = [icon("x", 2.6, BROKEN).move_to(machine.pic), icon("x", 1.4, BROKEN).move_to(tag)]

        b.step(tempting + [Create(machine.pic), FadeIn(shop)], t=1.0, cue="it is tempting")
        b.step([FadeIn(machine.cap), Indicate(machine.pic, color=FOCUS)], t=0.8,
               cue="Ford found a better machine")
        b.step([Create(tag)], t=0.6, cue="the end of the story")
        b.step([Create(noes[0]), Create(noes[1])], t=0.7, cue="is not a machine you buy")

        # ---- 5. a way of organising work, and the conditions it needs
        way = [actor(a, w, 2.1, MUTED) for a, w in (("users", "who does what"),
                                                    ("list-numbers", "in what order"),
                                                    ("stopwatch", "at what pace"),
                                                    ("tool", "with what tools"))]
        needs = [actor(a, w, 2.1, MUTED) for a, w in (
            ("car", "the same car,\nover and over"), ("puzzle", "parts that fit,\nevery time"),
            ("repeat", "one motion,\nall day"), ("chart-bar", "volume"))]
        organising = VGroup(*way).arrange(RIGHT, buff=1.1, aligned_edge=UP)
        conditions = VGroup(*needs).arrange(RIGHT, buff=1.1, aligned_edge=UP)
        fifth = st.place("full", VGroup(organising, conditions).arrange(DOWN, buff=0.55))

        b.step(fifth + st.show("title", title("A way of organising work"))
               + [Create(VGroup(*[w.pic for w in way]), lag_ratio=0.15),
                  *[FadeIn(w.cap) for w in way]] + [FadeOut(noes[0]), FadeOut(noes[1])],
               t=1.2, cue="a way of organising work")
        for person, cue in zip(way, ("who does what", "in what order", "at what pace",
                                     "with what tools")):
            b.step([FadeToColor(person, OBJ)], t=0.6, cue=cue)
        b.step(st.show("title", title("... that works only under conditions"))
               + [Create(VGroup(*[n.pic for n in needs]), lag_ratio=0.15),
                  *[FadeIn(n.cap) for n in needs]], t=1.2, cue="only works under conditions")
        for need, cue, tone in zip(needs, ("make the same car", "parts that fit",
                                           "workers willing", "you need volume"),
                                   (WHITE, WHITE, WHITE, FOCUS)):
            b.step([FadeToColor(need, tone)], t=0.7, cue=cue)

        # ---- 6. the question the next beat answers
        balance = icon("scale", 4.2, FOCUS)
        sides = [text("what the line costs\nto set up", 38, BROKEN, line_spacing=0.8),
                 text("what it saves\non every chassis", 38, KEEP, line_spacing=0.8)]
        weigh = VGroup(sides[0], balance, sides[1]).arrange(RIGHT, buff=0.7)
        sum_ = VGroup(icon("calculator", 1.9, WHITE), icon("pencil", 1.9, WHITE)) \
            .arrange(RIGHT, buff=0.7)
        sixth = st.place("full", VGroup(weigh, sum_).arrange(DOWN, buff=0.4))

        b.step(sixth + st.clear("title") + [Create(balance), FadeIn(sides[0], shift=RIGHT * 0.2),
                                            FadeIn(sides[1], shift=LEFT * 0.2)], t=1.0,
               cue="So the first question")
        b.step([Wiggle(balance)], t=0.9, cue="not why the line was faster")
        b.step(st.show("title", title("When does a line pay at all?", FOCUS))
               + [Indicate(balance, color=KEEP)], t=0.9, cue="when does a line pay")
        b.step([Create(sum_[0])], t=0.7, cue="That is a calculation")
        b.step([Create(sum_[1])], t=0.6, cue="Let us do it")
        b.run()


class BeatScale(Scene):
    """Two ways to build a chassis, and where the line starts to pay. Three pictures, 123 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatScale")

        # ---- 1. the two ways, and what each one costs
        chassis = icon("car", 1.6, MUTED)
        hands = VGroup(*[icon("man", 1.0, WHITE) for _ in range(4)]).arrange(RIGHT, buff=0.25)
        old_cap = text("the old way: standing still", LABEL, MUTED)
        rail = Line(ORIGIN, RIGHT * 4.8, color=OBJ, stroke_width=6)
        posts = VGroup(*[icon("man", 1.0, WHITE) for _ in range(5)]).arrange(RIGHT, buff=0.3) \
            .next_to(rail, DOWN, buff=0.55)
        new_cap = text("the line: the work moves", LABEL, OBJ)
        c_old = MathTex("C_0(q)", "=", "F_0", "+", r"c_0\,q", font_size=48)
        c_new = MathTex("C_L(q)", "=", "F_L", "+", r"c_L\,q", font_size=48)
        ways = VGroup(
            VGroup(VGroup(chassis, hands).arrange(DOWN, buff=0.1), old_cap, c_old).arrange(DOWN, buff=0.3),
            VGroup(VGroup(rail, posts), new_cap, c_new).arrange(DOWN, buff=0.3),
        ).arrange(RIGHT, buff=1.7, aligned_edge=DOWN)
        tones, names = [MUTED, OBJ], ["old way", "the line"]
        setup = bars([1, 2.4], names, tones, height=1.3, width=1.0, gap=1.0,
                     shown=[eq("F_0", 40, MUTED), eq("F_L", 40, OBJ)])
        each = bars([2.4, 1], names, tones, height=1.3, width=1.0, gap=1.0,
                    shown=[eq("c_0", 40, MUTED), eq("c_L", 40, OBJ)])
        heads = [text("cost to set up", LABEL, GREY_A).next_to(setup, UP, buff=0.25),
                 text("cost per chassis", LABEL, GREY_A).next_to(each, UP, buff=0.25)]
        costs = VGroup(VGroup(setup, heads[0]), VGroup(each, heads[1])).arrange(RIGHT, buff=2.6)
        first = st.place("full", VGroup(ways, costs).arrange(DOWN, buff=0.4))
        moving = stream(rail, n=3, period=6, token=icon("car", 0.85, OBJ))

        def grow(chart, head):
            return [Create(chart.base), FadeIn(head), *[GrowFromEdge(x, DOWN) for x in chart.bar],
                    *[FadeIn(x) for x in chart.value + chart.label]]

        b.step(first + [Create(chassis), Create(hands, lag_ratio=0.2), Create(rail),
                        Create(posts, lag_ratio=0.2)], t=1.4)
        b.step([FadeIn(old_cap), Indicate(chassis, color=FOCUS)], t=0.8, cue="The old way")
        b.step([FadeIn(new_cap)] + st.add_to("full", moving), t=0.8, cue="and the line")
        b.step([Write(c_old[0])], t=0.8, cue="Write C nought")
        b.step([Write(c_old[1:3])], t=0.7, cue="a fixed cost")
        b.step([Write(c_old[3:])], t=0.7, cue="plus a cost per chassis")
        b.step([Write(c_new[:3])], t=0.9, cue="its own fixed cost")
        b.step([Write(c_new[3:])], t=0.7, cue="its own cost per chassis")
        b.step(grow(setup, heads[0]), t=1.2, cue="costs more to set up")
        b.step([Indicate(c_new[2], color=FOCUS), Indicate(setup.value[1], color=FOCUS)], t=0.9,
               cue="F L is bigger")
        b.step(grow(each, heads[1]), t=1.2, cue="each chassis is cheaper")
        b.step([Indicate(c_new[4], color=FOCUS), Indicate(each.value[1], color=FOCUS)], t=0.9,
               cue="c L is smaller")

        # ---- 2. average cost: where the two curves cross
        ax, plot = axes_panel([0, 4, 1], [0, 6, 1], "chassis per year, q", "average cost",
                              width=6.4, height=4.4)
        old = ax.plot(lambda q: 0.5 / q + 2.0, x_range=[0.13, 4], color=MUTED, stroke_width=5)
        new = ax.plot(lambda q: 2.6 / q + 0.6, x_range=[0.49, 4], color=OBJ, stroke_width=5)
        lab_old = text("old way", LABEL, MUTED).next_to(ax.c2p(3.3, 2.15), UP, buff=0.12)
        lab_new = text("the line", LABEL, OBJ).next_to(ax.c2p(3.3, 1.39), DOWN, buff=0.12)
        meet = Dot(ax.c2p(1.5, 2.0 + 0.5 / 1.5), color=FOCUS, radius=0.1)
        drop = DashedLine(ax.c2p(1.5, 0), meet.get_center(), color=FOCUS)
        qbar = eq(r"\bar q", 40, FOCUS).next_to(ax.c2p(1.5, 0), UR, buff=0.12)
        win = Polygon(*[ax.c2p(*xy) for xy in ((1.5, 0), (4, 0), (4, 5.9), (1.5, 5.9))],
                      stroke_width=0, fill_color=KEEP, fill_opacity=0.14)
        lose = Polygon(*[ax.c2p(*xy) for xy in ((0, 0), (1.5, 0), (1.5, 5.9), (0, 5.9))],
                       stroke_width=0, fill_color=BROKEN, fill_opacity=0.14)
        win_cap = text("the line is cheaper", LABEL, KEEP).move_to(ax.c2p(2.75, 5.3))
        lose_cap = text("the line\nloses money", LABEL, BROKEN, line_spacing=0.8) \
            .move_to(ax.c2p(0.75, 0.9))
        gap = DoubleArrow(ax.c2p(3.9, 0.6 + 2.6 / 3.9), ax.c2p(3.9, 2.0 + 0.5 / 3.9), buff=0.05,
                          color=KEEP, stroke_width=5, tip_length=0.2)
        chart = VGroup(plot, old, new, lab_old, lab_new, meet, drop, qbar, win, lose, win_cap,
                       lose_cap, gap)

        ac = MathTex("AC_i(q)", "=", r"\frac{F_i}{q}", "+", "c_i", font_size=50)
        ineq1 = MathTex(r"\frac{F_L}{q}", "+", "c_L", "<", r"\frac{F_0}{q}", "+", "c_0", font_size=50)
        ineq2 = MathTex(r"\frac{F_L - F_0}{q}", "<", "c_0 - c_L", font_size=50)
        ineq3 = MathTex("q", ">", r"\bar q", r"\equiv", r"\frac{F_L - F_0}{c_0 - c_L}",
                        font_size=50, color=KEEP)
        save = VGroup(text("11 hours", 46, KEEP), text("saved per chassis", LABEL, GREY_A)) \
            .arrange(DOWN, buff=0.1)
        extra = VGroup(text("1.1 million hours", 46, OBJ),
                       text("extra fixed cost a year (illustrative)", LABEL, GREY_A)) \
            .arrange(DOWN, buff=0.1)
        num = MathTex(r"\bar q", "=", r"\frac{1{,}095{,}000}{12.5 - 1.55}", "=", r"100{,}000",
                      font_size=46, color=FOCUS)
        algebra = VGroup(ineq1, save, extra, num).arrange(DOWN, buff=0.4)
        for line in (ac, ineq2, ineq3):
            line.move_to(ineq1)
        second = st.place("full", VGroup(chart, VGroup(algebra, ac, ineq2, ineq3))
                          .arrange(RIGHT, buff=0.7))
        runner = Dot(old.get_start(), color=FOCUS, radius=0.1)

        b.step(second + [Create(ax), FadeIn(plot[1:]), Write(ac)], t=1.2,
               cue="Divide each total cost")
        b.step([Indicate(ac[2], color=FOCUS)], t=0.8, cue="the fixed cost spread")
        b.step([Indicate(ac[4], color=FOCUS)], t=0.8, cue="plus the cost per chassis")
        b.step([Create(old), FadeIn(lab_old)], t=1.2, cue="Both curves fall")
        b.step([MoveAlongPath(runner, old)], t=1.6, cue="because the fixed cost")
        b.step([FadeOut(runner), Create(new), FadeIn(lab_new)], t=1.2, cue="The line's curve")
        b.step([FadeIn(meet, scale=2.5), Flash(meet, color=FOCUS)], t=0.8,
               cue="where do they cross")
        b.step([FadeOut(ac, shift=UP * 0.3), Write(ineq1)], t=1.2, cue="The line is cheaper when")
        b.step([Later(lambda: [TransformMatchingTex(ineq1, ineq2)])], t=1.4,
               cue="Move the per-chassis costs")
        b.step([Indicate(ineq2[0], color=FOCUS)], t=0.9, cue="the difference in fixed costs")
        b.step([Indicate(ineq2[2], color=KEEP)], t=0.9, cue="the saving per chassis")
        b.step([Later(lambda: [TransformMatchingTex(ineq2, ineq3)])], t=1.4,
               cue="multiply through by q")
        b.step([Create(drop), Write(qbar)], t=0.7, cue="q bar")
        b.step([Indicate(ineq3[4], color=FOCUS)], t=0.9, cue="the extra fixed cost")
        b.step([FadeIn(win), FadeIn(win_cap)], t=0.8, cue="divided by the saving")
        b.step([FadeIn(save, shift=UP * 0.2)], t=0.7, cue="The saving is about eleven")
        b.step([GrowFromCenter(gap)], t=0.8, cue="labour hours per chassis")
        b.step([FadeIn(extra[1])], t=0.6, cue="purely for illustration")
        b.step([FadeIn(extra[0], shift=UP * 0.2)], t=0.7, cue="about one point one million")
        b.step([Write(num)], t=1.2, cue="Then q bar is")
        b.step([Indicate(num[4], color=KEEP), Indicate(qbar, color=KEEP)], t=0.8,
               cue="a hundred thousand chassis")
        b.step([FadeIn(lose), FadeIn(lose_cap)], t=0.8, cue="Below that")

        # ---- 3. the loop: each choice needs the others
        spots = {"volume": UP * 2.1, "a cheap car": RIGHT * 4.4, "low cost": DOWN * 2.1,
                 "the line": LEFT * 4.4}
        art = {"volume": "chart-bar", "a cheap car": "tag", "low cost": "coins",
               "the line": "building-factory-2"}
        node = {k: actor(art[k], k, 1.8, MUTED).move_to(at) for k, at in spots.items()}
        order = list(spots)
        needs = [flow(node[a], node[c], colour=MUTED) for a, c in zip(order, order[1:] + order[:1])]
        ring = Polygon(*[node[k].pic.get_center() for k in order], stroke_width=0)
        loop = VGroup(*node.values(), *needs, ring)
        third = st.place("full", loop)
        runners = stream(ring, n=4, period=8, colour=FOCUS)

        def wake(k, i):
            return [FadeToColor(node[k], OBJ), FadeToColor(needs[i], WHITE)]

        b.step(third + st.clear("title") + [Create(VGroup(*[n.pic for n in node.values()]), lag_ratio=0.2),
                                            *[FadeIn(n.cap) for n in node.values()]],
               t=1.2, cue="notice the loop")
        b.step([FadeToColor(node["volume"], OBJ), GrowArrow(needs[0].arrow)], t=0.9,
               cue="depends on the price")
        b.step([FadeToColor(node["a cheap car"], OBJ), GrowArrow(needs[1].arrow)], t=0.9,
               cue="The price depends on cost")
        b.step([FadeToColor(node["low cost"], OBJ), GrowArrow(needs[2].arrow)], t=0.9,
               cue="Cost depends on having")
        b.step([FadeToColor(node["the line"], OBJ), GrowArrow(needs[3].arrow)], t=0.9,
               cue="the line only pays")
        b.step(st.add_to("full", runners), t=0.5, cue="The line needs volume")
        b.step([Indicate(node["a cheap car"].pic, color=FOCUS)], t=0.8,
               cue="volume needs a cheap car")
        b.step([Indicate(node["the line"].pic, color=FOCUS)], t=0.8,
               cue="a cheap car needs the line")
        b.step(st.show("title", title("Choices that pay only together", FOCUS))
               + [Circumscribe(loop, color=FOCUS, buff=0.2)], t=1.2,
               cue="choices that pay only together")
        b.step([loop.animate.scale(0.78)], t=1.0, cue="the whole class")
        b.run()


class BeatFiveDollar(Scene):
    """The line's hidden cost, the five dollar day, and why paying double can pay. Six pictures, 144 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFiveDollar")

        # ---- 1. the cost that is not in the equation: one motion all day, quits, a line that stops
        plant = drift(photo("ford-line-1913", width=4.8), zoom=1.05, seconds=22)
        rate = VGroup(text("370%", NUMBER, BROKEN),
                      text("labour turnover at Ford, 1913", LABEL, GREY_A)).arrange(DOWN, buff=0.1)
        job = icon("briefcase", 1.2, WHITE)
        hires = VGroup(*[icon("user-plus", 1.0, BROKEN) for _ in range(4)]).arrange(RIGHT, buff=0.12)
        payroll = VGroup(VGroup(job, hires).arrange(RIGHT, buff=0.5),
                         text("one job on the payroll: almost four hires a year", LABEL, GREY_A)) \
            .arrange(DOWN, buff=0.15)
        rail = Line(ORIGIN, RIGHT * 8.4, color=MUTED, stroke_width=6)
        crew = VGroup(*[icon("man", 0.95, WHITE) for _ in range(9)]).arrange(RIGHT, buff=0.32) \
            .next_to(rail, DOWN, buff=0.5)
        motions = VGroup(*[icon("repeat", 0.5, FOCUS).next_to(m, DOWN, buff=0.08) for m in crew])
        watch = icon("stopwatch", 0.9, FOCUS).next_to(rail, LEFT, buff=0.25)
        door = icon("door-exit", 1.5, BROKEN)
        shop = VGroup(VGroup(watch, rail, crew, motions), door).arrange(RIGHT, buff=1.9, aligned_edge=DOWN)
        way_out = Line(crew.get_right() + RIGHT * 0.2, door.get_left() + LEFT * 0.1, stroke_width=0)
        first = st.place("full", Group(
            Group(plant, VGroup(rate, payroll).arrange(DOWN, buff=0.45)).arrange(RIGHT, buff=0.8),
            VGroup(shop, way_out)).arrange(DOWN, buff=0.4))
        cars = stream(rail, n=4, period=7, token=icon("car", 0.85, OBJ))
        quits = stream(way_out, n=2, period=3, token=icon("walk", 0.8, BROKEN))

        b.step(first + [FadeIn(plant), Create(rail), Create(crew, lag_ratio=0.1)], t=1.2)
        b.step(st.add_to("full", cars), t=0.6)
        b.step([Create(motions, lag_ratio=0.15)], t=1.5, cue="Each worker repeated")
        b.step([Create(watch)], t=0.7, cue="at the pace of")
        b.step([Create(door)] + st.add_to("full", quits), t=0.8, cue="voted with their feet")
        b.step([FadeIn(rate[1])], t=0.6, cue="labour turnover at Ford")
        b.step([FadeIn(rate[0], scale=1.3)], t=0.7, cue="three hundred and seventy")
        b.step([Create(job)], t=0.7, cue="for every job on the payroll")
        b.step([Create(hires, lag_ratio=0.2), FadeIn(payroll[1])], t=1.0, cue="almost four people")
        b.step([Circumscribe(VGroup(rail, crew), color=FOCUS)], t=1.0, cue="On a moving line")
        b.step([FadeOut(VGroup(crew[3], motions[3]))], t=0.7, cue="A missing or untrained worker")
        b.step([Halt(cars), FadeToColor(rail, BROKEN),
                FadeToColor(VGroup(*crew[4:], *motions[4:]), GREY_E)], t=0.7,
               cue="holds up everyone downstream")

        # ---- 2. January 1914: the wage doubles (the stack, in three dimensions)
        stack = model("wage-stack", width=5.0, loop=False)
        beside = lambda share: stack.get_corner(UR) + DOWN * share * stack.height   # read off the frames
        going = text("the going wage", BODY, GREY_A).next_to(beside(0.585), RIGHT, buff=0.3)
        rules = VGroup(icon("clipboard-check", 0.8, FOCUS),
                       text("paid to workers who met\nthe rules of conduct", LABEL, FOCUS,
                            line_spacing=0.8)).arrange(RIGHT, buff=0.15)
        bonus = VGroup(text("a bonus", 40, FOCUS), rules).arrange(DOWN, buff=0.15, aligned_edge=LEFT) \
            .next_to(beside(0.26), RIGHT, buff=0.3)
        day = VGroup(text("January 1914", BODY, GREY_A), text("5 dollars", NUMBER, FOCUS),
                     text("a day", HEAD, FOCUS), text("?", 110, FOCUS)).arrange(DOWN, buff=0.12)
        second = st.place("full", Group(day, Group(stack, going, bonus)).arrange(RIGHT, buff=0.7))

        b.step(second + [FadeIn(stack), FadeIn(day[0]), FadeIn(going)], t=1.0, cue="In January 1914")
        b.step([FadeIn(day[1], scale=1.2), FadeIn(day[2])], t=0.7, cue="the five dollar day")
        b.step([Run(stack, 0.0, 1.0)], t=2.2, cue="roughly double")
        b.step([FadeIn(bonus[0], shift=UP * 0.2)], t=0.6, cue="Most of it came")
        b.step([Create(rules[0]), FadeIn(rules[1])], t=0.9, cue="paid to workers")
        b.step(st.show("title", title("Why would a profit maximiser pay double?", FOCUS))
               + [FadeIn(day[3], scale=1.5)], t=0.8, cue="Why would a profit maximiser")
        b.step([Indicate(day[1], color=WHITE)], t=0.8, cue="pay double")

        # ---- 3. the economics: effort per dollar is the slope of a ray, steepest at the tangency
        e = lambda w: float(np.sqrt(max(w - 2.5, 0.0)))     # check_numbers.py: w0 = 2.5, beta = 1/2
        ax, plot = axes_panel([0, 9, 1], [0, 3, 1], "wage, w", "effort, e(w)", width=6.0, height=4.3)
        curve = ax.plot(e, x_range=[2.5, 9, 0.02], color=OBJ, stroke_width=5)
        dot = Dot(ax.c2p(2.5, 0), color=FOCUS, radius=0.1)

        def aim(line):                                      # the ray from the origin through the dot
            w, y = ax.p2c(dot.get_center())
            line.put_start_and_end_on(ax.c2p(0, 0), ax.c2p(9, 9 * y / max(w, 0.1)))

        ray = Line(ax.c2p(0, 0), ax.c2p(9, e(9)), color=FOCUS, stroke_width=4)
        ray.add_updater(aim)
        slope = MathTex(r"\text{slope}", "=", r"\frac{e(w)}{w}", font_size=40, color=FOCUS) \
            .next_to(ax.c2p(0.4, 3.0), DR, buff=0.05)
        drop = DashedLine(ax.c2p(5, 0), ax.c2p(5, e(5)), color=KEEP)
        wstar = eq("w^*", 40, KEEP).next_to(ax.c2p(5, 0), UR, buff=0.1)
        w0 = eq("w_0", 40, MUTED).next_to(ax.c2p(2.5, 0), UL, buff=0.1)
        pay = Arrow(ax.c2p(5, e(5)), ax.c2p(6.5, e(5)), buff=0, color=FOCUS, stroke_width=5)
        more = Arrow(ax.c2p(6.5, e(5)), ax.c2p(6.5, 1.3 * e(5)), buff=0, color=FOCUS, stroke_width=5)
        pay_cap = text("+1% pay", LABEL, FOCUS).next_to(pay, DOWN, buff=0.1).shift(RIGHT * 0.25)
        more_cap = text("+1% effort", LABEL, FOCUS).next_to(more, RIGHT, buff=0.12)
        chart = VGroup(plot, curve, dot, ray, slope, drop, wstar, w0, pay, more, pay_cap, more_cap)

        head = text("cost of a unit of effective work", LABEL, GREY_A)
        cost = MathTex(r"\min_{w}", r"\frac{w}{e(w)}", font_size=54)
        lhs = MathTex(r"\frac{d}{dw}\,\frac{w}{e(w)}", "=", font_size=42)
        num = MathTex("e(w)", "-", "w", "e'(w)", font_size=42)
        den = MathTex("e(w)^2", font_size=42)
        bar = Line(ORIGIN, RIGHT * (num.width + 0.2), stroke_width=2.5)
        frac = VGroup(num, bar, den).arrange(DOWN, buff=0.12)
        zero = MathTex("=", "0", font_size=42)
        foc = MathTex("e(w)", "=", "w", "e'(w)", font_size=50)
        solow = MathTex(r"\frac{e'(w^*)\,w^*}{e(w^*)}", "=", "1", font_size=50, color=KEEP)
        elast = text("elasticity of effort\nwith respect to the wage", LABEL, GREY_A, line_spacing=0.8)
        # The boxed result is a fraction, taller than the line it replaces: laid out on that
        # line's height, the box ran into the denominator above and the caption below.
        room = Rectangle(width=solow.width + 0.36, height=solow.height + 0.36, stroke_opacity=0)
        algebra = VGroup(VGroup(head, cost).arrange(DOWN, buff=0.2),
                         VGroup(lhs, frac, zero).arrange(RIGHT, buff=0.2), room, elast) \
            .arrange(DOWN, buff=0.3)
        foc.move_to(room)
        solow.move_to(room)
        box = SurroundingRectangle(solow, color=KEEP, buff=0.18)

        # the illustration takes the algebra's place: e(w) = sqrt(w - w0), so w* = 2 w0
        ill = text("an illustration, not a calibration", LABEL, GREY_A)
        root = MathTex("e(w)", "=", r"\sqrt{w - w_0}", font_size=50)
        outside = VGroup(eq("w_0", 36, MUTED),
                         text(": what the worker could earn elsewhere", LABEL, MUTED)) \
            .arrange(RIGHT, buff=0.1)
        cond = MathTex("w^*", "-", "w_0", "=", r"\frac{w^*}{2}", font_size=50)
        twice = MathTex("w^*", "=", "2", "w_0", font_size=50, color=KEEP)
        nums = MathTex("w_0 = 2.50", r"\;\Rightarrow\;", "w^* = 5", font_size=50)
        coins = model("wage-stack", width=2.6, loop=False)
        example = Group(ill, root, outside, cond, nums, coins).arrange(DOWN, buff=0.25)
        twice.move_to(cond)
        example.move_to(algebra)
        third = st.place("full", Group(chart, Group(algebra, foc, solow, box, example, twice))
                         .arrange(RIGHT, buff=0.7))
        back = ax.plot(e, x_range=[3.2, 9, 0.05]).reverse_direction()       # paths for the dot
        to_star = ax.plot(e, x_range=[3.2, 5, 0.05])
        star = ax.c2p(5, e(5))

        b.step(third + [Create(ax), FadeIn(plot[1:]), FadeIn(head)], t=1.0,
               cue="What the firm cares about")
        b.step([Write(cost[1])], t=0.9, cue="the cost of a unit")
        b.step([Create(curve)], t=1.2, cue="Write e of w")
        b.step([MoveAlongPath(dot, curve)], t=1.4, cue="which rises with the wage")
        b.step([Write(cost[0]), Create(ray), FadeIn(slope)], t=1.0, cue="The firm minimises")
        b.step([Write(lhs)], t=1.0, cue="Differentiate with respect to w")
        b.step([MoveAlongPath(dot, back)], t=1.5, cue="using the quotient rule")
        b.step([Write(num), Create(bar)], t=1.4, cue="e of w, minus w")
        b.step([Write(den)], t=0.8, cue="all over e of w squared")
        b.step([Write(zero)], t=0.6, cue="Set it to zero")
        b.step([FadeToColor(VGroup(bar, den), GREY_D)], t=0.6, cue="The denominator is positive")
        b.step([Indicate(num, color=FOCUS)], t=0.8, cue="the numerator must vanish")
        b.step([Later(lambda: [TransformMatchingTex(num.copy(), foc, key_map={"-": "="}),
                               MoveAlongPath(dot, to_star)])], t=1.3,
               cue="e equals w times e prime")
        b.step([Flash(star, color=KEEP), Create(drop), Write(wstar), FadeToColor(ray, KEEP)], t=0.8)
        b.step([Later(lambda: [TransformMatchingTex(foc, solow)])], t=1.3,
               cue="Divide both sides by e")
        b.step([FadeIn(elast), Indicate(solow[0], color=FOCUS)], t=0.9, cue="The elasticity of effort")
        b.step([Create(box)], t=0.7, cue="equals one")
        b.step(st.show("title", title("The Solow condition", KEEP)), t=0.6,
               cue="This is the Solow condition")
        b.step([GrowArrow(pay), FadeIn(pay_cap)], t=0.8, cue="one per cent more pay")
        b.step([GrowArrow(more), FadeIn(more_cap)], t=0.8, cue="one per cent more effort")

        # ---- 4. the illustration, on the same chart: the best wage is twice the outside wage
        b.step([FadeOut(VGroup(head, cost, lhs, frac, zero, solow, box, elast)), FadeIn(ill),
                FadeIn(coins)], t=0.9, cue="An illustration")
        b.step([Write(root)], t=1.0, cue="Let effort be the square root")
        b.step([Write(w0), FadeIn(outside)], t=0.8, cue="where w nought is")
        b.step([Write(cond)], t=1.2, cue="The condition gives")
        b.step([Later(lambda: [TransformMatchingTex(cond, twice)])], t=1.0, cue="so the best wage")
        b.step([Run(coins, 0.0, 1.0)], t=1.5, cue="twice the outside wage")
        b.step([Write(nums[0]), Transform(w0, eq("2.50", 40, MUTED).move_to(w0))], t=0.8,
               cue="two dollars fifty")
        b.step([Write(nums[1:]), Transform(wstar, eq("5", 44, KEEP).move_to(wstar)),
                Flash(star, color=KEEP)], t=0.8, cue="the best wage is five")

        # ---- 5. what happened to turnover, and how it is read
        fell = bars([370, 54, 16], ["1913", "1914", "1915"], [BROKEN, KEEP, KEEP], height=3.7,
                    width=1.4, gap=1.0, shown=["370%", "54%", "16%"])
        head5 = text("labour turnover at Ford, per year", BODY).next_to(fell, UP, buff=0.45)
        mid = (fell.bar[0].get_corner(DR) + fell.bar[1].get_corner(DL)) / 2
        mark = DashedLine(mid, mid + UP * 2.6, color=FOCUS)
        mark_cap = text("January 1914:\nthe five dollar day", LABEL, FOCUS, line_spacing=0.8) \
            .next_to(mark.get_end(), RIGHT, buff=0.15)
        argue = VGroup(icon("user", 1.3, MUTED), text("?", 70, FOCUS), icon("user", 1.3, MUTED)) \
            .arrange(RIGHT, buff=0.25)
        motive = VGroup(argue, text("Ford's motive?", LABEL, GREY_A)).arrange(DOWN, buff=0.15)
        reading = VGroup(icon("book-2", 1.3, OBJ), text("Raff and Summers (1987)", BODY)) \
            .arrange(RIGHT, buff=0.3)
        name = text("an efficiency wage", 46, FOCUS)
        fifth = st.place("full", VGroup(VGroup(fell, head5, mark, mark_cap),
                                        VGroup(motive, reading, name).arrange(DOWN, buff=0.5))
                         .arrange(RIGHT, buff=1.0))

        def rise(i):
            return [GrowFromEdge(fell.bar[i], DOWN), FadeIn(fell.value[i]), FadeIn(fell.label[i])]

        b.step(fifth + st.clear("title") + [Create(fell.base), FadeIn(head5)] + rise(0), t=1.0,
               cue="And turnover fell")
        b.step(rise(1), t=1.0, cue="fifty-four per cent")
        b.step(rise(2), t=1.0, cue="sixteen per cent")
        b.step([Create(mark), FadeIn(mark_cap)], t=0.8)
        b.step([Create(argue[0]), Create(argue[2]), FadeIn(argue[1]), FadeIn(motive[1])], t=0.9,
               cue="Economists still argue")
        b.step([Create(reading[0]), FadeIn(reading[1])], t=0.8, cue="Raff and Summers")
        b.step([FadeIn(name, scale=1.2)], t=0.8, cue="an efficiency wage")

        # ---- 6. the point for today: the line and the wage are one decision
        line_ = actor("building-factory-2", "the line", 2.6, MUTED)
        dull = actor("repeat", "monotonous jobs", 2.6, MUTED)
        wage = actor("coins", "a high wage pays", 2.6, MUTED)
        chain = VGroup(line_, dull, wage).arrange(RIGHT, buff=2.0, aligned_edge=DOWN)
        made = [flow(line_, dull, colour=WHITE), flow(dull, wage, colour=WHITE)]
        tie = CurvedArrow(wage.pic.get_top() + UP * 0.2, line_.pic.get_top() + UP * 0.2, angle=1.1,
                          color=FOCUS, stroke_width=5)
        later = VGroup(icon("calendar", 1.1, MUTED),
                       text("incentive pay: Aulas 13 to 16", LABEL, GREY_A)).arrange(RIGHT, buff=0.25)
        sixth = st.place("full", VGroup(VGroup(chain, *made, tie), later).arrange(DOWN, buff=0.5))

        b.step(sixth + [Create(VGroup(line_.pic, dull.pic, wage.pic), lag_ratio=0.2),
                        FadeIn(line_.cap), FadeIn(dull.cap), FadeIn(wage.cap)], t=1.2,
               cue="But here is the point")
        b.step([FadeToColor(line_, OBJ), GrowArrow(made[0].arrow), FadeToColor(dull, OBJ)], t=0.9,
               cue="The line made the jobs monotonous")
        b.step([GrowArrow(made[1].arrow), FadeToColor(wage, OBJ)], t=0.9,
               cue="monotony made a high wage pay")
        b.step([Create(tie)], t=1.0, cue="The wage decision is not separate")
        b.step(st.show("title", title("A first complementarity", FOCUS))
               + [Circumscribe(VGroup(chain, tie), color=FOCUS, buff=0.2)], t=1.2,
               cue="our first sighting of a complementarity")
        b.step([Create(later[0]), FadeIn(later[1])], t=0.8, cue="Incentive pay comes back")
        b.run()


# ------------------------------------------------------------------ Act I (end) and Act II: GM

FS_KEYS = [("product", "car", "one model"), ("machines", "settings", "dedicated\nmachines"),
           ("pay", "currency-dollar", "the five\ndollar day"), ("parts", "puzzle", "parts\nin-house"),
           ("jobs", "repeat", "narrow\njobs"), ("process", "list-numbers", "the moving\nline")]
FS_POS = {"machines": (-4.2, 1.45), "product": (0, 1.45), "pay": (4.2, 1.45),
          "parts": (-4.2, -1.55), "jobs": (0, -1.55), "process": (4.2, -1.55)}
FS_LINKS = [("parts", "jobs", 0), ("machines", "product", 0), ("product", "jobs", 0),
            ("jobs", "process", 0), ("process", "pay", 0.35), ("pay", "process", 0.35)]


def fs_ring(size, tone, cap=True):
    """Ford's six choices on a 3 x 2 grid, joined by the arrows of the argument. Returns (nodes, links, group)."""
    k = size / 1.5
    nodes = {key: actor(ic, lab if cap else "", size, tone) for key, ic, lab in FS_KEYS}
    for key, a in nodes.items():
        a.move_to(np.array([FS_POS[key][0] * k, FS_POS[key][1] * k, 0]))
    def joined(a, b, arc):
        na, nb = nodes[a], nodes[b]
        if not cap or FS_POS[a][0] != FS_POS[b][0]:
            return flow(na, nb, "", FOCUS, arc=arc)
        # One above the other: the upper one's name lies between the two drawings, and an arrow
        # joining them ran straight through it. It runs beside the name instead; where two
        # arrows share a column (pay and the line), one goes down each side.
        upper, lower = (na, nb) if FS_POS[a][1] > FS_POS[b][1] else (nb, na)
        down = upper is na
        side = RIGHT if (arc == 0 or not down) else LEFT
        off = side * (max(upper.cap.width, upper.pic.width, lower.pic.width) / 2 + 0.3)
        top = np.array([upper.pic.get_x(), upper.pic.get_bottom()[1] + 0.25, 0]) + off
        bottom = np.array([lower.pic.get_x(), lower.pic.get_top()[1] - 0.25, 0]) + off
        return flow(top, bottom, "", FOCUS) if down else flow(bottom, top, "", FOCUS)
    links = [joined(a, b, arc) for a, b, arc in FS_LINKS]
    return nodes, links, VGroup(*nodes.values(), *links)


def gm_ladder(names, size=1.5, step=0.8, w=2.0):
    """Steps rising to the right, a car on each; returns (steps, cars, labels, group)."""
    steps = VGroup(*[Rectangle(width=w, height=step * (i + 1), color=MUTED, stroke_width=3,
                               fill_color=GREY_E, fill_opacity=0.5) for i in range(len(names))])
    steps.arrange(RIGHT, buff=0, aligned_edge=DOWN)
    cars = VGroup(*[icon("car", size * (0.75 + 0.13 * i), MUTED).next_to(s, UP, buff=0.12)
                    for i, s in enumerate(steps)])
    labels = VGroup(*[text(n, 24, GREY_A).move_to(s.get_top() + DOWN * 0.3)
                      for n, s in zip(names, steps)])
    return steps, cars, labels, VGroup(steps, cars, labels)


class BeatFordSystem(Scene):
    """Ford's six choices as one system: each props up the others. Four pictures, 116 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFordSystem")

        # ---- 1. six choices, then the arrows that tie them together
        n, ln, ring = fs_ring(1.5, MUTED)
        first = None
        ordr = ["product", "machines", "process", "jobs", "pay", "parts"]
        cues = ["Product: one model", "Machines: dedicated", "Process: the moving line",
                "Jobs: narrow", "Pay: high", "Parts: made in-house"]
        L = dict(zip([(a, b_) for a, b_, _ in FS_LINKS], ln))
        det = dict(product="any colour, so long\nas it is black", machines="one part of\none car",
                   process="one chassis,\nmoving", jobs="one motion,\nlearned in minutes",
                   pay="five dollars\na day", parts="every piece fits,\nno filing")
        det = {k: (text(v, 24, FOCUS, line_spacing=0.8).next_to(n[k].pic, UP, buff=0.15) if k in
                   ("machines", "product", "pay") else text(v, 24, FOCUS, line_spacing=0.8)
                   .next_to(n[k].cap, DOWN, buff=0.1)) for k, v in det.items()}
        first = st.place("full", VGroup(ring, *det.values()))

        b.step(first + [Create(VGroup(*[a.pic for a in n.values()]), lag_ratio=0.15),
                        *[FadeIn(a.cap) for a in n.values()]], t=1.4)
        b.step([Indicate(VGroup(*[a.cap for a in n.values()]), color=FOCUS)], t=0.9,
               cue="not as a list of good ideas")
        b.step([Circumscribe(ring, color=FOCUS)], t=1.0, cue="but as a system")
        b.step(st.show("title", title("An organisation: a point in a space of designs")), t=0.8,
               cue="Think of an organisation")
        b.step([Indicate(VGroup(*[a.pic for a in n.values()]), color=FOCUS)], t=0.9,
               cue="one coordinate for each")
        b.step([Flash(ring.get_center(), color=FOCUS)], t=1.0, cue="Ford chose a very particular point")
        for key, cue in zip(ordr, cues):
            b.step([FadeToColor(n[key], OBJ), FadeIn(det[key], shift=UP * 0.15),
                    Indicate(n[key].pic, color=FOCUS)], t=0.9, cue=cue)
            if key == "product":
                b.step([Indicate(n[key].pic, color=FOCUS)], t=0.8, cue="a customer could have a car painted")
                b.step([FadeToColor(n[key].pic, WHITE)], t=0.8, cue="so long as it was black")
            if key == "parts":
                b.step([Indicate(n[key].pic, color=FOCUS)], t=0.8, cue="so that every piece arrives exactly")
                b.step([FadeToColor(n[key].pic, OBJ)], t=0.8, cue="fits without filing")
        b.step(st.show("title", title("Read it from the bottom up")) + [Circumscribe(ring, color=FOCUS)],
               t=1.2, cue="read the table from the bottom up")
        flows = {k: stream(L[k].arrow, n=1, period=2.5, token=icon("coin", 0.4, FOCUS)) for k in L}
        b.step([FadeOut(d) for d in det.values()] + [FadeToColor(VGroup(*[a.pic for a in n.values()]), WHITE)],
               t=0.6)
        b.step([GrowArrow(L[("parts", "jobs")].arrow), FadeToColor(n["parts"], KEEP)] +
               st.add_to("full", flows[("parts", "jobs")]), t=0.9,
               cue="Parts that fit every time")
        b.step([GrowArrow(L[("machines", "product")].arrow), FadeToColor(n["machines"], KEEP)] + st.add_to("full", flows[("machines", "product")]),
               t=0.9, cue="Dedicated machines only pay")
        b.step([GrowArrow(L[("product", "jobs")].arrow), FadeToColor(n["product"], KEEP)] + st.add_to("full", flows[("product", "jobs")]),
               t=0.9, cue="One model is what makes")
        b.step([GrowArrow(L[("jobs", "process")].arrow), FadeToColor(n["jobs"], KEEP)] + st.add_to("full", flows[("jobs", "process")]), t=0.9,
               cue="Narrow jobs are what make")
        b.step([GrowArrow(L[("process", "pay")].arrow), FadeToColor(n["process"], KEEP)] + st.add_to("full", flows[("process", "pay")]), t=0.9,
               cue="The line makes the jobs monotonous")
        b.step([GrowArrow(L[("pay", "process")].arrow), FadeToColor(n["pay"], KEEP)] + st.add_to("full", flows[("pay", "process")]), t=0.9,
               cue="And the high wage only pays")
        b.step([Halt(f) for f in flows.values()] + [FadeToColor(n["jobs"], BROKEN)], t=0.7,
               cue="Take out any one row")
        b.step([FadeToColor(VGroup(n["product"], n["parts"], n["process"]), BROKEN)], t=1.0,
               cue="the others start to fail")

        # ---- 2. two ways to break it
        cars = VGroup(*[icon("car", 1.1, WHITE) for _ in range(3)]).arrange(RIGHT, buff=0.3)
        vol = bars([3, 1], ["built for:\none model", "three models"], [MUTED, BROKEN], height=2.4,
                   width=1.3, gap=1.0, shown=["full volume", "a third"])
        left = VGroup(text("three models", BODY, WHITE), cars, vol).arrange(DOWN, buff=0.35)
        wage = actor("currency-dollar", "the old wage", 1.6, MUTED)
        crowd = VGroup(*[icon("user", 0.8, MUTED) for _ in range(6)]).arrange_in_grid(rows=2, buff=0.15)
        loop = icon("repeat", 1.5, BROKEN)
        churn = text("a workforce that turns over\nalmost four times a year", LABEL, BROKEN,
                     line_spacing=0.8)
        right = VGroup(wage, VGroup(crowd, loop).arrange(RIGHT, buff=0.5), churn) \
            .arrange(DOWN, buff=0.4)
        second = st.place("full", VGroup(left, right).arrange(RIGHT, buff=1.4, aligned_edge=UP))

        b.step(second + st.clear("title") + [FadeIn(left[0]), Create(cars, lag_ratio=0.2)], t=1.2,
               cue="Give Ford three models")
        b.step([Create(vol.base), GrowFromEdge(vol.bar[0], DOWN), FadeIn(vol.value[0]),
                FadeIn(vol.label[0])], t=1.0, cue="each set of dedicated machines")
        b.step([GrowFromEdge(vol.bar[1], DOWN), FadeIn(vol.value[1]), FadeIn(vol.label[1])],
               t=1.0, cue="at a third of")
        b.step([Create(wage.pic), FadeIn(wage.cap), Create(crowd, lag_ratio=0.1)], t=1.0,
               cue="Pay the old wage")
        b.step([Create(loop), FadeIn(churn), FadeToColor(crowd, BROKEN)], t=1.0,
               cue="a workforce that turns over")

        # ---- 3. the name
        n3, ln3, ring3 = fs_ring(1.0, KEEP, cap=False)
        frame = SurroundingRectangle(ring3, color=KEEP, buff=0.3, stroke_width=4)
        name = text("a coherent system", HEAD, KEEP)
        best = text("each choice the best response to all the others", BODY, GREY_A)
        third = st.place("full", VGroup(VGroup(ring3, frame), name, best).arrange(DOWN, buff=0.4))

        b.step(third + [Create(VGroup(*[a.pic for a in n3.values()]), lag_ratio=0.1),
                        *[GrowArrow(k.arrow) for k in ln3]], t=1.2, cue="Here is the name")
        b.step([FadeIn(name, shift=UP * 0.2), Create(frame)], t=0.9, cue="a coherent system")
        b.step([FadeIn(best)], t=0.9, cue="the best response to all")

        # ---- 4. what it was an answer to
        buyers = VGroup(*[icon("user", 0.9, MUTED) for _ in range(18)]).arrange_in_grid(rows=3, buff=0.15)
        car = actor("car", "any car, as cheaply as possible", 1.8, OBJ)
        want = flow(buyers, car, "", OBJ)
        ask = text("What happens to a perfect answer\nwhen the question changes?", HEAD, FOCUS,
                   line_spacing=0.8)
        fourth = st.place("full", VGroup(VGroup(buyers, want, car).arrange(RIGHT, buff=1.0),
                                         ask).arrange(DOWN, buff=0.6))

        b.step(fourth + st.clear("title") + [Create(buyers, lag_ratio=0.04)], t=1.2,
               cue="millions of first-time buyers")
        b.step([FadeToColor(buyers, WHITE), GrowArrow(want.arrow), Create(car.pic),
                FadeIn(car.cap)] + st.add_to("full", stream(want.arrow, n=3, period=3,
                                                              token=icon("coin", 0.45, FOCUS))), t=1.0,
               cue="a car, any car")
        b.step([FadeIn(ask, shift=UP * 0.2)], t=1.0, cue="So here is the next question")
        b.step([Indicate(ask, color=FOCUS)], t=0.9, cue="when the question changes")
        b.run()


class BeatGMFacts(Scene):
    """Replacement buyers, Sloan's three answers, Ford's six months, the 1940 shares. Six pictures, 117 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatGMFacts")

        def rise(chart, i):
            return [GrowFromEdge(chart.bar[i], DOWN), FadeIn(chart.value[i]), FadeIn(chart.label[i])]

        # ---- 1. 1921: the market shares
        s21 = bars([55, 11], ["the Model T\nalone", "all GM brands\ntogether"], [OBJ, KEEP],
                   height=4.0, width=2.2, gap=2.6, shown=["55%", "11%"])
        head = text("share of the American car market, 1921", BODY).next_to(s21, UP, buff=0.4)
        first = st.place("full", VGroup(head, s21).arrange(DOWN, buff=0.4))

        b.step(first + st.show("title", title("By the 1920s, the question had changed"))
               + [Create(s21.base), FadeIn(head)], t=1.0)
        b.step([Indicate(head, color=FOCUS)], t=0.8, cue="But look first at where General Motors")
        b.step(rise(s21, 0), t=1.0, cue="the Model T alone held")
        b.step(rise(s21, 1), t=1.0, cue="All of GM's brands together")
        b.step([Indicate(s21.bar[1], color=FOCUS)], t=0.8, cue="eleven per cent")

        # ---- 2. the replacement buyer
        her = actor("user", "a replacement buyer", 3.0, MUTED)
        old = actor("car", "her old car", 3.0, MUTED)
        new = actor("car", "the new one", 3.0, OBJ)
        pay = flow(old, new, "pays for the difference", FOCUS)
        diff = VGroup(*[text(w, HEAD, FOCUS) for w in ("more comfort", "more power", "more style")]) \
            .arrange(RIGHT, buff=0.9)
        row = VGroup(her, old, pay, new).arrange(RIGHT, buff=1.2)
        second = st.place("full", VGroup(row, diff).arrange(DOWN, buff=0.7))

        b.step(second + st.clear("title") + [Create(VGroup(her.pic, old.pic, new.pic), lag_ratio=0.2),
                                             FadeIn(her.cap), FadeIn(old.cap), FadeIn(new.cap)],
               t=1.2, cue="A growing share of buyers")
        b.step([Indicate(old.pic, color=FOCUS)], t=0.8, cue="already owned a car")
        b.step([FadeToColor(old, OBJ)], t=0.6, cue="They were not buying their first car")
        b.step([FadeToColor(her, WHITE)], t=0.6, cue="They were replacing one")
        b.step([Indicate(her.pic, color=FOCUS)], t=0.8, cue="Think about what a replacement")
        b.step([Indicate(old.pic, color=FOCUS)], t=0.8, cue="She already has transportation")
        b.step([GrowArrow(pay.arrow), FadeIn(pay.cap), FadeToColor(new, OBJ)], t=1.0,
               cue="the difference between her old car")
        for w, cue in zip(diff, ("more comfort", "more power", "more style")):
            b.step([FadeIn(w, shift=UP * 0.2)], t=0.6, cue=cue)
        b.step([Indicate(new.pic, color=FOCUS)], t=0.9, cue="a car that is different")

        # ---- 3. Sloan's three answers
        names = ["Chevrolet", "Oakland", "Oldsmobile", "Buick", "Cadillac"]
        steps, cars, labels, ladder = gm_ladder(names)
        cap = text("a car for every purse and purpose", LABEL, FOCUS)
        yr = actor("calendar-repeat", "a new model\nevery year", 2.0, MUTED)
        credit = actor("credit-card", "1919: GM's own\nfinance company", 2.0, MUTED)
        side = VGroup(yr, credit).arrange(DOWN, buff=0.6)
        crowd = VGroup(*[icon("user", 0.5, MUTED) for _ in range(8)]).arrange(RIGHT, buff=0.1)
        bigger = text("a bigger market", LABEL, KEEP)
        left = VGroup(VGroup(ladder, cap).arrange(DOWN, buff=0.4), VGroup(crowd, bigger)
                      .arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.4)
        third = st.place("full", VGroup(left, side).arrange(RIGHT, buff=1.0))

        b.step(third + st.show("title", title("General Motors, under Alfred Sloan")) +
               [Create(steps, lag_ratio=0.2), Create(yr.pic), FadeIn(yr.cap), Create(credit.pic),
                FadeIn(credit.cap)], t=1.2, cue="General Motors, under Alfred Sloan")
        b.step([Indicate(steps, color=FOCUS)], t=0.9, cue="a ladder of brands")
        b.step([Create(cars[0]), FadeIn(labels[0])], t=0.7, cue="from Chevrolet")
        b.step([Create(cars[1:], lag_ratio=0.3), FadeIn(labels[1:]), FadeToColor(cars, OBJ)],
               t=1.5, cue="to Cadillac at the top")
        b.step([FadeIn(cap, shift=UP * 0.2)], t=0.9, cue="a car for every purse")
        b.step([Circumscribe(cap, color=FOCUS)], t=0.9, cue="and purpose")
        b.step([FadeToColor(yr, OBJ)], t=0.9,
               cue="a new model every year")
        b.step([Indicate(yr.pic, color=FOCUS)], t=0.9, cue="so that style itself")
        b.step([FadeToColor(credit, OBJ)], t=0.9, cue="Third, credit")
        b.step([Indicate(credit.pic, color=FOCUS)], t=0.9, cue="In 1919 GM set up")
        b.step([Indicate(credit.cap, color=FOCUS)], t=0.9, cue="pay in instalments")
        b.step([Create(crowd, lag_ratio=0.1)], t=1.0, cue="Credit brought in buyers")
        b.step([Indicate(crowd, color=FOCUS)], t=0.8, cue="who could not pay")
        b.step([FadeIn(bigger, shift=UP * 0.2), FadeToColor(crowd, KEEP)], t=0.8,
               cue="It made the market bigger")

        # ---- 4. 1927: six months without a car to sell
        months = VGroup(*[VGroup(Rectangle(width=0.95, height=0.95, color=MUTED, stroke_width=3,
                                           fill_color=GREY_E, fill_opacity=0.5),
                                  text(m, 24, GREY_A)) for m in "JFMAMJJASOND"])
        for m in months:
            m[1].move_to(m[0])
        months.arrange(RIGHT, buff=0)
        halt = months[4:10]
        stopped = text("production stopped: retooling for the Model A", BODY, BROKEN)
        six = text("six months without a car to sell", HEAD, BROKEN)
        t_icon = actor("car", "the Model T", 2.6, MUTED)
        a_icon = actor("car", "the Model A", 2.6, OBJ)
        swap = flow(t_icon, a_icon, "1927", FOCUS)
        fourth = st.place("full", VGroup(VGroup(t_icon, swap, a_icon).arrange(RIGHT, buff=1.2),
                                         months, stopped, six).arrange(DOWN, buff=0.45))

        b.step(fourth + st.show("title", title("1927: Ford gives up the Model T"))
               + [Create(t_icon.pic), FadeIn(t_icon.cap), Create(months, lag_ratio=0.05)], t=1.2,
               cue="Ford held on to the Model T")
        b.step([GrowArrow(swap.arrow), FadeIn(swap.cap), Create(a_icon.pic), FadeIn(a_icon.cap)],
               t=1.0, cue="In 1927 it finally gave up")
        b.step([FadeToColor(halt, BROKEN), FadeIn(stopped)], t=1.2,
               cue="production stopped from May until November")
        b.step([Indicate(stopped, color=FOCUS)], t=0.8, cue="while the plants were retooled")
        b.step([FadeIn(six, shift=UP * 0.2)], t=0.9, cue="Six months without")

        # ---- 5. 1940
        s40 = bars([45, 16], ["General Motors", "Ford"], [KEEP, OBJ], height=4.0, width=2.2, gap=2.6,
                   shown=["45%", "16%"])
        head40 = text("share of the market, 1940 (Milgrom and Roberts)", BODY)
        fifth = st.place("full", VGroup(head40, s40).arrange(DOWN, buff=0.4))

        b.step(fifth + st.clear("title") + [Create(s40.base), FadeIn(head40)], t=1.0,
               cue="And by the end of the 1920s")
        b.step(rise(s40, 0), t=1.0, cue="By 1940")
        b.step([Indicate(s40.bar[0], color=FOCUS)], t=0.8, cue="forty-five per cent of the market")
        b.step(rise(s40, 1), t=1.0, cue="and Ford sixteen")

        # ---- 6. a different question
        cheaper = actor("car", "a cheaper\nModel T", 3.2, MUTED)
        no = icon("x", 3.2, BROKEN)
        diffb = actor("users", "buyers who care\nabout difference", 3.2, OBJ)
        bigm = actor("users", "a bigger market", 3.2, KEEP)
        ask = text("How many models should a firm make?", HEAD, FOCUS)
        sixth = st.place("full", VGroup(VGroup(cheaper, diffb, bigm).arrange(RIGHT, buff=1.5), ask)
                         .arrange(DOWN, buff=0.7))

        no.move_to(cheaper.pic)
        b.step(sixth + [Create(VGroup(cheaper.pic, diffb.pic, bigm.pic), lag_ratio=0.2),
                        FadeIn(cheaper.cap), FadeIn(diffb.cap), FadeIn(bigm.cap)], t=1.2,
               cue="Notice what did not happen")
        b.step([FadeToColor(cheaper, WHITE)], t=0.6, cue="building the Model T more cheaply")
        b.step([Create(no)], t=0.7, cue="Nobody could")
        b.step([Indicate(diffb.pic, color=FOCUS)], t=0.8, cue="answering a different question")
        b.step([FadeToColor(diffb, OBJ)], t=0.9, cue="Buyers who care about difference")
        b.step([FadeToColor(bigm, KEEP)], t=0.9, cue="and a bigger market")
        b.step([Circumscribe(VGroup(diffb, bigm), color=FOCUS)], t=0.9, cue="keep those two changes")
        b.step([Indicate(bigm.pic, color=FOCUS)], t=0.8, cue="To see what they do")
        b.step([FadeIn(ask, shift=UP * 0.2)], t=0.9, cue="How many models should a firm make")
        b.run()


def tangent(ax, f, df, n, half=0.9):
    """A short tangent segment of f at n, in axes ax."""
    return Line(ax.c2p(n - half, f(n) - df(n) * half), ax.c2p(n + half, f(n) + df(n) * half),
                color=FOCUS, stroke_width=5)


class BeatVariety(Scene):
    """The simple model: price, profit, the optimum n* = aq/F and the corner. Three pictures, 127 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatVariety")

        # ---- 1. set-up: the firm, its models, what buyers pay
        firm = actor("building-factory-2", "the firm", 1.9, MUTED)
        buyers = actor("users", "buyers", 1.9, MUTED)
        sell = flow(firm, buyers, "q cars a year", OBJ)
        models = VGroup(*[VGroup(icon("car", 0.85, MUTED), text("F", LABEL, FOCUS))
                          .arrange(DOWN, buff=0.08) for _ in range(4)]).arrange(RIGHT, buff=0.35)
        mcap = text("n models (at least one), each with a fixed cost F", LABEL, GREY_A)
        left = VGroup(VGroup(firm, sell, buyers).arrange(RIGHT, buff=1.0), models, mcap) \
            .arrange(DOWN, buff=0.35)
        ax1, pan1 = axes_panel([0, 8, 1], [0, 4, 1], "number of models, n", "price buyers pay",
                               width=4.6, height=3.0)
        pcurve = ax1.plot(lambda n: 1.2 + 1.1 * np.log(n), x_range=[1, 7.8], color=OBJ, stroke_width=5)
        price = MathTex(r"p(n)", "=", r"\bar p", "+", r"a\,\ln n", font_size=44)
        acap = text("a: how much buyers care about\nfinding the right car", LABEL, GREY_A,
                    line_spacing=0.8)
        right = VGroup(pan1, price, acap).arrange(DOWN, buff=0.3)
        first = st.place("full", VGroup(left, right).arrange(RIGHT, buff=0.8))

        b.step(first + st.show("title", title("A deliberately simple model")) +
               [Create(firm.pic), FadeIn(firm.cap), Create(buyers.pic), FadeIn(buyers.cap)],
               t=1.2)
        b.step([Indicate(firm.pic, color=FOCUS)], t=0.8, cue="of one firm's decision")
        b.step([GrowArrow(sell.arrow), FadeIn(sell.cap)], t=0.9, cue="sells q cars a year")
        b.step([Create(models[0][0]), FadeIn(models[0][1]), FadeIn(mcap)], t=0.9,
               cue="the number of different models")
        b.step([Create(VGroup(*[m[0] for m in models[1:]]), lag_ratio=0.3),
                *[FadeIn(m[1]) for m in models[1:]]], t=1.0, cue="Every model has a fixed cost")
        b.step([Indicate(models, color=FOCUS)], t=0.8, cue="Its own design")
        b.step([FadeToColor(models, OBJ)], t=0.8, cue="its own dies and tooling")
        b.step([Indicate(buyers.pic, color=FOCUS), Create(ax1)], t=1.0, cue="More models means")
        b.step([Write(price[:3])], t=0.9, cue="Write the price as p bar")
        b.step([Write(price[3:]), Create(pcurve)], t=1.2, cue="the natural log of n")
        b.step([FadeIn(acap)], t=0.8, cue="The parameter a measures")
        b.step([Indicate(price[4], color=FOCUS)], t=0.8, cue="how much buyers care")
        b.step([Indicate(pcurve, color=FOCUS)], t=1.0, cue="each extra model adds less")

        # ---- 2. profit, its derivative, the maximum, the corner
        ax, panel2 = axes_panel([0, 10, 1], [-60, 50, 25], "number of models, n",
                                "profit (illustrative)", width=5.4, height=4.1)
        pi = lambda n: 100 * np.log(n) - 25 * n
        dpi = lambda n: 100 / n - 25
        curve = ax.plot(pi, x_range=[1, 10], color=OBJ, stroke_width=5)
        dot = Dot(ax.c2p(1.6, pi(1.6)), color=FOCUS, radius=0.11)
        tan = tangent(ax, pi, dpi, 1.6)
        topn = DashedLine(ax.c2p(4, -60), ax.c2p(4, pi(4)), color=KEEP)
        nlab = eq("n^*", 40, KEEP).next_to(ax.c2p(4, -60), DOWN, buff=0.1)
        top = Dot(ax.c2p(4, pi(4)), color=KEEP, radius=0.13)
        low = ax.plot(lambda n: 20 * np.log(n) - 25 * n, x_range=[1, 2.4], color=BROKEN, stroke_width=5)
        corner = Dot(ax.c2p(1, -25), color=BROKEN, radius=0.13)
        lines = [MathTex(r"\Pi(n)=q\,(\bar p+a\ln n-c)-nF", font_size=38),
                 MathTex(r"\Pi'(n)=\frac{qa}{n}-F", font_size=38),
                 MathTex(r"\frac{qa}{n^*}=F", font_size=38),
                 MathTex("n^*", "=", r"\frac{a\,q}{F}", font_size=46, color=KEEP),
                 MathTex(r"\Pi''(n)=-\frac{qa}{n^2}<0", font_size=38),
                 MathTex(r"\frac{aq}{F}\le 1\ \Rightarrow\ \Pi'(1)\le 0\ \Rightarrow\ n^*=1",
                         font_size=38, color=BROKEN)]
        algebra = VGroup(*lines).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        second = st.place("full", VGroup(panel2, algebra).arrange(RIGHT, buff=0.7))

        b.step(second + st.clear("title") + [Create(ax), Write(lines[0])], t=1.2,
               cue="Profit, capital pi of n")
        b.step([Indicate(lines[0], color=FOCUS)], t=0.8, cue="times the margin")
        b.step([Create(curve)], t=1.3, cue="minus n times F")
        b.step([FadeIn(dot), Create(tan)], t=1.0, cue="Differentiate with respect to n")
        b.step([Indicate(lines[0], color=FOCUS)], t=0.8, cue="The constants vanish")
        b.step([Indicate(curve, color=FOCUS)], t=0.8, cue="the derivative of log n")
        b.step([Write(lines[1])], t=1.0, cue="So capital pi prime")
        b.step([dot.animate.move_to(ax.c2p(4, pi(4))), Transform(tan, tangent(ax, pi, dpi, 4))],
               t=1.4, cue="Set it to zero")
        b.step([Write(lines[2]), Create(topn), FadeIn(nlab)], t=1.0, cue="q a over n star equals F")
        b.step([Indicate(lines[2], color=FOCUS)], t=0.8, cue="Multiply both sides")
        b.step([Write(lines[3]), FadeIn(top, scale=2)], t=1.1, cue="The number of models is n star")
        b.step([Indicate(lines[3][2], color=FOCUS)], t=0.8, cue="equals a q over F")
        b.step([Write(lines[4])], t=1.0, cue="The second derivative")
        b.step([Indicate(curve, color=FOCUS)], t=1.0, cue="the profit curve is concave")
        b.step([Flash(top, color=KEEP)], t=0.8, cue="the turning point is the top")
        b.step([FadeOut(dot), FadeOut(tan), Create(low)], t=1.2, cue="The firm cannot make fewer")
        b.step([Write(lines[5])], t=1.2, cue="If a q over F is less than one")
        b.step([Indicate(lines[5], color=FOCUS)], t=0.8, cue="the derivative at n equals one")
        b.step([Indicate(low, color=FOCUS)], t=0.8, cue="is already negative")
        b.step([Indicate(lines[5], color=FOCUS)], t=0.8, cue="Every extra model loses money")
        b.step([FadeIn(corner, scale=2.5)], t=0.8, cue="the best you can do is the corner")
        b.step([Indicate(lines[3], color=FOCUS)], t=0.9, cue="Read the formula out loud")
        b.step([Indicate(lines[3][2], color=FOCUS)], t=1.0, cue="the taste for variety")
        b.step([Indicate(lines[3], color=FOCUS)], t=0.8, cue="the fixed cost of a model")

        # ---- 3. Ford's world
        buy = actor("users", "first-time buyers:\na close to zero", 2.0, MUTED)
        mach = actor("settings", "dedicated machines:\nF enormous", 2.0, MUTED)
        chart = bars([0.12, 1], ["a q / F", "the corner:\none"], [BROKEN, MUTED], height=2.4,
                     width=1.3, gap=1.1, shown=["far below one", "one"])
        one = actor("car", "one model:\nthe corner solution", 2.0, MUTED)
        third = st.place("full", VGroup(VGroup(buy, mach).arrange(RIGHT, buff=1.6),
                                        VGroup(chart, one).arrange(RIGHT, buff=1.8, aligned_edge=DOWN))
                         .arrange(DOWN, buff=0.6))

        b.step(third + [Create(VGroup(buy.pic, mach.pic, one.pic), lag_ratio=0.2), FadeIn(buy.cap),
                        FadeIn(mach.cap), FadeIn(one.cap), Create(chart.base)], t=1.0)
        b.step([FadeToColor(buy, OBJ), Indicate(buy.pic, color=FOCUS)], t=0.9, cue="First-time buyers who wanted")
        b.step([FadeToColor(mach, OBJ), Indicate(mach.pic, color=FOCUS)], t=0.9, cue="Dedicated machines: F enormous")
        b.step([GrowFromEdge(chart.bar[1], DOWN), FadeIn(chart.value[1]),
                FadeIn(chart.label[1])], t=1.0, cue="a q over F is far below one")
        b.step([GrowFromEdge(chart.bar[0], DOWN), FadeIn(chart.value[0]), FadeIn(chart.label[0])],
               t=1.0)
        b.step([FadeToColor(one, KEEP)], t=1.0,
               cue="Ford's one model was not a whim")
        b.step([Indicate(one.pic, color=FOCUS)], t=0.9, cue="It was the corner solution")
        b.run()


class BeatVarietyStatics(Scene):
    """Comparative statics of n*, the three firms on one axis, the cross-derivative. Four pictures, 118 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatVarietyStatics")

        # ---- 1. three derivatives, then logs
        spec = [("palette", "taste for variety, a", r"\frac{\partial n^*}{\partial a}=\frac{q}{F}", "arrow-up", KEEP),
                ("users", "size of the market, q", r"\frac{\partial n^*}{\partial q}=\frac{a}{F}", "arrow-up", KEEP),
                ("settings", "fixed cost of a model, F", r"\frac{\partial n^*}{\partial F}=-\frac{aq}{F^2}",
                 "arrow-down", BROKEN)]
        acts = [actor(ic, lab, 2.0, MUTED) for ic, lab, _, _, _ in spec]
        eqs = [MathTex(t, font_size=44) for _, _, t, _, _ in spec]
        arrows = [icon(ar, 1.1, tone) for _, _, _, ar, tone in spec]
        ten = [text(w, BODY, tone) for w, tone in (("+10% a:\n+10% models", KEEP), ("+10% q:\n+10% models", KEEP),
                                                  ("-10% F:\n+10% models", KEEP))]
        cols = VGroup(*[VGroup(a, e, ar, t).arrange(DOWN, buff=0.3)
                        for a, e, ar, t in zip(acts, eqs, arrows, ten)]).arrange(RIGHT, buff=0.9)
        logs = MathTex(r"\ln n^*", "=", r"\ln a", "+", r"\ln q", "-", r"\ln F", font_size=54, color=FOCUS)
        one = text("every elasticity is one in size", BODY, FOCUS)
        first = st.place("full", VGroup(cols, VGroup(logs, one).arrange(RIGHT, buff=0.8)).arrange(DOWN, buff=0.5))

        b.step(first + st.show("title", title("Let the world move"))
               + [Create(VGroup(*[a.pic for a in acts]), lag_ratio=0.2), *[FadeIn(a.cap) for a in acts]], t=1.2)
        for i, cue in enumerate(("With respect to a", "With respect to q", "With respect to F")):
            b.step([FadeToColor(acts[i], OBJ), Write(eqs[i]), FadeIn(arrows[i], shift=UP * 0.2)], t=1.0, cue=cue)
        b.step([Indicate(arrows[2], color=FOCUS)], t=0.8, cue="Negative")
        b.step([Write(logs[:3]), Indicate(cols, color=FOCUS)], t=1.0, cue="Take logs")
        b.step([Indicate(acts[0].pic, color=FOCUS)], t=0.6, cue="equals log a")
        b.step([Write(logs[3:5]), Indicate(acts[1].pic, color=FOCUS)], t=0.6, cue="plus log q")
        b.step([Write(logs[5:]), Indicate(acts[2].pic, color=FOCUS)], t=0.8, cue="minus log F")
        b.step([FadeIn(one), Indicate(arrows[0], color=FOCUS), Indicate(arrows[1], color=FOCUS),
                Indicate(arrows[2], color=FOCUS)], t=0.8, cue="Every elasticity is one in size")
        for i, cue in enumerate(("Ten per cent more taste for variety", "or ten per cent more market",
                                 "A ten per cent cut in the cost")):
            b.step([FadeIn(ten[i], shift=UP * 0.2)], t=0.8, cue=cue)

        # ---- 2. numbers
        pars = VGroup(eq("a=2", 54, WHITE), eq("q=50", 54, WHITE), eq("F=25", 54, WHITE)).arrange(DOWN, buff=0.4)
        half = eq("F=12.5", 54, FOCUS).move_to(pars[2])
        ch = bars([4, 8], ["F = 25", "F = 12.5"], [MUTED, KEEP], height=3.8, width=1.8, gap=2.0,
                  shown=[eq("n^*=4", 44, MUTED), eq("n^*=8", 44, KEEP)])
        second = st.place("full", VGroup(pars, ch).arrange(RIGHT, buff=2.0))
        b.step(second + [Write(pars[0]), Create(ch.base)], t=1.0, cue="With a equal to two")
        b.step([Write(pars[1])], t=0.8, cue="q equal to fifty")
        b.step([Write(pars[2])], t=0.8, cue="F equal to twenty-five")
        b.step([Create(ch.base), GrowFromEdge(ch.bar[0], DOWN), FadeIn(ch.value[0]), FadeIn(ch.label[0])],
               t=1.0, cue="n star is four")
        b.step([Transform(pars[2], half)], t=0.9, cue="Halve F")
        b.step([GrowFromEdge(ch.bar[1], DOWN), FadeIn(ch.value[1]), FadeIn(ch.label[1])], t=1.0,
               cue="doubles to eight")

        # ---- 3. the three firms on one axis aq/F
        firms = [actor("car", "Ford", 1.5, MUTED), actor("building-skyscraper", "GM", 1.5, MUTED),
                 actor("building-factory-2", "Toyota", 1.5, MUTED)]
        tracks = [Line(ORIGIN, RIGHT * 7.5, color=MUTED, stroke_width=5) for _ in firms]
        rows = VGroup(*[VGroup(f, t).arrange(RIGHT, buff=0.7) for f, t in zip(firms, tracks)]) \
            .arrange(DOWN, buff=0.8, aligned_edge=LEFT)
        T = lambda i, fr: tracks[i].point_from_proportion(fr)
        thr = DashedLine(T(0, 0.55) + UP * 1.1, T(2, 0.55) + DOWN * 0.9, color=FOCUS)
        axis = eq(r"\frac{aq}{F}=1", 40, FOCUS).next_to(thr, UP, buff=0.12)
        corner = text("the corner:\nn* = 1", LABEL, BROKEN, line_spacing=0.8).next_to(T(0, 0.25) + UP * 1.1, UP, buff=0.0)
        beyond = text("more models", LABEL, KEEP).move_to(T(0, 0.8) + UP * 1.1)
        dots = [Dot(T(0, 0.2), color=OBJ, radius=0.15), Dot(T(1, 0.2), color=OBJ, radius=0.15),
                Dot(T(2, 0.05), color=OBJ, radius=0.15)]
        moves = [Arrow(T(1, 0.2), T(1, 0.85), color=KEEP, buff=0.2), Arrow(T(2, 0.05), T(2, 0.85), color=KEEP, buff=0.2)]
        mlab = [text("a up, q up", LABEL, KEEP).next_to(moves[0], UP, buff=0.08),
                text("F down: cheap, fast changeovers", LABEL, KEEP).next_to(moves[1], UP, buff=0.08)]
        qs = text("small market: q small", LABEL, GREY_A).next_to(dots[2], DOWN, buff=0.25, aligned_edge=LEFT)
        third = st.place("full", VGroup(rows, thr, axis, corner, beyond, *dots, *moves, *mlab, qs))
        b.step(third + [Create(VGroup(*[f.pic for f in firms]), lag_ratio=0.2), *[FadeIn(f.cap) for f in firms],
                        *[Create(t) for t in tracks], Create(thr), FadeIn(axis), FadeIn(dots[0]),
                        FadeIn(corner)], t=1.4,
               cue="Put the three firms on that table")
        b.step([FadeIn(dots[1]), FadeToColor(firms[1], OBJ)], t=0.8, cue="The 1920s raised a")
        b.step([Indicate(firms[1].pic, color=FOCUS)], t=0.8, cue="through replacement buyers")
        b.step([Indicate(firms[1].pic, color=FOCUS)], t=0.8, cue="through credit")
        b.step([GrowArrow(moves[0]), dots[1].animate.move_to(T(1, 0.85)), FadeIn(mlab[0]), FadeIn(beyond)],
               t=1.4, cue="crossed one")
        b.step([Flash(dots[1], color=KEEP)], t=0.8, cue="That is GM's ladder")
        b.step([FadeIn(dots[2]), FadeToColor(firms[2], OBJ)], t=0.9, cue="Now Toyota, after the war")
        b.step([FadeIn(qs)], t=0.8, cue="Its market was small")
        b.step([Flash(dots[2], color=BROKEN)], t=0.8, cue="so q was small")
        b.step([Indicate(dots[2], color=FOCUS)], t=0.9, cue="should make very few models")
        b.step([Indicate(firms[2].pic, color=FOCUS)], t=0.9, cue="many different vehicles")
        b.step([GrowArrow(moves[1]), dots[2].animate.move_to(T(2, 0.85)), FadeIn(mlab[1])], t=1.6,
               cue="attack the denominator")
        b.step([Indicate(rows, color=FOCUS)], t=1.0, cue="So the same formula orders")
        b.step([Flash(dots[0], color=BROKEN), FadeToColor(firms[0], OBJ)], t=0.6, cue="Ford sits at the corner")
        b.step([Indicate(mlab[0], color=FOCUS)], t=0.6, cue="GM rides a and q")
        b.step([Indicate(mlab[1], color=FOCUS)], t=0.6, cue="Toyota cuts F")

        # ---- 4. the cross-derivative
        ax, panel = axes_panel([0, 8, 1], [-30, 130, 40], "number of models, n", "marginal profit of a model (illustrative)",
                               width=6.0, height=4.4)
        lo = ax.plot(lambda n: 100 / n - 25, x_range=[1, 8], color=MUTED, stroke_width=5)
        hi = ax.plot(lambda n: 150 / n - 25, x_range=[1, 8], color=OBJ, stroke_width=5)
        llo = text("lower a", LABEL, MUTED).next_to(ax.c2p(7, 100 / 7 - 25), DOWN, buff=0.15)
        lhi = text("higher a", LABEL, OBJ).next_to(ax.c2p(5, 150 / 5 - 25), UP, buff=0.15)
        gap = DoubleArrow(ax.c2p(2.5, 100 / 2.5 - 25), ax.c2p(2.5, 150 / 2.5 - 25), buff=0.03, color=KEEP,
                          stroke_width=5, tip_length=0.2)
        glab = eq(r"\frac{q}{n}", 40, KEEP).next_to(gap, RIGHT, buff=0.15)
        mp = MathTex(r"\frac{\partial \Pi}{\partial n}=\frac{qa}{n}-F", font_size=46)
        cross = MathTex(r"\frac{\partial^2\Pi}{\partial n\,\partial a}=\frac{q}{n}>0", font_size=52, color=KEEP)
        keep = text("a choice whose return rises\nwith another variable", BODY, FOCUS, line_spacing=0.8)
        fourth = st.place("full", VGroup(VGroup(panel, lo, hi, llo, lhi, gap, glab),
                                         VGroup(mp, cross, keep).arrange(DOWN, buff=0.6)).arrange(RIGHT, buff=0.8))
        b.step(fourth + st.clear("title") + [Create(ax)], t=1.2, cue="One more derivative")
        b.step([Write(mp), Create(lo), FadeIn(llo)], t=1.2, cue="Take the marginal profit")
        b.step([Create(hi), FadeIn(lhi)], t=1.2, cue="with respect to a")
        b.step([Write(cross), GrowArrow(gap), FadeIn(glab)], t=1.2, cue="You get q over n")
        b.step([Indicate(cross, color=FOCUS)], t=0.8, cue="Positive")
        b.step([Indicate(hi, color=FOCUS)], t=0.9, cue="The extra profit from one more model")
        b.step([FadeIn(keep, shift=UP * 0.2)], t=0.9, cue="A choice whose return rises")
        b.step(st.show("title", title("Keep that sign: in Act Four it gets a name", FOCUS)), t=0.8,
               cue="Keep that sign")
        b.run()


class BeatMForm(Scene):
    """Ford's single command, GM's multidivisional form, and why variety and divisions go together. Six pictures, 136 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMForm")
        names = ["Chevrolet", "Oakland", "Oldsmobile", "Buick", "Cadillac"]

        # ---- 1. Ford's chart, then five brands (everything laid out by hand, all inside the group)
        boxes = VGroup(*[VGroup(Rectangle(width=1.5, height=1.0, color=MUTED, stroke_width=3),
                                icon("building-factory" if i == 0 else "man", 0.7, MUTED)) for i in range(5)])
        for i, bx in enumerate(boxes):
            bx[1].move_to(bx[0])
            bx.move_to(np.array([-5.0 + 1.55 * i, -1.8 + 0.85 * i, 0]))
        links = VGroup(*[Line(boxes[i].get_top() + RIGHT * 0.3, boxes[i + 1].get_left() + DOWN * 0.1, color=MUTED)
                         for i in range(4)])
        pres = actor("user", "the president", 2.6, MUTED).move_to(np.array([1.6, 1.5, 0]))
        up = flow(boxes[4], pres, "", OBJ)
        car = actor("car", "one model", 2.6, OBJ).move_to(np.array([5.0, -0.2, 0]))
        brands = VGroup(*[VGroup(icon("car", 0.8, OBJ), text(n, 26, GREY_A)).arrange(RIGHT, buff=0.2)
                          for n in names]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        brands.move_to(np.array([4.9, -0.1, 0]))
        asks = [Arrow(br[0].get_left(), pres.get_right() + DOWN * 0.4, color=OBJ, buff=0.15, stroke_width=3)
                for br in brands]
        weeks = text("about six weeks", BODY, FOCUS).move_to(np.array([-3.9, 1.0, 0]))   # clear, above the lower steps
        first = st.place("full", VGroup(boxes, links, pres, up, car, brands, *asks, weeks))
        path = VMobject(color=FOCUS).set_points_as_corners([bx.get_center() for bx in boxes])
        mail = stream(path, n=1, period=6, token=icon("mail", 0.7, FOCUS))

        b.step(first + [Create(boxes, lag_ratio=0.15), Create(links), Create(pres.pic), FadeIn(pres.cap)], t=1.4)
        b.step([Indicate(boxes, color=FOCUS)], t=0.9, cue="Ford's company")
        b.step(st.show("title", title("Ford: decisions at the top")) +
               [FadeToColor(boxes[0], OBJ)], t=0.8, cue="run as one great operation")
        b.step([GrowArrow(up.arrow), FadeToColor(pres, OBJ)], t=0.9, cue="decisions taken at the top")
        b.step([Create(car.pic), FadeIn(car.cap)], t=0.9, cue="With one model")
        b.step([Indicate(car.pic, color=FOCUS)], t=0.8, cue="one thing to decide about")
        b.step([FadeToColor(links, FOCUS), Indicate(boxes, color=FOCUS)], t=1.0, cue="Henry Ford mocked")
        b.step([Indicate(links, color=FOCUS)], t=0.8, cue="a great big chart")
        b.step(st.add_to("full", mail) + [FadeIn(weeks)], t=1.0, cue="a message takes about six weeks")
        b.step([Indicate(boxes[0], color=FOCUS)], t=0.8, cue="the lower left-hand corner")
        b.step([Indicate(pres.pic, color=FOCUS)], t=0.8, cue="up to the president")
        b.step([FadeOut(car), Halt(mail), FadeOut(weeks), Create(brands, lag_ratio=0.2)], t=1.2, cue="With five brands")
        b.step([GrowArrow(a) for a in asks], t=1.0, cue="its own customers")
        b.step([FadeToColor(pres, BROKEN), Indicate(pres.pic, color=BROKEN)], t=1.0, cue="nobody at the top")

        # ---- 2. the multidivisional form
        head = actor("building-bank", "central office", 2.2, MUTED)
        divs = VGroup(*[VGroup(Rectangle(width=2.15, height=2.7, color=MUTED, stroke_width=3),
                               icon("car", 0.9, MUTED), text(n, 24, WHITE),
                               text("design\nproduction\nsales", 20, GREY_A, line_spacing=0.8))
                        for n in names])
        for d in divs:
            VGroup(d[1], d[2], d[3]).arrange(DOWN, buff=0.12).move_to(d[0])
        divs.arrange(RIGHT, buff=0.2)
        head.next_to(divs, UP, buff=1.0)
        hub = head.get_bottom() + DOWN * 0.15                 # under the name, not touching it
        lines = VGroup(*[Line(hub, d[0].get_top(), color=MUTED, stroke_width=3) for d in divs])
        backs = VGroup(*[Arrow(d[0].get_top() + RIGHT * 0.6, d[0].get_top() + RIGHT * 0.6 + UP * 0.8, color=KEEP,
                               buff=0, stroke_width=4) for d in divs])
        second = st.place("full", VGroup(head, lines, divs, backs))
        coins = [stream(Line(head.get_bottom() + DOWN * 0.15, d[0].get_top()), n=1, period=3,
                        token=icon("coin", 0.45, FOCUS)) for d in divs]
        for d in divs:
            d[3].set_opacity(0)
        b.step(second + st.clear("title") + [Create(head.pic), FadeIn(head.cap), Create(divs, lag_ratio=0.1)],
               t=1.3, cue="answer, under Sloan")
        b.step([FadeToColor(divs, OBJ), Create(lines)], t=1.0, cue="organise by division")
        b.step([FadeIn(d[3]) for d in divs], t=1.0, cue="design, production, sales")
        b.step([FadeToColor(head, FOCUS)] + [x for c in coins for x in st.add_to("full", c)], t=1.0,
               cue="The central office kept the money")
        b.step([Indicate(head.pic, color=FOCUS)], t=0.8, cue="set financial targets")
        b.step([GrowArrow(a) for a in backs], t=1.0, cue="measured each division's return")
        b.step(st.show("title", title("Decentralised operations, central money", KEEP)),
               t=0.9, cue="Decentralised operations")
        b.step([Indicate(divs, color=FOCUS)], t=0.8, cue="centralised financial control")
        b.step([Indicate(head.pic, color=FOCUS)], t=0.8, cue="the business historian Alfred Chandler")
        b.step(st.show("title", title("The multidivisional form", FOCUS)), t=0.8, cue="called it the multidivisional form")
        b.step([Circumscribe(VGroup(head, divs), color=FOCUS)], t=1.0, cue="template for the large corporation")

        # ---- 3. the scoreboard
        res = bars([0.2, 2.0], ["Ford", "General Motors"], [BROKEN, KEEP], height=4.0, width=2.2, gap=2.6,
                   shown=["lost 200 million dollars", "earned over 2 billion dollars"])
        yrs = text("1927 to 1937", BODY).next_to(res, UP, buff=0.4)
        mark = [icon("car", 2.4, OBJ), icon("building-skyscraper", 2.4, KEEP)]
        core = VGroup(yrs, res).arrange(DOWN, buff=0.4)
        for m, bar in zip(mark, res.bar):
            m.move_to(bar.get_bottom() + UP * 1.6)
        third = st.place("full", VGroup(core, *mark))
        b.step(third + st.show("title", title("Cumbersome to Ford, fearsome to rivals"))
               + [Create(res.base), FadeIn(yrs), FadeIn(res.label[0]), FadeIn(res.label[1]),
                                   Create(mark[0]), Create(mark[1])], t=1.0,
               cue="looked so cumbersome")
        b.step([Indicate(yrs, color=FOCUS)], t=0.8, cue="fearsome competitor")
        b.step([GrowFromEdge(res.bar[0], DOWN), FadeIn(res.value[0]), FadeOut(mark[0])], t=1.0,
               cue="Ford lost two hundred million")
        b.step([GrowFromEdge(res.bar[1], DOWN), FadeIn(res.value[1]), FadeOut(mark[1])], t=1.0,
               cue="while GM earned")

        # ---- 4. information streams
        topc = actor("user", "the top: n streams", 2.0, MUTED)
        lines_ = VGroup(*[VGroup(icon("car", 0.8, MUTED), text(f"line {i + 1}" if i < 4 else "line n", 22, GREY_A))
                          .arrange(DOWN, buff=0.05) for i in range(5)]).arrange(RIGHT, buff=0.4)
        left = VGroup(topc, lines_).arrange(DOWN, buff=1.5)
        into = [Arrow(l.get_top(), topc.get_bottom(), color=OBJ, buff=0.15, stroke_width=3) for l in lines_]
        divs2 = VGroup(*[VGroup(icon("car", 0.8, MUTED), icon("user", 0.8, MUTED)).arrange(DOWN, buff=0.8)
                         for _ in range(5)]).arrange(RIGHT, buff=0.45)
        each = [Arrow(d[0].get_bottom(), d[1].get_top(), color=KEEP, buff=0.1, stroke_width=3) for d in divs2]
        dcap = text("a division absorbs one", BODY, KEEP).next_to(divs2, DOWN, buff=0.4)
        fourth = st.place("full", VGroup(left, VGroup(divs2, dcap), *into, *each).arrange(RIGHT, buff=1.2)
                          if False else VGroup(VGroup(left, *into), VGroup(divs2, dcap, *each)).arrange(RIGHT, buff=1.2))
        b.step(fourth + st.clear("title") + [Create(topc.pic), FadeIn(topc.cap), Create(lines_, lag_ratio=0.1),
                                             Create(divs2, lag_ratio=0.1)], t=1.3, cue="Here is the logic in one line")
        b.step([FadeToColor(lines_, WHITE), FadeToColor(divs2, WHITE)], t=0.8,
               cue="Each product line generates its own stream")
        b.step([Indicate(lines_, color=FOCUS)], t=0.9, cue="its customers, its costs")
        b.step([GrowArrow(a) for a in into], t=1.2, cue="the top of the firm would have to absorb")
        b.step([FadeToColor(topc, BROKEN)], t=0.8, cue="n streams")
        b.step([GrowArrow(a) for a in each] + [FadeIn(dcap)], t=1.2, cue="a division absorbs one")

        # ---- 5. what the centre keeps
        hq = actor("building-bank", "the centre keeps the money", 2.4, OBJ)
        us = VGroup(*[VGroup(icon("user", 1.2, MUTED), text("more!", 26, BROKEN)).arrange(DOWN, buff=0.1)
                      for _ in range(5)]).arrange(RIGHT, buff=1.2)
        hq.next_to(us, UP, buff=1.3)
        gives = [Arrow(hq.get_bottom(), u.get_top(), color=FOCUS, buff=0.2, stroke_width=3) for u in us]
        ticks = [icon("check", 0.7, KEEP).next_to(u[0], RIGHT, buff=0.05) for u in us]
        fifth = st.place("full", VGroup(hq, us, *gives, *ticks))
        for u in us:
            u[1].set_opacity(0)
        b.step(fifth + st.clear("title") + [Create(hq.pic), FadeIn(hq.cap), Create(VGroup(*[u[0] for u in us]),
                                                                                   lag_ratio=0.15)], t=1.2,
               cue="What the centre cannot hand over")
        b.step([Indicate(hq.pic, color=FOCUS)], t=0.8, cue="the allocation of money")
        b.step([FadeIn(u[1]) for u in us], t=1.0, cue="every division will always ask")
        b.step([GrowArrow(a) for a in gives], t=1.0, cue="So the centre keeps the money")
        b.step([FadeIn(t) for t in ticks], t=1.0, cue="judges each division by its return")

        # ---- 6. variety and divisions are chosen together
        rows_ = [actor("car", "Ford's single model", 1.9, MUTED),
                 VGroup(VGroup(*[icon("car", 0.9, MUTED) for _ in range(5)]).arrange(RIGHT, buff=0.1),
                        text("GM's ladder", LABEL, GREY_A)).arrange(DOWN, buff=0.1)]
        cols_ = [actor("user", "Ford's single command", 1.9, MUTED), actor("building-bank", "GM's divisions", 1.9, MUTED)]
        cell = lambda t, c, ic: VGroup(icon(ic, 1.2, c), text(t, BODY, c, line_spacing=0.8)).arrange(DOWN, buff=0.1)
        cells = [[cell("fits", KEEP, "check"), cell("nothing for the\ndivisions to do", BROKEN, "x")],
                 [cell("drowns in\ndecisions", BROKEN, "x"), cell("fits", KEEP, "check")]]
        xs, ys = [-0.3, 4.4], [0.4, -2.5]
        rows_[0].move_to(np.array([-5.0, ys[0], 0]))
        rows_[1].move_to(np.array([-5.0, ys[1], 0]))
        for j, c in enumerate(cols_):
            c.move_to(np.array([xs[j], 2.6, 0]))
        for i in range(2):
            for j in range(2):
                cells[i][j].move_to(np.array([xs[j], ys[i], 0]))
        allg = VGroup(*rows_, *cols_, *[c for r in cells for c in r])
        sixth = st.place("full", allg)
        b.step(sixth + st.show("title", title("Variety and divisions go together", KEEP)) +
               [FadeIn(rows_[0]), FadeIn(rows_[1]), FadeIn(cols_[0]), FadeIn(cols_[1])], t=1.2,
               cue="Look at what happened")
        b.step([Indicate(cols_[1], color=FOCUS)], t=0.8, cue="the structure had to change")
        b.step([FadeIn(cells[0][0]), FadeIn(cells[1][1])], t=1.0, cue="chosen together")
        b.step([FadeIn(cells[1][0])], t=1.0, cue="would drown in decisions")
        b.step([FadeIn(cells[0][1])], t=1.0, cue="would have nothing for its divisions")
        b.step([Indicate(VGroup(cells[0][0], cells[1][1]), color=FOCUS)], t=1.0,
               cue="choices that only make sense as a set")
        b.step([Indicate(cols_[0], color=FOCUS), Indicate(cols_[1], color=FOCUS)], t=0.9,
               cue="How to divide decisions")
        b.step(st.show("title", title("Aula seven: centre and units")),
               t=0.9, cue="is the subject of Aula seven")
        b.step([Circumscribe(allg, color=KEEP)], t=1.0, cue="we only need the pattern")
        b.run()
