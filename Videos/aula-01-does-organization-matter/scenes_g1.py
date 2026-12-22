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
        algebra = VGroup(VGroup(head, cost).arrange(DOWN, buff=0.2),
                         VGroup(lhs, frac, zero).arrange(RIGHT, buff=0.2), foc, elast) \
            .arrange(DOWN, buff=0.45)
        solow.move_to(foc)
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
        third = st.place("full", Group(chart, Group(algebra, solow, box, example, twice))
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
