"""Lecture 3, group 1: Act I (what changes when the moves take turns), Act II up to the folding
of the tree, and the first failure of Nash (a bluff).

Walk:    layoutcheck . --file scenes_g1.py --scene BeatOpen --min-text 20 --min-math 28
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g1.py BeatOpen
"""
from scenes_common import *

# ---- scenes ----


OCT_WORDS = {"I": "ignore", "E": "escalate", "B": "back down", "N": "refuse"}


def g1_oct(width=8.8, height=4.9, boom=True):
    """The short October tree (Kennedy, Khrushchev), with the war drawing at the end of 'refuse'."""
    t = GameTree((0, {"I": (0, 0), "E": (1, {"B": (0, 0), "N": (0, 0)})}), names=("Kennedy", "Khrushchev"),
                 width=width, height=height, grow=RIGHT, pays=False, words=OCT_WORDS)
    war = VGroup(icon("bomb", 1.5, BROKEN), text("destroys both\ncountries", LABEL, BROKEN, line_spacing=0.8)) \
        .arrange(DOWN, buff=0.1)
    war.next_to(t.node["EN"], RIGHT, buff=0.4)
    return t, war


def g1_dark(t):
    """Paint a whole tree dark grey; lit("E") are the animations that give history E its colours back."""
    own = {h: [(d[h], c) for d, c in ((t.edge, GREY_A), (t.act, WHITE)) if h in d]
           + [(d[h], t.node[h].get_color()) for d in (t.node, t.who) if h in d] for h in ("", *t.edge)}
    VGroup(*[m for parts in own.values() for m, _ in parts]).set_color(GREY_D)
    return lambda h: [FadeToColor(m, c) for m, c in own[h]]


def g1_mark(ph, x0, y0, x1, y1, colour=FOCUS):
    """A frame on a photograph, given in the pixel box (x0, y0, x1, y1) of the 1920 x 1620 original."""
    s, c = ph.image.width / 1920, ph.image.get_center()
    return Rectangle(width=(x1 - x0) * s + 0.14, height=(y1 - y0) * s + 0.12, color=colour, stroke_width=5) \
        .move_to(c + RIGHT * ((x0 + x1) / 2 - 960) * s + DOWN * ((y0 + y1) / 2 - 810) * s)


def g1_climb(a, b, colour=FOCUS, arc=0.9):
    """A curved arrow from point a to point b (up the tree, from an ending back to a decision)."""
    return CurvedArrow(a, b, color=colour, stroke_width=7, angle=arc)


class BeatOpen(Scene):
    """The Cuban missile crisis as a question, the thesis, the road. Seven pictures, 90 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")

        # ---- 1. the photograph, the plane, Washington
        ph = photo("launch-site", 6.9)
        pin = actor("map-pin", "Washington", 2.4, MUTED)
        row = Group(ph, pin).arrange(RIGHT, buff=2.6)
        way = flow(ph.image, pin, None, FOCUS)
        first = st.place("full", Group(row, way))
        plane = icon("plane-inflight", 1.4, ROW).move_to([-7.4, ph.image.get_top()[1] - 0.9, 0])
        lane = Line(plane.get_center(), [ph.image.get_right()[0] - 0.8, plane.get_center()[1], 0])
        m_trailers = g1_mark(ph, 616, 1017, 790, 1050)
        m_build = [g1_mark(ph, 1741, 1158, 1869, 1192), g1_mark(ph, 281, 968, 552, 1004)]

        b.step(first + [FadeIn(ph.image), Create(ph.frame), FadeIn(ph.credit), Create(pin.pic), FadeIn(pin.cap)], t=1.2)
        b.step([FadeIn(plane), MoveAlongPath(plane, lane)], t=2.0, cue="An American spy")
        b.step([FadeOut(plane), Indicate(ph.frame, color=FOCUS, scale_factor=1.02)], t=0.8, cue="and brings back")
        b.step([Create(m_trailers)], t=0.8, cue="Soviet missile sites")
        b.step([Create(m_build[0]), Create(m_build[1])], t=0.8, cue="half built")
        b.step([GrowArrow(way.arrow), FadeToColor(pin, WHITE)], t=0.9, cue="within range of Washington")

        # ---- 2. the October choices as a short tree
        t, war = g1_oct()
        ships = VGroup(*[icon("ship", 0.7, ROW) for _ in range(3)])
        second = st.place("full", VGroup(t, war))
        for k, s in enumerate(ships):
            s.move_to(t.edge["E"].point_from_proportion(0.28 + 0.24 * k) + UP * 0.6 + RIGHT * 0.15)

        lit = g1_dark(t)
        b.step(second + t.reveal() + lit(""), t=0.8, cue="President Kennedy")
        b.step(lit("I"), t=0.7, cue="can ignore them")
        b.step(lit("E"), t=0.8, cue="Or he can escalate")
        b.step([Create(ships, lag_ratio=0.3)], t=1.0, cue="to ring the island")
        b.step([Indicate(t.who["E"], color=COL)] + lit("EB"), t=0.8, cue="Khrushchev can back down")
        b.step(lit("EN"), t=0.7, cue="Or he can refuse")
        b.step([Create(war[0]), FadeIn(war[1])], t=1.0, cue="a war that destroys")

        # ---- 3. the message
        kk = photo("kennedy-khrushchev", 6.6)
        names = VGroup(text("Kennedy", LABEL, ROW), text("Khrushchev", LABEL, COL))
        names[0].next_to(kk.image, UP, buff=0.12).align_to(kk.image, LEFT).shift(RIGHT * 0.5)
        names[1].next_to(kk.image, UP, buff=0.12).align_to(kk.image, RIGHT).shift(LEFT * 0.5)
        level(*names)
        msg = text("\u201cBack down, or we both pay dearly.\u201d", HEAD, ROW)
        ask = text("?", 170, FOCUS)
        left = Group(names, kk, msg).arrange(DOWN, buff=0.25)
        third = st.place("full", Group(left, ask).arrange(RIGHT, buff=0.9))

        b.step(third + [FadeIn(kk.image), Create(kk.frame), FadeIn(kk.credit), FadeIn(names)], t=1.0,
               cue="message amounts to this")
        b.step([Write(msg)], t=1.4, cue="Back down")
        b.step([FadeIn(ask, scale=1.4)], t=0.8, cue="believe him")

        # ---- 4. the warships go out, the missiles go home
        qr = photo("quarantine", 7.2)
        rockets = VGroup(*[icon("rocket", 1.3, COL) for _ in range(3)]).arrange(DOWN, buff=0.45)
        fourth = st.place("full", Group(rockets, qr).arrange(RIGHT, buff=1.0))

        b.step(fourth + [FadeIn(qr.image), Create(qr.frame), FadeIn(qr.credit)], t=1.0, cue="The warships went out")
        b.step([Create(rockets, lag_ratio=0.2)], t=0.8, cue="the missiles went home")
        b.step([Rotate(r, PI) for r in rockets] + [r.animate.shift(LEFT * 3.5 + DOWN * 3.5) for r in rockets]
               + [FadeOut(rockets)], t=1.6, cue="The war never came")

        # ---- 5. the same tree: what never happened decided the crisis
        t2, war2 = g1_oct()
        fifth = st.place("full", VGroup(t2, war2))
        up1 = up2 = None
        b.step(fifth + t2.reveal() + [FadeIn(war2)], t=1.2, cue="And here is the")
        b.step(t2.walk(["E", "EB"]), t=0.9, cue="you will compute")
        b.step([t2.edge["EN"].animate.set_stroke(FOCUS, 10), FadeToColor(war2, FOCUS)], t=0.9,
               cue="the war that never came")
        b.step([Indicate(t2.edge["EN"], color=FOCUS), Indicate(war2, color=FOCUS)], t=0.9,
               cue="exactly what decided the crisis")
        up1 = g1_climb(t2.node["EN"].get_center() + UP * 0.5 + LEFT * 0.1, t2.node["E"].get_center() + RIGHT * 0.4 + UP * 0.05, FOCUS, 0.6)
        up2 = g1_climb(t2.node["E"].get_center() + UP * 0.3, t2.node[""].get_center() + RIGHT * 0.3, FOCUS, 0.9)
        b.step([Create(up1)], t=0.9, cue="What each side would have done")
        b.step([Create(up2)], t=0.9, cue="settled every step")

        # ---- 6. at the same moment, in turns; the thesis as a letter
        a1, c1 = actor("user", "Alex", 3.0, MUTED), actor("user", "Chris", 3.0, MUTED)
        duo = VGroup(a1, c1).arrange(RIGHT, buff=4.2)
        same = text("same moment", HEAD, GREY_A).next_to(duo, DOWN, buff=0.5)
        turn = flow(a1, c1, "in turn", FOCUS)
        sixth = st.place("full", VGroup(duo, same, turn))
        b.step(sixth + [Create(a1.pic), Create(c1.pic), FadeIn(a1.cap), FadeIn(c1.cap)], t=1.0, cue="Last class")
        b.step([FadeToColor(a1, ROW), FadeToColor(c1, COL), FadeIn(same)], t=0.9, cue="the same moment")
        b.step([FadeOut(same), GrowArrow(turn.arrow), FadeIn(turn.cap)], t=1.0, cue="the moves take turns")

        letter = Letter("a strategy", [("first place", "an action"), ("next place", "an action"),
                                       ("never reached", "an action")], ROW, width=6.6, size=LABEL + 6)
        a2, c2 = actor("user", "Alex", 2.1, ROW), actor("user", "Chris", 2.1, COL)
        folk = VGroup(a2, c2).arrange(DOWN, buff=0.5)
        hold = VGroup(letter, folk).arrange(RIGHT, buff=2.4)
        reach = flow(letter.paper, folk, None, FOCUS)
        seventh = st.place("full", VGroup(hold, reach))
        b.step(seventh + [FadeIn(letter.paper), FadeIn(letter.head), FadeIn(letter.rule)], t=1.0,
               cue="A strategy must say")
        b.step([FadeIn(letter.ask[0]), FadeIn(letter.say[0]), FadeIn(letter.ask[1]), FadeIn(letter.say[1])], t=1.0,
               cue="what you would do everywhere")
        b.step([FadeIn(letter.ask[2]), FadeIn(letter.say[2])], t=0.8, cue="even in places")
        b.step([FadeToColor(letter.ask[2], FOCUS), FadeToColor(letter.say[2], FOCUS),
                Indicate(letter.ask[2], color=FOCUS)], t=0.9, cue="never reaches")
        b.step([GrowArrow(reach.arrow), Create(a2.pic), Create(c2.pic), FadeIn(a2.cap), FadeIn(c2.cap)], t=1.0,
               cue="what holds everyone here")
        b.step([Indicate(letter.paper, color=FOCUS, scale_factor=1.03)], t=0.7, cue="a plan deserves belief")
        b.step([Create(badge(letter.paper, "circle-check", KEEP, 1.1))], t=0.8, cue="carry it out")

        # ---- 7. the road
        stops = [("binary-tree", "the tree"), ("file-text", "the plan"), ("circle-check", "believable"),
                 ("building-factory-2", "firms"), ("rocket", "October")]
        places = [actor(n, c, 2.2, MUTED) for n, c in stops]
        track = VGroup(*places).arrange(RIGHT, buff=0.7)
        level(*[p.cap for p in places])
        road = Line(LEFT, RIGHT, color=GREY_D, stroke_width=14).set_width(track.width + 0.8).next_to(track, DOWN, buff=0.7)
        stones = VGroup(*[Dot(radius=0.2, color=GREY_D).move_to([p.pic.get_x(), road.get_y(), 0]) for p in places])
        eighth = st.place("full", VGroup(road, stones, track))
        b.step(eighth + [Create(road), FadeIn(stones), Create(VGroup(*[p.pic for p in places]), lag_ratio=0.15),
                         *[FadeIn(p.cap) for p in places]], t=1.4, cue="Here is the road")
        for p, stone, c, cue in zip(places, stones, (ROW, WHITE, KEEP, COL, FOCUS),
                                    ["how to draw a game", "what a plan is", "which plans are believable",
                                     "firms moving one after", "back to October"]):
            b.step([FadeToColor(p, c), FadeToColor(stone, c)], t=0.7, cue=cue)
        b.run()


# ================================================================== Act I, the phone call


def g1_bos(cell=(2.8, 1.5), size=42):
    """Last week's board: Alex (row), Chris (column), whole words."""
    return PayoffMatrix(["Opera", "Football"], ["Opera", "Football"], [[(2, 1), (0, 0)], [(0, 0), (1, 2)]],
                        row_player="Alex", col_player="Chris", cell=cell, size=size)


def g1_disc(r=0.7):
    """A disc half blue, half orange: a mixed equilibrium."""
    return VGroup(Sector(radius=r, angle=PI, start_angle=PI / 2, fill_color=ROW, fill_opacity=0.9, stroke_width=0),
                  Sector(radius=r, angle=PI, start_angle=-PI / 2, fill_color=COL, fill_opacity=0.9, stroke_width=0))


class BeatPhoneCall(Scene):
    """The same game with one phone call has one answer. Eight pictures, 90 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPhoneCall")
        ttl = title("What changes when the moves take turns?")

        # ---- 1. the evening and its payoffs
        alex, chris = actor("user", "Alex", 3.0, MUTED), actor("user", "Chris", 3.0, MUTED)
        mask, ball = icon("masks-theater", 3.0, MUTED), icon("ball-football", 3.0, MUTED)
        top = VGroup(alex, mask, ball, chris).arrange(RIGHT, buff=1.6)
        scale = [bars(v, ["Alex", "Chris"], [ROW, COL], 3.0, 1.3, 0.15) for v in ([2, 1], [1, 2], [0, 0])]
        heads = [icon("masks-theater", 0.9, ROW), icon("ball-football", 0.9, COL), text("apart", BODY, BROKEN)]
        cols = VGroup(*[VGroup(h, s).arrange(DOWN, buff=0.3) for h, s in zip(heads, scale)]).arrange(RIGHT, buff=1.2, aligned_edge=DOWN)
        heads[2].match_y(heads[0])
        first = st.place("full", VGroup(top, cols).arrange(DOWN, buff=0.5))

        b.step(first + [Create(alex.pic), Create(chris.pic), FadeIn(alex.cap), FadeIn(chris.cap), Create(mask), Create(ball),
                        *[Create(c.base) for c in scale], *[FadeIn(x) for c in scale for x in c.label]], t=1.2)
        b.step(st.show("title", ttl), t=0.5, cue="Start small")
        b.step([FadeToColor(alex, ROW), FadeToColor(mask, ROW)], t=0.8, cue="Alex prefers")
        b.step([FadeToColor(chris, COL), FadeToColor(ball, COL)], t=0.8, cue="Chris prefers the football")
        b.step([Create(heads[0])], t=0.7, cue="Together at the opera")
        b.step([GrowFromEdge(scale[0].bar[0], DOWN), FadeIn(scale[0].value[0]), GrowFromEdge(scale[0].bar[1], DOWN),
                FadeIn(scale[0].value[1])], t=0.9, cue="pays Alex two")
        b.step([Create(heads[1])], t=0.7, cue="Together at the football")
        b.step([GrowFromEdge(scale[1].bar[0], DOWN), FadeIn(scale[1].value[0]), GrowFromEdge(scale[1].bar[1], DOWN),
                FadeIn(scale[1].value[1])], t=0.9, cue="pays one and two")
        b.step([FadeIn(heads[2]), *[FadeIn(v) for v in scale[2].value]], t=0.9, cue="Apart")

        # ---- 2. last week's board
        m = g1_bos((3.2, 1.7), 46)
        disc = VGroup(g1_disc(1.1), text("mixed", BODY, WHITE)).arrange(DOWN, buff=0.15)
        qs = VGroup(*[text("?", NUMBER, FOCUS) for _ in range(3)]).arrange(RIGHT, buff=0.7)
        second = st.place("full", VGroup(VGroup(m, disc).arrange(RIGHT, buff=0.9), qs).arrange(DOWN, buff=0.4))
        r1, r2 = m.ring(0, 0), m.ring(1, 1)
        b.step(second + [FadeIn(m)], t=1.0, cue="Last class they chose")
        b.step([Create(r1), Create(r2)], t=0.9, cue="two equilibria in pure")
        b.step([Create(disc[0]), FadeIn(disc[1])], t=0.8, cue="one in mixed")
        b.step([FadeIn(qs, lag_ratio=0.3)], t=0.9, cue="which one to expect")

        # ---- 3. the clock
        # two people and a phone need room between 4:45 and 5:00, so the hours before are cut short: hence the break
        line = VGroup(Line(LEFT * 5.9, LEFT * 2.05, color=GREY_B, stroke_width=8),
                      *[Line([x - 0.12, -0.28, 0], [x + 0.12, 0.28, 0], color=GREY_B, stroke_width=5) for x in (-2.05, -1.75)],
                      Line(LEFT * 1.75, RIGHT * 5.9, color=GREY_B, stroke_width=8))
        xs = {"3:00": -5.9, "4:45": 2.2, "5:00": 5.9}
        ticks = VGroup(*[VGroup(Line(UP * 0.18, DOWN * 0.18, color=GREY_B, stroke_width=5).move_to([x, 0, 0]),
                                text(k, BODY, GREY_A).move_to([x, -0.6, 0])) for k, x in xs.items()])
        al, ch = actor("user", "Alex", 2.4, ROW), actor("user", "Chris", 2.4, COL)
        al.pic.move_to([-5.9, 1.6, 0]); al.cap.next_to(al.pic, UP, buff=0.25)
        ch.pic.move_to([5.9, 1.6, 0]); ch.cap.next_to(ch.pic, UP, buff=0.25)
        ring = icon("phone-ringing", 1.2, FOCUS).move_to([4.05, 1.6, 0])
        hello = text("I am here", BODY, ROW).next_to(ring, UP, buff=0.5)
        city = VGroup(*[icon(n, 2.0, GREY_D) for n in ("building-skyscraper", "building-community", "building-skyscraper")]) \
            .arrange(RIGHT, buff=0.3).move_to([-1.9, 1.4, 0])
        third = st.place("full", VGroup(line, ticks, al, ch, ring, hello, city))
        walkers = VGroup(al.pic, al.cap)
        b.step(third + [Create(line), FadeIn(ticks[0]), FadeIn(ticks[1]), FadeIn(ticks[2]), Create(al.pic), FadeIn(al.cap), Create(city)],
               t=1.0, cue="Now change one detail")
        b.step([Create(ch.pic), FadeIn(ch.cap)], t=0.8, cue="Chris finishes at")
        b.step([walkers.animate.shift(RIGHT * 8.1)], t=1.6, cue="So Alex can cross")
        b.step([Create(ring)], t=0.7, cue="phone Chris")
        b.step([FadeIn(hello)], t=0.7, cue="I am here")
        b.step([Indicate(ch, color=COL)], t=0.7, cue="What should Chris do")

        # ---- 4. Chris reads the call
        def situation(place, vals):                      # one unit of payoff is 2.0 tall in both panels
            head = VGroup(icon(place, 2.4, GREY_A), icon("phone-ringing", 1.6, FOCUS)).arrange(RIGHT, buff=0.3)
            return head, bars(vals, ["football", "opera"], [COL, COL], 2.0 * max(vals), 2.2, 0.8, size=BODY)
        h1, b1 = situation("masks-theater", [0, 1])
        h2, b2 = situation("building-stadium", [2, 0])
        panels = VGroup(b1, b2).arrange(RIGHT, buff=2.0, aligned_edge=DOWN)
        h2.next_to(b2, UP, buff=0.35)
        h1.move_to([b1.get_x(), h2.get_y(), 0])
        fourth = st.place("full", VGroup(panels, h1, h2))
        go1, go2 = icon("user", 0.9, COL).next_to(b1.bar[1], RIGHT, buff=0.3).align_to(b1.bar[1], DOWN), \
            icon("user", 0.9, COL).next_to(b2.bar[0], LEFT, buff=0.3).align_to(b2.bar[0], DOWN)
        b.step(fourth + [Create(h1), Create(b1.base), *[FadeIn(x) for x in b1.label], Create(h2), Create(b2.base),
                         *[FadeIn(x) for x in b2.label]], t=1.0, cue="Suppose the call comes from the opera")
        b.step([GrowFromEdge(b1.bar[0], DOWN), FadeIn(b1.value[0])], t=0.8, cue="football alone pays zero")
        b.step([GrowFromEdge(b1.bar[1], DOWN), FadeIn(b1.value[1])], t=0.8, cue="The opera with Alex pays one")
        b.step([FadeToColor(b1.bar[1], KEEP), Create(go1)], t=0.9, cue="Chris goes to the opera")
        b.step([Indicate(h2, color=FOCUS)], t=0.8, cue="call comes from the stadium")
        b.step([GrowFromEdge(b2.bar[0], DOWN), FadeIn(b2.value[0]), GrowFromEdge(b2.bar[1], DOWN), FadeIn(b2.value[1])],
               t=0.9, cue="Football together pays two")
        b.step([FadeToColor(b2.bar[0], KEEP), Create(go2)], t=0.8, cue="So wherever the call")
        b.step([Indicate(VGroup(go1, go2), color=FOCUS)], t=0.8, cue="Chris follows")

        # ---- 5. Alex works it out at three
        a5 = actor("user", "Alex", 3.2, ROW)
        o5, f5 = actor("masks-theater", "opera", 3.2, MUTED), actor("ball-football", "football", 3.2, MUTED)
        goal = VGroup(o5, f5).arrange(DOWN, buff=1.0)
        ways = VGroup(a5, goal).arrange(RIGHT, buff=3.6)
        w1, w2 = flow(a5, o5, "Chris follows: 2", GREY_A, side=UP, size=BODY), flow(a5, f5, "Chris follows: 1", GREY_A, side=DOWN, size=BODY)
        w1.cap.next_to(w1.arrow, UP, buff=0.4)
        w2.cap.next_to(w2.arrow, DOWN, buff=0.4)
        fifth = st.place("full", VGroup(ways, w1, w2))
        b.step(fifth + [Create(a5.pic), FadeIn(a5.cap), Create(o5.pic), Create(f5.pic), FadeIn(o5.cap), FadeIn(f5.cap)], t=1.0,
               cue="And at three")
        b.step([GrowArrow(w1.arrow), FadeIn(w1.cap), FadeToColor(o5, WHITE)], t=0.9, cue="Opera, Chris follows")
        b.step([GrowArrow(w2.arrow), FadeIn(w2.cap), FadeToColor(f5, WHITE)], t=0.9, cue="Alex gets one")
        b.step([FadeToColor(w1.arrow, KEEP), FadeToColor(o5, KEEP), FadeToColor(f5, MUTED)], t=0.9, cue="Alex goes to the opera")

        # ---- 6. one answer instead of three
        m6 = g1_bos((3.2, 1.7), 46)
        d6 = VGroup(g1_disc(1.1), text("mixed", BODY, WHITE)).arrange(DOWN, buff=0.15)
        six = VGroup(m6, d6).arrange(RIGHT, buff=0.9)
        n3, n1 = text("3", NUMBER, FOCUS), text("1", NUMBER, KEEP)
        both = VGroup(six, n3).arrange(DOWN, buff=0.4)
        sixth = st.place("full", both)
        n1.move_to(n3)
        q1, q2 = m6.ring(0, 0), m6.ring(1, 1)
        b.step(sixth + [FadeIn(m6)], t=1.0, cue="The same two people")
        b.step([Indicate(m6.cells[(0, 0)], color=FOCUS), Indicate(m6.cells[(1, 1)], color=FOCUS)], t=0.8, cue="The same four outcomes")
        b.step([Indicate(m6.pay[(0, 0)][0], color=ROW), Indicate(m6.pay[(1, 1)][1], color=COL)], t=0.8, cue="The same payoffs")
        b.step([Create(q1), Create(q2), Create(d6[0]), FadeIn(d6[1]), FadeIn(n3)], t=1.2, cue="Last week there were")
        b.step([FadeOut(q2), FadeOut(d6), FadeOut(n3), FadeIn(n1)], t=1.0, cue="Today there is one")

        # ---- 7. who paid
        c7 = actor("user", "Chris", 3.4, COL)
        p7 = icon("phone-ringing", 2.6, FOCUS)
        e7 = VGroup(icon("ball-football", 3.0, COL), text("football evening", BODY, COL)).arrange(DOWN, buff=0.2)
        row7 = VGroup(c7, p7, e7).arrange(RIGHT, buff=1.4)
        e7.align_to(c7, DOWN), level(c7.cap, e7[1])
        seventh = st.place("full", row7)
        gone = badge(e7[0], "x", BROKEN, 1.4)
        b.step(seventh + [Create(c7.pic), FadeIn(c7.cap), Create(p7)], t=1.0, cue="Notice who paid")
        b.step([Indicate(c7, color=COL)], t=0.7, cue="Chris now knows more")
        b.step([Create(e7[0]), FadeIn(e7[1])], t=0.8, cue="the football evening")
        b.step([Create(gone), FadeToColor(e7, MUTED)], t=0.9, cue="is gone")
        b.step([Indicate(p7, color=FOCUS)], t=0.8, cue="knowing more can hurt")

        # ---- 8. a picture is needed
        t8 = GameTree(PHONE, width=10.4, height=5.0, grow=RIGHT)
        q8 = text("?", 170, FOCUS)
        t8.set_opacity(0.3)
        eighth = st.place("full", VGroup(t8, q8).arrange(RIGHT, buff=0.8))
        b.step(eighth + [FadeIn(VGroup(*t8.submobjects))], t=1.2, cue="So we need a picture")
        b.step([FadeIn(q8, scale=1.3)], t=0.8, cue="who moves when")
        b.run()


# ================================================================== Act I, the game tree


def g1_edges(t, *hs):
    """Animations that draw the line into each history, its action and the node it reaches (never a payoff)."""
    out = []
    for h in hs:
        out += [Create(t.edge[h]), FadeIn(t.act[h])]
        out += [Create(t.node[h])] if h in t.node else []
        out += [FadeIn(t.who[h])] if h in t.who else []
    return out


def g1_token(t, h, colour=FOCUS):
    """A dot and the animations that carry it from the root to the ending h (call after st.place)."""
    dot = Dot(t.node[""].get_center(), radius=0.2, color=colour).set_z_index(5)
    stops = [t.node[h[:i]].get_center() for i in range(len(h))] + [t.edge[h].get_end() + UP * 0.3]
    return dot, [FadeIn(dot), MoveAlongPath(dot, VMobject(stroke_opacity=0).set_points_as_corners(stops))]


class BeatTree(Scene):
    """Root, nodes, endings, one path to each; Nature; the three parts of a game. Five pictures, 94 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTree")

        # ---- 1. the whole tree in dark grey at second 0; each part lights on its word
        t = GameTree(PHONE, width=11.6, height=4.9, words=BOS_WORDS)
        for e_ in t.edge.values():
            e_.set_stroke(GREY_D, 4.5)
        for n_ in t.node.values():
            n_.set_color(GREY_D)
        first = st.place("full", t)
        lt = {h: text(h[-1], 40, ROW if h[-1].isupper() else COL).move_to(t.act[h]) for h in t.act}
        level(lt["O"], lt["F"]), level(*[lt[h] for h in lt if len(h) == 2])
        lit = lambda h: [t.edge[h].animate.set_stroke(GREY_A, 4.5), FadeIn(t.act[h])]  # noqa: E731
        b.step(first + [Create(e_) for e_ in t.edge.values()] + [Create(n_) for n_ in t.node.values()], t=1.4)
        b.step(st.show("title", title("The game tree")) + [FadeToColor(t.node[""], ROW), FadeIn(t.who[""])], t=0.7, cue="It starts at a single node")
        b.step([Indicate(t.node[""], color=FOCUS, scale_factor=2.0), Indicate(t.who[""], color=ROW)], t=0.8, cue="That is Alex at three")
        b.step([Indicate(VGroup(t.edge["O"], t.edge["F"]), color=FOCUS)], t=0.8, cue="From the root grows one branch")
        b.step(lit("O"), t=0.7, cue="Opera")
        b.step(lit("F"), t=0.7, cue="Football")
        b.step([FadeToColor(t.node["O"], COL), FadeToColor(t.node["F"], COL), FadeIn(t.who["O"]), FadeIn(t.who["F"])], t=0.8,
               cue="there Chris moves")
        b.step([a_ for h in ("Oo", "Of", "Fo", "Ff") for a_ in lit(h)], t=1.2, cue="Two branches again")
        b.step([FadeOut(VGroup(*t.act.values())), FadeIn(VGroup(*lt.values()))], t=0.7, cue="Capital letters")
        b.step([Indicate(VGroup(*[lt[h] for h in lt if h[-1].isupper()]), color=ROW)], t=0.8, cue="for the first mover")
        b.step([Indicate(VGroup(*[lt[h] for h in lt if h[-1].islower()]), color=COL)], t=0.8, cue="small letters")
        b.step([Indicate(VGroup(*lt.values()), color=FOCUS, scale_factor=1.15)], t=0.8, cue="never mix them up")
        ends = VGroup(*[t.edge[h] for h in ("Oo", "Of", "Fo", "Ff")])
        b.step([FadeToColor(ends, FOCUS)], t=0.7, cue="the story ends")
        b.step([Indicate(ends, color=FOCUS), FadeToColor(ends, GREY_A)], t=0.9, cue="terminal nodes")
        b.step([Flash(t.edge[h].get_end(), color=FOCUS, line_length=0.25, flash_radius=0.4) for h in ("Oo", "Of", "Fo", "Ff")],
               t=0.8, cue="under each one we write")
        b.step([Indicate(t.who[""], color=ROW)], t=0.6, cue="Alex first")
        b.step([Indicate(VGroup(t.who["O"], t.who["F"]), color=COL)], t=0.6, cue="Chris second")
        path = {h: [t.edge[h[0]], t.edge[h]] for h in ("Oo", "Of", "Fo", "Ff")}      # each ending with the path to it
        unlit = lambda h: [FadeToColor(e_, GREY_A) for e_ in path[h]]  # noqa: E731
        lit_ = lambda h: [FadeToColor(e_, FOCUS) for e_ in path[h]]  # noqa: E731
        b.step(lit_("Oo") + [FadeIn(t.pay["Oo"])], t=0.7, cue="Two and one")
        b.step([FadeToColor(t.edge["Oo"], GREY_A), FadeToColor(t.edge["Of"], FOCUS), FadeIn(t.pay["Of"])], t=0.6, cue="Zero and zero")
        b.step(unlit("Of") + lit_("Fo") + [FadeIn(t.pay["Fo"])], t=0.6, cue="Zero and zero")
        b.step([FadeToColor(t.edge["Fo"], GREY_A), FadeToColor(t.edge["Ff"], FOCUS), FadeIn(t.pay["Ff"])], t=0.7, cue="One and two")
        b.step(unlit("Ff"), t=0.6, cue="What makes this a tree")

        # ---- 2. what makes it a tree
        tok1, run1 = g1_token(t, "Oo")
        tok2, run2 = g1_token(t, "Of")
        tok3, run3 = g1_token(t, "Fo")
        tok4, run4 = g1_token(t, "Ff")
        back = CurvedArrow(t.node["O"].get_center() + LEFT * 0.2 + UP * 0.1, t.node[""].get_center() + DOWN * 0.3 + RIGHT * 0.1,
                           color=FOCUS, stroke_width=7, angle=0.7)
        b.step([Indicate(t.node[""], color=FOCUS, scale_factor=2.2)], t=0.8, cue="There is one root")
        b.step([Create(back)], t=0.9, cue="Every other node")
        b.step([FadeOut(back)], t=0.5, cue="exactly one node just before")
        b.step(run1, t=1.1, cue="from the root to any ending")
        b.step([FadeOut(tok1)] + run2, t=0.9, cue="one path")
        b.step([FadeOut(tok2)] + run3, t=1.1, cue="and only one")
        b.step([FadeOut(tok3)] + run4, t=1.1, cue="Why insist on that")

        # ---- 3. two zeros, two stories
        t3 = GameTree(PHONE, width=11.0, height=3.7)
        s1 = VGroup(VGroup(icon("user", 1.8, ROW), icon("masks-theater", 1.8, MUTED)).arrange(RIGHT, buff=0.2),
                    text("Alex alone at\nthe opera", LABEL, ROW, line_spacing=0.8)).arrange(DOWN, buff=0.15)
        s2 = VGroup(VGroup(icon("user", 1.8, ROW), icon("building-stadium", 1.8, MUTED)).arrange(RIGHT, buff=0.2),
                    text("Alex alone at\nthe stadium", LABEL, ROW, line_spacing=0.8)).arrange(DOWN, buff=0.15)
        low = t3.get_bottom()[1] - 1.7
        s1.move_to([t3.pay["Of"].get_x(), low, 0])
        s2.move_to([t3.pay["Fo"].get_x(), low, 0])
        level(s1[1], s2[1])
        third = st.place("full", VGroup(t3, s1, s2))
        rz = [SurroundingRectangle(t3.pay[h], color=BROKEN, buff=0.12, stroke_width=5) for h in ("Of", "Fo")]
        b.step(third + [FadeOut(tok4)] + t3.reveal(), t=1.0, cue="Look at the two endings")
        b.step([Create(rz[0]), Create(rz[1])], t=0.8, cue="that pay zero")
        b.step([FadeIn(s1)], t=0.9, cue="In one, Alex sits alone")
        b.step([FadeIn(s2)], t=0.9, cue="In the other")
        b.step([Indicate(rz[0], color=BROKEN), Indicate(rz[1], color=BROKEN)], t=0.8, cue="The payoffs are the same")
        b.step(t3.walk("Of", FOCUS), t=0.8, cue="a node is not a place")
        b.step(t3.walk("Fo", FOCUS), t=0.8, cue="A node is a whole history")

        # ---- 4. Nature moves
        cloud = actor("cloud-rain", "Nature", 3.2, MUTED)
        play, cancel = actor("ball-football", "the match is played", 1.6, MUTED), actor("circle-off", "cancelled", 1.6, MUTED)
        ends4 = VGroup(play, cancel).arrange(RIGHT, buff=5.0)
        level(play.cap, cancel.cap)
        fork = VGroup(cloud, ends4).arrange(DOWN, buff=1.8)
        la = flow(cloud, play, "p", FOCUS, side=LEFT)
        lb = flow(cloud, cancel, "1 \u2212 p", FOCUS, side=RIGHT)
        fourth = st.place("full", VGroup(fork, la, lb))
        b.step(fourth + [Create(cloud.pic), FadeIn(cloud.cap), Create(play.pic), Create(cancel.pic),
                         FadeIn(play.cap), FadeIn(cancel.cap)], t=1.2, cue="Somebody who is not a player")
        b.step([FadeToColor(cloud, WHITE)], t=0.7, cue="If rain decides")
        b.step([FadeToColor(play, KEEP), FadeToColor(cancel, BROKEN)], t=0.8, cue="the match is played")
        b.step([Indicate(cloud, color=FOCUS)], t=0.7, cue="we give that node to Nature")
        b.step([GrowArrow(la.arrow), GrowArrow(lb.arrow), FadeIn(la.cap), FadeIn(lb.cap)], t=1.0,
               cue="probabilities on its branches")

        # ---- 5. the three parts
        a5, c5 = actor("user", "Alex", 1.7, MUTED), actor("user", "Chris", 1.7, MUTED)
        players = VGroup(VGroup(a5, c5).arrange(DOWN, buff=0.4), text("players", BODY, GREY_A)).arrange(UP, buff=0.35)
        pays = VGroup(*[pair(*v, size=40) for v in ((2, 1), (0, 0), (0, 0), (1, 2))]).arrange(DOWN, buff=0.3)
        payoffs = VGroup(pays, text("payoffs", BODY, GREY_A)).arrange(UP, buff=0.35)
        t5 = GameTree(PHONE, width=5.4, height=3.4, pays=False, size=30, name_size=26)
        tree5 = VGroup(t5, text("the tree", BODY, GREY_A)).arrange(UP, buff=0.35)
        cols = VGroup(players, payoffs, tree5).arrange(RIGHT, buff=1.1, aligned_edge=UP)
        level(players[1], payoffs[1], tree5[1])
        fifth = st.place("full", cols)
        qs = text("?", 150, FOCUS).move_to((t5.node["O"].get_center() + t5.node["F"].get_center()) / 2)
        b.step(fifth + [FadeIn(players), FadeIn(payoffs), FadeIn(VGroup(*t5.submobjects, tree5[1]))], t=1.0, cue="three parts")
        b.step([FadeToColor(a5, ROW), FadeToColor(c5, COL), Indicate(players[1], color=FOCUS)], t=1.0, cue="The players")
        b.step([Indicate(pays, color=FOCUS, scale_factor=1.1)], t=1.0, cue="Their payoffs at every ending")
        b.step([Indicate(tree5[1], color=FOCUS, scale_factor=1.2)], t=1.0, cue="And the tree")
        b.step([FadeIn(qs, scale=1.3)], t=0.9, cue="what each player knows when")
        b.step([Indicate(cols, color=FOCUS, scale_factor=1.03)], t=0.9, cue="common knowledge")
        b.step([Indicate(qs, color=FOCUS, scale_factor=1.3)], t=0.9, cue="not drawn yet")
        b.run()


# ================================================================== Act I, information sets


def g1_menu(lines, colour=GREY_A):
    """A small card listing what a node offers."""
    x, *words = level(text("x", LABEL + 2), *[text(w, LABEL + 2, colour) for w in lines])
    words = VGroup(*[w.shift(DOWN * 0.42 * i) for i, w in enumerate(words)])      # even lines, equal cards
    card = Rectangle(width=words.width + 0.4, height=0.42 * len(lines) + 0.3, color=GREY_B, stroke_width=3)
    return VGroup(card.move_to([words.get_x(), x.get_y() - 0.21 * (len(lines) - 1), 0]), words)


class BeatInfoSets(Scene):
    """Simultaneous moves drawn as a tree with an oval; what separates the games is knowledge, not the clock.
    Seven pictures, 97 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatInfoSets")
        ttl = title("What does Chris know?")

        # ---- 1-2. last week's board, the tree with Alex first, the dead phone and the oval
        board = g1_bos((2.5, 1.35), 40)
        dead = VGroup(icon("phone-off", 2.0, BROKEN), text("dead phone", LABEL, BROKEN)).arrange(DOWN, buff=0.1)
        t = GameTree(PHONE, sets=[("O", "F")], width=7.0, height=4.6)
        first = st.place("full", VGroup(VGroup(board, dead).arrange(DOWN, buff=0.6), t).arrange(RIGHT, buff=0.7))
        qs = VGroup(*[text("?", 80, FOCUS).move_to(t.node[h].get_center() + RIGHT * k) for h, k in (("O", -0.95), ("F", 0.95))])
        b.step(first + [FadeIn(board), Create(t.node[""]), FadeIn(t.who[""])], t=1.0)
        b.step(st.show("title", ttl) + [Indicate(board, color=FOCUS, scale_factor=1.03)], t=0.8, cue="Can a tree draw that")
        b.step([Create(t.edge["O"]), Create(t.edge["F"]), FadeIn(t.act["O"]), FadeIn(t.act["F"])], t=0.9,
               cue="somebody always goes first")
        b.step([Create(t.node["O"]), Create(t.node["F"]), FadeIn(t.who["O"]), Indicate(t.who[""], color=ROW)], t=0.9,
               cue="Put Alex first anyway")
        b.step([Indicate(VGroup(t.edge["O"], t.edge["F"]), color=ROW)], t=0.8, cue="Alex chooses")
        b.step(g1_edges(t, "Oo", "Of", "Fo", "Ff")[:0] + [m for h in ("Oo", "Of", "Fo", "Ff") for m in (Create(t.edge[h]), FadeIn(t.act[h]), FadeIn(t.pay[h]))],
               t=1.2, cue="then Chris chooses")
        b.step([Create(VGroup(*dead[0:1])), FadeIn(dead[1])], t=0.9, cue="the phone is dead")
        b.step([Indicate(t.node["O"], color=FOCUS, scale_factor=2.0), Indicate(t.node["F"], color=FOCUS, scale_factor=2.0)], t=0.9,
               cue="stands at one of these two nodes")
        b.step([FadeIn(qs, scale=1.4)], t=0.8, cue="cannot tell")
        b.step([Create(t.oval[0])], t=1.0, cue="draw an oval")
        b.step([Indicate(t.oval[0], color=FOCUS), FadeOut(qs)], t=0.9, cue="called an information set")
        b.step([Indicate(t.who["O"], color=COL)], t=0.8, cue="knows nothing more")

        # ---- 3. the two games side by side
        tl = GameTree(PHONE, width=5.6, height=3.9)
        tr = GameTree(PHONE, sets=[("O", "F")], width=5.6, height=3.9)
        tl.who["O"].shift(LEFT * 0.3)
        tl.who["F"].shift(RIGHT * 0.3)
        hl = VGroup(icon("phone-ringing", 1.1, KEEP), text("phone works", BODY, KEEP)).arrange(RIGHT, buff=0.25)
        hr = VGroup(icon("phone-off", 1.1, BROKEN), text("phone dead", BODY, BROKEN)).arrange(RIGHT, buff=0.25)
        left = VGroup(hl, tl).arrange(DOWN, buff=0.4)
        right = VGroup(hr, tr).arrange(DOWN, buff=0.4)
        second = st.place("full", VGroup(left, right).arrange(RIGHT, buff=1.0))
        small = [DashedVMobject(Ellipse(width=0.6, height=0.6, color=FOCUS, stroke_width=5).move_to(tl.node[h].get_center()),
                                num_dashes=24) for h in ("O", "F")]
        b.step(second + tl.reveal() + tr.reveal()[:0] + [Create(hl[0]), FadeIn(hl[1])], t=1.2, cue="Now put the two games")
        b.step(tr.reveal(), t=1.0, cue="The same root")
        b.step([Create(hr[0]), FadeIn(hr[1])], t=0.8, cue="On the left the phone works")
        b.step([Create(small[0]), Create(small[1])], t=0.9, cue="two information sets")
        b.step([Indicate(VGroup(*small), color=FOCUS)], t=0.8, cue="one node in each")
        b.step([Create(tr.oval[0])], t=0.9, cue="a single set")
        b.step([Indicate(tr.oval[0], color=FOCUS, scale_factor=1.15)], t=0.9, cue="the whole difference")

        # ---- 4. the clock is not the point
        al, ch = actor("user", "Alex", 3.0, ROW), actor("user", "Chris", 3.0, COL)
        ta, tc = text("3:00", HEAD, GREY_A), text("5:00", HEAD, GREY_A)
        ends = VGroup(VGroup(al, ta).arrange(DOWN, buff=0.3), VGroup(ch, tc).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=6.0)
        mail = icon("mail", 1.2, FOCUS).move_to(al.pic.get_right() + RIGHT * 0.9 + UP * 0.2)
        lane = Line(mail.get_center(), ends.get_center() + UP * 0.2, color=FOCUS)
        lost = icon("x", 1.4, BROKEN).move_to(ends.get_center() + UP * 0.2)
        same = text("still simultaneous", BODY, FOCUS).next_to(ends, DOWN, buff=0.4)
        eye = icon("eye", 1.5, FOCUS).next_to(ch.pic, UP, buff=0.3)
        fourth = st.place("full", VGroup(ends, mail, lost, same, eye))
        b.step(fourth + [Create(al.pic), FadeIn(al.cap), Create(ch.pic), FadeIn(ch.cap), FadeIn(ta), FadeIn(tc)], t=1.2,
               cue="So the clock is not the point")
        b.step([FadeToColor(al, ROW), FadeToColor(ch, COL), Indicate(ta, color=FOCUS), Indicate(tc, color=FOCUS)], t=0.9, cue="leave at three")
        b.step([FadeIn(mail), MoveAlongPath(mail, lane)], t=1.2, cue="If the news never arrives")
        b.step([Create(lost), FadeIn(same)], t=0.8, cue="still simultaneous")
        b.step([Create(eye)], t=0.8, cue="what you know when")

        # ---- 5. the oval's rule
        a1, a2 = Dot(radius=0.14, color=COL), Dot(radius=0.14, color=COL)
        m1, m2 = g1_menu(["opera", "football"]), g1_menu(["opera", "dinner"])
        c1, c2 = VGroup(a1, m1).arrange(DOWN, buff=0.75), VGroup(a2, m2).arrange(DOWN, buff=0.75)
        nodes = VGroup(c1, c2).arrange(RIGHT, buff=2.4)
        oval = DashedVMobject(Ellipse(width=nodes.width + 1.2, height=1.0, color=FOCUS, stroke_width=5)
                              .move_to((a1.get_center() + a2.get_center()) / 2), num_dashes=46)
        reader = actor("user", "Chris", 2.3, COL)
        rule = text("same actions in every node", BODY, GREY_A)
        scene5 = VGroup(VGroup(reader, nodes).arrange(RIGHT, buff=1.4), rule).arrange(DOWN, buff=0.5)
        fifth = st.place("full", VGroup(scene5, oval))
        oval.move_to((a1.get_center() + a2.get_center()) / 2)
        cross = icon("x", 2.4, BROKEN).move_to(oval.get_center())
        b.step(fifth + [Create(a1), Create(a2), Create(reader.pic), FadeIn(reader.cap), Create(oval)], t=1.0, cue="Ovals obey one rule")
        b.step([FadeIn(rule)], t=0.8, cue="Every node inside must offer")
        b.step([FadeIn(m1)], t=0.8, cue="one node offered opera or football")
        b.step([FadeIn(m2)], t=0.8, cue="the other offered opera or dinner")
        b.step([Indicate(reader, color=COL), Indicate(m2[1][1], color=BROKEN)], t=0.9,
               cue="Chris would read the menu")
        b.step([Create(cross), FadeToColor(oval, BROKEN)], t=0.9, cue="The oval would be false")

        # ---- 6. perfect and imperfect information
        chess, cards = icon("chess", 3.0, WHITE), icon("cards", 3.0, WHITE)
        pt = GameTree(PHONE, width=4.8, height=3.0, pays=False, size=30, name_size=26)
        it = GameTree(PHONE, sets=[("O", "F")], width=4.8, height=3.0, pays=False, size=30, name_size=26)
        perfect = VGroup(VGroup(chess, text("perfect", HEAD, KEEP)).arrange(DOWN, buff=0.2), pt).arrange(DOWN, buff=0.3)
        imperfect = VGroup(VGroup(cards, text("imperfect", HEAD, BROKEN)).arrange(DOWN, buff=0.2), it).arrange(DOWN, buff=0.3)
        sixth = st.place("full", VGroup(perfect, imperfect).arrange(RIGHT, buff=1.4))
        b.step(sixth + [Create(chess), Create(cards), FadeIn(VGroup(*pt.submobjects)),
                          FadeIn(VGroup(*[m for m in it.submobjects if m not in it.oval]))], t=1.2,
               cue="When every information set holds a single node")
        b.step([FadeIn(perfect[0][1])], t=0.7, cue="perfect information")
        b.step([Indicate(chess, color=FOCUS)], t=0.7, cue="Chess is like that")
        b.step([Create(it.oval[0]), FadeToColor(cards, WHITE)], t=0.9, cue="some oval holds two nodes")
        b.step([FadeIn(imperfect[0][1])], t=0.7, cue="the information is imperfect")
        b.step([Indicate(cards, color=FOCUS)], t=0.7, cue="Poker is like that")

        # ---- 7. what changes is what each player knows
        clock = icon("clock", 4.0, MUTED)
        know = icon("eye", 4.0, FOCUS)
        words = [text("the clock", HEAD, MUTED), text("what each player knows", HEAD, FOCUS)]
        seventh = st.place("full", VGroup(VGroup(clock, words[0]).arrange(DOWN, buff=0.3),
                                          VGroup(know, words[1]).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=2.4))
        off = badge(clock, "x", BROKEN, 1.6)
        b.step(seventh + [Create(clock), Create(know), FadeIn(words[0]), FadeIn(words[1])], t=1.2, cue="That answers our first question")
        b.step([Create(off)], t=0.8, cue="not the clock")
        b.step([Indicate(know, color=FOCUS, scale_factor=1.1)], t=0.9, cue="what each player knows when")
        b.run()


# ================================================================== Act II, what is a plan


def g1_note(words, colour=COL, width=4.4):
    """A one-line sheet of paper."""
    paper = Rectangle(width=width, height=1.5, color=GREY_A, stroke_width=3, fill_color=GREY_E, fill_opacity=0.55)
    line = text(words, LABEL + 4, colour).move_to(paper)
    return VGroup(paper, line)


def g1_four():
    """The four letters of Chris, in the order oo, of, fo, ff (first answers the opera, second the stadium)."""
    rows = {"oo": ("opera", "opera"), "of": ("opera", "football"), "fo": ("football", "opera"),
            "ff": ("football", "football")}
    return [Letter("Chris", [("opera call", a), ("stadium call", b_)], COL, width=4.9, size=BODY, row=0.6)
            for a, b_ in rows.values()]


class BeatPlan(Scene):
    """A strategy is a complete letter; counting letters. Six pictures, 98 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPlan")
        ttl = title("What is a plan?")

        # ---- 1. the one-line letter fails
        chris = actor("user", "Chris, in a meeting", 2.8, COL)
        friend = actor("user", "a friend", 2.8, MUTED)
        note = g1_note("go to the football")
        send = flow(chris, friend, None, GREY_A)
        ring = icon("phone-ringing", 1.6, FOCUS)
        call = text("\u201cI am at the opera\u201d", BODY, ROW)
        lost = VGroup(*[text("?", 90, FOCUS) for _ in range(2)]).arrange(RIGHT, buff=0.3)
        row = VGroup(chris, friend).arrange(RIGHT, buff=5.0, aligned_edge=UP)
        level(chris.cap, friend.cap)
        note.move_to(send.arrow.get_center() + UP * 1.3)
        ring.next_to(friend.pic, RIGHT, buff=0.4).shift(UP * 0.3)
        call.next_to(row, DOWN, buff=0.5).align_to(friend, RIGHT)
        lost.next_to(friend.pic, UP, buff=0.3)
        cross = icon("x", 2.0, BROKEN).move_to(note.get_corner(UR))
        first = st.place("full", VGroup(row, send, note, ring, call, lost, cross))
        b.step(first + [Create(chris.pic), FadeIn(chris.cap), Create(friend.pic), FadeIn(friend.cap)], t=1.2)
        b.step(st.show("title", ttl) + [FadeToColor(chris, COL)], t=0.7, cue="What exactly is a plan")
        b.step([FadeToColor(friend, WHITE)], t=0.7, cue="a friend will act")
        b.step([GrowArrow(send.arrow), FadeIn(note[0])], t=0.9, cue="Write me a letter")
        b.step([Write(note[1])], t=0.9, cue="Go to the football")
        b.step([Create(ring)], t=0.8, cue="the phone rings")
        b.step([FadeIn(call)], t=0.9, cue="calling from the opera")
        b.step([FadeIn(lost, scale=1.4)], t=0.8, cue="the friend is lost")
        b.step([Indicate(note, color=FOCUS)], t=0.8, cue="Did Chris mean football")
        b.step([Create(cross), FadeToColor(note[1], BROKEN)], t=0.9, cue="So the letter needs one line")

        # ---- 2. the complete letter
        letter = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=6.0, size=LABEL + 6)
        t2 = GameTree(PHONE, width=5.8, height=3.6, pays=False)
        word = text("strategy", NUMBER, KEEP)
        sec = st.place("full", VGroup(VGroup(letter, word).arrange(DOWN, buff=0.5), t2).arrange(RIGHT, buff=1.0))
        dots = [VGroup(Circle(0.3, color=FOCUS, stroke_width=5), text(str(k + 1), LABEL, FOCUS)) for k in (0, 1)]
        for d, h, k in zip(dots, ("O", "F"), (1, -1)):
            d.move_to(t2.node[h].get_center() + RIGHT * 0.6 * k + DOWN * 0.1)
        d_l = [VGroup(Circle(0.3, color=FOCUS, stroke_width=5), text(str(k + 1), LABEL, FOCUS)) for k in (0, 1)]
        for d, a in zip(d_l, letter.ask):
            d.next_to(a, LEFT, buff=0.15).shift(LEFT * 0.0)
        b.step(sec + [FadeIn(letter.paper), FadeIn(letter.head), FadeIn(letter.rule), FadeIn(VGroup(*t2.submobjects)),
                       FadeIn(letter.ask[0]), Create(dots[0])], t=1.2, cue="If the call comes from the opera")
        b.step([FadeIn(letter.say[0])], t=0.7, cue="do this")
        b.step([FadeIn(letter.ask[1]), Create(dots[1])], t=0.8, cue="If the call comes from the stadium")
        b.step([FadeIn(letter.say[1])], t=0.7, cue="do that")
        b.step([FadeIn(word, scale=1.2)], t=0.9, cue="That complete letter is a strategy")
        b.step([Indicate(VGroup(letter, *t2.submobjects), color=FOCUS, scale_factor=1.03)], t=0.9, cue="A pure strategy gives an action")
        b.step([Indicate(dots[0], color=FOCUS), Indicate(dots[1], color=FOCUS)], t=0.9, cue="for every information set")
        b.step([Indicate(letter.say[0], color=COL), Indicate(letter.say[1], color=COL)], t=0.9, cue="Not one action for the game")

        b.step([Indicate(letter.paper, color=FOCUS, scale_factor=1.03), Indicate(t2.who["O"], color=COL), Indicate(t2.who["F"], color=COL)],
               t=0.9, cue="Now count the letters")

        # ---- 3. counting the letters
        fk = lambda: VGroup(Line(ORIGIN, UL * 0.7 + DOWN * 0.0, color=GREY_A, stroke_width=5), Line(ORIGIN, DR * 0.7 + UL * 0.0 + LEFT * 0.0, color=GREY_A, stroke_width=5)) # noqa
        def fork():
            return VGroup(Line(ORIGIN, LEFT * 0.6 + DOWN * 0.6, color=GREY_A, stroke_width=6),
                          Line(ORIGIN, RIGHT * 0.6 + DOWN * 0.6, color=GREY_A, stroke_width=6),
                          Dot(ORIGIN, radius=0.11, color=COL))
        math = VGroup(VGroup(fork(), text("2", BODY, WHITE)).arrange(DOWN, buff=0.1), text("\u00d7", HEAD),
                      VGroup(fork(), text("2", BODY, WHITE)).arrange(DOWN, buff=0.1), text("= 4", NUMBER, FOCUS)).arrange(DOWN, buff=0.3)
        letters = g1_four()
        names = [text(n, 56, WHITE) for n in ("oo", "of", "fo", "ff")]
        VGroup(*letters).arrange_in_grid(2, 2, buff=(0.5, 1.05))
        for nm, l in zip(names, letters):
            nm.next_to(l, UP, buff=0.15)
        third = st.place("full", VGroup(math, VGroup(*letters, *names)).arrange(RIGHT, buff=1.0))
        for l in letters:
            l.set_opacity(1)
        sheets = [[FadeIn(l.paper), FadeIn(l.head), FadeIn(l.rule)] for l in letters]
        fill = [[FadeIn(VGroup(*l.ask)), FadeIn(VGroup(*l.say))] for l in letters]
        b.step(third + [FadeIn(math[0]), FadeIn(math[2])] + [a for sh in sheets for a in sh], t=1.0, cue="Chris has two information sets")
        b.step([FadeIn(math[1]), FadeIn(math[3], scale=1.2)], t=0.8, cue="Two times two is four")
        b.step(fill[0], t=0.9, cue="Always opera")
        b.step(fill[1], t=0.9, cue="Follow Alex")
        b.step(fill[2], t=0.9, cue="Do the opposite")
        b.step(fill[3], t=0.9, cue="Always football")
        b.step([FadeIn(VGroup(*names), lag_ratio=0.2)], t=1.0, cue="each letter gets a short name")
        b.step([FadeToColor(VGroup(*[n[0] for n in names]), FOCUS), Indicate(VGroup(*[l.ask[0] for l in letters]), color=FOCUS)], t=0.9,
               cue="The first character answers")
        b.step([FadeToColor(VGroup(*[n[1] for n in names]), FOCUS), Indicate(VGroup(*[l.ask[1] for l in letters]), color=FOCUS)], t=0.9,
               cue="The second answers")

        # ---- 4. the dead phone: one line
        t4 = GameTree(PHONE, sets=[("O", "F")], width=5.6, height=3.6, pays=False)
        l1 = Letter("Chris", [("any call", "opera")], COL, width=4.4, size=LABEL + 4)
        l2 = Letter("Chris", [("any call", "football")], COL, width=4.4, size=LABEL + 4)
        nums = VGroup(text("4", NUMBER, GREY_A), text("\u2192", NUMBER), text("2", NUMBER, KEEP)).arrange(RIGHT, buff=0.5)
        letters4 = VGroup(l1, l2).arrange(DOWN, buff=0.6)
        fourth = st.place("full", VGroup(VGroup(t4, nums).arrange(DOWN, buff=0.6), letters4).arrange(RIGHT, buff=1.4))
        b.step(fourth + [FadeIn(VGroup(*[m for m in t4.submobjects if m not in t4.oval]))], t=1.0, cue="And with the dead phone")
        b.step([Create(t4.oval[0])], t=0.8, cue="One information set")
        b.step([FadeIn(l1)], t=0.9, cue="so the letter has one line")
        b.step([FadeIn(l2)], t=0.9, cue="Two letters")
        b.step([FadeIn(nums[0]), FadeIn(nums[1])], t=0.8, cue="The same person")
        b.step([FadeIn(nums[2], scale=1.3)], t=0.8, cue="half as many plans")

        # ---- 5. multiply: 2 x 3 x 4 = 24 (neutral squares, FOCUS for the set being named)
        def boxes(n):
            return VGroup(*[Square(0.9, color=GREY_D, stroke_width=5) for _ in range(n)]).arrange(RIGHT, buff=0.2)
        rws = [VGroup(text(f"set {i + 1}", BODY, GREY_A), boxes(n)).arrange(RIGHT, buff=0.4) for i, n in enumerate((2, 3, 4))]
        stack = VGroup(*rws).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for r_ in rws:
            r_[1].align_to(rws[-1][1], LEFT)
        mult = text("2 \u00d7 3 \u00d7 4", NUMBER, FOCUS)
        small = VGroup(*[icon("file-text", 0.85, GREY_D) for _ in range(24)]).arrange_in_grid(4, 6, buff=0.2)
        n24 = text("24", NUMBER, FOCUS)
        right = VGroup(small, n24).arrange(DOWN, buff=0.35)
        fifth = st.place("full", VGroup(VGroup(stack, mult).arrange(DOWN, buff=0.5), right).arrange(RIGHT, buff=1.0))
        b.step(fifth + [FadeIn(r_[0]) for r_ in rws] + [Create(r_[1]) for r_ in rws] + [Create(small)], t=1.0, cue="In general you multiply")
        b.step([Indicate(stack, color=FOCUS, scale_factor=1.03)], t=0.9, cue="three information sets")
        b.step([LaggedStart(*[FadeToColor(r_[1], FOCUS) for r_ in rws], lag_ratio=0.7)], t=2.0, cue="two, three and four")
        b.step([FadeToColor(r_[1], GREY_A) for r_ in rws] + [FadeIn(mult)], t=0.9, cue="two times three times four")
        b.step([FadeToColor(small, WHITE), FadeIn(n24, scale=1.2)], t=1.6, cue="Twenty-four strategies")

        # ---- 6. an action is not a strategy
        word6 = text("opera", NUMBER, COL)
        act = text("an action", HEAD, GREY_A)
        left6 = VGroup(word6, act).arrange(DOWN, buff=0.4)
        l6 = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=6.2, size=LABEL + 6)
        strat = text("a strategy", HEAD, KEEP)
        right6 = VGroup(l6, strat).arrange(DOWN, buff=0.4)
        sixth = st.place("full", VGroup(left6, right6).arrange(RIGHT, buff=2.2))
        x6, k6 = icon("x", 2.2, BROKEN).next_to(word6, RIGHT, buff=0.3), badge(l6.paper, "circle-check", KEEP, 1.4)
        b.step(sixth + [FadeIn(word6), FadeIn(l6)], t=1.0, cue="the first habit to take from today")
        b.step([Create(x6), FadeIn(act)], t=0.9, cue="the word opera is not an answer")
        b.step([FadeToColor(word6, MUTED)], t=0.7, cue="That is an action")
        b.step([Create(k6), FadeIn(strat)], t=0.9, cue="The answer is")
        b.run()


# ================================================================== Act II, why plan for a place you never reach


def g1_cuba(width=9.6, height=5.8, **kw):
    """The October tree of the lecture: Kennedy and Khrushchev, whole words, the oval, bare endings.
    The four last labels stand right of their endings and the names stand in the free wedges."""
    t = GameTree(CUBA, names=("Kennedy", "Khrushchev"), words=CUBA_WORDS, grow=RIGHT, width=width, height=height,
                 sets=[("ENR", "END")], pays=False, size=26, name_size=26, **kw)
    for h in ("ENRr", "ENRd", "ENDr", "ENDd"):
        t.act[h].next_to(t.node[h], RIGHT, buff=0.2)
    c = lambda h: t.node[h].get_center()  # noqa: E731
    t.who[""].shift(UP * 0.2)
    t.who["E"].move_to(c("E") + RIGHT * 1.3 + DOWN * 0.12)
    t.who["EN"].move_to(c("EN") + RIGHT * 1.15)
    t.who["ENR"].move_to((c("ENR") + c("END")) / 2 + RIGHT * 1.45)
    return t


def g1_ring(t, h, colour=FOCUS, r=0.34):
    """A ring on a decision node (call after st.place)."""
    return Circle(r, color=colour, stroke_width=6).move_to(t.node[h].get_center())


class BeatWhyEverywhere(Scene):
    """Why lines that are never read matter. Six pictures, 76 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWhyEverywhere")
        ttl = title("Why plan for a place you never reach?")

        # ---- 1. the October tree; Kennedy's two places
        t = g1_cuba()
        first = st.place("full", t)
        r0, r1 = g1_ring(t, ""), g1_ring(t, "EN")
        b.step(first + t.reveal() + [Create(t.oval[0])], t=1.6)
        b.step(st.show("title", ttl) + [Create(r0)], t=0.9, cue="Kennedy moves first")
        b.step([Indicate(VGroup(t.edge["I"], t.act["I"], t.edge["E"], t.act["E"]), color=FOCUS)], t=1.0, cue="Ignore, or escalate")
        b.step([Indicate(VGroup(t.edge["EB"], t.edge["EN"], t.who["E"]), color=COL)], t=1.0, cue="if it goes badly")
        b.step([Create(r1), Indicate(VGroup(t.edge["ENR"], t.edge["END"]), color=FOCUS)], t=1.2, cue="he moves again at the very end")

        # ---- 2. the letter with a line for both places, and the button
        button = model("button", 4.6, loop=False)
        letter = Letter("Kennedy", [("at the start", "ignore"), ("in the war", "the button")], ROW, width=6.4, size=LABEL + 6)
        second = st.place("full", Group(button, letter).arrange(RIGHT, buff=1.2))
        b.step(second + [FadeIn(button), FadeIn(letter.paper), FadeIn(letter.head), FadeIn(letter.rule), Run(button, 0.0, 0.5)], t=1.4,
               cue="Retreat, or press the button")
        b.step([FadeIn(letter.ask[0]), FadeIn(letter.ask[1])], t=0.9, cue="needs a line for both places")
        b.step([FadeIn(letter.say[0])], t=0.8, cue="Ignore the missiles")
        b.step([FadeIn(letter.say[1]), Run(button, 0.5, 1.0)], t=1.2, cue="And in the war")

        # ---- 3. what war?
        t3 = g1_cuba()
        third = st.place("full", t3)
        qm = text("?", 120, FOCUS).move_to([t3.act["ENDd"].get_x(), (t3.node["I"].get_y() + t3.node["ENRr"].get_y()) / 2, 0])
        b.step(third + t3.reveal() + [Create(t3.oval[0])], t=1.0, cue="What war")
        b.step(t3.walk("I", KEEP) + t3.fade("E"), t=1.0, cue="He has just ignored")
        b.step([FadeIn(qm, scale=1.4)], t=0.8, cue="never gets there")
        b.step([Indicate(qm, color=FOCUS, scale_factor=1.3)], t=0.8, cue="in a place that his own plan avoids")

        # ---- 4. three places, and each reads the one after it
        k1, h1, k3 = actor("user", "Kennedy", 2.6, MUTED), actor("user", "Khrushchev", 2.6, MUTED), actor("user", "Kennedy at the end", 2.6, MUTED)
        m1, m2, m3 = g1_menu(["ignore", "escalate"]), g1_menu(["back down", "go on"]), g1_menu(["retreat", "the button"])
        cols4 = VGroup(*[VGroup(x_, m_).arrange(DOWN, buff=0.4) for x_, m_ in ((k1, m1), (h1, m2), (k3, m3))]) \
            .arrange(RIGHT, buff=1.5, aligned_edge=UP)
        m2.align_to(m1, UP)                                  # "Khrushchev" has no hanging letter to push it down
        chain = VGroup(*[Line(x_.pic.get_right() + RIGHT * 0.15, y_.pic.get_left() + LEFT * 0.15, color=GREY_B, stroke_width=6)
                         for x_, y_ in ((k1, h1), (h1, k3))])
        eyes = VGroup(*[icon("eye", 1.2, FOCUS).next_to(x_.pic, UP, buff=2.0) for x_ in (k1, h1)])
        fourth = st.place("full", VGroup(cols4, chain, eyes))
        a1 = CurvedArrow(k3.pic.get_top() + UP * 0.25, h1.pic.get_top() + UP * 0.25 + RIGHT * 0.2, color=FOCUS, stroke_width=7, angle=1.5)
        a2 = CurvedArrow(h1.pic.get_top() + UP * 0.25 + LEFT * 0.2, k1.pic.get_top() + UP * 0.25, color=FOCUS, stroke_width=7, angle=1.5)
        b.step(fourth + [Create(k1.pic), Create(h1.pic), Create(k3.pic), FadeIn(k1.cap), FadeIn(h1.cap), FadeIn(k3.cap),
                         FadeIn(m1), FadeIn(m2), FadeIn(m3), Create(chain)] + [FadeOut(qm)], t=1.2, cue="not the only one choosing")
        b.step([FadeToColor(h1, COL), Indicate(m2, color=COL)], t=0.9, cue="Khrushchev decides whether to back down")
        b.step([FadeToColor(k3, ROW), Create(a1)], t=1.0, cue="asking what Kennedy would do")
        b.step([FadeToColor(k1, ROW), Indicate(m1, color=ROW)], t=0.9, cue="Kennedy decides whether to escalate")
        b.step([Create(a2)], t=1.0, cue="asking what Khrushchev would do next")
        b.step([Create(eyes[0]), Create(eyes[1])], t=1.0, cue="read by both of them")

        # ---- 5. Alex and the road not taken
        t5 = GameTree(PHONE, width=10.6, height=4.8, words=BOS_WORDS)
        fifth = st.place("full", t5)
        qs = text("?", 110, FOCUS).next_to(t5.pay["Oo"], RIGHT, buff=0.5)
        b.step(fifth + t5.reveal(), t=1.2, cue="It is the same with Alex")
        b.step(t5.walk("Oo", KEEP) + [Indicate(t5.pay["Oo"], color=ROW)], t=0.9, cue="by comparing two evenings")
        b.step(t5.fade("F") + [m.animate.set_opacity(1) for m in (t5.pay["Ff"],)], t=1.0, cue="the stadium")
        b.step([Indicate(t5.pay["Ff"][0], color=ROW)], t=0.8, cue="would also have followed")
        b.step([FadeOut(t5.pay["Ff"])], t=0.8, cue="never happens")
        b.step([FadeIn(qs, scale=1.4), Indicate(t5.pay["Oo"], color=ROW)], t=0.9, cue="nothing to compare")
        b.step([FadeIn(t5.pay["Ff"]), FadeOut(qs)], t=0.9, cue="a comparison with a road not taken")
        b.step([Indicate(t5.edge["Ff"], color=FOCUS), Indicate(t5.edge["F"], color=FOCUS)], t=0.9, cue="where that road would have led")

        # ---- 6. on the path, off the path
        t6 = g1_cuba()
        sixth = st.place("full", t6)
        on, off = text("on the path", BODY, KEEP), text("off the path", BODY, FOCUS)
        legend = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.9, color=KEEP, stroke_width=10), on).arrange(RIGHT, buff=0.3),
                        VGroup(Line(ORIGIN, RIGHT * 0.9, color=FOCUS, stroke_width=10), off).arrange(RIGHT, buff=0.3)
                        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_corner(DL, buff=0.7)
        rest = [h for h in t6.edge if h not in ("E", "EB")]
        b.step(sixth + t6.reveal() + [Create(t6.oval[0])], t=1.2, cue="The branches that the players actually follow")
        b.step(t6.walk(["E", "EB"], KEEP) + [FadeIn(legend[0])], t=1.0, cue="called the path")
        b.step([t6.edge[h].animate.set_stroke(FOCUS, 7) for h in rest] + [FadeIn(legend[1])], t=1.1, cue="Everything else is off the path")
        b.step([Indicate(VGroup(*[t6.edge[h] for h in rest]), color=FOCUS, scale_factor=1.03)], t=0.9, cue="almost everything that matters")
        b.run()


# ================================================================== Act II, folding the tree


def g1_fold_board(cell=(1.75, 1.5), size=42):
    """Alex's two rows against the four letters of Chris, in the order oo, of, fo, ff."""
    pays = [[(2, 1), (2, 1), (0, 0), (0, 0)], [(0, 0), (1, 2), (0, 0), (1, 2)]]
    return PayoffMatrix(["O", "F"], ["oo", "of", "fo", "ff"], pays, row_player="Alex", col_player="Chris",
                        cell=cell, size=size)


def g1_box(m, cells, colour):
    return SurroundingRectangle(VGroup(*[m.cells[c] for c in cells]), color=colour, buff=0.06)


class BeatTreeToMatrix(Scene):
    """The tree folds into a board with three Nash equilibria. One picture, 87 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTreeToMatrix")
        t = GameTree(PHONE, width=3.6, height=5.2, size=30, pay_size=30, name_size=28)
        m = g1_fold_board()
        cellpair = lambda r, c: m.submobjects[2 * (r * 4 + c) + 1]  # noqa: E731
        first = st.place("full", VGroup(t, m).arrange(RIGHT, buff=0.7))
        road = {(0, 0): "Oo", (0, 1): "Oo", (0, 2): "Of", (0, 3): "Of", (1, 0): "Fo", (1, 1): "Ff", (1, 2): "Fo", (1, 3): "Ff"}
        grey = lambda h: [t.edge[k].animate.set_stroke(GREY_A, 4.5) for k in (h[:1], h)]  # noqa: E731
        lit = lambda h: t.walk(h, FOCUS)  # noqa: E731
        hide = [cellpair(r, c) for r in range(2) for c in range(4)]
        for p in hide:
            p.set_opacity(0)
        board_parts = [x for x in m.submobjects if x not in hide]
        cols = [m.col_labels[c] for c in range(4)]
        last = {"h": None}

        def cell(r, c):
            """Animations: the cell's payoffs appear and its road lights on the tree (the last road goes grey)."""
            h = road[(r, c)]
            out = ([a for a in grey(last["h"])] if last["h"] else []) + lit(h) + [cellpair(r, c).animate.set_opacity(1)]
            last["h"] = h
            return out

        b.step(first + t.reveal() + [FadeIn(VGroup(*[x for x in board_parts if x not in cols and x is not m.col_player]))] , t=1.4)
        b.step(st.show("title", title("Folding the tree into a matrix")) + [FadeIn(m.col_player)] + [FadeIn(x) for x in cols[:0]], t=0.6, cue="any tree can be folded")
        b.step([Indicate(VGroup(*m.row_labels), color=ROW)], t=0.8, cue="Alex has two strategies")
        b.step([FadeIn(VGroup(*cols))], t=0.8, cue="Chris has four letters")
        b.step([LaggedStart(*[Indicate(l, color=FOCUS) for l in cols], lag_ratio=0.5)], t=2.2, cue="Always opera, follow")
        b.step(cell(0, 0), t=0.8, cue="Alex goes to the opera")
        b.step(cell(0, 1), t=0.8, cue="or follow")
        b.step([Indicate(VGroup(cellpair(0, 0), cellpair(0, 1)), color=FOCUS)], t=0.8, cue="Two and one")
        b.step(cell(0, 2), t=0.8, cue="it says opposite")
        b.step(cell(0, 3), t=0.8, cue="or always football")
        b.step([Indicate(VGroup(cellpair(0, 2), cellpair(0, 3)), color=BROKEN)], t=0.8, cue="Zero and zero")
        b.step([Indicate(m.row_labels[1], color=ROW)], t=0.8, cue="Bottom row")
        b.step(cell(1, 0), t=0.8, cue="Always opera gives zero")
        b.step(cell(1, 1), t=0.8, cue="Follow gives one and two")
        b.step(cell(1, 2), t=0.8, cue="Opposite gives")
        b.step(cell(1, 3), t=0.8, cue="Always football gives")
        b.step([a for a in grey(last["h"])], t=0.5, cue="Now mark the best responses")

        # ---- best responses, Alex by column, then Chris by row
        mk = lambda r, c, w: m.mark(r, c, w)  # noqa: E731
        k = {key: mk(*key) for key in [(0, 0, 0), (0, 1, 0), (0, 2, 0), (1, 2, 0), (1, 3, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1), (1, 3, 1)]}
        colbox = [g1_box(m, [(0, c), (1, c)], ROW) for c in range(4)]
        rowbox = [g1_box(m, [(r, c) for c in range(4)], COL) for r in range(2)]
        b.step([Create(colbox[0]), Indicate(m.row_player, color=ROW)], t=0.8, cue="For Alex, column by column")
        b.step([Create(k[(0, 0, 0)])], t=0.7, cue="Against always opera, the opera")
        b.step([FadeOut(colbox[0]), Create(colbox[1]), Create(k[(0, 1, 0)])], t=0.8, cue="Against follow")
        b.step([Indicate(m.pay[(0, 1)][0], color=ROW), Indicate(m.pay[(1, 1)][0], color=BROKEN)], t=0.8, cue="two beats one")
        b.step([FadeOut(colbox[1]), Create(colbox[2]), Create(k[(0, 2, 0)]), Create(k[(1, 2, 0)])], t=1.0, cue="Against opposite")
        b.step([FadeOut(colbox[2]), Create(colbox[3]), Create(k[(1, 3, 0)])], t=0.8, cue="Against always football")
        b.step([FadeOut(colbox[3]), Create(rowbox[0]), Indicate(m.col_player, color=COL)], t=0.8, cue="For Chris, row by row")
        b.step([Create(k[(0, 0, 1)]), Create(k[(0, 1, 1)])], t=0.9, cue="always opera and follow both pay one")
        b.step([FadeOut(rowbox[0]), Create(rowbox[1]), Create(k[(1, 1, 1)]), Create(k[(1, 3, 1)])], t=1.0,
               cue="follow and always football both pay two")

        # ---- three equilibria, and how they end
        rings = [m.ring(0, 0), m.ring(0, 1), m.ring(1, 3)]
        b.step([FadeOut(rowbox[1])] + [Create(r) for r in rings], t=1.2, cue="Three cells carry both marks")
        b.step([Indicate(rings[0], color=FOCUS), Indicate(rings[1], color=FOCUS)], t=0.8, cue="Opera with always opera")
        b.step([Indicate(rings[2], color=FOCUS)], t=0.8, cue="Football with always football")
        b.step([Indicate(VGroup(*rings), color=FOCUS, scale_factor=1.04)], t=0.8, cue="Three Nash equilibria")
        b.step(lit("Oo") + [Indicate(t.pay["Oo"], color=FOCUS)], t=0.9, cue="The first two end at the opera")
        b.step([t.edge[k_].animate.set_stroke(GREY_A, 4.5) for k_ in ("O", "Oo")] + lit("Ff") + [Indicate(t.pay["Ff"], color=FOCUS)], t=0.9,
               cue="The third ends at the football")
        b.step([Indicate(t.node[""], color=FOCUS, scale_factor=2.0)], t=0.9, cue="plain common sense")
        b.step([t.edge[k_].animate.set_stroke(GREY_A, 4.5) for k_ in ("F", "Ff")] + [Indicate(t.who["O"], color=FOCUS), Indicate(t.who["F"], color=FOCUS)],
               t=1.0, cue="Something in the tree was lost")
        b.run()


# ================================================================== Act II, a letter or a coin


class BeatLetterOrCoin(Scene):
    """Mixed against behavioural strategies, Kuhn, perfect recall, the motorway. Seven pictures, 91 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatLetterOrCoin")
        ttl = title("Two ways to randomise")

        # ---- 1. the hat: a lottery over complete plans (the hat stands still; the sheets go in)
        sheets = VGroup(*[VGroup(icon("file-text", 2.0, WHITE), text(n, BODY, COL)).arrange(DOWN, buff=0.3)
                          for n in ("oo", "of", "fo", "ff")]).arrange_in_grid(2, 2, buff=0.4)
        for left, right in (sheets[:2], sheets[2:]):                    # a short "oo" set its sheet lower
            right.align_to(left, UP), level(left[1], right[1])
        hat = model("hat", 6.6, loop=False)
        drawn = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=5.6, size=LABEL + 4)
        mixed = text("mixed strategy", HEAD, KEEP)
        keep = VGroup(drawn, mixed).arrange(DOWN, buff=0.5).move_to(sheets)
        first = st.place("full", Group(VGroup(sheets, keep), hat).arrange(RIGHT, buff=1.4))
        lock = badge(drawn.paper, "lock", FOCUS, 1.1)
        mouth = hat.get_top() + DOWN * 0.5
        b.step(first + [FadeIn(sheets), FadeIn(hat)], t=1.2)
        b.step(st.show("title", ttl) + [Indicate(sheets, color=FOCUS, scale_factor=1.04)], t=0.8, cue="Last week players could randomise")
        b.step([Indicate(hat, color=FOCUS, scale_factor=1.04)], t=0.8, cue="The first uses a hat")
        b.step([FadeOut(sh, target_position=mouth, scale=0.3) for sh in sheets] + [Run(hat, 0.0, 0.4)], t=1.1, cue="Put the four letters in it")
        b.step([FadeIn(drawn.paper), FadeIn(drawn.head), FadeIn(drawn.rule), FadeIn(VGroup(*drawn.ask)), FadeIn(VGroup(*drawn.say)),
                Run(hat, 0.4, 0.8)], t=1.2, cue="Draw one before the game starts")
        b.step([Create(lock), Run(hat, 0.8, 1.0)], t=0.9, cue="seal it")
        b.step([Indicate(drawn.paper, color=FOCUS, scale_factor=1.03)], t=0.8, cue="obey it to the end")
        b.step([FadeIn(mixed)], t=0.8, cue="That is a mixed strategy")
        b.step([Indicate(mixed, color=FOCUS)], t=0.8, cue="a lottery over complete plans")

        # ---- 2. the coin: a separate lottery at each information set
        t2 = GameTree(PHONE, grow=RIGHT, width=7.4, height=4.6, size=30, pay_size=32, name_size=28)
        co, cf = model("coin-toss", 2.0, loop=False), model("coin-toss", 2.0, loop=False)
        behav = text("behavioural strategy", HEAD, KEEP)
        board = Group(Group(co, cf).arrange(DOWN, buff=0.3), t2).arrange(RIGHT, buff=1.0)
        second = st.place("full", Group(board, behav).arrange(DOWN, buff=0.4))
        yo, yf = t2.node["O"].get_y(), t2.node["F"].get_y()
        co.set_y(yo + 0.75)
        cf.set_y(yf + 0.75)
        links = [DashedLine([c_.get_x() + 0.75, y_, 0], t2.node[h].get_center(), color=GREY_B, stroke_width=3)
                 for c_, y_, h in ((co, yo, "O"), (cf, yf, "F"))]
        b.step(second + t2.reveal() + [FadeIn(co), FadeIn(cf)], t=1.2, cue="The second uses a coin")
        b.step([Create(links[0]), Create(links[1])], t=0.8, cue="Decide nothing in advance")
        b.step([Indicate(t2.node["O"], color=FOCUS, scale_factor=2.0)], t=0.8, cue="When the phone rings")
        b.step([Run(co, 0.0, 1.0)], t=1.6, cue="toss the coin for the situation")
        b.step([FadeIn(behav)], t=0.8, cue="That is a behavioural strategy")
        b.step([Run(cf, 0.0, 1.0)], t=1.6, cue="separate lottery at each")

        # ---- 3. two coins make four quarters
        def prob(tag, x):
            return text(tag, LABEL, GREY_A)
        pt = GameTree((1, {"o": (1, {"o": (0, 0), "f": (0, 0)}), "f": (1, {"o": (0, 0), "f": (0, 0)})}), names=("Chris", "Chris"),
                      width=5.0, height=4.2, grow=RIGHT, pays=False, words={"o": "\u00bd", "f": "\u00bd"}, size=34, name_size=24)
        # root: Chris's first coin; the two nodes after it: the second coin; the four endings are the four letters
        bar4 = bars([0.25] * 4, ["oo", "of", "fo", "ff"], [COL] * 4, height=3.6, width=1.0, gap=0.35, shown=["\u00bc"] * 4, size=HEAD)
        pt_w = text("two fair coins", BODY, GREY_A)
        third = st.place("full", Group(VGroup(pt, pt_w).arrange(DOWN, buff=0.3), bar4).arrange(RIGHT, buff=1.2))
        outl = VGroup(*[bb.copy().set_fill(opacity=0).set_stroke(GREY_D, 3) for bb in bar4.bar])
        b.step(third + pt.reveal("") + pt.reveal("o", "f") + [Create(bar4.base), *[FadeIn(x) for x in bar4.label], Create(outl)], t=1.2,
               cue="Are those two different things")
        b.step(pt.reveal("oo", "of", "fo", "ff") + [FadeIn(pt_w)], t=1.2, cue="Let Chris toss a fair coin at each node")
        b.step([Indicate(VGroup(*bar4.label), color=FOCUS)], t=0.8, cue="each of the four letters")
        b.step([GrowFromEdge(x, DOWN) for x in bar4.bar] + [FadeIn(x) for x in bar4.value], t=1.4, cue="comes up with probability")

        # ---- 4. the hat gives the same four bars; Alex cannot tell the difference
        hat4 = model("hat", 3.2, loop=False)
        bar4b = bars([0.25] * 4, ["oo", "of", "fo", "ff"], [COL] * 4, height=3.4, width=0.75, gap=0.22, shown=["\u00bc"] * 4, size=HEAD)
        wall = Rectangle(width=0.3, height=4.4, color=GREY_B, fill_color=GREY_D, fill_opacity=0.9, stroke_width=3)
        alex = actor("user", "Alex", 2.0, ROW)
        eye = icon("eye-question", 1.2, FOCUS)
        right4 = VGroup(alex, eye).arrange(DOWN, buff=0.3)
        fourth = st.place("full", Group(hat4, bar4b, wall, right4).arrange(RIGHT, buff=0.8))
        drops = [icon("file-text", 0.8, WHITE).move_to([hat4.get_x(), bar4b.bar[0].get_top()[1] + 1.15, 0]) for _ in range(4)]
        b.step(fourth + [FadeIn(hat4), Create(bar4b.base), *[FadeIn(x) for x in bar4b.label], *[GrowFromEdge(x, DOWN) for x in bar4b.bar],
                         *[FadeIn(x) for x in bar4b.value]], t=1.2, cue="Now put the four letters in a hat")
        b.step([Run(hat4, 0.0, 0.5)] + [FadeIn(d, shift=UP * 0.8) for d in drops], t=1.2, cue="one quarter each")
        b.step([d.animate.move_to(bar4b.bar[i].get_top() + UP * 1.15) for i, d in enumerate(drops)], t=0.9, cue="From the outside")
        b.step([FadeIn(wall), Create(alex.pic), FadeIn(alex.cap), Create(eye)], t=1.0, cue="Alex cannot tell")
        b.step([Indicate(eye, color=FOCUS, scale_factor=1.2)], t=0.8, cue="which one Chris is using")

        # ---- 5. Kuhn and perfect recall
        who = VGroup(text("Harold Kuhn", NUMBER, WHITE), text("1953", NUMBER, FOCUS)).arrange(DOWN, buff=0.3)
        chain = VGroup(*[Dot(radius=0.2, color=GREY_B) for _ in range(5)]).arrange(RIGHT, buff=1.0)
        for a_, b_ in zip(chain[:-1], chain[1:]):
            pass
        links5 = VGroup(*[Line(a_.get_center(), b_.get_center(), color=GREY_B, stroke_width=5) for a_, b_ in zip(chain[:-1], chain[1:])])
        head = icon("brain", 3.2, COL).next_to(chain, UP, buff=0.9)
        memo = VGroup(*[DashedLine(head.get_bottom(), d.get_center() + UP * 0.1, color=COL, stroke_width=3) for d in chain[:-1]])
        cond = text("perfect recall", HEAD, KEEP)
        right5 = VGroup(VGroup(head, memo, links5, chain), cond).arrange(DOWN, buff=0.5)
        fifth = st.place("full", VGroup(who, right5).arrange(RIGHT, buff=1.5))
        memo.become(VGroup(*[DashedLine(head.get_bottom() + DOWN * 0.15, d.get_center() + UP * 0.12, color=COL, stroke_width=3) for d in chain[:-1]]))
        b.step(fifth + [FadeIn(who[0]), Create(links5), Create(chain)], t=1.2, cue="Harold Kuhn proved")
        b.step([FadeIn(who[1], scale=1.2)], t=0.8, cue="nineteen fifty-three")
        b.step([Indicate(who, color=FOCUS, scale_factor=1.04)], t=0.8, cue="this always works")
        b.step([FadeIn(cond)], t=0.9, cue="Perfect recall")
        b.step([Create(head), Create(memo)], t=1.2, cue="No player ever forgets")
        b.step([FadeToColor(memo, BROKEN)], t=0.8, cue="What if they do forget")

        # ---- 6. the motorway: the car itself drives
        road = Line(LEFT * 6, RIGHT * 6, color=GREY_D, stroke_width=30)
        e1 = Line(LEFT * 1.3, LEFT * 1.3 + UP * 3.1, color=GREY_D, stroke_width=22)
        e2 = Line(RIGHT * 2.6, RIGHT * 2.6 + UP * 3.1, color=GREY_D, stroke_width=22)
        car = icon("car", 2.2, WHITE).move_to(LEFT * 4.8 + UP * 0.9)
        home = actor("home", "home", 2.2, KEEP)
        home.pic.next_to(e2, UP, buff=0.15)
        home.cap.next_to(home.pic, RIGHT, buff=0.2)
        other = icon("building-warehouse", 2.2, MUTED).next_to(e1, UP, buff=0.15)
        x1, x2 = (text(w, LABEL, GREY_A).next_to(e.get_start(), DOWN, buff=0.35) for w, e in (("exit 1", e1), ("exit 2", e2)))
        unsure = text("?", 110, FOCUS).next_to(car, UP, buff=0.4).shift(RIGHT * 0.5)
        cars = [car, car.copy(), car.copy()]
        sixth = st.place("full", VGroup(road, e1, e2, home, other, x1, x2, *cars, unsure))
        y0 = car.get_y()
        sx, e1x, e2x = car.get_x(), e1.get_x(), e2.get_x()
        top = e1.get_end()[1] - car.height / 2 - 0.1
        P = lambda *pts: VMobject(stroke_opacity=0).set_points_as_corners([[x_, y_, 0] for x_, y_ in pts])  # noqa: E731
        p_one = P((sx, y0), (e1x, y0), (e1x, top))
        p_none = P((sx, y0), (road.get_right()[0] - car.width / 2, y0))
        p_coin = P((sx, y0), (e2x, y0), (e2x, top))
        mk = [text("always take it", BODY, BROKEN), text("never take it", BODY, BROKEN), text("coin at each exit", BODY, KEEP)]
        for m_ in mk:
            m_.move_to([sx, home.pic.get_y(), 0]).align_to(road, LEFT)
        b.step(sixth + [Create(road), Create(e1), Create(e2), Create(car), FadeIn(x1), FadeIn(x2)], t=1.2, cue="Picture a tired driver")
        b.step([Create(other), FadeIn(unsure)], t=0.8, cue="Two exits look the same")
        b.step([Create(home.pic), FadeIn(home.cap)], t=0.9, cue="the way home")
        b.step([Indicate(unsure, color=FOCUS, scale_factor=1.3)], t=0.8, cue="cannot remember whether")
        b.step([FadeOut(unsure), FadeIn(mk[0])], t=0.6, cue="can only say")
        b.step([MoveAlongPath(cars[0], p_one)], t=1.3, cue="always take the exit")
        b.step([FadeOut(mk[0]), FadeOut(cars[0]), FadeIn(cars[1])], t=0.5, cue="or never")
        b.step([FadeIn(mk[1])], t=0.5, cue="take it")
        b.step([MoveAlongPath(cars[1], p_none)], t=1.6, cue="Neither one ever takes")
        b.step([FadeOut(mk[1]), FadeOut(cars[1]), FadeIn(cars[2])], t=0.6, cue="A coin tossed")
        b.step([FadeIn(mk[2])], t=0.5, cue="at each exit")
        b.step([MoveAlongPath(cars[2], p_coin), Indicate(home, color=KEEP)], t=1.2, cue="sometimes does")

        # ---- 7. the recap: each line of the letter, with the place it answers
        letter = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL, width=6.2, size=LABEL + 8, row=1.0)
        t7 = GameTree(PHONE, width=5.2, height=3.6, pays=False, size=30, name_size=26)
        t7.who["O"].shift(LEFT * 0.3)
        t7.who["F"].shift(RIGHT * 0.3)
        glow = text("including places you do not intend to go", BODY, FOCUS)
        seventh = st.place("full", VGroup(VGroup(letter, t7).arrange(RIGHT, buff=1.0), glow).arrange(DOWN, buff=0.6))
        boxes7 = [SurroundingRectangle(VGroup(letter.ask[k], letter.say[k]), color=WHITE, buff=0.12, stroke_width=4) for k in (0, 1)]
        rings7 = [Circle(0.25, color=WHITE, stroke_width=5).move_to(t7.node[h].get_center()) for h in ("O", "F")]
        b.step(seventh + [FadeIn(letter.paper), FadeIn(letter.head), FadeIn(letter.rule), FadeIn(VGroup(*letter.ask)),
                          FadeIn(VGroup(*letter.say)), FadeIn(VGroup(*t7.submobjects))], t=1.2, cue="We will assume that players remember")
        b.step([Indicate(letter.paper, color=FOCUS, scale_factor=1.03)], t=0.8, cue="whichever is easier")
        b.step([Indicate(letter.head, color=COL)], t=0.8, cue="A plan is a complete letter")
        b.step([Create(boxes7[0]), Create(rings7[0])], t=0.8, cue="One line for every place")
        b.step([Create(boxes7[1]), Create(rings7[1])], t=0.8, cue="you could be asked to choose")
        b.step([FadeToColor(boxes7[1], FOCUS), FadeToColor(rings7[1], FOCUS), FadeIn(glow)], t=1.0, cue="including the places")
        b.run()


# ================================================================== Act III, a bluff that Nash does not see


def g1_halves(sheet, first):
    """A g1_note torn in two between its words, drawn exactly over it: the halves, each with its word.

    first: how many letters stay on the left half. Call it after st.place, fade the note out as the
    halves come in, then move them apart."""
    box, words = sheet[0], sheet[1].copy()
    low, high = box.get_corner(DL), box.get_corner(UR)
    x = (words[first - 1].get_right()[0] + words[first].get_left()[0]) / 2
    zig = [[x + dx, low[1] + up * box.height, 0]
           for dx, up in ((0, 1), (0.2, 0.8), (-0.03, 0.62), (0.03, 0.38), (-0.2, 0.2), (0, 0))]
    kw = dict(color=GREY_A, stroke_width=3, fill_color=GREY_E, fill_opacity=0.7)
    return (VGroup(Polygon([low[0], high[1], 0], *zig, [low[0], low[1], 0], **kw), words[:first]),
            VGroup(Polygon([high[0], high[1], 0], *zig, [high[0], low[1], 0], **kw), words[first:]))


class BeatFootballOrNothing(Scene):
    """A Nash equilibrium held up by a bluff. Five pictures, 91 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFootballOrNothing")
        ttl = title("Would you really do it?")

        # ---- 1. the third equilibrium on the tree and in the letter
        t = GameTree(PHONE, width=6.8, height=4.6, words=BOS_WORDS, size=30, pay_size=32, name_size=26)
        letter = Letter("Chris", [("opera calls", "football"), ("stadium calls", "football")], COL, width=5.4, size=LABEL + 2)
        first = st.place("full", VGroup(t, letter).arrange(RIGHT, buff=0.9))
        b.step(first + t.reveal() + [FadeIn(letter.paper), FadeIn(letter.head), FadeIn(letter.rule)], t=1.4)
        b.step(st.show("title", ttl) + t.walk(["F", "Ff"], KEEP), t=0.9, cue="Look again at the third equilibrium")
        b.step([Indicate(t.who[""], color=ROW)], t=0.7, cue="Alex goes to the football")
        b.step([FadeIn(letter.ask[0]), FadeIn(letter.say[0]), FadeIn(letter.ask[1]), FadeIn(letter.say[1])] + t.walk(["Of"], BROKEN),
               t=1.1, cue="the letter of Chris says")
        b.step([Indicate(VGroup(*letter.say), color=FOCUS)], t=0.8, cue="always football")

        # ---- 2. the announcement at noon
        chris = actor("user", "Chris", 2.8, COL)
        horn = icon("speakerphone", 1.8, COL)
        said = text("\u201cfootball, wherever you are\u201d", BODY, COL)
        noon = text("noon", HEAD, GREY_A)
        left = VGroup(VGroup(chris, horn).arrange(RIGHT, buff=0.3), said, noon).arrange(DOWN, buff=0.35)
        alex = actor("user", "Alex", 2.8, ROW)
        o2, f2 = actor("masks-theater", "opera", 1.9, MUTED), actor("ball-football", "football", 1.9, MUTED)
        goals = VGroup(o2, f2).arrange(DOWN, buff=0.9)
        right = VGroup(alex, goals).arrange(RIGHT, buff=3.0)
        row2 = VGroup(left, right).arrange(RIGHT, buff=1.2)
        w0 = flow(alex, o2, "0", GREY_A, side=UP, size=BODY)
        w1 = flow(alex, f2, "1", GREY_A, side=DOWN, size=BODY)
        two = text("2", NUMBER, COL)
        second = st.place("full", VGroup(row2, w0, w1))
        two.next_to(chris.pic, LEFT, buff=0.5)
        b.step(second + [Create(chris.pic), FadeIn(chris.cap), Create(alex.pic), FadeIn(alex.cap), Create(o2.pic), Create(f2.pic),
                         FadeIn(o2.cap), FadeIn(f2.cap)], t=1.2, cue="Imagine that Chris announced it")
        b.step([Create(horn), FadeIn(noon)], t=0.8, cue="at noon")
        b.step([FadeIn(said)], t=0.9, cue="I am going to the football")
        b.step([FadeToColor(alex, ROW)], t=0.6, cue="If Alex believes that")
        b.step([GrowArrow(w0.arrow), FadeIn(w0.cap), FadeToColor(o2, BROKEN)], t=0.9, cue="the opera means an evening alone")
        b.step([GrowArrow(w1.arrow), FadeIn(w1.cap), FadeToColor(f2, WHITE)], t=0.9, cue="The football is worth one")
        b.step([FadeToColor(w1.arrow, KEEP), FadeToColor(f2, KEEP)], t=0.9, cue="So Alex goes to the football")
        b.step([FadeIn(two, scale=1.4)], t=0.9, cue="the best evening of all")

        # ---- 3. the Nash check: Alex's half, Chris's half, the tick between them
        a_f, a_o = actor("ball-football", "football: 1", 1.8, ROW), actor("masks-theater", "opera: 0", 1.8, MUTED)
        ax = VGroup(a_f, a_o).arrange(RIGHT, buff=2.0)
        alex_half = VGroup(text("Alex", HEAD, ROW), ax).arrange(DOWN, buff=0.6)
        c_f = actor("file-text", "ff: 2", 1.6, COL)
        alts = VGroup(actor("file-text", "oo: 0", 1.6, MUTED), actor("file-text", "of: 2", 1.6, MUTED),
                      actor("file-text", "fo: 0", 1.6, MUTED)).arrange(DOWN, buff=0.35)
        cx = VGroup(c_f, alts).arrange(RIGHT, buff=1.8)
        chris_half = VGroup(text("Chris", HEAD, COL), cx).arrange(DOWN, buff=0.6)
        blocks = VGroup(alex_half, chris_half).arrange(RIGHT, buff=2.6, aligned_edge=UP)
        ax.match_y(cx)
        level(a_f.cap, a_o.cap, c_f.cap, alts[1].cap)
        ar = flow(a_f, a_o, "alone", GREY_A, side=UP)
        cr = [flow(c_f, m_, None, GREY_A) for m_ in alts]
        third = st.place("full", VGroup(blocks, ar, *cr))
        cross = badge(a_o, "x", BROKEN, 1.2)
        tick = VGroup(*[icon("circle-check", 1.0, KEEP).next_to(half[0], RIGHT, buff=0.3) for half in (alex_half, chris_half)])
        b.step(third + [FadeIn(alex_half[0]), FadeIn(chris_half[0]), Create(a_f.pic), FadeIn(a_f.cap), Create(a_o.pic), FadeIn(a_o.cap),
                        Create(c_f.pic), FadeIn(c_f.cap), *[Create(m_.pic) for m_ in alts], *[FadeIn(m_.cap) for m_ in alts]],
               t=1.3, cue="Is it a Nash equilibrium")
        b.step([FadeToColor(a_f, ROW), FadeToColor(c_f, COL)], t=0.8, cue="Check both players")
        b.step([GrowArrow(ar.arrow), FadeIn(ar.cap), Create(cross)], t=1.0, cue="Alex cannot do better than football")
        b.step([GrowArrow(cr[0].arrow), GrowArrow(cr[1].arrow), GrowArrow(cr[2].arrow)], t=1.3, cue="Chris gets two")
        b.step([Indicate(alts, color=FOCUS)], t=0.8, cue="nothing pays more")
        b.step([Create(tick)], t=0.9, cue="So yes")

        # ---- 4. the bluff is called
        alex4 = actor("user", "Alex", 2.4, ROW)
        op4, fb4 = actor("masks-theater", "opera", 2.0, MUTED), actor("ball-football", "football", 2.0, MUTED)
        scene4 = VGroup(alex4, VGroup(op4, fb4).arrange(DOWN, buff=1.0)).arrange(RIGHT, buff=1.8)
        chris4 = actor("user", "Chris", 2.4, COL)
        note4 = g1_note("always football", width=3.6)
        c4 = VGroup(chris4, note4).arrange(DOWN, buff=0.5)
        cmp4 = bars([0, 1], ["football", "opera"], [COL, COL], height=2.6, width=1.2, gap=0.5, size=BODY)
        ring4 = icon("phone-ringing", 1.5, FOCUS)
        row4 = VGroup(scene4, c4, cmp4).arrange(RIGHT, buff=1.3)
        ring4.next_to(chris4.pic, UP, buff=0.2)
        fourth = st.place("full", VGroup(row4, ring4))
        hl, hr = g1_halves(note4, len("always"))
        goto = flow(chris4.pic, op4.pic, None, KEEP, arc=0.6)
        b.step(fourth + [Create(alex4.pic), FadeIn(alex4.cap), Create(op4.pic), Create(fb4.pic), FadeIn(op4.cap), FadeIn(fb4.cap),
                         Create(chris4.pic), FadeIn(chris4.cap), FadeIn(note4)], t=1.4, cue="Now let Alex call the bluff")
        b.step([FadeToColor(alex4, ROW), FadeToColor(op4, ROW)], t=0.8, cue="Alex goes to the opera anyway")
        b.step([Create(ring4)], t=0.8, cue="the phone rings")
        b.step([Indicate(chris4, color=COL)], t=0.7, cue="What does Chris do now")
        b.step([Indicate(note4, color=FOCUS)], t=0.7, cue="The letter says football")
        b.step([Create(cmp4.base), *[FadeIn(x) for x in cmp4.label], GrowFromEdge(cmp4.bar[0], DOWN), FadeIn(cmp4.value[0])], t=1.0,
               cue="Football alone pays zero")
        b.step([GrowFromEdge(cmp4.bar[1], DOWN), FadeIn(cmp4.value[1]), FadeToColor(cmp4.bar[1], KEEP)], t=0.9, cue="The opera with Alex pays one")
        b.step([FadeOut(note4), FadeIn(hl), FadeIn(hr)], t=0.4, cue="Chris tears up")
        b.step([hl.animate.shift(LEFT * 0.4 + DOWN * 0.15).rotate(0.2), hr.animate.shift(RIGHT * 0.4 + DOWN * 0.15).rotate(-0.2)],
               t=0.9, cue="the letter")
        b.step([GrowArrow(goto.arrow)], t=1.0, cue="goes to the opera")
        b.step([Indicate(VGroup(hl, hr), color=BROKEN, scale_factor=1.1)], t=0.8, cue="the threat worked only as long")

        # ---- 5. what Nash checks: the path, not the plan
        t5 = GameTree(PHONE, width=6.6, height=4.6, size=30, pay_size=32, name_size=26)
        l5 = Letter("Chris", [("opera calls", "football"), ("stadium calls", "football")], COL, width=5.4, size=LABEL + 2)
        never = text("never read", BODY, GREY_A)
        nc = text("not credible", HEAD, BROKEN)
        right5 = VGroup(l5, never, nc).arrange(DOWN, buff=0.35)
        fifth = st.place("full", VGroup(t5, right5).arrange(RIGHT, buff=1.8))
        lens = icon("zoom", 1.5, FOCUS)
        lens.move_to(t5.pay["Ff"].get_right() + RIGHT * 0.9)
        b.step(fifth + t5.reveal() + [FadeIn(l5.paper), FadeIn(l5.head), FadeIn(l5.rule), FadeIn(VGroup(*l5.ask)), FadeIn(VGroup(*l5.say))] + t5.walk(["F", "Ff"], KEEP),
               t=1.2, cue="In this equilibrium Alex goes to the football")
        b.step([Indicate(t5.node["O"], color=FOCUS, scale_factor=2.2), t5.edge["Of"].animate.set_stroke(GREY_D, 4.5)], t=0.9,
               cue="The call from the opera never comes")
        b.step([FadeToColor(l5.ask[0], GREY_D), FadeToColor(l5.say[0], GREY_D), FadeIn(never)], t=0.9, cue="never read")
        b.step([Indicate(l5.say[0], color=FOCUS)], t=0.8, cue="write anything there for free")
        b.step([Indicate(t5.node[""], color=FOCUS, scale_factor=2.0)], t=0.8, cue="That is what we lost")
        b.step([Create(lens)], t=1.0, cue="Nash checks the plans against the path")
        b.step([Indicate(t5.edge["Of"], color=BROKEN, scale_factor=1.1)], t=0.8, cue="Whatever is written off the path")
        b.step([Indicate(VGroup(*l5.ask, *l5.say), color=FOCUS, scale_factor=1.03)], t=0.8, cue="so nobody checks it")
        b.step([Indicate(lens, color=FOCUS, scale_factor=1.2)], t=0.8, cue="A threat that you would not carry")
        b.step([FadeIn(nc)], t=0.9, cue="is not credible")
        b.step([Create(badge(l5.paper, "x", BROKEN, 1.2))], t=0.8, cue="a test that throws it out")
        b.run()
