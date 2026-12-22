from scenes_common import *

# ---- scenes ----

from video_explainer.manim_kit import cue_times


class G2Beat(Beat):
    """Beat that stretches each gesture into the narration's slack (up to G2_LONGEST seconds).

    A quick highlight followed by a long still reads as a frozen picture; the same gesture
    spread over the gap to the next cue keeps the picture moving.
    """

    G2_LONGEST = 2.0

    def run(self):
        cued = [c for *_, c in self._steps if c]
        times = iter(cue_times(self.beat_id, cued) if cued else [])
        pins = [(0, 0.0)] + [(i, next(times)) for i, st_ in enumerate(self._steps) if st_[3]]
        if len(pins) > 1 and pins[1][0] == 0:
            pins = pins[1:]
        pins.append((len(self._steps), self.total))
        for (i, a), (j, b_) in zip(pins, pins[1:]):
            slack = b_ - a - sum(s_[1] for s_ in self._steps[i:j]) - 0.1 * (j - i)
            for _ in range(4):
                open_ = [k for k in range(i, j) if self._steps[k][1] < self.G2_LONGEST and self._steps[k][0]]
                if slack <= 0.05 or not open_:
                    break
                share = slack / len(open_)
                for k in open_:
                    an, t, h, c = self._steps[k]
                    add = min(share, self.G2_LONGEST - t)
                    self._steps[k] = (an, t + add, h, c)
                    slack -= add
        super().run()


def g2_x(mob, size=0.7):
    """A red cross on a drawing's corner: the practice that looks like a mistake."""
    return badge(mob.pic if hasattr(mob, "pic") else mob, "x", BROKEN, size)


class BeatToyota(Scene):
    """Toyota's situation, its five practices and two details, then Ford's eyes. 6 pictures."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatToyota")

        # ---- 1. the opposite of Ford's situation
        home = actor("home", "a small\nhome market", 2.3, MUTED)
        many = actor("car", "many vehicles,\nsmall numbers", 2.3, MUTED)
        cash = actor("coin", "very little\ncapital", 2.3, MUTED)
        machines = actor("settings", "no money for Ford's\ndedicated machines", 2.1, MUTED)
        stock = actor("packages", "no money for\nmountains of inventory", 2.1, MUTED)
        top = VGroup(home, many, cash).arrange(RIGHT, buff=1.6)
        low = VGroup(machines, stock).arrange(RIGHT, buff=2.6)
        first = st.place("full", VGroup(top, low).arrange(DOWN, buff=0.6))
        b.step(first + [Create(VGroup(*[a.pic for a in (home, many, cash, machines, stock)]),
                               lag_ratio=0.15),
                        *[FadeIn(a.cap) for a in (home, many, cash, machines, stock)]], t=1.4)
        b.step([FadeToColor(home, OBJ), Indicate(home.pic, scale_factor=1.25, color=OBJ)], t=0.6, cue="small home market")
        b.step([FadeToColor(many, OBJ), Indicate(many.pic, scale_factor=1.25, color=OBJ)], t=0.6, cue="many different")
        b.step([FadeToColor(cash, FOCUS), Indicate(cash.pic, scale_factor=1.25, color=FOCUS)], t=0.6, cue="very little capital")
        b.step([FadeToColor(machines, WHITE), *st.add_to('full', g2_x(machines), Create)], t=0.8, cue="dedicated machines")
        b.step([FadeToColor(stock, WHITE), *st.add_to('full', g2_x(stock), Create)], t=0.8, cue="mountains of inventory")

        # ---- 2. Ohno and the pull system
        ohno = Group(photo("taiichi-ohno", width=3.6),
                     text("Taiichi Ohno", BODY, OBJ)).arrange(DOWN, buff=0.2)
        kb = model("kanban", width=7.0, loop=False)
        pull = text("pulled by the next station", BODY, KEEP)
        pushed = VGroup(icon("calendar", 1.1, MUTED), text("a schedule\nfrom above", LABEL, MUTED,
                                                           line_spacing=0.8)).arrange(DOWN, buff=0.1)
        card_tag = text("the card: a kanban", BODY, FOCUS)
        none = text("almost no inventory between stations", LABEL, FOCUS)
        right = Group(kb, card_tag, pull, none).arrange(DOWN, buff=0.25)
        second = st.place("full", Group(Group(ohno, pushed).arrange(DOWN, buff=0.4), right)
                          .arrange(RIGHT, buff=0.9))
        cross = g2_x(pushed[0], 0.6)
        b.step(second + [FadeIn(ohno[0]), FadeIn(kb)], t=1.0, cue="Over the decades")
        b.step([Indicate(kb, scale_factor=1.04)], t=0.8, cue="on the shop floor")
        b.step([FadeIn(ohno[1]), Circumscribe(ohno, color=OBJ)], t=1.0, cue="Taiichi Ohno")
        b.step([Indicate(kb, scale_factor=1.04)], t=0.8, cue="built a different")
        b.step(st.show("title", title("One: just in time", OBJ)), t=0.6, cue="Just in time")
        b.step([Indicate(kb, scale_factor=1.04)], t=0.8, cue="Each station")
        b.step([Run(kb, 0.0, 0.15)], t=1.2, cue="produces only what")
        b.step([Run(kb, 0.15, 0.3)], t=1.2, cue="has asked for")
        b.step([FadeIn(card_tag)], t=0.7, cue="a kanban")
        b.step([FadeIn(pull)] + [Run(kb, 0.3, 0.75)], t=1.8, cue="Production is pulled by the next")
        b.step([FadeIn(pushed), *st.add_to('full', cross, Create)], t=0.8, cue="not pushed by a schedule")
        b.step([Run(kb, 0.75, 1.0), FadeIn(none)], t=1.6, cue="Almost no inventory")

        # ---- 3. five practices in a row under Toyota's name
        kinds = [("clipboard-list", "just\nin time"), ("refresh", "quick\nchangeovers"),
                 ("bell-ringing", "anyone stops\nthe line"), ("users-group", "multi-skilled\nteams"),
                 ("truck-delivery", "few long-term\nsuppliers")]
        five = [actor(n, w, 2.0, OBJ if i == 0 else MUTED) for i, (n, w) in enumerate(kinds)]
        row = VGroup(*five).arrange(RIGHT, buff=0.7)
        cause = actor("zoom-check", "cause found,\nremoved", 1.5, KEEP)
        cause.next_to(row, DOWN, buff=0.4).align_to(five[2], LEFT)
        third = st.place("full", VGroup(row, cause))
        b.step(third + st.show("title", title("Toyota", OBJ))
               + [Create(VGroup(*[a.pic for a in five]), lag_ratio=0.1),
                  *[FadeIn(a.cap) for a in five]], t=1.2,
               cue="Quick changeovers")
        b.step([FadeToColor(five[1], OBJ)], t=0.6, cue="A press can be switched")
        b.step([FadeToColor(five[2], OBJ)], t=0.6, cue="Any worker can stop")
        b.step([Indicate(five[2].pic, color=FOCUS)], t=0.8, cue="pulling a cord")
        b.step([Create(cause.pic), FadeIn(cause.cap)], t=0.9, cue="forces the cause")
        b.step([FadeToColor(five[3], OBJ)], t=0.6, cue="multi-skilled teams")
        b.step([Indicate(five[3].pic, color=FOCUS)], t=0.8, cue="rotate jobs")
        b.step([FadeToColor(five[4], OBJ)], t=0.6, cue="A few suppliers")
        b.step([Indicate(five[4].pic, color=FOCUS)], t=0.8, cue="share information")

        # ---- 4. two details: repair and redesign
        own = actor("tool", "Toyota: operators\nrepair their own\nequipment", 2.2, MUTED)
        wait = actor("clock", "United States: a\nseparate job, the\noperator waits", 2.2, MUTED)
        repairs = VGroup(own, wait).arrange(DOWN, buff=0.5)
        redo = bars([1, 2], ["GM,\n1950s-60s", "Toyota"], [MUTED, OBJ], height=3.4, width=1.4,
                    gap=1.2, shown=["every\n12 years", "twice as\noften"])
        head = text("major redesign of a car", BODY).next_to(redo, UP, buff=0.4)
        fourth = st.place("full", VGroup(repairs, VGroup(redo, head)).arrange(RIGHT, buff=1.4))
        b.step(fourth + st.clear("title") + [Create(own.pic), Create(wait.pic), FadeIn(own.cap),
                                              FadeIn(wait.cap), FadeIn(head), Create(redo.base)],
               t=1.2, cue="Milgrom and Roberts")
        b.step([FadeToColor(own, OBJ)], t=0.6, cue="trained its machine")
        b.step([FadeToColor(wait, FOCUS)], t=0.6, cue="in the United States repair")
        b.step([Indicate(wait.pic, color=BROKEN)], t=0.8, cue="waiting for the specialist")
        b.step([GrowFromEdge(redo.bar[1], DOWN), FadeIn(redo.value[1]), FadeIn(redo.label[1])],
               t=1.0, cue="Toyota redesigned its cars")
        b.step([GrowFromEdge(redo.bar[0], DOWN), FadeIn(redo.value[0]), FadeIn(redo.label[0])],
               t=1.0, cue="which in the")
        b.step([Indicate(redo.value[0], color=FOCUS)], t=0.8, cue="once every twelve years")

        # ---- 5. through Ford's eyes
        pairs = [("packages", "no inventory", "alert-triangle", "any hiccup\nstops the line"),
                 ("bell-ringing", "workers may stop\nthe line", "trash", "output thrown\naway"),
                 ("truck-delivery", "a handful of\nsuppliers", "lock", "at their\nmercy")]
        cols, fears = [], []
        for pic, cap, fpic, fcap in pairs:
            p, f = actor(pic, cap, 2.0, OBJ), actor(fpic, fcap, 2.0, MUTED)
            cols.append(p)
            fears.append(f)
        for p, f in zip(cols, fears):
            f.next_to(p, DOWN, buff=1.5)
        grid = VGroup(*[VGroup(p, f) for p, f in zip(cols, fears)]).arrange(RIGHT, buff=2.0)
        fifth = st.place("full", grid)
        arrows = [flow(p.cap, f.pic, colour=MUTED) for p, f in zip(cols, fears)]
        b.step(fifth + st.show("title", title("Through Ford's eyes", FOCUS))
               + [*st.add_to('full', VGroup(*arrows), lambda m: AnimationGroup(*[GrowArrow(x.arrow) for x in arrows])), Create(VGroup(*[a.pic for a in cols + fears]), lag_ratio=0.1),
                  *[FadeIn(a.cap) for a in cols + fears]], t=1.2, cue="Now look at")
        for i, (cue, tone) in enumerate((("No inventory", BROKEN), ("Let workers stop the line", BROKEN),
                                         ("Depend on a handful", BROKEN))):
            b.step([FadeToColor(fears[i], tone), *st.add_to('full', g2_x(cols[i]), Create)], t=0.8, cue=cue)
        b.step([Indicate(VGroup(*[a.pic for a in cols]), color=BROKEN)], t=0.9, cue="looks like a mistake")

        # ---- 6. Cabral's puzzle
        ring = [actor(n, w, 1.5, OBJ) for n, w in kinds]
        centre = text("?", 140, FOCUS)
        circle = VGroup(*ring)
        import math
        for i, a in enumerate(ring):
            ang = math.pi / 2 - 2 * math.pi * i / 5
            a.move_to([4.6 * math.cos(ang), 1.9 * math.sin(ang) - 0.1, 0])
        ties = VGroup(*[Line(ring[i].pic.get_center(), ring[j].pic.get_center(), color=MUTED,
                             stroke_width=2, stroke_opacity=0.4) for i in range(5) for j in range(i + 1, 5)])
        sixth = st.place("full", VGroup(ties, circle, centre))
        b.step(sixth + st.show("title", title("Luis Cabral's puzzle"))
               + [FadeIn(ties), Create(VGroup(*[a.pic for a in ring]), lag_ratio=0.1),
                  *[FadeIn(a.cap) for a in ring]], t=1.3, cue="The industrial economist")
        b.step([Indicate(ring[4], color=FOCUS)], t=0.8, cue="procurement")
        b.step([FadeIn(centre, scale=1.4), Flash(ring[4].pic, color=KEEP)], t=0.9,
               cue="clearly superior")
        b.step([Indicate(circle, color=FOCUS)], t=1.0, cue="so many different aspects")
        b.step([Indicate(centre, color=BROKEN)], t=1.0, cue="crucial success factors")
        b.run()


FIRM = (WHITE, ORANGE, OBJ)
FIRM_NAMES = ("Ford", "GM", "Toyota")


def g2_icons(names, size, colour=MUTED):
    """One cell: one to three drawings in a row."""
    return VGroup(*[icon(n, size, colour) for n in names]).arrange(RIGHT, buff=0.12)


def g2_trio(cells, heads=True):
    """Three firm columns: a name over a picture (photo, model or drawing) with its caption.

    cells: three mobjects, already captioned. Returns (group, heads) laid out in a row.
    """
    cols = []
    names = [text(n, HEAD, c) for n, c in zip(FIRM_NAMES, FIRM)]
    for n, c in zip(names, cells):
        cols.append(Group(n, c).arrange(DOWN, buff=0.35))
    return Group(*cols).arrange(RIGHT, buff=0.9, aligned_edge=UP), names


def g2_bond(st, f):
    """Reveal a flow inside the current picture, so it leaves with it."""
    return st.add_to("full", f, lambda m: AnimationGroup(GrowArrow(m.arrow), FadeIn(m.cap)))


class BeatTwoProblems(Scene):
    """Coordination and motivation, at Ford, GM and Toyota; the course map; the fit. 7 pictures."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatTwoProblems")

        # ---- 1. coordination: many people, pieces that must fit
        crowd = actor("users-group", "thousands of people,\neach knows a small piece", 2.6, MUTED)
        fit = actor("puzzle", "pieces that fit", 2.6, MUTED)
        link = flow(crowd, fit, colour=MUTED)
        needs = [actor(n, w, 1.7, MUTED) for n, w in (("check", "the right things"),
                                                       ("clock", "at the right time"),
                                                       ("chart-bar", "in the right quantities"))]
        top = VGroup(crowd, fit).arrange(RIGHT, buff=3.2)
        low = VGroup(*needs).arrange(RIGHT, buff=1.5)
        first = st.place("full", VGroup(top, low).arrange(DOWN, buff=0.7))
        link = flow(crowd, fit, colour=MUTED)
        b.step(first + [Create(crowd.pic), Create(fit.pic), FadeIn(crowd.cap), FadeIn(fit.cap),
                        Create(VGroup(*[n.pic for n in needs])), *[FadeIn(n.cap) for n in needs]],
               t=1.2)
        b.step([Indicate(crowd, color=FOCUS)], t=0.8, cue="name what each of them")
        b.step(st.show("title", title("Two problems")), t=0.6, cue="two problems")
        b.step(st.show("title", title("1. Coordination", FOCUS)) + [FadeToColor(crowd, WHITE)],
               t=0.8, cue="The first is coordination")
        b.step([FadeToColor(needs[0], OBJ)], t=0.6, cue="the right things")
        b.step([FadeToColor(needs[1], OBJ)], t=0.6, cue="the right time")
        b.step([FadeToColor(needs[2], OBJ)], t=0.6, cue="the right quantities")
        b.step(st.add_to("full", link, lambda m: GrowArrow(m.arrow)) + [FadeToColor(fit, KEEP)], t=0.9, cue="their pieces fit")

        # ---- 2. coordination at the three firms
        ford = Group(photo("ford-line-1913", width=3.9),
                     text("the line sets\neveryone's pace", LABEL, MUTED, line_spacing=0.8)) \
            .arrange(DOWN, buff=0.2)
        gm_c = VGroup(icon("building-bank", 1.5, MUTED),
                      VGroup(*[icon("building-factory-2", 0.9, MUTED) for _ in range(3)])
                      .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.35)
        gm = VGroup(gm_c, text("the centre: money\nthe divisions: products", LABEL, MUTED,
                               line_spacing=0.8)).arrange(DOWN, buff=0.25)
        kb = model("kanban", width=3.9, loop=False)
        toyota = Group(kb, text("a card travels back\nup the line", LABEL, MUTED,
                                line_spacing=0.8)).arrange(DOWN, buff=0.2)
        trio, names = g2_trio([ford, gm, toyota])
        second = st.place("full", trio)
        b.step(second + [FadeIn(trio)] + st.show("title", title("Coordination")), t=1.2,
               cue="At Ford, the line")
        b.step([FadeToColor(ford[1], WHITE)], t=0.6, cue="its speed sets everyone's pace")
        b.step([Indicate(ford[0], scale_factor=1.03)], t=0.8, cue="almost nothing to decide")
        b.step([FadeToColor(gm, ORANGE)], t=0.6, cue="At GM, the centre")
        b.step([Indicate(gm_c[1], color=FOCUS)], t=0.8, cue="each division")
        b.step([FadeToColor(toyota[1], OBJ)], t=0.6, cue="At Toyota, a card")
        b.step([Run(kb, 0.0, 0.3)], t=2.0, cue="tells each station")

        # ---- 3. motivation: own interests
        own = actor("target", "each has their\nown interests", 2.6, MUTED)
        acts = [actor(n, w, 2.0, MUTED) for n, w in (("clock", "show up"),
                                                      ("stopwatch", "keep the pace"),
                                                      ("alert-triangle", "report the defect,\nnot pass it on"))]
        wants = VGroup(*acts).arrange(RIGHT, buff=1.2)
        third = st.place("full", VGroup(own, wants).arrange(RIGHT, buff=1.8))
        b.step(third + st.show("title", title("2. Motivation", FOCUS))
               + [Create(own.pic), FadeIn(own.cap), Create(VGroup(*[a.pic for a in acts])),
                  *[FadeIn(a.cap) for a in acts]], t=1.2, cue="The second is motivation")
        b.step([FadeToColor(own, WHITE)], t=0.6, cue="their own interests")
        b.step([FadeToColor(acts[0], OBJ)], t=0.6, cue="to show up")
        b.step([FadeToColor(acts[1], OBJ)], t=0.6, cue="to keep the pace")
        b.step([FadeToColor(acts[2], OBJ)], t=0.6, cue="to report the defect")

        # ---- 4. motivation at the three firms
        f4 = VGroup(icon("currency-dollar", 1.8, MUTED),
                    text("the five dollar day", LABEL, MUTED)).arrange(DOWN, buff=0.3)
        g4 = VGroup(VGroup(icon("building-factory-2", 1.1, MUTED), icon("chart-line", 1.1, MUTED))
                    .arrange(RIGHT, buff=0.3),
                    text("divisions judged,\nmanagers rewarded,\nby return on capital", LABEL,
                         MUTED, line_spacing=0.8)).arrange(DOWN, buff=0.3)
        t4 = VGroup(VGroup(icon("users-group", 1.1, MUTED), icon("shield-check", 1.1, MUTED))
                    .arrange(RIGHT, buff=0.3),
                    text("teams own their quality;\nlong-term employment", LABEL, MUTED,
                         line_spacing=0.8)).arrange(DOWN, buff=0.3)
        trio4, names4 = g2_trio([f4, g4, t4])
        fourth = st.place("full", trio4)
        b.step(fourth + st.show("title", title("Motivation", FOCUS)) + [FadeIn(trio4), FadeToColor(f4, WHITE)], t=1.2,
               cue="At Ford, the five dollar day")
        b.step([FadeToColor(g4, ORANGE)], t=0.6, cue="At GM, divisions judged")
        b.step([Indicate(g4[0][1], color=FOCUS)], t=0.8, cue="return on capital")
        b.step([FadeToColor(t4, OBJ)], t=0.6, cue="At Toyota, teams responsible")
        b.step([Indicate(t4[0][1], color=FOCUS)], t=0.8, cue="long-term employment")

        # ---- 5. information against interests
        info = actor("message-circle", "who knows what, and\nhow it reaches whoever decides", 2.6, MUTED)
        wish = actor("heart", "who wants what, and\nhow to line it up with the plan", 2.6, MUTED)
        k_coord = text("Coordination", HEAD, FOCUS)
        k_mot = text("Motivation", HEAD, FOCUS)
        left = VGroup(k_coord, info).arrange(DOWN, buff=0.4)
        right = VGroup(k_mot, wish).arrange(DOWN, buff=0.4)
        fifth = st.place("full", VGroup(left, right).arrange(RIGHT, buff=2.4))
        b.step(fifth + st.clear("title") + [FadeIn(k_coord), FadeIn(k_mot), Create(info.pic),
                                            Create(wish.pic), FadeIn(info.cap), FadeIn(wish.cap)],
               t=1.2, cue="Coordination is about information")
        b.step([FadeToColor(info, WHITE)], t=0.6, cue="who knows")
        b.step([FadeToColor(wish, WHITE)], t=0.6, cue="Motivation is about interests")
        b.step([Indicate(wish.pic, color=FOCUS)], t=0.8, cue="who wants what")
        b.step([FadeToColor(info, KEEP), FadeToColor(wish, KEEP)], t=0.8, cue="what the organisation needs")
        b.step([Indicate(k_coord, color=FOCUS), Indicate(k_mot, color=FOCUS)], t=0.9, cue="These two words")
        b.step([Circumscribe(VGroup(left, right), color=OBJ)], t=1.0, cue="where the three cases lead")

        # ---- 6. the course
        coord = [actor(n, w, 1.7, MUTED) for n, w in (("building-store", "markets"),
                                                      ("hierarchy-3", "management"))]
        motiv = [actor(n, w, 1.7, MUTED) for n, w in (("file-text", "contracts"),
                                                      ("lock", "private\ninformation"),
                                                      ("user-x", "adverse\nselection"),
                                                      ("eye-off", "moral\nhazard"),
                                                      ("coin", "incentives"))]
        h_c = text("Aulas 6 to 8: coordination", BODY, FOCUS)
        h_m = text("Aulas 9 to 16: motivation", BODY, FOCUS)
        r_c = VGroup(h_c, VGroup(*coord).arrange(RIGHT, buff=1.0)).arrange(DOWN, buff=0.3)
        r_m = VGroup(h_m, VGroup(*motiv).arrange(RIGHT, buff=0.7)).arrange(DOWN, buff=0.3)
        sixth = st.place("full", VGroup(r_c, r_m).arrange(DOWN, buff=0.7))
        b.step(sixth + [FadeIn(h_c), FadeIn(h_m),
                        Create(VGroup(*[a.pic for a in coord + motiv]), lag_ratio=0.1),
                        *[FadeIn(a.cap) for a in coord + motiv]], t=1.4,
               cue="they organise this whole course")
        b.step([FadeToColor(coord[0], OBJ)], t=0.6, cue="by markets")
        b.step([FadeToColor(coord[1], OBJ)], t=0.6, cue="and by management")
        for a, cue in zip(motiv, ("contracts", "private information", "adverse selection",
                                  "moral hazard", "and incentives")):
            b.step([FadeToColor(a, KEEP)], t=0.6, cue=cue)

        # ---- 7. the fit
        c1, m1 = actor("network", "coordination\nchoices", 1.7, OBJ), actor("heart", "motivation\nchoices", 1.7, OBJ)
        d2, i2 = actor("user-check", "delegated\nauthority", 1.7, MUTED), actor("coin", "incentives", 1.7, MUTED)
        a3, w3 = actor("bell-ringing", "anyone may stop\nthe line", 1.7, MUTED), actor("users-group", "workers motivated to\nstop it for good reasons", 1.7, MUTED)
        rows = [VGroup(x, y).arrange(RIGHT, buff=4.0) for x, y in ((c1, m1), (d2, i2), (a3, w3))]
        seventh = st.place("full", VGroup(*rows).arrange(DOWN, buff=0.35))
        bonds = [flow(x, y, l, colour=KEEP, side=UP) for (x, y), l in ((((c1, m1)), "fit"),
                                                                      ((d2, i2), "complements"),
                                                                      ((a3, w3), "the same fit"))]
        b.step(seventh + [Create(VGroup(*[x.pic for x in (c1, m1, d2, i2, a3, w3)]), lag_ratio=0.1),
                          *[FadeIn(x.cap) for x in (c1, m1, d2, i2, a3, w3)]], t=1.3,
               cue="And notice")
        b.step(g2_bond(st, bonds[0]), t=0.9, cue="fit each other")
        b.step([FadeToColor(d2, OBJ), FadeToColor(i2, OBJ)], t=0.7, cue="Milgrom and Roberts say it")
        b.step(g2_bond(st, bonds[1]), t=0.9, cue="are complements")
        b.step([FadeToColor(a3, OBJ)], t=0.7, cue="Toyota can let anyone")
        b.step([FadeToColor(w3, OBJ)] + g2_bond(st, bonds[2]), t=0.9,
               cue="motivated to stop it")
        b.step([Indicate(VGroup(*rows), color=FOCUS, scale_factor=1.03)], t=1.0, cue="That fit is")
        b.run()


G2_TABLE = [
    ("products", [["car"], ["stairs-up"], ["car", "truck", "bus"]]),
    ("machines", [["tool"], ["puzzle"], ["refresh"]]),
    ("inventory", [["packages"], ["packages"], ["packages"]]),
    ("jobs", [["user"], ["user"], ["users-group"]]),
    ("who may stop", [["briefcase"], ["briefcase"], ["bell-ringing"]]),
    ("suppliers", [["building-factory-2"], ["truck", "truck", "truck"], ["heart-handshake"]]),
]


def g2_table(cols=(0, 1, 2), step=0.94, gap=3.2, size=0.8, tint=None):
    """Firms as columns, practices as rows of drawings, all grey.

    Returns (group, cell, label, head): cell[(r, k)] is the drawing of column k in row r.
    """
    cell, label, head, parts = {}, [], [], []
    xs = [gap * k for k in range(len(cols))]
    for k, c in enumerate(cols):
        h = text(FIRM_NAMES[c], HEAD, FIRM[c]).move_to([xs[k], 0.9, 0])
        head.append(h)
        parts.append(h)
    for r, (name, per_firm) in enumerate(G2_TABLE):
        y = -step * r
        lab = text(name, LABEL, MUTED).move_to([-3.0, y, 0])
        label.append(lab)
        parts.append(lab)
        for k, c in enumerate(cols):
            names = per_firm[c]
            m = g2_icons(names, size if len(names) == 1 else size * 0.7,
                         tint[k] if tint else MUTED).move_to([xs[k], y, 0])
            cell[(r, k)] = m
            parts.append(m)
    return VGroup(*parts), cell, label, head


class BeatThreeSystems(Scene):
    """Ford, GM and Toyota practice by practice; three coherent systems; GM copies one by one."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatThreeSystems")

        # ---- 1. three firms
        firms = [actor("building-factory-2", n, 2.8, MUTED) for n in FIRM_NAMES]
        first = st.place("full", VGroup(*firms).arrange(RIGHT, buff=2.0))
        b.step(first + [Create(VGroup(*[f.pic for f in firms]), lag_ratio=0.2),
                        *[FadeIn(f.cap) for f in firms]], t=0.8)
        b.step([Indicate(VGroup(*firms), color=FOCUS)], t=0.9, cue="one industry")
        b.step([FadeToColor(f, c) for f, c in zip(firms, FIRM)], t=0.9, cue="side by side")

        # ---- 2. the table, as drawings
        grid, cell, label, head = g2_table()
        second = st.place("full", grid)
        every = [m for m in grid]
        b.step(second + [FadeIn(grid)] + st.show("title", title("a caricature of each system")),
               t=1.2, cue="in broad strokes")

        def light(r, ks, cue, extra=()):
            b.step([FadeToColor(cell[(r, k)], FIRM[k]) for k in ks] + [Indicate(cell[(r, k)], scale_factor=1.5, color=FIRM[k]) for k in ks]
                   + [FadeToColor(label[r], WHITE)]
                   + list(extra), t=0.7, cue=cue)

        light(0, [0], "Ford makes one model")
        light(0, [1], "GM a ladder")
        light(0, [2], "Toyota many models")
        light(1, [0], "Ford's are dedicated")
        light(1, [1], "GM's are specialised")
        light(1, [2], "Toyota's are flexible")
        light(2, [0, 1], "Ford and GM hold buffers")
        light(2, [2], "Toyota holds almost none", [*st.add_to("full", g2_x(cell[(2, 2)], 0.45), Create)])
        light(3, [0, 1], "narrow at Ford and GM")
        light(3, [2], "Broad, and rotating")
        light(4, [0, 1], "at Ford and GM, managers")
        light(4, [2], "At Toyota, anyone")
        light(5, [0], "Ford makes its own")
        light(5, [1], "GM buys from many")
        light(5, [2], "Toyota keeps a few")
        col = VGroup(head[2], *[cell[(r, 2)] for r in range(6)])
        rowbox = VGroup(label[1], *[cell[(1, k)] for k in range(3)])
        b.step([Circumscribe(col, color=FOCUS)], t=1.0, cue="down a column")
        b.step([Circumscribe(rowbox, color=FOCUS)], t=1.0, cue="across a row")
        b.step([Indicate(rowbox, color=BROKEN)], t=0.9, cue="three different answers")
        b.step([Indicate(VGroup(*[cell[(r, k)] for r in range(6) for k in range(3)]), color=FOCUS,
                         scale_factor=1.03)], t=0.9, cue="the same design question")
        b.step(st.show("title", title("a list of practices  vs  a system", FOCUS)), t=0.8,
               cue="the difference between a list of practices")
        b.step([Circumscribe(VGroup(head[1], *[cell[(r, 1)] for r in range(6)]), color=FOCUS)],
               t=1.2, cue="the columns matter more")

        # ---- 3. each system answers its own environment
        sys_ = [actor("building-factory-2", n, 1.9, c) for n, c in zip(FIRM_NAMES, FIRM)]
        env = [text(w, NUMBER, FOCUS) for w in ("a", "q", "F")]
        for e, s_ in zip(env, sys_):
            pass
        top = VGroup(*sys_).arrange(RIGHT, buff=0.9)
        bottom = VGroup(*env).arrange(RIGHT, buff=2.2)
        left = VGroup(top, bottom).arrange(DOWN, buff=1.2)
        fremont = Group(photo("fremont-plant", width=5.2),
                        text("Fremont, 1980s", LABEL, MUTED)).arrange(DOWN, buff=0.2)
        third = st.place("full", Group(left, fremont).arrange(RIGHT, buff=0.6))
        pointer = flow(top, bottom, "environment", colour=KEEP, side=LEFT)
        b.step(third + st.clear("title") + [Create(VGroup(*[s_.pic for s_ in sys_]), lag_ratio=0.2),
                                            *[FadeIn(s_.cap) for s_ in sys_]], t=1.2,
               cue="Three coherent systems")
        b.step(g2_bond(st, pointer), t=0.9, cue="answer to its own environment")
        for e, cue in zip(env, ("to a", "to q", "and to F")):
            b.step([FadeIn(e, scale=1.3)], t=0.6, cue=cue)
        b.step([FadeIn(fremont)], t=1.0, cue="as Fremont showed")
        b.step([Indicate(sys_[2], color=FOCUS)], t=0.9, cue="Toyota's system was beating")
        b.step([Indicate(sys_[1], color=BROKEN)], t=0.9, cue="on GM's own ground")

        # ---- 4. GM adopts Toyota's practices one at a time
        grid4, cell4, label4, head4 = g2_table(cols=(1, 2), gap=3.6, tint=(ORANGE, OBJ))
        fourth = st.place("full", grid4)
        copy = lambda r: cell4[(r, 1)].copy()
        b.step(fourth + [FadeIn(grid4)], t=1.2,
               cue="the obvious move for GM")
        b.step([Indicate(VGroup(head4[1], *[cell4[(r, 1)] for r in range(6)]), color=OBJ)],
               t=1.0, cue="best practices from the right-hand column")
        for r, cue in zip((2, 4, 3), ("Start with the one that looks most valuable", "Then the next",
                                      "most managers would do")):
            dup = copy(r)
            st.add_to("full", dup)
            b.step([Succession(FadeIn(dup), dup.animate.move_to(cell4[(r, 0)]))], t=1.4, cue=cue)
        b.step(st.add_to("full", icon("x", 4.5, BROKEN).move_to(grid4), Create), t=0.9, cue="And it is wrong")
        b.step([Wiggle(grid4)], t=1.0, cue="doing it carefully")
        b.run()


class BeatWrongAttempt(Scene):
    """The additive profit and why copying best practices one at a time fails. 4 pictures."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatWrongAttempt")

        # ---- 1. the additive world: switches and a profit stack
        names = [MathTex(t, font_size=40, color=WHITE) for t in ("x_1", "x_2", "x_3", "x_n")]
        boxes = [RoundedRectangle(width=1.3, height=0.9, corner_radius=0.15, color=MUTED, stroke_width=3)
                 for _ in names]
        zeros = [text("0", BODY, MUTED).move_to(bx) for bx in boxes]
        ones = [text("1", BODY, KEEP).move_to(bx) for bx in boxes]
        fills = [bx.copy().set_fill(KEEP, 0.25).set_stroke(KEEP) for bx in boxes]
        for n, bx in zip(names, boxes):
            n.next_to(bx, LEFT, buff=0.3)
        rows = VGroup(*[VGroup(n, bx, z, o, f_) for n, bx, z, o, f_ in zip(names, boxes, zeros, ones, fills)]) \
            .arrange(DOWN, buff=0.45)
        heights = (0.6, 0.9, 0.5, 0.7)
        base = Rectangle(width=1.9, height=0.9, color=MUTED, stroke_width=3).set_fill(MUTED, 0.25)
        base_l = MathTex(r"\pi_0", font_size=40).move_to(base)
        blocks = [Rectangle(width=1.9, height=h, color=KEEP, stroke_width=3).set_fill(KEEP, 0.3)
                  for h in heights]
        blabs = [MathTex(t, font_size=36) for t in ("v_1", "v_2", "v_3", "v_n")]
        stack = VGroup(base, base_l)
        top = base
        for blk, lab in zip(blocks, blabs):
            blk.next_to(top, UP, buff=0)
            lab.move_to(blk)
            stack.add(blk, lab)
            top = blk
        f1 = eq(r"\pi(x)=\pi_0+\sum_i v_i x_i", 42)
        f2 = eq(r"\pi(x_i{=}1)-\pi(x_i{=}0)=v_i", 42)
        right = VGroup(f1, f2).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        first = st.place("full", VGroup(rows, stack, right).arrange(RIGHT, buff=0.9, aligned_edge=DOWN))
        piv = text("profit", BODY, MUTED).next_to(stack, UP, buff=0.2)
        flips = lambda i: [FadeIn(fills[i]), FadeOut(zeros[i]), FadeIn(ones[i]),
                           FadeIn(blocks[i]), FadeIn(blabs[i])]
        b.step(first + [Create(VGroup(*boxes)), FadeIn(VGroup(*names)), FadeIn(VGroup(*zeros))], t=1.2)
        b.step([Indicate(VGroup(*names), color=FOCUS)], t=0.9, cue="x one to x n")
        b.step([Indicate(VGroup(*zeros), color=MUTED)], t=0.8, cue="not adopted")
        b.step([Indicate(VGroup(*boxes), color=KEEP)], t=0.8, cue="or one adopted")
        b.step([Create(base), FadeIn(base_l)], t=0.9, cue="And write pi of x")
        b.step([FadeIn(f1, shift=UP * 0.2)], t=0.9, cue="Profit is pi nought")
        b.step(flips(0), t=0.9, cue="Each practice adds its own value")
        b.step(flips(1), t=0.9, cue="whatever else")
        b.step([FadeIn(f2, shift=UP * 0.2)], t=0.9, cue="compute the gain")
        b.step([Indicate(blocks[1], color=KEEP)], t=0.9, cue="Profit with x i equal to one")
        b.step([Indicate(boxes[2], color=MUTED)], t=0.9, cue="minus profit with")
        b.step([Indicate(f2, color=FOCUS)], t=0.9, cue="Every other term cancels")
        b.step([Indicate(VGroup(*blabs[:2]), color=FOCUS)], t=0.9, cue="the gain is just")
        b.step(flips(2), t=0.9, cue="adopt every practice with positive")
        b.step(flips(3), t=0.9, cue="in any order")
        b.step([Indicate(stack, color=KEEP, scale_factor=1.04)], t=1.0, cue="every single step pays")

        # ---- 2. just in time alone, in a plant not ready for it
        jit = actor("packages", "buffers thrown away", 2.0, MUTED)
        late = actor("truck-delivery", "suppliers still\ndeliver late", 2.0, MUTED)
        raw = actor("users-group", "workers not trained to\nfind and fix problems", 2.0, MUTED)
        causes = VGroup(jit, late, raw).arrange(RIGHT, buff=1.5)
        halt = actor("alert-triangle", "every delay and\ndefect stops the line", 2.0, MUTED)
        fall = actor("trending-down", "profit falls", 2.0, MUTED)
        effects = VGroup(halt, fall).arrange(RIGHT, buff=2.4)
        second = st.place("full", VGroup(causes, effects).arrange(DOWN, buff=0.9))
        arrows = [flow(a.cap, halt.pic, colour=MUTED) for a in (jit, late, raw)]
        b.step(second + st.show("title", title("GM: just in time, and only that"))
               + [Create(VGroup(*[a.pic for a in (jit, late, raw, halt, fall)]), lag_ratio=0.1),
                  *[FadeIn(a.cap) for a in (jit, late, raw, halt, fall)]], t=1.4, cue="Now test it")
        b.step([FadeToColor(jit, WHITE)], t=0.7, cue="It throws away its inventory buffers")
        b.step([FadeToColor(late, WHITE)], t=0.7, cue="its suppliers still deliver late")
        b.step([FadeToColor(raw, WHITE)], t=0.7, cue="workers are not trained")
        b.step([FadeToColor(halt, BROKEN)] + g2_bond_pair(st, arrows), t=0.8, cue="stops the line")
        b.step([FadeToColor(fall, BROKEN), Indicate(fall.pic, color=BROKEN)], t=0.9, cue="Profit falls")

        # ---- 3. the same practice where the rest is in place
        jit2 = actor("packages", "the same\njust in time", 2.0, WHITE)
        sup = actor("truck-delivery", "reliable suppliers", 2.0, MUTED)
        team = actor("users-group", "problem-solving teams", 2.0, MUTED)
        causes3 = VGroup(jit2, sup, team).arrange(RIGHT, buff=1.5)
        cost = actor("coin", "removes cost", 2.0, MUTED)
        early = actor("zoom-check", "exposes defects\nearly", 2.0, MUTED)
        rise = actor("trending-up", "profit rises", 2.0, MUTED)
        effects3 = VGroup(cost, early, rise).arrange(RIGHT, buff=1.3)
        third = st.place("full", VGroup(causes3, effects3).arrange(DOWN, buff=0.9))
        b.step(third + st.show("title", title("The same practice, the rest in place"))
               + [Create(VGroup(*[a.pic for a in (jit2, sup, team, cost, early, rise)]), lag_ratio=0.1),
                  *[FadeIn(a.cap) for a in (jit2, sup, team, cost, early, rise)]], t=1.3,
               cue="Now imagine the same")
        b.step([FadeToColor(sup, OBJ)], t=0.7, cue="reliable suppliers")
        b.step([FadeToColor(team, OBJ)], t=0.7, cue="problem-solving teams")
        b.step([FadeToColor(cost, KEEP)], t=0.7, cue="removes cost")
        b.step([FadeToColor(early, KEEP)], t=0.7, cue="exposes defects early")
        b.step([FadeToColor(rise, KEEP), Indicate(rise.pic, color=KEEP)], t=0.9, cue="Profit rises")

        # ---- 4. one practice, two values: the fault is in the plus
        one = actor("packages", "just in time", 2.6, WHITE)
        down = actor("trending-down", "", 1.8, BROKEN)
        up = actor("trending-up", "", 1.8, KEEP)
        outs = VGroup(down, up).arrange(DOWN, buff=1.0)
        left = VGroup(one, outs).arrange(RIGHT, buff=2.2)
        form = MathTex(r"\pi(x)=\pi_0", "+", r"\sum_i v_i x_i", font_size=52)
        fourth = st.place("full", VGroup(left, form).arrange(RIGHT, buff=1.4))
        f_dep = [flow(one, down, colour=BROKEN), flow(one, up, colour=KEEP)]
        b.step(fourth + st.clear("title") + [Create(one.pic), FadeIn(one.cap), FadeIn(form)], t=1.2,
               cue="The same practice")
        b.step(g2_bond_pair(st, f_dep) + [Create(down.pic), Create(up.pic)], t=1.0,
               cue="Two opposite values")
        b.step([Indicate(one, color=FOCUS)], t=0.9, cue="depends on what else the plant does")
        b.step([Indicate(form, color=FOCUS)], t=0.9, cue="sets to zero")
        b.step([Circumscribe(form[1], color=BROKEN)], t=1.0, cue="The mistake is not in the arithmetic")
        b.step([form[1].animate.scale(1.8).set_color(BROKEN)], t=0.9, cue="the plus sign")
        b.step([Indicate(form[1], color=FOCUS)], t=0.9, cue="replace the plus sign")
        b.run()


def g2_bond_pair(st, flows):
    """Reveal several flows inside the current picture."""
    g = VGroup(*flows)
    return st.add_to("full", g, lambda m: AnimationGroup(*[GrowArrow(f.arrow) for f in flows]))


G2_F = {(0, 0): 0, (1, 0): -2, (0, 1): -1, (1, 1): 5}     # f(x, y): check_numbers.py


class G2Board(VGroup):
    """The 2 by 2 board of f(x, y): rows x (just in time), columns y (teams); cells hold f."""

    def __init__(self, cw=2.6, ch=1.6, size=50):
        super().__init__()
        self.cell, self.val, self.centre = {}, {}, {}
        for x in (0, 1):
            for y in (0, 1):
                box = Rectangle(width=cw, height=ch, color=MUTED, stroke_width=3) \
                    .move_to([y * cw, -x * ch, 0])
                v = G2_F[(x, y)]
                tone = BROKEN if v < 0 else KEEP if v > 0 else WHITE
                num = text(str(v).replace("-", "\u2212"), size, tone).move_to(box.get_center() + [-0.45, 0.22, 0])
                self.cell[(x, y)], self.val[(x, y)], self.centre[(x, y)] = box, num, box.get_center()
                self.add(box, num)
        self.cols = [text(str(y), BODY, FOCUS).next_to(self.cell[(0, y)], UP, buff=0.15) for y in (0, 1)]
        self.rows = [text(str(x), BODY, FOCUS).next_to(self.cell[(x, 0)], LEFT, buff=0.2) for x in (0, 1)]
        self.coltitle = text("y: problem-solving teams", LABEL, MUTED).next_to(VGroup(*self.cols), UP, buff=0.15)
        self.rowtitle = text("x: just in time", LABEL, MUTED).rotate(PI / 2) \
            .next_to(VGroup(*self.rows), LEFT, buff=0.2)
        self.add(*self.cols, *self.rows, self.coltitle, self.rowtitle)

    def hide_values(self):
        return [FadeOut(v) for v in self.val.values()]

    def pull(self, a, b, label, colour, shift=0.0):
        """Arrow from cell a to cell b with its gain beside it."""
        p, q = self.cell[a].get_center(), self.cell[b].get_center()
        vertical = abs(p[0] - q[0]) < 1e-6
        off = np.array([0.45, 0, 0]) if vertical else np.array([0, -0.4, 0])
        arrow = Arrow(p + off, q + off, buff=0.3, color=colour, stroke_width=7)
        # The gain sits inside one cell, beside the arrow (down: in the cell it reaches; across: in
        # the cell it leaves). At the arrow's middle it lay on the line between the two cells.
        at = q + off + np.array([0.4, 0.47, 0]) if vertical else p + off + np.array([0.85, 0.3, 0])
        cap = text(label, 34, colour).move_to(at)
        return VGroup(arrow, cap)


def g2_show(st, mobs, how=FadeIn):
    """Reveal drawings that sit in the current picture, so they leave with it."""
    g = VGroup(*mobs)
    return st.add_to("full", g, lambda m: AnimationGroup(*[how(x) for x in mobs]))


class BeatIncreasingDiff(Scene):
    """Gains, cross effect, increasing differences, supermodularity, join and meet on the board."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatIncreasingDiff")
        FS = 36

        # ---- 1. the four organisations as blocks and as board
        blocks = model("payoff-blocks", width=6.0, loop=False)
        bd = G2Board()
        first = st.place("full", Group(blocks, bd).arrange(RIGHT, buff=0.9))
        b.step(first + [FadeIn(blocks), FadeIn(
            VGroup(*[bd.cell[k] for k in bd.cell], *bd.cols, *bd.rows, bd.coltitle, bd.rowtitle))],
               t=1.2)
        b.step([Indicate(bd.rowtitle, color=FOCUS)], t=0.8, cue="x is just in time")
        b.step([Indicate(bd.coltitle, color=FOCUS)], t=0.8, cue="y is problem-solving teams")
        b.step([Indicate(VGroup(*bd.cell.values()), color=FOCUS)], t=0.9, cue="four possible organisations")
        b.step([FadeIn(bd.val[(0, 0)], scale=1.3)], t=0.7, cue="Neither")
        b.step([Run(blocks, 0.0, 0.33), FadeIn(bd.val[(1, 0)], scale=1.3)], t=2.4, cue="Just in time alone")
        b.step([Run(blocks, 0.33, 0.63), FadeIn(bd.val[(0, 1)], scale=1.3)], t=1.8, cue="Teams alone")
        b.step([Run(blocks, 0.63, 1.0), FadeIn(bd.val[(1, 1)], scale=1.3)], t=2.4, cue="Both")

        # ---- 2. the gain from x, in each column; the cross effect
        bd2 = G2Board()
        e1 = eq(r"f(1,0)-f(0,0)=-2", FS, BROKEN)
        e2 = eq(r"f(1,1)-f(0,1)=5-(-1)=6", FS, KEEP)
        e3 = eq(r"6-(-2)=8", FS, FOCUS)
        side = VGroup(e1, e2, e3).arrange(DOWN, buff=0.8, aligned_edge=LEFT)
        second = st.place("full", VGroup(bd2, side).arrange(RIGHT, buff=1.1))
        a0 = bd2.pull((0, 0), (1, 0), "\u22122", BROKEN)
        a1 = bd2.pull((0, 1), (1, 1), "+6", KEEP)
        b.step(second + [FadeIn(bd2)], t=1.0, cue="First, the gain from adopting x")
        b.step([*g2_show(st, [a0]), FadeIn(e1, shift=UP * 0.2)], t=0.9, cue="when y is zero")
        b.step([Indicate(bd2.val[(1, 0)], color=BROKEN)], t=0.8, cue="A loss")
        b.step([*g2_show(st, [a1]), FadeIn(e2, shift=UP * 0.2)], t=0.9, cue="when y is one")
        b.step([Indicate(a0, color=BROKEN), Indicate(a1, color=KEEP)], t=1.0, cue="The same practice is worth")
        b.step([FadeIn(e3, shift=UP * 0.2)], t=0.9, cue="The difference between the two")
        b.step([Indicate(e3, color=FOCUS, scale_factor=1.2)], t=0.9, cue="is the cross effect")
        b.step([FadeToColor(e3, MUTED)], t=0.8, cue="In the additive world")

        # ---- 3. the definition: the gain from x is larger when y is present
        bd3 = G2Board()
        d1 = eq(r"f(1,1)-f(0,1)\;\geq\; f(1,0)-f(0,0)", 30)
        d2 = eq(r"f(1,1)-f(1,0)\;\geq\; f(0,1)-f(0,0)", 30)
        d3 = eq(r"7\;\geq\;-1", 38, KEEP)
        tag = text("increasing differences", BODY, FOCUS)
        side3 = VGroup(tag, d1, d2, d3).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        third = st.place("full", VGroup(bd3, side3).arrange(RIGHT, buff=0.9))
        c0 = bd3.pull((0, 0), (1, 0), "\u22122", BROKEN)
        c1 = bd3.pull((0, 1), (1, 1), "+6", KEEP)
        r0 = bd3.pull((0, 0), (0, 1), "\u22121", BROKEN)
        r1 = bd3.pull((1, 0), (1, 1), "+7", KEEP)
        b.step(third + [FadeIn(bd3)], t=1.0, cue="Now the definition")
        b.step([*g2_show(st, [c0]), *g2_show(st, [c1])], t=0.9, cue="x and y are complements")
        b.step([FadeIn(d1, shift=UP * 0.2), Indicate(c1, color=KEEP)], t=1.0, cue="when y is present")
        b.step([Indicate(c1, color=KEEP)], t=0.8, cue="f of one one minus f of zero one")
        b.step([Indicate(c0, color=BROKEN)], t=0.8, cue="f of one zero minus f of zero zero")
        b.step([FadeIn(tag)], t=0.8, cue="increasing differences")
        b.step([FadeOut(c0), FadeOut(c1)], t=0.7, cue="Add f of zero one")
        b.step([FadeIn(d2, shift=UP * 0.2)], t=0.9, cue="You get")
        b.step([*g2_show(st, [r0]), *g2_show(st, [r1])], t=0.9, cue="The gain from y is larger")
        b.step([FadeIn(d3, shift=UP * 0.2)], t=0.9, cue="seven against minus one")
        b.step([Indicate(VGroup(d1, d2), color=FOCUS)], t=1.0, cue="Complementarity is symmetric")

        # ---- 4. supermodularity: the diagonal beats the other diagonal
        bd4 = G2Board()
        s1 = eq(r"f(1,1)+f(0,0)\;\geq\; f(1,0)+f(0,1)", 30)
        s2 = eq(r"5\;\geq\;-3", 40, KEEP)
        tag4 = text("supermodularity", BODY, FOCUS)
        side4 = VGroup(tag4, s1, s2).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        fourth = st.place("full", VGroup(bd4, side4).arrange(RIGHT, buff=0.9))
        dg = Line(bd4.cell[(0, 0)].get_center() + [0.9, -0.5, 0], bd4.cell[(1, 1)].get_center() + [-0.9, 0.5, 0], color=KEEP, stroke_width=8)
        og = Line(bd4.cell[(1, 0)].get_center() + [0.9, 0.5, 0], bd4.cell[(0, 1)].get_center() + [-0.9, -0.5, 0], color=BROKEN, stroke_width=8)
        b.step(fourth + [FadeIn(bd4)], t=1.0, cue="Now rearrange once more")
        b.step([FadeIn(s1, shift=UP * 0.2)], t=0.9, cue="putting the corners together")
        b.step(g2_show(st, [dg], Create), t=0.9, cue="f of one one plus f of zero zero")
        b.step(g2_show(st, [og], Create), t=0.9, cue="f of one zero plus f of zero one")
        b.step([Indicate(dg, color=KEEP)], t=0.9, cue="Both plus neither")
        b.step([Indicate(og, color=BROKEN)], t=0.9, cue="one of each")
        b.step([FadeIn(s2, shift=UP * 0.2)], t=0.9, cue="Five against minus three")
        b.step([FadeIn(tag4)], t=0.8, cue="supermodularity")

        # ---- 5. join and meet
        pts = {"meet": (0, -1.2), "x": (-1.6, 0), "y": (1.6, 0), "join": (0, 1.2)}
        lab = {"meet": r"(0,0)", "x": r"x=(1,0)", "y": r"y=(0,1)", "join": r"(1,1)"}
        dots = {k: Dot(np.array([*p, 0]), radius=0.14, color=MUTED) for k, p in pts.items()}
        tags = {k: MathTex(lab[k], font_size=34).next_to(dots[k], DOWN if k == "meet" else UP if k == "join"
                                                         else LEFT if k == "x" else RIGHT, buff=0.2)
                for k in pts}
        edges = VGroup(*[Line(dots[a].get_center(), dots[c].get_center(), color=MUTED, stroke_width=3)
                         for a, c in (("meet", "x"), ("meet", "y"), ("x", "join"), ("y", "join"))])
        names = {"join": text("join: the maximum,\ncomponent by component", LABEL, FOCUS, line_spacing=0.8)
                 .next_to(tags["join"], UP, buff=0.2),
                 "meet": text("meet: the minimum", LABEL, FOCUS).next_to(tags["meet"], DOWN, buff=0.2)}
        lat = VGroup(edges, *dots.values(), *tags.values(), *names.values())
        ra = eq(r"f(1,1)-f(0,1)\;\geq\; f(1,0)-f(0,0)", 34, MUTED)
        rb = eq(r"f(1,1)+f(0,0)\;\geq\; f(1,0)+f(0,1)", 34, MUTED)
        rc = eq(r"f(x\vee y)+f(x\wedge y)\;\geq\; f(x)+f(y)", 36, WHITE)
        recap = VGroup(ra, rb, rc).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        fifth = st.place("full", VGroup(lat, recap).arrange(RIGHT, buff=0.8))
        b.step(fifth + [FadeIn(edges), *[FadeIn(d) for d in dots.values()], FadeIn(tags["x"]),
                        FadeIn(tags["y"]), FadeIn(ra), FadeIn(rb)], t=1.2,
               cue="For whole vectors of practices")
        b.step([FadeIn(tags["join"]), FadeIn(names["join"]), FadeToColor(dots["join"], KEEP)], t=0.9,
               cue="the join")
        b.step([FadeIn(tags["meet"]), FadeIn(names["meet"]), FadeToColor(dots["meet"], KEEP)], t=0.9,
               cue="the meet")
        b.step([FadeIn(rc, shift=UP * 0.2)], t=1.0, cue="The same inequality reads")
        b.step([Indicate(ra, color=FOCUS), Indicate(rb, color=FOCUS), Indicate(rc, color=FOCUS)], t=1.2,
               cue="Three ways")
        b.step([Circumscribe(recap, color=KEEP)], t=1.2, cue="Doing more of one thing")
        b.run()


class BeatCrossPartial(Scene):
    """From increasing differences to the cross partial, on a rectangle in the (x, y) plane."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatCrossPartial")

        # ---- 1. continuous choices
        kinds = [actor(n, w, 2.4, MUTED) for n, w in (("packages", "how much inventory"),
                                                      ("car", "how many models"),
                                                      ("school", "how much training"))]
        row = VGroup(*kinds).arrange(RIGHT, buff=1.6)
        rails = [Line(LEFT * 1.0, RIGHT * 1.0, color=MUTED, stroke_width=5) for _ in kinds]
        knobs = [Dot(radius=0.14, color=FOCUS) for _ in kinds]
        for r_, a_ in zip(rails, kinds):
            r_.move_to(a_.get_center() + DOWN * 2.1)
        for r_, d_ in zip(rails, knobs):
            d_.move_to(r_.get_left())
        first = st.place("full", VGroup(row, *rails, *knobs))
        b.step(first + [Create(VGroup(*[k.pic for k in kinds]), lag_ratio=0.15),
                        *[FadeIn(k.cap) for k in kinds], Create(VGroup(*rails)), FadeIn(VGroup(*knobs))],
               t=1.2)
        b.step([FadeToColor(kinds[0], OBJ), knobs[0].animate.move_to(rails[0].get_right())], t=1.2,
               cue="How much inventory")
        b.step([FadeToColor(kinds[1], OBJ), knobs[1].animate.move_to(rails[1].point_from_proportion(0.6))],
               t=1.0, cue="how many models")
        b.step([FadeToColor(kinds[2], OBJ), knobs[2].animate.move_to(rails[2].point_from_proportion(0.3))],
               t=1.0, cue="how much training")

        # ---- 2. the rectangle in the plane
        ax, panel = axes_panel((0, 4), (0, 4), "x", None, width=5.8, height=4.8)
        panel.add(text("y", LABEL, GREY_B).next_to(ax.y_axis, LEFT, buff=0.25))
        h, k = ValueTracker(1.6), ValueTracker(1.6)
        X0, Y0 = 1.3, 1.0                          # far enough from the y axis for the corner labels
        e1 = eq(r"f(x{+}h,y{+}k)-f(x,y{+}k)\\ \geq f(x{+}h,y)-f(x,y)", 30)
        e2 = eq(r"\frac{f(x{+}h,y{+}k)-f(x,y{+}k)-f(x{+}h,y)+f(x,y)}{hk}\geq 0", 30)
        e3 = eq(r"\frac{f_x(x,y{+}k)-f_x(x,y)}{k}\geq 0", 32)
        e4 = eq(r"f_{xy}(x,y)\geq 0", 40, FOCUS)
        side = VGroup(e1, e2, e3, e4).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        second = st.place("full", VGroup(panel, side).arrange(RIGHT, buff=0.8))
        P = lambda dx, dy: ax.c2p(X0 + dx * h.get_value(), Y0 + dy * k.get_value())
        rect = always_redraw(lambda: Polygon(P(0, 0), P(1, 0), P(1, 1), P(0, 1), color=FOCUS,
                                             stroke_width=4, fill_color=FOCUS, fill_opacity=0.12))
        corners = {}
        for name, (dx, dy), tex, where in (("a", (0, 0), "f(x,y)", DL), ("b", (1, 0), "f(x{+}h,y)", DR),
                                           ("c", (0, 1), "f(x,y{+}k)", UL), ("d", (1, 1), "f(x{+}h,y{+}k)", UR)):
            dot = Dot(radius=0.09, color=FOCUS)
            dot.add_updater(lambda m, dx=dx, dy=dy: m.move_to(P(dx, dy)))
            lab = MathTex(tex, font_size=28, color=WHITE)
            lab.add_updater(lambda m, dot=dot, where=where: m.next_to(dot, where, buff=0.1))
            dot.move_to(P(dx, dy))
            corners[name] = (dot, lab)
        top_arrow = always_redraw(lambda: Arrow(P(0, 1), P(1, 1), buff=0.0, color=KEEP, stroke_width=6,
                                                max_tip_length_to_length_ratio=0.3))
        low_arrow = always_redraw(lambda: Arrow(P(0, 0), P(1, 0), buff=0.0, color=MUTED, stroke_width=6,
                                                max_tip_length_to_length_ratio=0.3))
        allc = [m for d, l in corners.values() for m in (d, l)]
        b.step(second + [FadeIn(panel)], t=1.0, cue="Increase x by a small amount h")
        b.step(g2_show(st, [corners["a"][0], corners["a"][1], corners["b"][0], corners["b"][1]]),
               t=0.9, cue="and y by a small amount k")
        b.step(g2_show(st, [corners["c"][0], corners["c"][1], corners["d"][0], corners["d"][1], rect]),
               t=1.0, cue="both positive")
        b.step([FadeIn(e1, shift=UP * 0.2)], t=0.9, cue="Increasing differences says")
        b.step(g2_show(st, [top_arrow], GrowArrow), t=0.9, cue="the gain from raising x, with y raised")
        b.step([Indicate(corners["d"][1], color=FOCUS), Indicate(corners["c"][1], color=FOCUS)], t=0.9,
               cue="f of x plus h, y plus k")
        b.step([Indicate(e1, color=FOCUS)], t=0.9, cue="is at least the gain")
        b.step(g2_show(st, [low_arrow], GrowArrow), t=0.9, cue="with y where it was")
        b.step([Indicate(e1, color=FOCUS)], t=0.9, cue="Their difference")
        b.step([FadeIn(e2, shift=UP * 0.2), Indicate(rect, color=FOCUS)], t=0.7, cue="Divide everything by")
        b.step([Indicate(e2, color=FOCUS)], t=0.8, cue="keeps its direction")
        b.step([h.animate.set_value(0.12)], t=1.6, cue="Now let h shrink to zero")
        b.step([FadeIn(e3, shift=UP * 0.2)], t=0.9, cue="partial derivative with respect")
        b.step([Indicate(e3, color=FOCUS)], t=0.9, cue="What is left")
        b.step([Indicate(top_arrow, color=FOCUS)], t=0.8, cue="minus f x at y")
        b.step([Indicate(low_arrow, color=FOCUS)], t=0.8, cue="all over k")
        b.step([k.animate.set_value(0.12)], t=1.6, cue="Now let k shrink to zero")
        b.step([FadeIn(e4, shift=UP * 0.2), Indicate(corners["a"][0], color=FOCUS, scale_factor=2.5)],
               t=0.9, cue="The cross partial")

        # ---- 3. and back: integrating the cross partial fills the rectangle
        ax3, panel3 = axes_panel((0, 4), (0, 4), "x", None, width=5.8, height=4.8)
        panel3.add(text("y", LABEL, GREY_B).next_to(ax3.y_axis, LEFT, buff=0.25))
        i1 = eq(r"\int_x^{x+h}\!\!\int_y^{y+k} f_{xy}\,dy\,dx\;\geq\;0", 36)
        i2 = eq(r"=f(x{+}h,y{+}k)-f(x,y{+}k)\\ \quad -f(x{+}h,y)+f(x,y)", 30)
        side3 = VGroup(i1, i2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        third = st.place("full", VGroup(panel3, side3).arrange(RIGHT, buff=0.8))
        box = Polygon(ax3.c2p(1, 1), ax3.c2p(2.6, 1), ax3.c2p(2.6, 2.6), ax3.c2p(1, 2.6), color=KEEP,
                      stroke_width=4, fill_color=KEEP, fill_opacity=0.0)
        b.step(third + [FadeIn(panel3)] + g2_show(st, [box], Create), t=1.0, cue="for smooth functions it works backwards")
        b.step([FadeIn(i1, shift=UP * 0.2)], t=0.9, cue="never negative")
        b.step([box.animate.set_fill(KEEP, 0.4)], t=0.7, cue="integrating it")
        b.step([FadeIn(i2, shift=UP * 0.2)], t=1.0, cue="gives back increasing differences")

        # ---- 4. three checks
        cols = []
        for fx, res, word, icons, tone in (
                (r"f=xy", r"f_{xy}=1", "complements", [icon("link", 1.9, KEEP)], KEEP),
                (r"f=x+y", r"f_{xy}=0", "the additive world:\nnothing depends on anything",
                 [icon("unlink", 1.9, MUTED)], MUTED),
                (r"\Pi(n,a)", r"\Pi_{na}=\frac{q}{n}>0", "models and taste\nfor variety: complements",
                 [icon("car", 1.2, KEEP), icon("heart", 1.2, KEEP)], KEEP)):
            pic = VGroup(*icons).arrange(RIGHT, buff=0.3)
            c = VGroup(eq(fx, 44, WHITE), pic, eq(res, 44, tone),
                       text(word, LABEL, tone, line_spacing=0.8)).arrange(DOWN, buff=0.4)
            cols.append(c)
        fourth = st.place("full", VGroup(*cols).arrange(RIGHT, buff=1.0, aligned_edge=UP))
        b.step(fourth + [FadeIn(VGroup(*[c[0] for c in cols]))] + [FadeIn(cols[0][1])], t=1.2,
               cue="Three checks")
        b.step([FadeIn(cols[0][2], shift=UP * 0.2)], t=0.8, cue="the cross partial is one")
        b.step([FadeIn(cols[0][3])], t=0.7, cue="Complements")
        b.step([FadeIn(cols[1][1])], t=0.7, cue="f equals x plus y")
        b.step([FadeIn(cols[1][2], shift=UP * 0.2)], t=0.8, cue="the cross partial is zero")
        b.step([FadeIn(cols[1][3])], t=0.9, cue="the additive world")
        b.step([FadeIn(cols[2][1])], t=0.8, cue="our variety model")
        b.step([FadeIn(cols[2][2], shift=UP * 0.2)], t=0.9, cue="q over n")
        b.step([FadeIn(cols[2][3]), Indicate(cols[2][2], color=FOCUS)], t=0.9, cue="Positive")
        b.step([Circumscribe(cols[2], color=KEEP)], t=1.0, cue="complements all along")
        b.run()


class BeatSubstitutes(Scene):
    """Inventory against problem solving; the sign trick z = -y; the two coherent plants. 4 pictures."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatSubstitutes")

        # ---- 1. buffers or problem solving: each lowers what the other is worth
        def line_of(buffers):
            parts = []
            for i in range(3):
                parts.append(icon("building-factory-2", 1.7, MUTED))
                if i < 2:
                    parts.append(icon("packages", 1.4, MUTED) if buffers else Line(ORIGIN, RIGHT * 0.5, color=MUTED))
            return VGroup(*parts).arrange(RIGHT, buff=0.25)

        rowA, rowB = line_of(True), line_of(False)
        fixA = actor("tool", "problem solving:\nworth little", 1.2, MUTED)
        fixB = actor("tool", "problem solving:\nworth a great deal", 2.6, MUTED)
        capA = text("big buffers", BODY, MUTED).next_to(rowA, UP, buff=0.15)
        capB = text("no buffers", BODY, MUTED).next_to(rowB, UP, buff=0.15)
        A = VGroup(VGroup(capA, rowA), fixA).arrange(RIGHT, buff=1.2)
        B = VGroup(VGroup(capB, rowB), fixB).arrange(RIGHT, buff=1.2)
        verdict = eq(r"f_{xy}\leq 0:\ \text{substitutes}", 44, FOCUS)
        first = st.place("full", VGroup(A, B, verdict).arrange(DOWN, buff=0.7))
        stop = icon("alert-triangle", 0.9, BROKEN).next_to(rowA[2], DOWN, buff=0.1)
        stop2 = icon("alert-triangle", 0.9, BROKEN).next_to(rowB[2], DOWN, buff=0.1)
        capB.shift(UP * 0.0)
        b.step(first + [Create(VGroup(rowA, rowB), lag_ratio=0.05), FadeIn(capA), FadeIn(capB),
                        Create(fixA.pic), Create(fixB.pic), FadeIn(fixA.cap), FadeIn(fixB.cap)], t=1.4)
        b.step([FadeToColor(rowA, OBJ)], t=0.8, cue="One is inventory")
        b.step([FadeToColor(VGroup(fixA, fixB), WHITE)], t=0.8, cue="The other is problem solving")
        b.step([Indicate(rowA, color=FOCUS)], t=0.9, cue="With big buffers")
        b.step(g2_show(st, [stop], Create), t=0.8, cue="a stoppage does little damage")
        b.step([FadeToColor(fixA, MUTED)], t=0.8, cue="worth little")
        b.step([Indicate(rowB, color=BROKEN)], t=0.9, cue="Without buffers")
        b.step(g2_show(st, [stop2], Create) + [FadeToColor(rowB, BROKEN)], t=0.9, cue="halts the plant")
        b.step([FadeToColor(fixB, KEEP), Indicate(fixB.pic, color=KEEP)], t=0.9, cue="worth a great deal")
        b.step([Indicate(VGroup(rowA, rowB), color=FOCUS, scale_factor=1.03)], t=1.0, cue="More of one lowers")
        b.step([FadeIn(verdict, shift=UP * 0.2)], t=0.9, cue="The cross partial is negative")

        # ---- 2. the trick: turn y upside down
        yl = text("y: how much problem solving", LABEL, OBJ)
        zl = text("z = \u2212y: how little", LABEL, FOCUS)
        ya = Arrow(LEFT * 2.6, RIGHT * 2.6, color=OBJ, buff=0, stroke_width=5)
        za = Arrow(LEFT * 2.6, RIGHT * 2.6, color=FOCUS, buff=0, stroke_width=5)
        yends = VGroup(text("little", LABEL, MUTED).next_to(ya, DOWN, buff=0.1).align_to(ya, LEFT),
                       text("a lot", LABEL, MUTED).next_to(ya, DOWN, buff=0.1).align_to(ya, RIGHT))
        zends = VGroup(text("a lot", LABEL, MUTED).next_to(za, DOWN, buff=0.1).align_to(za, LEFT),
                       text("little", LABEL, MUTED).next_to(za, DOWN, buff=0.1).align_to(za, RIGHT))
        ydot = Dot(color=OBJ, radius=0.16).move_to(ya.point_from_proportion(0.2))
        zdot = Dot(color=FOCUS, radius=0.16).move_to(za.point_from_proportion(0.8))
        ytrack = VGroup(yl, ya, yends).arrange(DOWN, buff=0.15)
        ztrack = VGroup(zl, za, zends).arrange(DOWN, buff=0.15)
        axes2 = VGroup(ytrack, ztrack).arrange(DOWN, buff=0.9)
        a1 = eq(r"f_{xy}\leq 0", 42)
        a2 = eq(r"z=-y,\quad g(x,z)=f(x,-z)", 38)
        a3 = eq(r"g_{xz}=-f_{xy}", 42)
        a4 = eq(r"-f_{xy}\geq 0\ \Rightarrow\ x,z\ \text{complements}", 38, KEEP)
        alg = VGroup(a1, a2, a3, a4).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        second = st.place("full", VGroup(axes2, alg).arrange(RIGHT, buff=0.9))
        ydot.move_to(ya.point_from_proportion(0.2))
        zdot.move_to(za.point_from_proportion(0.8))
        b.step(second + [Create(VGroup(ya, za)), FadeIn(VGroup(yl, zl, yends, zends))], t=1.2,
               cue="Do we need a second theory")
        b.step([FadeIn(a1, shift=UP * 0.2)], t=0.9, cue="Let f of x and y have")
        b.step(g2_show(st, [ydot]), t=0.7, cue="Define a new variable")
        b.step([FadeIn(a2, shift=UP * 0.2)], t=0.9,
               cue="z equals minus y")
        b.step(g2_show(st, [zdot]) + [ydot.animate.move_to(ya.point_from_proportion(0.8)),
                                      zdot.animate.move_to(za.point_from_proportion(0.2))], t=1.6,
               cue="If y measures how much")
        b.step([Indicate(zl, color=FOCUS)], t=0.9, cue="z measures how little")
        b.step([Indicate(a2, color=FOCUS)], t=0.9, cue="Write g of x and z")
        b.step([FadeIn(a3, shift=UP * 0.2)], t=1.0, cue="By the chain rule")
        b.step([Indicate(a3, color=FOCUS)], t=0.9, cue="minus one")
        b.step([FadeIn(a4, shift=UP * 0.2)], t=1.0, cue="minus a non-positive")
        b.step([Indicate(a4, color=KEEP)], t=0.9, cue="x and z are complements")
        b.step([Circumscribe(axes2, color=KEEP)], t=1.2, cue="everything we prove about complements")

        # ---- 3. coherent and incoherent plants
        def cell(pics, tone):
            return VGroup(*[icon(n, 1.1, tone) for n in pics]).arrange(RIGHT, buff=0.2)
        cells = {(0, 0): cell(["packages", "user"], MUTED), (0, 1): cell(["packages", "users-group"], MUTED),
                 (1, 0): cell(["tag", "user"], MUTED), (1, 1): cell(["tag", "users-group"], MUTED)}
        cells[(1, 0)] = cell(["packages", "user"], MUTED)
        cells[(1, 1)] = cell(["packages", "users-group"], MUTED)
        frames = {k: RoundedRectangle(width=3.8, height=2.3, corner_radius=0.2, color=MUTED, stroke_width=3)
                  for k in cells}
        for (r_, c_), f_ in frames.items():
            f_.move_to([c_ * 4.2, -r_ * 2.4, 0])
            cells[(r_, c_)].move_to(f_.get_center() + UP * 0.2)
        rowh = [text("big buffers", BODY, WHITE).next_to(frames[(0, 0)], LEFT, buff=0.3),
                text("almost no buffers", BODY, WHITE).next_to(frames[(1, 0)], LEFT, buff=0.3)]
        colh = [text("narrow jobs", BODY, WHITE).next_to(frames[(0, 0)], UP, buff=0.2),
                text("teams that remove causes", BODY, WHITE).next_to(frames[(0, 1)], UP, buff=0.2)]
        # big buffers + teams, and no buffers + narrow jobs are the mixtures
        names = {(0, 0): text("Ford's plant", LABEL, WHITE), (1, 1): text("Toyota's plant", LABEL, OBJ)}
        for k, n in names.items():
            n.move_to(frames[k].get_bottom() + UP * 0.28)
        third_g = VGroup(*frames.values(), *cells.values(), *rowh, *colh, *names.values())
        third = st.place("full", third_g)
        marks = {(0, 0): badge(frames[(0, 0)], "check", KEEP, 0.7), (1, 1): badge(frames[(1, 1)], "check", KEEP, 0.7),
                 (0, 1): badge(frames[(0, 1)], "x", BROKEN, 0.7), (1, 0): badge(frames[(1, 0)], "x", BROKEN, 0.7)}
        b.step(third + [FadeIn(VGroup(*frames.values())), FadeIn(VGroup(*cells.values())),
                                               FadeIn(VGroup(*rowh)), FadeIn(VGroup(*colh))], t=0.9,
               cue="In words")
        b.step([FadeToColor(frames[(0, 0)], KEEP), FadeToColor(cells[(0, 0)], WHITE)], t=0.9,
               cue="inventory, and the absence")
        b.step([FadeToColor(frames[(1, 1)], KEEP), FadeToColor(cells[(1, 1)], OBJ)], t=0.9,
               cue="So are low inventory")
        b.step([FadeIn(names[(0, 0)])] + g2_show(st, [marks[(0, 0)]], Create), t=0.9, cue="Ford's plant")
        b.step([FadeIn(names[(1, 1)])] + g2_show(st, [marks[(1, 1)]], Create), t=0.9, cue="Toyota's")
        b.step([FadeToColor(frames[(0, 1)], BROKEN), FadeToColor(frames[(1, 0)], BROKEN)], t=0.9,
               cue="What is incoherent")
        b.step(g2_show(st, [marks[(0, 1)]], Create), t=0.9, cue="big buffers with skilled")
        b.step(g2_show(st, [marks[(1, 0)]], Create), t=0.9, cue="or no buffers with workers")

        # ---- 4. pair by pair
        import math
        kinds5 = [("packages", "inventory"), ("tool", "problem\nsolving"), ("users-group", "teams"),
                  ("truck-delivery", "suppliers"), ("bell-ringing", "who may stop\nthe line")]
        ring = [actor(n, w, 1.5, MUTED) for n, w in kinds5]
        for i, a in enumerate(ring):
            ang = math.pi / 2 - 2 * math.pi * i / 5
            a.move_to([4.2 * math.cos(ang), 1.9 * math.sin(ang) - 0.1, 0])
        links = {(i, j): Line(ring[i].pic.get_center(), ring[j].pic.get_center(), color=MUTED,
                              stroke_width=3, stroke_opacity=0.5) for i in range(5) for j in range(i + 1, 5)}
        fourth = st.place("full", VGroup(*links.values(), *ring))
        b.step(fourth + [FadeIn(VGroup(*links.values())), Create(VGroup(*[a.pic for a in ring])),
                         *[FadeIn(a.cap) for a in ring]], t=1.2, cue="the wrong first attempt again")
        b.step([Indicate(ring[0], color=FOCUS), Indicate(ring[1], color=FOCUS)], t=0.9, cue="from a new angle")
        b.step([FadeToColor(links[(0, 1)], KEEP), links[(0, 1)].animate.set_stroke(width=8, opacity=1)],
               t=0.9, cue="Read an organisation pair by pair")
        b.step([FadeToColor(links[(1, 2)], KEEP), links[(1, 2)].animate.set_stroke(width=8, opacity=1),
                FadeToColor(links[(2, 3)], KEEP), links[(2, 3)].animate.set_stroke(width=8, opacity=1)],
               t=1.0, cue="not practice by practice")
        b.run()


class BeatTopkis(Scene):
    """Why complements move together: comparative statics on a curve, the variety check, Topkis. 4 pictures."""

    def construct(self):
        st, b = Stage(self), G2Beat(self, "BeatTopkis")
        T1, T2 = 1.3, 2.5                     # two values of t; f(x, t) = t x - x^2 / 2 (illustrative)
        curve = lambda t: (lambda x: t * x - x * x / 2)

        def panel():
            ax, grp = axes_panel((0, 4), (-1, 3.4), "x", "f(x, t)", width=5.6, height=4.6)
            return ax, grp

        # ---- 1. the firm picks x on a curve; t is not its choice
        ax, grp = panel()
        l1 = eq(r"\max_x\ f(x,t),\qquad f_{xx}<0", 36)
        l2 = eq(r"f_x(x^*(t),\,t)=0\quad\text{for every } t", 36)
        side = VGroup(l1, l2).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        env = actor("heart", "t: the environment,\nnot chosen", 1.9, MUTED)
        right = VGroup(env, side).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        first = st.place("full", VGroup(grp, right).arrange(RIGHT, buff=0.7))
        c1 = ax.plot(curve(T1), x_range=[0, 2.9], color=OBJ, stroke_width=5)
        d1 = Dot(ax.c2p(T1, T1 * T1 / 2), color=FOCUS, radius=0.12)
        flat = Line(ax.c2p(T1 - 0.7, T1 * T1 / 2), ax.c2p(T1 + 0.7, T1 * T1 / 2), color=FOCUS, stroke_width=4)
        xs1 = MathTex(r"x^*(t)", font_size=30, color=FOCUS).next_to(ax.c2p(T1, 0), DOWN, buff=0.1)
        b.step(first + [FadeIn(grp)], t=1.0, cue="Now the payoff")
        b.step(g2_show(st, [c1], Create) + [FadeIn(l1, shift=UP * 0.2)], t=1.2, cue="a firm choosing x")
        b.step([Create(env.pic), FadeIn(env.cap)], t=0.9, cue="where t is something")
        b.step([FadeToColor(env, FOCUS)], t=0.8, cue="like the taste for variety")
        b.step([Indicate(l1, color=FOCUS)], t=0.9, cue="strictly concave")
        b.step(g2_show(st, [d1, xs1], FadeIn), t=0.9, cue="At the optimum x star")
        b.step(g2_show(st, [flat], Create) + [FadeIn(l2, shift=UP * 0.2)], t=1.0,
               cue="the first-order condition holds")
        b.step([Indicate(l2, color=FOCUS)], t=0.9, cue="for every value of")

        # ---- 2. differentiate in t
        ax2, grp2 = panel()
        m2 = eq(r"f_x(x^*(t),\,t)=0\quad\text{for every } t", 32, MUTED)
        m3 = eq(r"f_{xx}\,\frac{dx^*}{dt}+f_{xt}=0", 38)
        m4 = eq(r"\frac{dx^*}{dt}=-\frac{f_{xt}}{f_{xx}}", 42)
        m5 = eq(r"f_{xx}<0,\ f_{xt}\geq 0\ \Rightarrow\ \frac{dx^*}{dt}\geq 0", 36, KEEP)
        side2 = VGroup(m2, m3, m4, m5).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        second = st.place("full", VGroup(grp2, side2).arrange(RIGHT, buff=0.7))
        k1 = ax2.plot(curve(T1), x_range=[0, 2.9], color=OBJ, stroke_width=5)
        k2 = ax2.plot(curve(T2), x_range=[0, 3.8], color=KEEP, stroke_width=5)
        e1 = Dot(ax2.c2p(T1, T1 * T1 / 2), color=FOCUS, radius=0.12)
        e2 = Dot(ax2.c2p(T2, T2 * T2 / 2), color=FOCUS, radius=0.12)
        step_arrow = Arrow(ax2.c2p(T1, -0.7), ax2.c2p(T2, -0.7), buff=0, color=FOCUS, stroke_width=6)
        b.step(second + [FadeIn(grp2), FadeIn(m2)] + g2_show(st, [k1, e1], Create), t=1.0,
               cue="So differentiate both sides")
        b.step(g2_show(st, [k2, e2], Create), t=1.2, cue="with respect to t")
        b.step([FadeIn(m3, shift=UP * 0.2)], t=1.0, cue="The chain rule gives two terms")
        b.step([Indicate(m3, color=FOCUS)], t=0.9, cue="plus f x t")
        b.step([Indicate(m2, color=FOCUS)], t=0.9, cue="still zero")
        b.step([FadeIn(m4, shift=UP * 0.2)], t=1.0, cue="Solve for the derivative")
        b.step([Indicate(m4, color=FOCUS, scale_factor=1.1)], t=0.9, cue="d x star d t equals")
        b.step([Indicate(m3, color=FOCUS)], t=0.9, cue="minus f x t over")
        b.step([Indicate(m4, color=FOCUS)], t=0.9, cue="Now read the signs")
        b.step([FadeToColor(m4, BROKEN), Indicate(m4, scale_factor=1.12, color=BROKEN)], t=0.8, cue="The denominator")
        b.step([FadeToColor(m4, KEEP), Indicate(m4, scale_factor=1.12, color=KEEP)], t=0.8, cue="The numerator")
        b.step([FadeToColor(m4, FOCUS), Indicate(m4, scale_factor=1.12, color=FOCUS)], t=0.8, cue="that is increasing differences")
        b.step([Indicate(m2, color=FOCUS)], t=0.8, cue="between the choice and the environment")
        b.step([FadeIn(m5, shift=UP * 0.2)], t=1.0, cue="Minus a non-negative number")
        b.step([Indicate(m5, color=FOCUS)], t=0.9, cue="over a negative number")
        b.step([FadeToColor(m4, KEEP), Indicate(m4, scale_factor=1.12, color=KEEP)], t=0.8, cue="is non-negative")
        b.step([Indicate(grp2, color=FOCUS, scale_factor=1.02)], t=0.9, cue="So if the environment raises")
        b.step(g2_show(st, [step_arrow], GrowArrow), t=1.0, cue="the optimal x rises")

        # ---- 3. the variety model gives the same answer
        n_, a_ = actor("car", "n: models", 2.4, OBJ), actor("heart", "a: taste for variety", 2.4, FOCUS)
        pair = VGroup(a_, n_).arrange(RIGHT, buff=2.6)
        v1 = eq(r"f_{na}=\frac{q}{n}", 44)
        v2 = eq(r"f_{nn}=-\frac{qa}{n^2}", 44)
        v3 = eq(r"-\frac{f_{na}}{f_{nn}}=\frac{n}{a}=\frac{q}{F}\ \text{ at } n^*", 44, KEEP)
        third = st.place("full", VGroup(pair, v1, v2, v3).arrange(DOWN, buff=0.5))
        b.step(third + [Create(a_.pic), Create(n_.pic), FadeIn(a_.cap), FadeIn(n_.cap)], t=1.2,
               cue="Check it on the variety model")
        b.step(g2_bond(st, flow(a_, n_, "n* rises with a", colour=KEEP)) + [FadeIn(v1, shift=UP * 0.2)], t=0.9, cue="f n a is q over n")
        b.step([FadeIn(v2, shift=UP * 0.2)], t=0.9, cue="f n n is minus")
        b.step([FadeIn(v3, shift=UP * 0.2)], t=1.0, cue="Minus their ratio")
        b.step([Indicate(v3, color=FOCUS)], t=0.9, cue="which at n star equals")
        b.step([Circumscribe(v3, color=KEEP)], t=1.0, cue="The same answer we")

        # ---- 4. Topkis 1978, Milgrom and Roberts 1990
        y78, y90 = text("1978", NUMBER, FOCUS), text("1990", NUMBER, FOCUS)
        no_d = actor("math-function", "no derivatives, no concavity:\nbest choices rise with the parameter,\nfor whole lattices at once", 2.0, MUTED, 24)
        ford = Group(photo("ford-line-1913", width=3.2), text("mass production", LABEL, MUTED)) \
            .arrange(DOWN, buff=0.15)
        flex = Group(model("kanban", width=3.2, loop=False), text("flexible manufacturing", LABEL, MUTED)) \
            .arrange(DOWN, buff=0.15)
        move = Group(ford, flex).arrange(RIGHT, buff=1.3)
        five = [icon(n, 0.9, MUTED) for n in ("clipboard-list", "refresh", "bell-ringing", "users-group", "truck-delivery")]
        allfive = VGroup(*five).arrange(RIGHT, buff=0.5)
        left = Group(y78, no_d).arrange(DOWN, buff=0.35)
        right = Group(y90, move, allfive).arrange(DOWN, buff=0.3)
        fourth = st.place("full", Group(left, right).arrange(RIGHT, buff=1.3, aligned_edge=UP))
        arrow4 = Arrow(ford.get_right() + LEFT * 0.3, flex.get_left() + RIGHT * 0.3, buff=0, color=FOCUS)
        b.step(fourth + [FadeIn(y78), Create(no_d.pic), FadeIn(no_d.cap)], t=1.2,
               cue="This argument used derivatives")
        b.step([Indicate(no_d, color=FOCUS)], t=0.9, cue="In 1978 Donald Topkis")
        b.step(g2_show(st, [g2_x(no_d, 0.8)], Create), t=0.8, cue="neither is needed")
        b.step([Indicate(no_d.cap, color=KEEP)], t=0.9, cue="the best choices are non-decreasing")
        b.step([Indicate(no_d.cap, color=KEEP)], t=0.9, cue="whole lattices")
        b.step([FadeIn(y90), FadeIn(ford)], t=1.0, cue="In 1990")
        b.step(g2_show(st, [arrow4], GrowArrow) + [FadeIn(flex), Run(flex[0], 0.0, 0.4)], t=1.4,
               cue="the move from Ford's mass production")
        b.step([FadeToColor(flex[1], OBJ)], t=0.8, cue="flexible manufacturing")
        b.step([Create(allfive[0])], t=0.6, cue="Not one practice changing")
        b.step([Create(VGroup(*five[1:]), lag_ratio=0.2)], t=1.2, cue="but all of them")
        b.step([FadeToColor(allfive, KEEP)], t=0.9, cue="together")
        b.run()
