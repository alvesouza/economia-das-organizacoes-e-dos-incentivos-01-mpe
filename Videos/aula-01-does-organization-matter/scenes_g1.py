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
        b.step([loop.animate.scale(0.6)], t=1.0, cue="the whole class")
        b.run()
