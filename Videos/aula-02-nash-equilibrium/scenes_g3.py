"""Lecture 2, group 3: mixed strategies from Alex's best response to existence (Act V), then
the bank's monitoring game, solved and read as policy (Act VI), and the close.

Walk:    layoutcheck . --file scenes_g3.py --scene BeatAlexBR
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g3.py BeatAlexBR
"""
from scenes_common import *

# ---- scenes ----


def g3_tick(ax, x, y, tex, side=DOWN, colour=GREY_A, size=34):
    """A tick label set beside its own data point, so it is measured, never guessed."""
    return eq(tex, size, colour).next_to(ax.c2p(x, y), side, buff=0.16)


def g3_path(ax, points, colour, width=7):
    """A polyline through data points: one flight of a best-response staircase."""
    return VMobject(color=colour, stroke_width=width).set_points_as_corners(
        [ax.c2p(*p) for p in points])


def g3_band(ax, x0, x1, top, colour, opacity=0.14):
    """The part of a chart between two values of x, shaded up to `top`."""
    low = ax.y_range[0]
    return Polygon(*[ax.c2p(*xy) for xy in ((x0, low), (x1, low), (x1, top), (x0, top))],
                   stroke_width=0, fill_color=colour, fill_opacity=opacity)


def g3_follow(mob, point):
    """Keep `mob` centred on the point that `point()` returns, frame after frame."""
    mob.add_updater(lambda m: m.move_to(point()))
    return mob


def g3_mix(ax, value, colour, drop=1.02, height=0.34):
    """A probability drawn as a bar under an x axis: the filled share is `value()`, live.

    The bar is as long as the axis, so its filled end sits under the point of the chart
    that this probability selects. Returns (rail, fill); call fill.update() once the
    drawing is placed, so it fades in at its first value. Bring the rail in with FadeIn,
    not Create: a rail half drawn has no width for the fill to take its share of.
    """
    x0, x1, low = ax.x_range[0], ax.x_range[1], ax.y_range[0]
    left, right = ax.c2p(x0, low), ax.c2p(x1, low)
    rail = Rectangle(width=right[0] - left[0], height=height, color=GREY_B, stroke_width=2) \
        .move_to((left + right) / 2 + DOWN * drop)
    fill = Rectangle(width=rail.width, height=height, stroke_width=0, fill_color=colour,
                     fill_opacity=0.9).move_to(rail)

    def reshape(m):
        width = max((value() - x0) / (x1 - x0), 0.004) * rail.width
        if width < 1e-6:
            return
        if m.width < 1e-6:              # a bar squeezed flat cannot be stretched back
            m.set_points(Rectangle(width=width, height=rail.height).points)
        m.stretch_to_fit_width(width).align_to(rail, LEFT).set_y(rail.get_y())

    fill.add_updater(reshape)
    return rail, fill


def g3_board(rows, cols, payoffs, row_actor, col_actor, cell=(2.3, 1.4), size=42, who=1.1,
             headroom=0.25):
    """A game as a board with its two players drawn beside it.

    The row player stands at the corner above the row names, the column player over the
    column names (`headroom` leaves room between the two for a line of probabilities).
    row_actor, col_actor: (drawing name, label). Returns a group with .board (the
    PayoffMatrix: mark and ring on it once placed), .row and .col (the actors, grey until
    lit), .pairs[(r, c)] (each cell's payoffs as one piece) and .names (strategy labels).
    """
    board = PayoffMatrix(rows, cols, payoffs, cell=cell, size=size, row_colour=ROW,
                         col_colour=COL)
    row = actor(row_actor[0], row_actor[1], who, MUTED) \
        .next_to(board.cells[(0, 0)].get_corner(UL), UL, buff=0.22)
    col = actor(col_actor[0], col_actor[1], who, MUTED) \
        .next_to(VGroup(*board.col_labels), UP, buff=headroom)
    group = VGroup(board, row, col)
    group.board, group.row, group.col = board, row, col
    group.pairs = {(r, c): board[2 * (r * len(cols) + c) + 1]
                   for r in range(len(rows)) for c in range(len(cols))}
    group.names = VGroup(*board.row_labels, *board.col_labels)
    return group


def g3_bos(**kw):
    """The battle of the sexes: Alex picks the row, Chris the column."""
    return g3_board(["opera", "football"], ["opera", "football"],
                    [[(2, 1), (0, 0)], [(0, 0), (1, 2)]], ("woman", "Alex"), ("man", "Chris"),
                    **kw)


class BeatAlexBR(Scene):
    """Alex's two payoff lines against Chris's mix, their crossing at one third, and her
    best response traced as a staircase in the square. Four pictures, 107 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatAlexBR")
        third, q, p = 1 / 3, ValueTracker(0.0), ValueTracker(0.0)
        at, up = q.get_value, p.get_value

        # ---- the chart that stays: what each action pays Alex, against Chris's mix
        ax, plot = axes_panel([0, 1, 1], [0, 2, 1], width=5.2, height=3.7)
        ticks = VGroup(g3_tick(ax, 0, 0, "0"), g3_tick(ax, 1, 0, "1"),
                       g3_tick(ax, 0, 1, "1", LEFT), g3_tick(ax, 0, 2, "2", LEFT))
        x_third = g3_tick(ax, third, 0, r"\tfrac{1}{3}", DOWN, FOCUS)
        y_third = g3_tick(ax, 0, 2 / 3, r"\tfrac{2}{3}", LEFT, FOCUS)
        ylab = text("Alex's expected payoff", LABEL, ROW).rotate(PI / 2) \
            .next_to(ax.y_axis, LEFT, buff=0.62)
        rail, fill = g3_mix(ax, at, COL)
        mix_cap = text("q: Chris goes to the opera", LABEL, COL).next_to(rail, DOWN, buff=0.14)
        opera = Line(ax.c2p(0, 0), ax.c2p(1, 2), color=ROW, stroke_width=6)
        football = DashedLine(ax.c2p(0, 1), ax.c2p(1, 0), color=ROW, stroke_width=6,
                              dash_length=0.16)
        lab_o = text("opera", LABEL, ROW).next_to(ax.c2p(1, 2), UL, buff=0.08)
        lab_f = text("football", LABEL, ROW).next_to(ax.c2p(0, 1), UR, buff=0.1)
        probe = g3_follow(DashedLine(ax.c2p(0, 0), ax.c2p(0, 2), color=FOCUS, stroke_width=3),
                          lambda: ax.c2p(at(), 1))
        on_o = g3_follow(Dot(radius=0.09, color=FOCUS), lambda: ax.c2p(at(), 2 * at()))
        on_f = g3_follow(Dot(radius=0.09, color=FOCUS), lambda: ax.c2p(at(), 1 - at()))
        level = DashedLine(ax.c2p(third, 2 / 3), ax.c2p(0, 2 / 3), color=FOCUS, stroke_width=3)
        meet = Dot(ax.c2p(third, 2 / 3), radius=0.12, color=FOCUS)
        zone_f, zone_o = g3_band(ax, 0, third, 2, ROW), g3_band(ax, third, 1, 2, ROW)
        mark_f = icon("ball-football", 0.8, ROW).move_to(ax.c2p(third / 2, 1.72))
        mark_o = icon("masks-theater", 0.8, ROW).move_to(ax.c2p(0.56, 1.72))
        chart = VGroup(plot, ticks, x_third, y_third, ylab, rail, fill, mix_cap, zone_f, zone_o,
                       opera, football, lab_o, lab_f, probe, on_o, on_f, level, meet, mark_f,
                       mark_o)

        # ---- 1. beside it: the two actions, and the algebra of the crossing
        seat = Rectangle(width=5.2, height=5.8, stroke_opacity=0)
        go_o = actor("masks-theater", "the opera", 1.3, MUTED)
        go_f = actor("ball-football", "the football", 1.3, MUTED)
        pays = [eq("2q", 46, MUTED), eq("1-q", 46, MUTED)]
        options = VGroup(VGroup(go_o, pays[0]).arrange(DOWN, buff=0.18),
                         VGroup(go_f, pays[1]).arrange(DOWN, buff=0.18)) \
            .arrange(RIGHT, buff=1.0, aligned_edge=UP)
        e1 = MathTex("2q", "=", "1", "-", "q", font_size=54)
        e2 = MathTex("2q", "+", "q", "=", "1", "-", "q", "+", "q", font_size=54)
        e3 = MathTex("3q", "=", "1", font_size=54)
        e4 = MathTex("q", "=", r"\tfrac{1}{3}", font_size=54, color=FOCUS)
        checks = VGroup(
            VGroup(icon("masks-theater", 0.6, ROW),
                   MathTex(r"2\cdot\tfrac{1}{3}", "=", r"\tfrac{2}{3}", font_size=46, color=ROW))
            .arrange(RIGHT, buff=0.3),
            VGroup(icon("ball-football", 0.6, ROW),
                   MathTex(r"1-\tfrac{1}{3}", "=", r"\tfrac{2}{3}", font_size=46, color=ROW))
            .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.28)
        algebra = VGroup(e1, checks).arrange(DOWN, buff=0.5)

        # ---- 2. Alex reads her choice off the chart
        alex = actor("woman", "Alex", 1.7, ROW)

        # ---- 3. the square: Chris's q across, Alex's p up
        sq, grid = axes_panel([0, 1, 1], [0, 1, 1], width=4.0, height=4.0)
        sq_ticks = VGroup(g3_tick(sq, 0, 0, "0"), g3_tick(sq, 1, 0, "1"),
                          g3_tick(sq, 0, 1, "1", LEFT))
        sq_third = g3_tick(sq, third, 0, r"\tfrac{1}{3}", DOWN, FOCUS)
        sq_x = text("q: Chris at the opera", LABEL, COL).next_to(sq.x_axis, DOWN, buff=0.78)
        sq_y = text("p: Alex at the opera", LABEL, ROW).rotate(PI / 2) \
            .next_to(sq.y_axis, LEFT, buff=0.5)
        frame = DashedVMobject(g3_path(sq, ((0, 1), (1, 1), (1, 0)), GREY_D, 2), num_dashes=40)
        steps = [g3_path(sq, pts, ROW, 8) for pts in (((0, 0), (third, 0)),
                                                      ((third, 0), (third, 1)),
                                                      ((third, 1), (1, 1)))]
        whole_br = g3_path(sq, ((0, 0), (third, 0), (third, 1), (1, 1)), FOCUS, 12)
        name = eq("BR_A(q)", 40, ROW).next_to(sq.c2p(third, 0.5), RIGHT, buff=0.25)
        tracer = g3_follow(Dot(radius=0.12, color=FOCUS), lambda: sq.c2p(at(), up()))
        sq_probe = g3_follow(DashedLine(sq.c2p(0, 0), sq.c2p(0, 1), color=FOCUS, stroke_width=3),
                             lambda: sq.c2p(at(), 0.5))
        square = VGroup(grid, sq_ticks, sq_third, sq_x, sq_y, frame, *steps, whole_br, name,
                        tracer, sq_probe)

        # ---- 4. where the third came from: the board, with the players beside it
        game = g3_bos(headroom=0.95)
        board = game.board
        w_o = eq(r"q=\tfrac{1}{3}", 38, COL).next_to(board.col_labels[0], UP, buff=0.18)
        w_f = eq(r"1-q=\tfrac{2}{3}", 38, COL).next_to(board.col_labels[1], UP, buff=0.18)
        game.add(w_o, w_f)

        VGroup(chart, seat).arrange(RIGHT, buff=0.45)
        options.move_to(seat).align_to(seat, UP)
        algebra.next_to(options, DOWN, buff=0.45)
        for line in (e2, e3, e4):
            line.move_to(e1)
        alex.move_to(seat).align_to(seat, DOWN)
        square.move_to(seat)
        game.move_to(chart)
        first = st.place("full", VGroup(chart, seat, options, algebra, e2, e3, e4, alex, square,
                                        game))
        for live in (fill, probe, on_o, on_f, tracer, sq_probe):
            live.update()
        to_o, to_f = flow(alex, options[0], colour=ROW), flow(alex, options[1], colour=ROW)
        chosen = eq(r"q=\tfrac{1}{3}", 40, COL).next_to(steps[1], UP, buff=0.2)
        mine = VGroup(*[board.pay[k][0] for k in board.pay])
        theirs = VGroup(*[board.pay[k][1] for k in board.pay])

        b.step(first + [Create(ax), FadeIn(ticks), FadeIn(ylab), FadeIn(rail), FadeIn(fill),
                        FadeIn(mix_cap), Create(go_o.pic), Create(go_f.pic), FadeIn(go_o.cap),
                        FadeIn(go_f.cap), FadeIn(pays[0]), FadeIn(pays[1])], t=1.0)
        b.step([FadeIn(probe), Indicate(mix_cap, color=FOCUS, scale_factor=1.08)], t=0.8,
               cue="The probability q")
        b.step([q.animate(rate_func=linear).set_value(1)], t=1.4, cue="from zero to one")
        b.step([Indicate(ylab, color=FOCUS, scale_factor=1.08), q.animate.set_value(0)], t=1.0,
               cue="Expected payoff goes up")
        b.step([FadeToColor(VGroup(go_o, pays[0]), ROW), FadeIn(on_o),
                Create(opera, rate_func=linear), q.animate(rate_func=linear).set_value(1)],
               t=1.8, cue="The opera line")
        b.step([FadeIn(lab_o), Indicate(ticks[3], color=FOCUS), q.animate.set_value(0)], t=1.0,
               cue="rises to two")
        b.step([FadeToColor(VGroup(go_f, pays[1]), ROW), FadeIn(on_f),
                Create(football, rate_func=linear), q.animate(rate_func=linear).set_value(1)],
               t=1.8, cue="The football line")
        b.step([FadeIn(lab_f)], t=0.6, cue="falls to zero")
        b.step([q.animate.set_value(third)], t=1.0, cue="Where do they cross")
        b.step([Write(e1)], t=1.0, cue="Set two q equal")
        b.step([Later(lambda: [TransformMatchingTex(e1, e2)])], t=1.0, cue="Add q to both sides")
        b.step([Later(lambda: [TransformMatchingTex(e2, e3, transform_mismatches=True)])], t=1.0,
               cue="Three q equals one")
        b.step([Later(lambda: [TransformMatchingTex(e3, e4, transform_mismatches=True)]),
                FadeIn(x_third, shift=DOWN * 0.2)], t=1.0, cue="So q equals one third")
        b.step([Create(level), FadeIn(y_third, shift=LEFT * 0.2)], t=0.9,
               cue="At that point both lines")
        b.step([FadeIn(checks[0], shift=UP * 0.2), Indicate(on_o, color=ROW)], t=0.9,
               cue="Two times one third")
        b.step([FadeIn(checks[1], shift=UP * 0.2), Indicate(on_f, color=ROW)], t=0.9,
               cue="One minus one third")
        b.step([FadeIn(meet, scale=2.5), Flash(meet, color=FOCUS)], t=0.8, cue="The lines meet")

        # ---- 2.
        b.step(st.show("title", title("Read Alex's best response off the picture"))
               + [FadeOut(e4), FadeOut(checks), Create(alex.pic), FadeIn(alex.cap)], t=1.0,
               cue="Read the best response")
        b.step([q.animate.set_value(0.16), FadeIn(zone_f)], t=1.0, cue="If q is below one third")
        b.step([Indicate(lab_f, color=FOCUS), Create(mark_f)], t=0.9,
               cue="the football line is higher")
        b.step([GrowArrow(to_f.arrow), FadeToColor(go_f, FOCUS)], t=0.8,
               cue="so Alex goes to the football")
        b.step([q.animate.set_value(0.72), FadeIn(zone_o), FadeOut(to_f), FadeToColor(go_f, ROW)],
               t=1.0, cue="If q is above one third")
        b.step([Indicate(lab_o, color=FOCUS), Create(mark_o)], t=0.9,
               cue="the opera line is higher")
        b.step([GrowArrow(to_o.arrow), FadeToColor(go_o, FOCUS)], t=0.8,
               cue="so Alex goes to the opera")
        b.step([q.animate.set_value(third), FadeToColor(go_o, ROW)], t=1.0,
               cue="And exactly at one third")
        b.step([Flash(meet, color=FOCUS), Indicate(pays[0], color=FOCUS),
                Indicate(pays[1], color=FOCUS)], t=0.8, cue="both actions pay the same")
        b.step([GrowArrow(to_f.arrow), FadeToColor(VGroup(to_o, to_f), FOCUS)], t=0.8,
               cue="so any mix is a best response")

        # ---- 3.
        b.step(st.clear("title") + [FadeOut(VGroup(options, alex, to_o, to_f)), Create(sq),
                                    Create(frame), FadeIn(sq_ticks), FadeIn(sq_y)], t=1.2,
               cue="Now let p be the probability")
        b.step(st.show("title", title("Alex's best response, in the square"))
               + [q.animate.set_value(0), FadeIn(sq_x), FadeIn(tracer, scale=2)], t=1.0,
               cue="draw Alex's best response")
        b.step([Indicate(sq_x, color=FOCUS, scale_factor=1.08)], t=0.5, cue="q across")
        b.step([Indicate(sq_y, color=FOCUS, scale_factor=1.08)], t=0.6, cue="p up")
        b.step([q.animate(rate_func=linear).set_value(third), Create(steps[0], rate_func=linear)],
               t=1.4, cue="For q below one third")
        b.step([Indicate(steps[0], color=FOCUS)], t=0.7, cue="That is the bottom edge")
        b.step([Flash(meet, color=FOCUS), FadeIn(sq_third, shift=DOWN * 0.2)], t=0.8,
               cue="At q equal to one third")
        b.step([p.animate(rate_func=linear).set_value(1), Create(steps[1], rate_func=linear)],
               t=1.4, cue="p can be anything")
        b.step([Indicate(steps[1], color=FOCUS)], t=0.7, cue="That is a vertical segment")
        b.step([q.animate(rate_func=linear).set_value(1), Create(steps[2], rate_func=linear)],
               t=1.4, cue="For q above one third")
        b.step([Indicate(steps[2], color=FOCUS)], t=0.7, cue="That is the top edge")
        b.step([Write(name)], t=0.9, cue="This is a correspondence again")
        b.step([FadeIn(sq_probe), q.animate.set_value(0.86)], t=1.0, cue="At every q but one")
        b.step([Later(lambda: [Flash(tracer.get_center(), color=FOCUS)])], t=0.7,
               cue="it has a single value")
        b.step([q.animate.set_value(third)], t=1.0, cue="At q equal to one third")
        b.step([p.animate.set_value(0), FadeToColor(steps[1], FOCUS)], t=1.2,
               cue="it is the whole interval")
        b.step([p.animate.set_value(1)], t=1.2, cue="from zero to one")

        # ---- 4.
        b.step([FadeOut(sq_probe), FadeOut(tracer), FadeToColor(steps[1], ROW),
                ShowPassingFlash(whole_br, time_width=0.5)], t=1.4,
               cue="So Alex's best response is a staircase")
        b.step([Indicate(steps[1], color=FOCUS)], t=0.8, cue="its one vertical step")
        b.step([Circumscribe(sq_third, color=FOCUS)], t=0.9, cue="at q equal to one third")
        b.step(st.clear("title") + [FadeOut(chart), Create(VGroup(*board.cells.values())),
                                    FadeIn(VGroup(*game.pairs.values())), FadeIn(game.names),
                                    Create(game.row.pic), FadeIn(game.row.cap),
                                    Create(game.col.pic), FadeIn(game.col.cap)],
               t=1.2, cue="Remember where that third came from")
        b.step([FadeToColor(game.row, ROW), FadeToColor(theirs, GREY_D),
                *[Indicate(m, color=ROW, scale_factor=1.35) for m in mine]], t=1.0,
               cue="It came from Alex's payoffs")
        b.step([FadeToColor(game.col, COL), FadeIn(w_o, shift=UP * 0.2),
                FadeIn(w_f, shift=UP * 0.2)], t=1.0, cue="and it describes Chris's behaviour")
        b.step(st.show("title", title("The step sits at a probability chosen by Chris", FOCUS))
               + [Indicate(w_o, color=FOCUS)], t=0.9, cue="This is the point students")
        b.step([Indicate(steps[1], color=FOCUS)], t=0.8, cue="The step in Alex's best response")
        b.step([TransformFromCopy(w_o, chosen), FadeToColor(sq_third, COL)], t=1.2,
               cue="sits at a probability chosen by Chris")
        b.run()
