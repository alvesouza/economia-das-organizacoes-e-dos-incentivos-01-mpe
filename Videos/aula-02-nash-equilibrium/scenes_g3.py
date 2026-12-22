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


# ================================================================ helpers for the beats below

def g3_cols(values, scale, colour, base, width=1.1, gap=0.9):
    """Columns standing on one baseline, heights value*scale (a zero stays a hairline).

    Same scale across calls keeps a Transform between two sets honest. `colour` is one
    colour or a list; `base` is the bottom-centre of the first column.
    """
    cols = VGroup()
    for i, v in enumerate(values):
        c = colour[i] if isinstance(colour, (list, tuple)) else colour
        cols.add(Rectangle(width=width, height=max(v * scale, 0.04), stroke_width=0,
                           fill_color=c, fill_opacity=0.9)
                 .move_to(base + RIGHT * i * (width + gap), aligned_edge=DOWN))
    return cols


def g3_rail(width, share, colour, height=0.3):
    """A probability as a bar: outline plus a fill of `share` of its width (static)."""
    rail = Rectangle(width=width, height=height, color=GREY_B, stroke_width=2)
    fill = Rectangle(width=max(width * share, 0.02), height=height, stroke_width=0,
                     fill_color=colour, fill_opacity=0.9).align_to(rail, LEFT).set_y(rail.get_y())
    return VGroup(rail, fill)


def g3_slider(width, value, colour, height=0.3):
    """A probability bar whose fill follows `value()`; call .update() on the fill once placed."""
    rail = Rectangle(width=width, height=height, color=GREY_B, stroke_width=2)
    fill = Rectangle(width=width, height=height, stroke_width=0, fill_color=colour,
                     fill_opacity=0.9)

    def reshape(m):
        w = max(value(), 0.005) * width
        m.become(Rectangle(width=w, height=height, stroke_width=0, fill_color=colour,
                           fill_opacity=0.9).align_to(rail, LEFT).set_y(rail.get_y()))

    fill.add_updater(reshape)
    return rail, fill


def g3_panel(mix, pay, shown, x0=0.8):
    """Two stacked column charts over the same three strategies a1, a2, a3.

    Top: the mix (probabilities); bottom: each pure strategy's expected payoff, with
    p.level(v, colour) giving a dashed level at payoff v. Positions are fixed so that
    columns built later with g3_cols(..., p.bm / p.bp) line up for a Transform.
    """
    from types import SimpleNamespace
    p = SimpleNamespace(bm=np.array([x0, 1.0, 0.0]), bp=np.array([x0, -2.0, 0.0]))
    p.mix = g3_cols(mix, 1.3, ROW, p.bm)
    p.shown = VGroup(*[eq(s, 36, ROW).next_to(p.mix[i], UP, buff=0.12)
                       for i, s in enumerate(shown)])
    p.pay = g3_cols(pay, 0.3, GREY_A, p.bp)
    p.names = VGroup(*[text(f"a{i + 1}", LABEL, GREY_A).next_to(p.pay[i], DOWN, buff=0.15)
                       for i in range(3)])
    p.rails = VGroup(Line(p.bm + LEFT * 0.7, p.bm + RIGHT * 4.7, color=GREY_B),
                     Line(p.bp + LEFT * 0.7, p.bp + RIGHT * 4.7, color=GREY_B))
    p.cap_m = text("the mix", LABEL, ROW).move_to(p.bm + UP * 2.2, LEFT) \
        .align_to(p.rails[0], LEFT)
    p.cap_p = text("expected payoff of each strategy", LABEL, GREY_A) \
        .move_to(p.bp + UP * 2.35).align_to(p.rails[0], LEFT)
    p.level = lambda v, colour: DashedLine(p.bp + LEFT * 0.7 + UP * v * 0.3,
                                           p.bp + RIGHT * 4.7 + UP * v * 0.3, color=colour,
                                           stroke_width=4)
    p.group = VGroup(p.mix, p.shown, p.pay, p.names, p.rails, p.cap_m, p.cap_p)
    return p


def g3_lines(*lines, size=28, colour=GREY_A):
    """Statement lines, one Text each, stacked at the left edge."""
    return VGroup(*[text(s, size, colour, line_spacing=0.8) for s in lines]) \
        .arrange(DOWN, buff=0.45, aligned_edge=LEFT)


class BeatIndifference(Scene):
    """The principle of indifference: statement, proof both ways, the third action, and
    whose mix makes whom indifferent, checked on the board. Five pictures, 128 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatIndifference")

        # ---- 1. the statement, on mix and payoff columns
        P = g3_panel([0.6, 0.4, 0], [5, 5, 3], [">0", ">0", "0"])
        u_line = P.level(5, KEEP)
        u_lab = eq("u^*", 38, KEEP).next_to(u_line, RIGHT, buff=0.1)
        hold = SurroundingRectangle(VGroup(P.mix[0], P.mix[1], P.shown[0], P.shown[1]),
                                    color=FOCUS, buff=0.12, stroke_width=4)
        hold_lab = text("support", LABEL, FOCUS).next_to(hold, RIGHT, buff=0.1)
        hold_lab.align_to(P.mix, UP)
        sup = text("support:\nthe strategies played\nwith positive probability", 28, GREY_A,
                   line_spacing=0.8)
        c1 = text("1  inside the support, every\n    strategy earns the same\n    payoff, the equilibrium one",
                  28, GREY_A, line_spacing=0.8)
        c2 = text("2  outside the support,\n    no strategy earns more", 28, GREY_A,
                  line_spacing=0.8)
        lead = text("Nash equilibrium if and only if,\nfor every player:", 28, FOCUS, line_spacing=0.8)
        words = VGroup(sup, lead, c1, c2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        low = eq(r"\le u^*", 34, GREY_A).next_to(P.pay[2], UP, buff=0.12)
        panel = VGroup(P.group, words, u_line, u_lab, hold, hold_lab, low)
        words.next_to(P.group, LEFT, buff=0.6)
        first = st.place("full", panel)

        b.step(first + [FadeIn(P.rails), FadeIn(P.cap_m), FadeIn(P.names), FadeIn(P.cap_p),
                        GrowFromEdge(P.mix[0], DOWN), GrowFromEdge(P.mix[1], DOWN),
                        FadeIn(P.mix[2])], t=1.4)
        b.step(st.show("title", title("The principle of indifference", FOCUS)), t=0.9,
               cue="the principle of indifference")
        b.step([FadeIn(sup, shift=RIGHT * 0.2), FadeIn(P.shown[2])], t=0.9, cue="First a name")
        b.step([Create(hold), FadeIn(P.shown[0]), FadeIn(P.shown[1]), FadeIn(hold_lab)], t=1.0,
               cue="with positive probability")
        b.step([FadeIn(P.pay[0]), FadeIn(P.pay[1]), FadeIn(P.pay[2])], t=1.0,
               cue="Now the statement")
        b.step([FadeIn(lead, shift=RIGHT * 0.2)], t=0.9, cue="A mixed profile sigma star")
        b.step([Indicate(lead, color=FOCUS)], t=0.8, cue="for every player two conditions hold")
        b.step([FadeIn(c1, shift=RIGHT * 0.2)], t=0.9, cue="Condition one")
        b.step([Indicate(P.pay[0], color=FOCUS), Indicate(P.pay[1], color=FOCUS)], t=0.9,
               cue="Every pure strategy in the support")
        b.step([Create(u_line)], t=0.9, cue="the same expected payoff")
        b.step([FadeIn(u_lab)], t=0.7, cue="equal to the player's equilibrium payoff")
        b.step([FadeIn(c2, shift=RIGHT * 0.2)], t=0.9, cue="Condition two")
        b.step([Indicate(P.pay[2], color=FOCUS), FadeIn(low)], t=1.0,
               cue="No pure strategy outside the support earns more")

        # ---- 2. the proof, both ways
        Q = g3_panel([0.5, 0.5, 0], [5, 5, 3], ["", "", ""])
        Q.shown = VGroup()
        u2 = Q.level(5, KEEP)
        # one name above its line, the other below: side by side at the line ends they overlapped
        u2_lab = eq("u^*", 38, KEEP).next_to(u2.get_right(), UR, buff=0.05)
        avg = Q.level(4, FOCUS)
        avg_lab = text("average", LABEL, FOCUS).next_to(avg.get_right(), DR, buff=0.05)
        new_mix = g3_cols([0.2, 0.3, 0.5], 1.3, ROW, Q.bm)
        pay_odd = g3_cols([5, 4, 3], 0.3, [GREY_A, BROKEN, GREY_A], Q.bp)
        back_mix = g3_cols([0.5, 0.5, 0], 1.3, ROW, Q.bm)
        one_mix = g3_cols([1, 0, 0], 1.3, ROW, Q.bm)
        avg0, avg1 = Q.level(4.5, GREY_B), Q.level(5, FOCUS)
        head = text("indifference gives Nash", 30, FOCUS)
        t1 = g3_lines("take any other mix", "its payoff is an average\nof the pure payoffs",
                      "each is at most u*, so\nthe average is at most u*")
        t2 = g3_lines("suppose condition 1 fails:\ntwo support payoffs differ",
                      "move probability from the\nworse onto the better",
                      "it earns strictly more:\nnot a best response", size=26)
        head2 = text("Nash gives indifference", 30, BROKEN)
        mover = Arrow(Q.mix[1].get_top() + UP * 0.3, Q.mix[0].get_top() + UP * 0.3, buff=0.1,
                      color=FOCUS, path_arc=-0.9)
        left = VGroup(head, t1).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        left.next_to(Q.group, LEFT, buff=0.6)
        head2.move_to(head, LEFT)
        t2.next_to(head2, DOWN, buff=0.4, aligned_edge=LEFT)
        qn = eq(r"\sigma_i'", 40, ROW).next_to(Q.cap_m, RIGHT, buff=0.3)
        done = icon("circle-check", 0.9, KEEP).next_to(u2_lab, UP, buff=0.3)
        cross = icon("circle-x", 0.9, BROKEN).move_to(done)
        second = st.place("full", VGroup(Q.group, u2, u2_lab, avg, avg_lab, new_mix, pay_odd,
                                         back_mix, one_mix, avg0, avg1, head2, t2, mover, left, qn,
                                         done, cross))

        b.step(st.clear("title") + second + [FadeIn(Q.rails), FadeIn(Q.cap_m), FadeIn(Q.mix),
                                             FadeIn(Q.names), FadeIn(Q.cap_p), FadeIn(Q.pay),
                                             Create(u2), FadeIn(u2_lab)], t=1.2)
        b.step([FadeIn(head, shift=RIGHT * 0.2)], t=0.8, cue="The proof runs in both directions")
        b.step([Transform(Q.mix, new_mix), FadeIn(t1[0], shift=RIGHT * 0.2), FadeIn(qn)], t=1.2,
               cue="Take any mix sigma i prime")
        b.step([Create(avg), FadeIn(avg_lab), FadeIn(t1[1], shift=RIGHT * 0.2)], t=1.0,
               cue="Its payoff is an average of pure strategy payoffs")
        b.step([Indicate(Q.pay[0], color=FOCUS), Indicate(Q.pay[1], color=FOCUS),
                Indicate(Q.pay[2], color=FOCUS), FadeIn(t1[2], shift=RIGHT * 0.2)], t=1.1,
               cue="each of those pure payoffs is at most the equilibrium payoff")
        b.step([Indicate(avg, color=FOCUS)], t=0.9, cue="So the average is at most")
        b.step([FadeIn(done, scale=1.4)], t=0.8, cue="No mix does better")
        b.step([FadeOut(done), FadeOut(t1), FadeOut(head), FadeOut(avg), FadeOut(avg_lab),
                Transform(Q.mix, back_mix), FadeIn(head2, shift=RIGHT * 0.2)], t=1.2,
               cue="Now Nash implies indifference")
        b.step([Transform(Q.pay, pay_odd), FadeIn(t2[0], shift=RIGHT * 0.2)], t=1.2,
               cue="Suppose condition one fails")
        b.step([Indicate(Q.mix[1], color=FOCUS), FadeIn(t2[1], shift=RIGHT * 0.2)], t=0.9,
               cue="Take the probability on the worse one")
        b.step([Create(mover), Create(avg0)], t=1.0, cue="and move it onto the better one")
        b.step([Transform(Q.mix, one_mix), FadeOut(mover), Create(avg1),
                FadeIn(t2[2], shift=RIGHT * 0.2)], t=1.2, cue="That new mix earns strictly more")
        b.step([FadeIn(cross, scale=1.4)], t=0.8, cue="So sigma i star was not a best response")
        b.step([Indicate(Q.pay[2], color=FOCUS)], t=0.8, cue="Condition two follows")

        # ---- 3. a third action that pays more
        R = g3_panel([0.5, 0.5, 0], [5, 5, 7], ["", "", ""])
        R.shown = VGroup()
        r_u = R.level(5, KEEP)
        r_u_lab = eq("u^*", 38, KEEP).next_to(r_u, RIGHT, buff=0.1)
        higher = g3_cols([5, 5, 7], 0.3, [GREY_A, GREY_A, BROKEN], R.bp)
        to_third = g3_cols([0, 0, 1], 1.3, ROW, R.bm)
        far = text("two actions tie,\nbut a third action,\noutside the mix,\npays strictly more", 30,
                   GREY_A, line_spacing=0.8)
        far2 = text("so the whole mix\nshould move to it:\nnot an equilibrium", 30, BROKEN,
                    line_spacing=0.8)
        words3 = VGroup(far, far2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        R.group.add(words3)
        words3.next_to(R.group, LEFT, buff=0.6)
        bad = icon("circle-x", 0.9, BROKEN).next_to(r_u_lab, UP, buff=0.3)
        third = st.place("full", VGroup(R.group, r_u, r_u_lab, higher, to_third, bad))
        pay3 = VGroup(*[R.pay[i] for i in range(3)])

        b.step(st.show("title", title("Condition two matters too", BROKEN)) + third
               + [FadeIn(R.rails), FadeIn(R.cap_m), FadeIn(R.mix), FadeIn(R.names),
                  FadeIn(R.cap_p), FadeIn(pay3), Create(r_u), FadeIn(r_u_lab)], t=1.3,
               cue="Condition two matters too")
        b.step([FadeIn(far, shift=RIGHT * 0.2), Indicate(R.mix[0], color=FOCUS),
                Indicate(R.mix[1], color=FOCUS)], t=1.1,
               cue="A player who is indifferent between two actions")
        b.step([Transform(R.pay, higher), FadeIn(bad, scale=1.4)], t=1.2,
               cue="a third action outside the mix")
        b.step([FadeIn(far2, shift=RIGHT * 0.2), Transform(R.mix, to_third)], t=1.4,
               cue="Then the whole mix should")

        # ---- 4. whose mix makes whom indifferent
        alex, chris = actor("woman", "Alex", 2.2, MUTED), actor("man", "Chris", 2.2, MUTED)
        rail_a, rail_c = g3_rail(3.2, 2 / 3, ROW), g3_rail(3.2, 1 / 3, COL)
        cap_a, cap_c = text("Alex's mix", LABEL, ROW), text("Chris's mix", LABEL, COL)
        chip_a = VGroup(text("indifferent", BODY, ROW)); chip_c = VGroup(text("indifferent", BODY, COL))
        for chip, col in ((chip_a, ROW), (chip_c, COL)):
            chip.add(SurroundingRectangle(chip[0], color=col, buff=0.2, corner_radius=0.1))
        side_a = VGroup(alex, VGroup(rail_a, cap_a).arrange(DOWN, buff=0.15), chip_a) \
            .arrange(DOWN, buff=0.7)
        side_c = VGroup(chris, VGroup(rail_c, cap_c).arrange(DOWN, buff=0.15), chip_c) \
            .arrange(DOWN, buff=0.7)
        both = VGroup(side_a, side_c).arrange(RIGHT, buff=3.4)
        c_to_a = flow(rail_c, chip_a, colour=COL, width=6)
        a_to_c = flow(rail_a, chip_c, colour=ROW, width=6)
        no_me = VGroup()
        for cap_, chip_ in ((cap_a, chip_a), (cap_c, chip_c)):
            top, bot = cap_.get_bottom() + DOWN * 0.1, chip_.get_top()
            no_me.add(DashedLine(top, bot, color=BROKEN, stroke_width=4),
                      Cross(Square(0.4).move_to((top + bot) / 2), stroke_color=BROKEN,
                            stroke_width=8))
        fourth = st.place("full", VGroup(both, c_to_a, a_to_c, no_me))

        b.step(st.clear("title") + fourth + [Create(alex.pic), Create(chris.pic), FadeIn(alex.cap),
                                             FadeIn(chris.cap), FadeIn(rail_a), FadeIn(rail_c),
                                             FadeIn(cap_a), FadeIn(cap_c)], t=1.2)
        b.step([FadeToColor(alex, ROW), Indicate(rail_a, color=FOCUS)], t=1.0,
               cue="If a player mixes in equilibrium")
        b.step([FadeIn(chip_a, shift=UP * 0.2)], t=1.0, cue="he must be indifferent between")
        b.step([FadeToColor(chris, COL), Indicate(rail_c, color=FOCUS), GrowArrow(c_to_a.arrow)],
               t=1.2, cue="And what makes him indifferent is the other player's mix")
        b.step([GrowArrow(a_to_c.arrow), FadeIn(chip_c, shift=UP * 0.2)], t=1.2,
               cue="So my probabilities are chosen to make you indifferent")
        b.step([Create(no_me)], t=0.9, cue="not me")

        # ---- 5. checked on the Battle of the Sexes
        game = g3_bos(headroom=0.95)
        board = game.board
        w_o = eq(r"q=\tfrac{1}{3}", 38, COL).next_to(board.col_labels[0], UP, buff=0.18)
        game.add(w_o)
        mine = [VGroup(*[board.pay[(r, c)][0] for c in (0, 1)]) for r in (0, 1)]
        pa = ValueTracker(0.0)
        rail_p, fill_p = g3_slider(3.2, pa.get_value, ROW)
        cap_p2 = text("Alex's p: opera", LABEL, ROW)
        slide = VGroup(rail_p, cap_p2).arrange(DOWN, buff=0.15)
        l1 = MathTex(r"2\cdot\tfrac{1}{3}", "=", r"\tfrac{2}{3}", font_size=44, color=ROW)
        l2 = MathTex(r"1-\tfrac{1}{3}", "=", r"\tfrac{2}{3}", font_size=44, color=ROW)
        o_i, f_i = icon("masks-theater", 0.7, ROW), icon("ball-football", 0.7, ROW)
        rows = VGroup(VGroup(o_i, l1).arrange(RIGHT, buff=0.3),
                      VGroup(f_i, l2).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.4)
        readout = VGroup(text("any p pays", LABEL, GREY_A), eq(r"\tfrac{2}{3}", 48, ROW)) \
            .arrange(RIGHT, buff=0.3)
        side = VGroup(rows, slide, readout).arrange(DOWN, buff=0.7)
        both5 = VGroup(game, side).arrange(RIGHT, buff=0.6)
        tick = g3_tick  # noqa: F841 (kept for symmetry with BeatAlexBR)
        fifth = st.place("full", both5)
        fill_p.update()
        fill_p.move_to(rail_p.get_left(), LEFT)

        b.step(st.show("title", title("Check it on the Battle of the Sexes")) + fifth
               + [Create(VGroup(*board.cells.values())), FadeIn(VGroup(*game.pairs.values())),
                  FadeIn(game.names), Create(game.row.pic), FadeIn(game.row.cap),
                  Create(game.col.pic), FadeIn(game.col.cap)], t=1.3,
               cue="Check it on the Battle of the Sexes")
        b.step([FadeToColor(game.col, COL), FadeIn(w_o, shift=UP * 0.2)], t=1.0,
               cue="When Chris plays the opera with probability one third")
        b.step([FadeToColor(game.row, ROW), Indicate(mine[0], color=ROW, scale_factor=1.3),
                FadeIn(rows[0], shift=LEFT * 0.2)], t=1.2, cue="Alex's opera pays two thirds")
        b.step([Indicate(mine[1], color=ROW, scale_factor=1.3), FadeIn(rows[1], shift=LEFT * 0.2)],
               t=1.2, cue="and her football pays two thirds")
        b.step([FadeIn(rail_p), FadeIn(fill_p), FadeIn(cap_p2), pa.animate(rate_func=linear)
                .set_value(1.0), FadeIn(readout)], t=1.8, cue="So any mix is")
        b.step([pa.animate.set_value(2 / 3), Flash(rail_p.get_center() + RIGHT * 0.67, color=FOCUS)],
               t=1.2, cue="including the one that keeps Chris indifferent")
        b.run()


class BeatAllEquilibria(Scene):
    """Chris's payoff lines and indifference at p = 2/3, his best response in the square,
    the three crossings on the board, what the mixed one pays and wastes. 4 pictures."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatAllEquilibria")
        two3, third = 2 / 3, 1 / 3
        p = ValueTracker(0.0)
        at = p.get_value

        # ---- 1. Chris's two payoff lines against Alex's p
        ax, plot = axes_panel([0, 1, 1], [0, 2, 1], width=5.2, height=3.6)
        ticks = VGroup(g3_tick(ax, 0, 0, "0"), g3_tick(ax, 1, 0, "1"),
                       g3_tick(ax, 0, 1, "1", LEFT), g3_tick(ax, 0, 2, "2", LEFT))
        x_t = g3_tick(ax, two3, 0, r"\tfrac{2}{3}", DOWN, FOCUS)
        y_t = g3_tick(ax, 0, two3, r"\tfrac{2}{3}", LEFT, FOCUS)
        ylab = text("Chris's expected payoff", LABEL, COL).rotate(PI / 2) \
            .next_to(ax.y_axis, LEFT, buff=0.62)
        rail, fill = g3_mix(ax, at, ROW)
        mix_cap = text("p: Alex goes to the opera", LABEL, ROW).next_to(rail, DOWN, buff=0.14)
        opera = Line(ax.c2p(0, 0), ax.c2p(1, 1), color=COL, stroke_width=6)
        football = DashedLine(ax.c2p(0, 2), ax.c2p(1, 0), color=COL, stroke_width=6,
                              dash_length=0.16)
        lab_o = text("opera", LABEL, COL).next_to(ax.c2p(1, 1), UL, buff=0.1)
        lab_f = text("football", LABEL, COL).next_to(ax.c2p(0, 2), DR, buff=0.1)
        probe = g3_follow(DashedLine(ax.c2p(0, 0), ax.c2p(0, 2), color=FOCUS, stroke_width=3),
                          lambda: ax.c2p(at(), 1))
        on_o = g3_follow(Dot(radius=0.09, color=FOCUS), lambda: ax.c2p(at(), at()))
        on_f = g3_follow(Dot(radius=0.09, color=FOCUS), lambda: ax.c2p(at(), 2 - 2 * at()))
        level = DashedLine(ax.c2p(two3, two3), ax.c2p(0, two3), color=FOCUS, stroke_width=3)
        meet = Dot(ax.c2p(two3, two3), radius=0.12, color=FOCUS)
        chart = VGroup(plot, ticks, x_t, y_t, ylab, rail, fill, mix_cap, opera, football, lab_o,
                       lab_f, probe, on_o, on_f, level, meet)
        seat = Rectangle(width=5.2, height=5.8, stroke_opacity=0)
        chris = actor("man", "Chris", 1.2, COL)
        go_o = actor("masks-theater", "the opera", 1.1, MUTED)
        go_f = actor("ball-football", "the football", 1.1, MUTED)
        pays = [eq("p", 46, MUTED), eq("2(1-p)", 46, MUTED)]
        options = VGroup(VGroup(go_o, pays[0]).arrange(DOWN, buff=0.15),
                         VGroup(go_f, pays[1]).arrange(DOWN, buff=0.15)) \
            .arrange(RIGHT, buff=1.0, aligned_edge=UP)
        e1 = MathTex("p", "=", "2", "-", "2p", font_size=54)
        e2 = MathTex("p", "+", "2p", "=", "2", "-", "2p", "+", "2p", font_size=54)
        e3 = MathTex("3p", "=", "2", font_size=54)
        e4 = MathTex("p", "=", r"\tfrac{2}{3}", font_size=54, color=FOCUS)
        stack = VGroup(chris, options, e1).arrange(DOWN, buff=0.4)
        VGroup(chart, seat).arrange(RIGHT, buff=0.45)
        stack.move_to(seat)
        for line in (e2, e3, e4):
            line.move_to(e1)

        # ---- 2. the square: q across, p up; Alex's staircase, then Chris's
        sq, grid = axes_panel([0, 1, 1], [0, 1, 1], width=4.4, height=4.4)
        sq_ticks = VGroup(g3_tick(sq, 0, 0, "0"), g3_tick(sq, 1, 0, "1"),
                          g3_tick(sq, 0, 1, "1", LEFT),
                          g3_tick(sq, third, 0, r"\tfrac{1}{3}", DOWN, FOCUS),
                          g3_tick(sq, 0, two3, r"\tfrac{2}{3}", LEFT, FOCUS))
        sq_x = text("q: Chris at the opera", LABEL, COL).next_to(sq.x_axis, DOWN, buff=0.78)
        sq_y = text("p: Alex at the opera", LABEL, ROW).rotate(PI / 2) \
            .next_to(sq.y_axis, LEFT, buff=0.55)
        a_br = g3_path(sq, ((0, 0), (third, 0), (third, 1), (1, 1)), ROW, 8)
        c_left = g3_path(sq, ((0, 0), (0, two3)), COL, 8)
        c_mid = g3_path(sq, ((0, two3), (1, two3)), COL, 8)
        c_right = g3_path(sq, ((1, two3), (1, 1)), COL, 8)
        q0 = text("q = 0", LABEL, COL).next_to(sq.c2p(0, 0.33), RIGHT, buff=0.12)
        q1 = text("q = 1", LABEL, COL).next_to(sq.c2p(1, 0.83), LEFT, buff=0.12)
        spots = [Dot(sq.c2p(*xy), radius=0.14, color=KEEP) for xy in ((0, 0), (1, 1),
                                                                      (third, two3))]
        square = VGroup(grid, sq_ticks, sq_x, sq_y, a_br, c_left, c_mid, c_right, q0, q1, *spots)
        game = g3_bos(headroom=0.95, cell=(1.9, 1.2), size=36, who=0.9)
        board = game.board
        mixed = VGroup(eq(r"q=\tfrac{1}{3}", 34, COL).next_to(board.col_labels[0], UP, buff=0.15),
                       eq(r"1-q=\tfrac{2}{3}", 34, COL).next_to(board.col_labels[1], UP,
                                                                  buff=0.15),
                       eq(r"p=\tfrac{2}{3}", 34, ROW).next_to(board.row_labels[0], LEFT,
                                                               buff=0.15))
        game.add(mixed)
        both2 = VGroup(square, game).arrange(RIGHT, buff=0.9)
        mine = VGroup(*[board.pay[k][0] for k in board.pay])
        theirs = VGroup(*[board.pay[k][1] for k in board.pay])
        pm = text("the mixed one:\nAlex 2/3 opera, Chris 1/3", LABEL, KEEP, line_spacing=0.8)
        pm.next_to(game, DOWN, buff=0.3)
        both2.add(pm)

        # ---- 3. what the mixed equilibrium pays
        alex_a, chris_a = actor("woman", "Alex", 1.2, ROW), actor("man", "Chris", 1.2, COL)
        sc = 0.9
        vals = [(2, 1), (1, 2), (two3, two3)]
        names = ["both opera", "both football", "mixed"]
        gA = g3_cols([v[0] for v in vals], sc, [ROW, ROW, KEEP], ORIGIN, width=0.9, gap=0.5)
        gC = g3_cols([v[1] for v in vals], sc, [COL, COL, KEEP], ORIGIN, width=0.9, gap=0.5)
        shown = [r"2", r"1", r"\tfrac{2}{3}"], [r"1", r"2", r"\tfrac{2}{3}"]

        def chart_of(cols, labs, who):
            lbl = VGroup(*[eq(labs[i], 40, WHITE).next_to(cols[i], UP, buff=0.1) for i in range(3)])
            nm = VGroup(*[text(names[i].replace(" ", "\n"), 24, GREY_A, line_spacing=0.8)
                          .next_to(cols[i], DOWN, buff=0.15) for i in range(3)])
            base = Line(cols[0].get_corner(DL) + LEFT * 0.3, cols[2].get_corner(DR) + RIGHT * 0.3,
                        color=GREY_B)
            return VGroup(base, cols, lbl, nm, who).arrange_in_grid if False else (base, cols, lbl, nm)
        bA, cA, lA, nA = chart_of(gA, shown[0], alex_a)
        bC, cC, lC, nC = chart_of(gC, shown[1], chris_a)
        groupA = VGroup(bA, cA, lA, nA)
        groupC = VGroup(bC, cC, lC, nC)
        colA = VGroup(alex_a, groupA).arrange(DOWN, buff=0.4)
        colC = VGroup(chris_a, groupC).arrange(DOWN, buff=0.4)
        payoffs = VGroup(colA, colC).arrange(RIGHT, buff=1.5)
        two_line = DashedLine(cA[2].get_corner(UL) + LEFT * 0.3, cA[2].get_corner(UR),
                              color=KEEP, stroke_width=3)

        # ---- 4. apart with probability five ninths: an area model
        S = 4.2
        origin = np.array([0.0, 0.0, 0.0])
        wq = [third * S, two3 * S]         # Chris: opera, football
        hp = [two3 * S, third * S]         # Alex: opera, football
        area = VGroup()
        cell_boxes = {}
        for r in range(2):
            for c in range(2):
                bad = (r, c) in ((0, 1), (1, 0))
                box = Rectangle(width=wq[c], height=hp[r], stroke_width=3, stroke_color=GREY_B,
                                fill_color=BROKEN if bad else GREY_D,
                                fill_opacity=0.55 if bad else 0.25)
                cell_boxes[(r, c)] = box
                area.add(box)
        cell_boxes[(0, 0)].move_to(origin, UL)
        cell_boxes[(0, 1)].next_to(cell_boxes[(0, 0)], RIGHT, buff=0)
        cell_boxes[(1, 0)].next_to(cell_boxes[(0, 0)], DOWN, buff=0)
        cell_boxes[(1, 1)].next_to(cell_boxes[(1, 0)], RIGHT, buff=0)
        top_lab = VGroup(text("opera 1/3", LABEL, COL).next_to(cell_boxes[(0, 0)], UP, buff=0.12),
                         text("football 2/3", LABEL, COL).next_to(cell_boxes[(0, 1)], UP, buff=0.12))
        side_lab = VGroup(text("Alex:\nopera 2/3", LABEL, ROW, line_spacing=0.8)
                          .next_to(cell_boxes[(0, 0)], LEFT, buff=0.15),
                          text("football\n1/3", LABEL, ROW, line_spacing=0.8)
                          .next_to(cell_boxes[(1, 0)], LEFT, buff=0.15))
        who_c = text("Chris", LABEL, COL).next_to(top_lab, UP, buff=0.12)
        n49 = eq(r"\tfrac{4}{9}", 52, WHITE).move_to(cell_boxes[(0, 1)])
        n19 = eq(r"\tfrac{1}{9}", 52, WHITE).move_to(cell_boxes[(1, 0)])
        model_g = VGroup(area, top_lab, side_lab, who_c, n49, n19)
        f1 = MathTex(r"\tfrac{2}{3}\cdot\tfrac{2}{3}", "=", r"\tfrac{4}{9}", font_size=48)
        f2 = MathTex(r"\tfrac{1}{3}\cdot\tfrac{1}{3}", "=", r"\tfrac{1}{9}", font_size=48)
        f3 = MathTex(r"\tfrac{4}{9}+\tfrac{1}{9}", "=", r"\tfrac{5}{9}", font_size=52, color=BROKEN)
        f4 = text("more than half\nthe evenings wasted", BODY, BROKEN, line_spacing=0.8)
        book = VGroup(icon("book", 0.7, GREY_A), text("Tadelis 6.1, p. 123", LABEL, GREY_A)) \
            .arrange(RIGHT, buff=0.25)
        sums = VGroup(f1, f2, f3, f4, book).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        pic4 = VGroup(model_g, sums).arrange(RIGHT, buff=1.2)

        first = st.place("full", VGroup(chart, seat, stack, e2, e3, e4, square, both2, payoffs,
                                        two_line, pic4))
        fill.update(); probe.update(); on_o.update(); on_f.update()
        r11, r00 = board.ring(1, 1), board.ring(0, 0)

        b.step(first + [Create(ax), FadeIn(ticks), FadeIn(ylab), FadeIn(rail), FadeIn(fill),
                        FadeIn(mix_cap), Create(chris.pic), FadeIn(chris.cap), Create(go_o.pic),
                        Create(go_f.pic), FadeIn(go_o.cap), FadeIn(go_f.cap), FadeIn(pays[0]),
                        FadeIn(pays[1])], t=1.2)
        b.step([FadeIn(probe), Indicate(mix_cap, color=FOCUS, scale_factor=1.08),
                p.animate.set_value(0.0)], t=1.0, cue="Let Alex go to the opera with probability p")
        b.step([FadeToColor(VGroup(go_o, pays[0]), COL), FadeIn(on_o)], t=0.8,
               cue="If Chris goes to the opera")
        b.step([Create(opera, rate_func=linear), p.animate(rate_func=linear).set_value(1)],
               t=1.6, cue="he gets one when Alex is there")
        b.step([FadeIn(lab_o), p.animate.set_value(0)], t=0.9, cue="His expected payoff is p")
        b.step([FadeToColor(VGroup(go_f, pays[1]), COL), FadeIn(on_f)], t=0.8,
               cue="If Chris goes to the football")
        b.step([Create(football, rate_func=linear), p.animate(rate_func=linear).set_value(1)],
               t=1.6, cue="he gets zero when Alex is at the opera")
        b.step([FadeIn(lab_f), p.animate.set_value(0)], t=0.9,
               cue="His expected payoff is two times one minus p")
        b.step([Write(e1), p.animate.set_value(two3)], t=1.1, cue="Chris is indifferent when p equals")
        b.step([Later(lambda: [TransformMatchingTex(e1, e2)])], t=1.0, cue="Add two p to both sides")
        b.step([Later(lambda: [TransformMatchingTex(e2, e3, transform_mismatches=True)])], t=1.0,
               cue="Three p equals two")
        b.step([Later(lambda: [TransformMatchingTex(e3, e4, transform_mismatches=True)]),
                FadeIn(x_t, shift=DOWN * 0.2), Create(level), FadeIn(y_t, shift=LEFT * 0.2),
                FadeIn(meet, scale=2.5), Flash(meet, color=FOCUS)], t=1.2,
               cue="So p equals two thirds")

        # ---- 2.
        b.step(st.show("title", title("Chris's best response, in the same square"))
               + [FadeOut(chart), FadeOut(stack), FadeOut(e4), Create(sq), FadeIn(sq_ticks),
                  FadeIn(sq_x), FadeIn(sq_y), FadeIn(a_br)], t=1.3,
               cue="Draw Chris's best response in the same square")
        b.step([Create(c_left, rate_func=linear), FadeIn(q0)], t=1.2,
               cue="For p below two thirds")
        b.step([Indicate(c_left, color=FOCUS)], t=0.8, cue="That is the left edge")
        b.step([Create(c_mid, rate_func=linear)], t=1.2, cue="At p equal to two thirds")
        b.step([Indicate(c_mid, color=FOCUS)], t=0.8, cue="That is a horizontal segment")
        b.step([Create(c_right, rate_func=linear), FadeIn(q1)], t=1.1, cue="Above two thirds")
        b.step([Indicate(c_right, color=FOCUS)], t=0.7, cue="the right edge")
        b.step([FadeOut(q0), FadeOut(q1), Create(VGroup(*board.cells.values())),
                FadeIn(VGroup(*game.pairs.values())), FadeIn(game.names),
                Create(game.row.pic), FadeIn(game.row.cap), Create(game.col.pic),
                FadeIn(game.col.cap)], t=1.2, cue="Now look for crossings")
        b.step([FadeIn(s, scale=2) for s in spots], t=0.8, cue="There are three")
        b.step([Flash(spots[0], color=FOCUS), Create(r11)], t=1.0,
               cue="The bottom left corner")
        b.step([Flash(spots[1], color=FOCUS), Create(r00)], t=0.8,
               cue="The top right corner")
        b.step([Indicate(spots[0], color=FOCUS), Indicate(spots[1], color=FOCUS)], t=0.6,
               cue="These are the two pure equilibria")
        b.step([Flash(spots[2], color=FOCUS, flash_radius=0.5), FadeToColor(spots[2], FOCUS)],
               t=0.7, cue="And one more")
        b.step([FadeIn(mixed[2], shift=RIGHT * 0.2), FadeToColor(game.row, ROW),
                FadeToColor(spots[2], KEEP)], t=1.0, cue="Alex goes to the opera with probability")
        b.step([FadeIn(mixed[0]), FadeIn(mixed[1]), FadeToColor(game.col, COL), FadeIn(pm)], t=1.0,
               cue="and Chris with probability one third")
        b.step([Circumscribe(spots[2], color=FOCUS), Indicate(pm, color=FOCUS)], t=0.8,
               cue="A mixed equilibrium")
        b.step([FadeToColor(theirs, COL), Indicate(mixed[2], color=FOCUS),
                *[Indicate(m, color=COL, scale_factor=1.3) for m in theirs]], t=1.2,
               cue="came from Chris's indifference")
        b.step([*[Indicate(m, color=ROW, scale_factor=1.3) for m in mine],
                Indicate(mixed[0], color=FOCUS)], t=1.2, cue="came from Alex's payoffs")

        # ---- 3.
        b.step(st.show("title", title("How good is the mixed equilibrium?"))
               + [FadeOut(square), FadeOut(game), FadeOut(pm), FadeOut(r11), FadeOut(r00), FadeIn(alex_a), FadeIn(chris_a),
                  FadeIn(bA), FadeIn(bC), FadeIn(nA), FadeIn(nC)], t=1.2,
               cue="How good is this third equilibrium")
        b.step([FadeIn(cA[2]), FadeIn(lA[2]), FadeIn(cC[2]), FadeIn(lC[2])], t=1.0,
               cue="Each player expects two thirds")
        b.step([Create(two_line), FadeIn(cA[0]), FadeIn(lA[0]), FadeIn(cA[1]), FadeIn(lA[1]),
                FadeIn(cC[0]), FadeIn(lC[0]), FadeIn(cC[1]), FadeIn(lC[1])], t=1.4,
               cue="That is less than either player")
        b.step([Indicate(cA[0], color=FOCUS), Indicate(cA[1], color=FOCUS),
                Indicate(cC[0], color=FOCUS), Indicate(cC[1], color=FOCUS)], t=1.0,
               cue="in either pure equilibrium")

        # ---- 4.
        b.step(st.show("title", title("Apart with probability five ninths", BROKEN))
               + [FadeOut(payoffs), FadeOut(two_line), FadeIn(area), FadeIn(top_lab),
                  FadeIn(side_lab), FadeIn(who_c)], t=1.3, cue="They end up apart")
        b.step([Indicate(cell_boxes[(0, 1)], color=FOCUS)], t=0.8,
               cue="Opera for Alex and football for Chris")
        b.step([FadeIn(f1, shift=LEFT * 0.2), FadeIn(n49)], t=1.0, cue="two thirds times two thirds")
        b.step([Indicate(cell_boxes[(1, 0)], color=FOCUS)], t=0.8,
               cue="Football for Alex and opera for Chris")
        b.step([FadeIn(f2, shift=LEFT * 0.2), FadeIn(n19)], t=1.0, cue="one third times one third")
        b.step([FadeIn(f3, shift=LEFT * 0.2), Indicate(n49, color=FOCUS), Indicate(n19, color=FOCUS)],
               t=1.1, cue="Together five ninths")
        b.step([Indicate(f3, color=FOCUS)], t=0.8, cue="So randomising here is not a clever plan")
        b.step([Circumscribe(cell_boxes[(0, 0)], color=FOCUS), Circumscribe(cell_boxes[(1, 1)], color=FOCUS)],
               t=1.0, cue="It is what happens when")
        b.step([Indicate(cell_boxes[(0, 1)], color=FOCUS), Indicate(cell_boxes[(1, 0)], color=FOCUS)],
               t=1.0, cue="The mixed equilibrium is stable")
        b.step([FadeIn(f4, shift=UP * 0.2)], t=1.0, cue="it wastes more than half the evenings")
        b.step([FadeIn(book, shift=UP * 0.2)], t=0.9, cue="Tadelis exercise six point one")
        b.step([Circumscribe(book, color=FOCUS)], t=1.0, cue="asks for exactly this analysis")
        b.run()


def g3_work_board(**kw):
    """The monitoring game: the employee picks the row, the manager the column."""
    return g3_board(["work", "shirk"], ["monitor", "no check"],
                    [[(8, 9), (8, 10)], [(0, -1), (10, -10)]], ("woman", "the employee"),
                    ("man", "the manager"), **kw)


def g3_bos_square(size=4.4):
    """The Battle of the Sexes square: q (Chris) across, p (Alex) up, both staircases.

    Returns (axes, group, parts) with parts: a_br, c_br and the three crossings.
    """
    third, two3 = 1 / 3, 2 / 3
    sq, grid = axes_panel([0, 1, 1], [0, 1, 1], width=size, height=size)
    ticks = VGroup(g3_tick(sq, 0, 0, "0"), g3_tick(sq, 1, 0, "1"), g3_tick(sq, 0, 1, "1", LEFT),
                   g3_tick(sq, third, 0, r"\tfrac{1}{3}", DOWN, FOCUS),
                   g3_tick(sq, 0, two3, r"\tfrac{2}{3}", LEFT, FOCUS))
    sq_x = text("q: Chris at the opera", LABEL, COL).next_to(sq.x_axis, DOWN, buff=0.78)
    sq_y = text("p: Alex at the opera", LABEL, ROW).rotate(PI / 2).next_to(sq.y_axis, LEFT, buff=0.55)
    a_br = g3_path(sq, ((0, 0), (third, 0), (third, 1), (1, 1)), ROW, 8)
    c_br = g3_path(sq, ((0, 0), (0, two3), (1, two3), (1, 1)), COL, 8)
    spots = [Dot(sq.c2p(*xy), radius=0.14, color=KEEP) for xy in ((0, 0), (1, 1), (third, two3))]
    return sq, VGroup(grid, ticks, sq_x, sq_y, a_br, c_br, *spots), (a_br, c_br, spots)


class BeatExistence(Scene):
    """Three readings of a mix, Nash's theorem, Cournot as the counter-case, and why mixing
    closes the gaps in best responses. Four pictures, 77 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatExistence")
        # ---- 1. three readings of a mix
        def reading(name, head, line):
            pic = actor(name, head, 2.2, MUTED)
            bar = g3_rail(2.8, 1 / 3, ROW)
            note_ = text(line, LABEL, GREY_A, line_spacing=0.8)
            col = VGroup(pic, bar, note_).arrange(DOWN, buff=0.35)
            col.pic, col.bar, col.note = pic, bar, note_
            return col
        r_b = reading("bulb", "Beliefs", "what player i believes\nthe others will do")
        r_f = reading("repeat", "Frequencies", "how often each action is\nchosen in the long run")
        r_p = reading("users", "Populations", "the share of a large population\nusing each action")
        readings = VGroup(r_b, r_f, r_p).arrange(RIGHT, buff=0.8)
        coin = icon("dice", 0.9, GREY_A).next_to(r_b.pic, RIGHT, buff=0.1).shift(UP * 0.5)
        coin_x = Cross(coin, stroke_color=BROKEN, stroke_width=8)
        first = st.place("full", VGroup(readings, coin, coin_x))

        b.step(st.show("title", title("What does it mean to mix?")) + first
               + [Create(r.pic.pic) for r in readings] + [FadeIn(r.pic.cap) for r in readings]
               + [FadeIn(r.bar) for r in readings] + [FadeIn(r.note) for r in readings], t=1.5)
        b.step([FadeToColor(r_b.pic, FOCUS)], t=0.7, cue="Beliefs")
        b.step([Indicate(r_b.note, color=FOCUS)], t=1.0, cue="Sigma minus i describes")
        b.step([FadeIn(coin), Create(coin_x)], t=1.0, cue="not a coin anyone flips")
        b.step([FadeToColor(r_b.pic, MUTED), FadeToColor(r_f.pic, FOCUS), FadeOut(coin),
                FadeOut(coin_x)], t=0.8, cue="Frequencies")
        b.step([Indicate(r_f.note, color=FOCUS), Indicate(r_f.bar, color=FOCUS)], t=1.0,
               cue="In repeated interactions")
        b.step([FadeToColor(r_f.pic, MUTED), FadeToColor(r_p.pic, FOCUS)], t=0.8,
               cue="Populations")
        b.step([Indicate(r_p.note, color=FOCUS), Indicate(r_p.bar, color=FOCUS)], t=1.0,
               cue="The mix is the share of a large population")

        b.step(st.show("title", title("A question we have been avoiding", FOCUS))
               + [FadeToColor(r_p.pic, MUTED), Circumscribe(readings, color=FOCUS)], t=1.2,
               cue="Mixing also settles a question")

        # ---- 2. Nash's theorem
        nash = photo("john-nash", 4.4)
        drift(nash, 1.1, 14)
        year = text("1950", NUMBER, FOCUS)
        claim = text("every finite normal form game\nhas a Nash equilibrium\nin mixed strategies", BODY,
                     WHITE, line_spacing=0.85)
        pure_cap = text("a pure profile is a mix with all\nits weight on one action", LABEL, GREY_A,
                        line_spacing=0.8)
        pure_bar = g3_rail(3.4, 1.0, KEEP)
        pure = VGroup(pure_bar, pure_cap).arrange(DOWN, buff=0.2)
        right = VGroup(year, claim, pure).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        second = st.place("full", Group(nash, right).arrange(RIGHT, buff=1.0))

        b.step(st.show("title", title("Does every game have an equilibrium?", FOCUS))
               + second + [FadeIn(nash)], t=1.2,
               cue="Does every game have an equilibrium")
        b.step([FadeIn(year, scale=1.3)], t=0.8, cue="Nash proved in nineteen fifty")
        b.step([FadeIn(claim, shift=UP * 0.2)], t=1.2, cue="every finite normal form game")
        b.step([FadeIn(pure, shift=UP * 0.2), Indicate(pure_bar, color=FOCUS)], t=1.2,
               cue="Since a pure profile is just a degenerate mixed profile")
        b.step([Indicate(claim, color=KEEP)], t=0.8, cue="But it always exists")

        # ---- 3. Cournot: infinitely many strategies, still a pure equilibrium
        clip = model("cournot-response", 8.0, loop=False)
        cour = photo("cournot", 3.2)
        says = text("infinitely many strategies,\nstill a pure equilibrium", BODY, KEEP,
                    line_spacing=0.85)
        side = Group(cour, says).arrange(DOWN, buff=0.35)
        third_pic = st.place("full", Group(clip, side).arrange(RIGHT, buff=0.8))

        b.step(st.show("title", title("The theorem is sufficient, not necessary", FOCUS))
               + third_pic + [FadeIn(clip)], t=1.2,
               cue="The theorem is sufficient")
        b.step([FadeIn(cour), FadeIn(says), Run(clip, 0, 1.0)], t=2.5,
               cue="Cournot has infinitely many strategies")

        # ---- 4. why mixing helps
        sq, grp, (a_br, c_br, spots) = g3_bos_square(4.4)
        game = g3_work_board(cell=(2.0, 1.2), size=36, who=0.9)
        board = game.board
        no_pure = icon("circle-x", 0.8, BROKEN)
        no_cap = text("no pure crossing", LABEL, BROKEN)
        bank = icon("building-bank", 0.8, GREY_A)
        badge4 = VGroup(bank, no_pure, no_cap).arrange(RIGHT, buff=0.25)
        right4 = VGroup(game, badge4).arrange(DOWN, buff=0.3)
        dice = icon("dice", 1.0, KEEP)
        both4 = VGroup(grp, right4).arrange(RIGHT, buff=1.0)
        dice.next_to(grp, LEFT, buff=0.15).align_to(grp, UP)
        fourth = st.place("full", VGroup(both4, dice))
        mid = spots[2]

        b.step(st.show("title", title("Why does mixing help?"))
               + fourth
               + [Create(sq), FadeIn(grp[1]), FadeIn(grp[2]), FadeIn(grp[3])], t=1.3,
               cue="Why does mixing help")
        b.step([Create(a_br), Create(c_br)], t=1.4,
               cue="With probabilities a best response has no gaps")
        b.step([Indicate(a_br, color=FOCUS), Indicate(c_br, color=FOCUS)], t=1.0,
               cue="At the point of indifference")
        b.step([ShowPassingFlash(a_br.copy().set_color(FOCUS), time_width=0.5)], t=1.0,
               cue="the staircase climbs straight up")
        b.step([FadeIn(s, scale=2) for s in spots], t=1.2, cue="so two staircases in a square")
        b.step([Flash(mid, color=FOCUS, flash_radius=0.5)], t=0.8, cue="cannot slip past each other")
        b.step([Create(VGroup(*board.cells.values())), FadeIn(VGroup(*game.pairs.values())),
                FadeIn(game.names), Create(game.row.pic), FadeIn(game.row.cap),
                Create(game.col.pic), FadeIn(game.col.cap), FadeIn(bank)], t=1.3,
               cue="Pure strategies alone can miss")
        b.step([FadeIn(no_pure, scale=1.4), FadeIn(no_cap)], t=1.0, cue="as the bank is about to show")
        b.step([FadeIn(dice, scale=1.4)], t=1.0, cue="A rational player can be unpredictable")
        b.step([FadeToColor(VGroup(*spots), FOCUS), Flash(mid, color=FOCUS, flash_radius=0.6)],
               t=1.2, cue="some crossing of best responses always exists")
        b.run()


def g3_params(size=44, colour=GREY_A):
    """The four parameters of the monitoring game as equations: w=10, g=2, v=20, h=1."""
    rows = {k: eq(t, size, colour) for k, t in (("w", "w=10"), ("g", "g=2"), ("v", "v=20"),
                                                ("h", "h=1"))}
    group = VGroup(*rows.values()).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    group.rows = rows
    return group


class BeatWorkShirk(Scene):
    """The monitoring game: its three actors and numbers, the story behind them, the board
    filled in, and the best-response circle with no equilibrium. Four pictures, 136 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWorkShirk")

        # ---- 1. who acts, and the four numbers
        emp = actor("woman", "the employee", 2.2, MUTED)
        soft = actor("device-laptop", "monitoring", 2.2, MUTED)
        mgr = actor("man", "the manager", 2.2, MUTED)
        top = VGroup(emp, soft, mgr).arrange(RIGHT, buff=2.4)
        works = VGroup(icon("briefcase", 0.8, GREY_B), text("work", LABEL, GREY_B)).arrange(DOWN, buff=0.1)
        shirks = VGroup(icon("bed", 0.8, GREY_B), text("shirk", LABEL, GREY_B)).arrange(DOWN, buff=0.1)
        sees = VGroup(icon("eye", 0.8, GREY_B), text("monitor", LABEL, GREY_B)).arrange(DOWN, buff=0.1)
        blind = VGroup(icon("eye-off", 0.8, GREY_B), text("no check", LABEL, GREY_B)).arrange(DOWN, buff=0.1)
        picks_e = VGroup(works, shirks).arrange(RIGHT, buff=0.7).next_to(emp, DOWN, buff=0.35)
        picks_m = VGroup(sees, blind).arrange(RIGHT, buff=0.7).next_to(mgr, DOWN, buff=0.35)
        chips = []
        for tex, cap in (("w=10", "the wage"), ("g=2", "effort cost"), ("v=20", "value of output"),
                         ("h=1", "cost of monitoring")):
            chips.append(VGroup(eq(tex, 48, GREY_A), text(cap, LABEL, GREY_B)).arrange(DOWN, buff=0.12))
        params = VGroup(*chips).arrange(RIGHT, buff=0.9)
        loses = VGroup(icon("cash", 0.8, BROKEN), text("caught:\nloses the wage", 22, BROKEN, line_spacing=0.8)) \
            .arrange(DOWN, buff=0.08)
        pic1 = VGroup(top, picks_e, picks_m, params, loses)
        VGroup(VGroup(top, picks_e, picks_m), params).arrange(DOWN, buff=0.7)
        first = st.place("full", pic1)
        watch = flow(soft, emp, colour=BROKEN)
        m_to_s = flow(mgr, soft, colour=COL)
        loses.move_to(watch.get_center() + UP * 0.95)

        b.step(first + [Create(emp.pic), Create(soft.pic), Create(mgr.pic), FadeIn(emp.cap),
                        FadeIn(soft.cap), FadeIn(mgr.cap)], t=1.3)
        b.step([FadeToColor(emp, ROW), FadeIn(picks_e, shift=UP * 0.2)], t=1.0,
               cue="A remote employee chooses to work or to shirk")
        b.step([FadeToColor(mgr, COL), FadeToColor(soft, WHITE), GrowArrow(m_to_s.arrow),
                FadeIn(picks_m, shift=UP * 0.2)], t=1.1,
               cue="the manager chooses to monitor or not")
        b.step([GrowArrow(watch.arrow), FadeIn(loses, shift=UP * 0.2)], t=1.1,
               cue="A shirker who is caught loses the wage")
        b.step([FadeIn(chips[0], shift=UP * 0.2)], t=0.8, cue="The wage w is ten")
        b.step([FadeIn(chips[1], shift=UP * 0.2)], t=0.8, cue="The employee's cost of effort")
        b.step([FadeIn(chips[2], shift=UP * 0.2)], t=0.8, cue="The value of the employee's output")
        b.step([FadeIn(chips[3], shift=UP * 0.2)], t=0.8, cue="the cost of monitoring")

        # ---- 2. the story: bars
        story = bars([20, 10, 2, 1], ["value v", "wage w", "effort g", "check h"],
                     [KEEP, GREY_A, ROW, COL], height=3.0, width=1.0, gap=0.7, size=NUMBER // 2)
        m_s = actor("man", "the manager", 1.6, COL)
        e_s = actor("woman", "the employee", 1.6, ROW)
        second = st.place("full", Group(m_s, story, e_s).arrange(RIGHT, buff=0.9))

        b.step(st.show("title", title("The story behind the numbers")) + second
               + [FadeOut(watch), FadeOut(m_to_s), FadeOut(loses)]
               + [Create(m_s.pic), FadeIn(m_s.cap), Create(e_s.pic), FadeIn(e_s.cap),
                  FadeIn(story.base), *[FadeIn(l) for l in story.label]], t=1.3,
               cue="The story behind these numbers is simple")
        b.step([GrowFromEdge(story.bar[0], DOWN), FadeIn(story.value[0])], t=0.9,
               cue="The firm values the employee's work at twenty")
        b.step([GrowFromEdge(story.bar[1], DOWN), FadeIn(story.value[1])], t=0.9,
               cue="and pays ten for it")
        b.step([GrowFromEdge(story.bar[2], DOWN), FadeIn(story.value[2]), Indicate(e_s, color=FOCUS)],
               t=0.9, cue="Effort costs the employee two")
        b.step([GrowFromEdge(story.bar[3], DOWN), FadeIn(story.value[3]), Indicate(m_s, color=FOCUS)],
               t=0.9, cue="Checking costs the manager one")
        b.step([Indicate(story.bar[3], color=FOCUS)], t=0.9,
               cue="whether or not anything is found")

        # ---- 3. the board, filled in, with its numbers beside it
        game = g3_work_board(cell=(3.0, 1.6), size=44, who=1.1)
        board = game.board
        ps = g3_params(40)
        book = VGroup(icon("book", 0.8, GREY_A), text("Tadelis 6.4\npp. 123-124:\ndraw both\nbest responses",
                                                        LABEL, GREY_A, line_spacing=0.8)).arrange(RIGHT, buff=0.3)
        both = VGroup(game, VGroup(ps, book).arrange(DOWN, buff=0.8, aligned_edge=LEFT)).arrange(RIGHT, buff=0.9)
        pairs = game.pairs
        third_pic = st.place("full", both)
        ps.rows["w"].set_color(GREY_B)
        arrows = {}

        def hop(a, z, colour):
            """Arrow edge to edge between two payoff pairs, so it never covers a number."""
            p0, p1 = pairs[a], pairs[z]
            if a[0] == z[0]:
                ends = (p0.get_right(), p1.get_left()) if a[1] < z[1] else (p0.get_left(), p1.get_right())
            else:
                ends = (p0.get_bottom(), p1.get_top()) if a[0] < z[0] else (p0.get_top(), p1.get_bottom())
            return Arrow(*ends, buff=0.1, color=colour, stroke_width=6,
                         max_tip_length_to_length_ratio=0.35)
        a1, a2, a3, a4 = (hop((0, 0), (0, 1), COL), hop((0, 1), (1, 1), ROW),
                          hop((1, 1), (1, 0), COL), hop((1, 0), (0, 0), ROW))
        grid_all = VGroup(*board.cells.values())

        b.step(st.show("title", title("Fill in the matrix")) + third_pic
               + [Create(grid_all), FadeIn(game.names), Create(game.row.pic), FadeIn(game.row.cap),
                  Create(game.col.pic), FadeIn(game.col.cap), FadeIn(ps)], t=1.0,
               cue="Fill in the matrix")
        b.step([FadeToColor(game.row, ROW), Indicate(VGroup(*board.row_labels), color=FOCUS)], t=0.9,
               cue="The employee picks the row")
        b.step([FadeToColor(game.col, COL), Indicate(VGroup(*board.col_labels), color=FOCUS)], t=0.9,
               cue="the manager the column")
        b.step([Indicate(VGroup(board.cells[(0, 0)], board.cells[(0, 1)]), color=FOCUS)], t=0.8,
               cue="If the employee works")
        b.step([Indicate(ps.rows["w"], color=FOCUS), Indicate(ps.rows["g"], color=FOCUS)], t=0.9,
               cue="she earns the wage minus effort")
        b.step([Indicate(ps.rows["v"], color=FOCUS), Indicate(ps.rows["w"], color=FOCUS),
                Indicate(ps.rows["h"], color=FOCUS)], t=1.0, cue="The manager gets twenty minus ten")
        b.step([FadeIn(pairs[(0, 0)], scale=1.2)], t=0.8, cue="Nine with monitoring")
        b.step([FadeIn(pairs[(0, 1)], scale=1.2)], t=0.8, cue="ten without")
        b.step([Indicate(board.cells[(1, 0)], color=FOCUS), FadeIn(pairs[(1, 0)], scale=1.2)], t=1.2,
               cue="If the employee shirks and is caught")
        b.step([Indicate(board.cells[(1, 1)], color=FOCUS), FadeIn(pairs[(1, 1)], scale=1.2)], t=1.2,
               cue="If she shirks and is not caught")

        b.step([Indicate(ps.rows["w"], color=FOCUS), Indicate(pairs[(1, 1)][0], color=ROW, scale_factor=1.4)],
               t=1.0, cue="she keeps the wage")
        b.step([Indicate(pairs[(1, 1)][1], color=COL, scale_factor=1.4)], t=1.0,
               cue="and the firm loses ten")

        # ---- 4. the circle of best responses
        b.step(st.show("title", title("A pure Nash equilibrium?", FOCUS))
               + [Circumscribe(game.row, color=FOCUS), Circumscribe(game.col, color=FOCUS)], t=1.0, cue="Is there a Nash equilibrium in pure strategies")
        b.step([Indicate(grid_all, color=FOCUS), FadeToColor(ps, GREY_A)], t=1.2,
               cue="Follow the best responses around the matrix")
        b.step([ Create(board.mark(0, 1, 1)), GrowArrow(a1)], t=1.0,
               cue="If the employee works the manager prefers not to monitor")
        b.step([Create(board.mark(1, 1, 0)), GrowArrow(a2)], t=1.0,
               cue="If the manager does not monitor the employee prefers to shirk")
        b.step([Create(board.mark(1, 0, 1)), GrowArrow(a3)], t=1.0,
               cue="If the employee shirks the manager prefers to monitor")
        b.step([Create(board.mark(0, 0, 0)), GrowArrow(a4)], t=1.0,
               cue="if the manager monitors the employee prefers to work")
        b.step([Indicate(VGroup(pairs[(0, 1)][0], pairs[(1, 1)][0]), color=FOCUS, scale_factor=1.4)],
               t=1.2, cue="Check one arrow")
        b.step([Indicate(pairs[(0, 1)][0], color=ROW, scale_factor=1.5)], t=1.0,
               cue="working pays eight")
        b.step([Indicate(pairs[(1, 1)][0], color=ROW, scale_factor=1.5)], t=1.0,
               cue="shirking pays ten")
        b.step([Indicate(VGroup(a1, a2, a3, a4), color=FOCUS)], t=1.2,
               cue="Each of the four arrows")
        b.step([*[ShowPassingFlash(a.copy().set_color(FOCUS), time_width=0.8) for a in (a1, a2, a3, a4)]],
               t=1.5, cue="The arrows chase each other in a circle")
        b.step(st.show("title", title("No cell is a mutual best response", BROKEN))
               + [Indicate(grid_all, color=BROKEN)], t=1.0, cue="No cell is a mutual best response")
        b.step(st.show("title", title("The only equilibrium is mixed", KEEP)), t=0.9,
               cue="So the only equilibrium is mixed")
        b.step([Indicate(VGroup(a1, a2, a3, a4), color=FOCUS)], t=1.0, cue="Notice what the circle means")
        b.step([Indicate(game.col, color=COL), Indicate(VGroup(pairs[(1, 0)], pairs[(1, 1)]), color=ROW)],
               t=1.3, cue="A predictable manager invites shirking")
        b.step([Indicate(game.row, color=ROW), Indicate(VGroup(pairs[(0, 1)], pairs[(1, 1)]), color=COL)],
               t=1.3, cue="and a predictable worker invites")
        b.step(st.show("title", title("The book: another calibration")),
               t=1.0, cue="The book has the same game")
        b.step([FadeIn(book, shift=UP * 0.2)], t=1.0, cue="Tadelis exercise six point four")
        b.step([Indicate(game.names, color=FOCUS)], t=1.0, cue="calls it monitoring")
        b.step([Circumscribe(book, color=FOCUS)], t=1.0, cue="asks you to draw both best responses")
        b.run()


class BeatMonitorSolve(Scene):
    """Both indifference conditions of the monitoring game, solved beside its board; each
    line that lands is answered on the board. Three pictures, 134 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMonitorSolve")

        game = g3_work_board(cell=(2.3, 1.4), size=38, who=1.0, headroom=0.75)
        board = game.board
        pairs = game.pairs
        seat = Rectangle(width=5.0, height=5.6, stroke_opacity=0)
        lm = eq("m", 40, COL).next_to(board.col_labels[0], UP, buff=0.12)
        l1m = eq("1-m", 40, COL).next_to(board.col_labels[1], UP, buff=0.12)
        ls = eq("s", 40, ROW).next_to(board.cells[(1, 1)], RIGHT, buff=0.2)
        l1s = eq("1-s", 40, ROW).next_to(board.cells[(0, 1)], RIGHT, buff=0.2)
        left = VGroup(game, lm, l1m, ls, l1s)
        VGroup(left, seat).arrange(RIGHT, buff=0.5)
        row_pay = [VGroup(*[board.pay[(r, c)][0] for c in (0, 1)]) for r in (0, 1)]
        col_pay = [VGroup(*[board.pay[(r, c)][1] for r in (0, 1)]) for c in (0, 1)]

        hdr_e = text("the employee is indifferent", 28, ROW)
        hdr_m = text("the manager is indifferent", 28, COL)
        er1 = MathTex(r"\text{work: } w-g", font_size=38, color=ROW)
        er2 = MathTex(r"\text{shirk: } (1-m)\,w", font_size=38, color=ROW)
        er3 = MathTex(r"w-g=(1-m)\,w", font_size=38)
        er3b = MathTex(r"1-\tfrac{g}{w}=1-m", font_size=38)
        er4 = MathTex(r"m^*=\tfrac{g}{w}=\tfrac{2}{10}=0.2", font_size=40, color=KEEP)
        mr1 = MathTex(r"\text{M: } (1-s)(v-w)-h", font_size=36, color=COL)
        mr2 = MathTex(r"\text{N: } (1-s)(v-w)-s\,w", font_size=36, color=COL)
        mr3 = MathTex(r"h=s\,w", font_size=38)
        mr4 = MathTex(r"s^*=\tfrac{h}{w}=\tfrac{1}{10}=0.1", font_size=40, color=KEEP)
        chk1 = MathTex(r"0.8\cdot 10=8=w-g", font_size=38, color=ROW)
        chk2 = MathTex(r"\text{manager: } 8 \text{ either way}", font_size=38, color=COL)
        ass = VGroup(MathTex(r"g<w", font_size=46), MathTex(r"h<w", font_size=46)).arrange(RIGHT, buff=0.9)
        okm = icon("circle-check", 0.6, KEEP)
        rail_m, rail_s = g3_rail(3.2, 0.2, COL), g3_rail(3.2, 0.1, ROW)
        lab_m, lab_s = eq("m^*", 34, COL), eq("s^*", 34, ROW)
        rails = VGroup(VGroup(lab_m, rail_m).arrange(RIGHT, buff=0.3),
                       VGroup(lab_s, rail_s).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.3)
        never = VGroup(icon("users", 0.9, BROKEN), text("a manager known never\nto monitor: always shirk", 26,
                                                        BROKEN, line_spacing=0.8)).arrange(RIGHT, buff=0.3)
        first = st.place("full", VGroup(left, seat))
        lm2 = eq("m=0.2", 36, COL).move_to(lm)
        l1m2 = eq("0.8", 36, COL).move_to(l1m)
        ls2 = eq("s=0.1", 36, ROW).move_to(ls, LEFT)
        l1s2 = eq("0.9", 36, ROW).move_to(l1s, LEFT)
        c_to_r = flow(game.col, game.row, colour=COL, arc=0.5)
        r_to_c = flow(game.row, game.col, colour=ROW, arc=0.5)
        ys = [0.3, 1.2, 2.0, 2.9, 4.0, 4.9]

        def slot(mob, k, x=0.0):
            return mob.move_to(seat.get_corner(UL) + RIGHT * x + DOWN * ys[k], LEFT)
        for m_ in (hdr_e, hdr_m):
            slot(m_, 0)
        for m_ in (er1, mr1, chk1):
            slot(m_, 1)
        for m_ in (er2, mr2, chk2):
            slot(m_, 2)
        for m_ in (er3, er3b, mr3):
            slot(m_, 3)
        slot(er4, 4), slot(mr4, 5)
        slot(ass, 1), slot(rails, 2.6 if False else 2), slot(never, 3)
        grid = VGroup(*board.cells.values())

        b.step(first + [Create(grid), FadeIn(VGroup(*pairs.values())), FadeIn(game.names),
                        Create(game.row.pic), FadeIn(game.row.cap), Create(game.col.pic),
                        FadeIn(game.col.cap)] + st.show("title", title("Solve by indifference", FOCUS)),
               t=1.3)
        b.step([GrowArrow(c_to_r.arrow), GrowArrow(r_to_c.arrow)], t=1.4,
               cue="Each player's probability is chosen to make the other indifferent")
        b.step([FadeIn(hdr_e, shift=LEFT * 0.2), Indicate(game.row, color=ROW)], t=0.9,
               cue="Start with the employee")
        b.step([FadeIn(lm), FadeIn(l1m)], t=0.9, cue="Let m be the probability")
        b.step([FadeIn(er1, shift=LEFT * 0.2), Indicate(row_pay[0], color=ROW, scale_factor=1.3)], t=1.2,
               cue="Working pays w minus g for sure")
        b.step([Indicate(pairs[(1, 0)][0], color=ROW, scale_factor=1.5)], t=1.0,
               cue="Shirking pays zero when monitored")
        b.step([Indicate(pairs[(1, 1)][0], color=ROW, scale_factor=1.5)], t=0.8, cue="and w when not")
        b.step([FadeIn(er2, shift=LEFT * 0.2)], t=1.0, cue="So it pays one minus m")
        b.step([FadeIn(er3, shift=LEFT * 0.2), Indicate(row_pay[0], color=FOCUS)], t=1.1,
               cue="The employee is indifferent when")
        b.step([Indicate(er2, color=FOCUS)], t=0.9, cue="equals one minus m")
        b.step([Transform(er3, er3b)], t=1.0, cue="Divide by w")
        b.step([FadeIn(er4, shift=LEFT * 0.2)], t=1.0, cue="m star equals g over w")
        b.step([Transform(lm, lm2), Transform(l1m, l1m2)], t=1.0, cue="two over ten")

        # ---- the manager
        b.step([FadeOut(VGroup(er1, er2, er3)), FadeOut(hdr_e), FadeIn(hdr_m, shift=LEFT * 0.2),
                Indicate(game.col, color=COL)], t=1.0, cue="Now the manager")
        b.step([FadeIn(ls), FadeIn(l1s)], t=0.9, cue="Let s be the probability")
        b.step([FadeIn(mr1, shift=LEFT * 0.2), Indicate(col_pay[0], color=COL, scale_factor=1.3)], t=1.3,
               cue="Monitoring pays one minus s")
        b.step([Indicate(pairs[(0, 0)][1], color=COL, scale_factor=1.4),
                Indicate(pairs[(1, 0)][1], color=COL, scale_factor=1.4)], t=1.0,
               cue="The cost h is paid whatever the employee does")
        b.step([FadeIn(mr2, shift=LEFT * 0.2), Indicate(col_pay[1], color=COL, scale_factor=1.3)], t=1.3,
               cue="Not monitoring pays one minus s")
        b.step([Indicate(pairs[(1, 1)][1], color=BROKEN, scale_factor=1.5)], t=1.0,
               cue="The loss w happens only if she shirks")
        b.step([Circumscribe(mr1, color=FOCUS), Circumscribe(mr2, color=FOCUS)], t=1.0,
               cue="The first terms cancel")
        b.step([FadeOut(mr1), FadeOut(mr2), FadeIn(mr3, shift=LEFT * 0.2)], t=1.0,
               cue="What remains is h equals s times w")
        b.step([FadeIn(mr4, shift=LEFT * 0.2)], t=1.0, cue="So s star equals h over w")
        b.step([Transform(ls, ls2), Transform(l1s, l1s2)], t=1.0, cue="one over ten")

        # ---- the check
        b.step([FadeOut(mr3), FadeOut(hdr_m), Indicate(ls, color=FOCUS)], t=0.8, cue="Check it")
        b.step([Indicate(lm, color=FOCUS), Indicate(l1m, color=FOCUS)], t=1.0,
               cue="With monitoring at zero point two")
        b.step([FadeIn(chk1, shift=LEFT * 0.2), Indicate(row_pay[1], color=ROW, scale_factor=1.3)], t=1.2,
               cue="shirking pays zero point eight times ten")
        b.step([Indicate(row_pay[0], color=KEEP, scale_factor=1.3)], t=0.9, cue="exactly what working pays")
        b.step([FadeIn(chk2, shift=LEFT * 0.2), Indicate(col_pay[0], color=COL, scale_factor=1.3),
                Indicate(col_pay[1], color=COL, scale_factor=1.3)], t=1.2,
               cue="With shirking at zero point one")
        b.step([Indicate(board.col_labels[0], color=COL), Indicate(board.col_labels[1], color=COL)], t=0.9,
               cue="whether he monitors or not")

        # ---- reading the formulas
        b.step([Indicate(er4, color=FOCUS), Indicate(mr4, color=FOCUS)], t=1.2,
               cue="Now read the two formulas again")
        b.step([Indicate(game.row, color=ROW), Indicate(row_pay[0], color=ROW), Indicate(row_pay[1], color=ROW),
                Indicate(er4, color=FOCUS)], t=1.4, cue="contains the employee's cost of effort")
        b.step([Indicate(game.col, color=COL), Indicate(col_pay[0], color=COL), Indicate(col_pay[1], color=COL),
                Indicate(mr4, color=FOCUS)], t=1.4, cue="contains the manager's cost of monitoring")
        b.step([Indicate(c_to_r.arrow, color=FOCUS), Indicate(r_to_c.arrow, color=FOCUS)], t=1.2,
               cue="Each probability is pinned down")

        # ---- assumptions
        b.step([FadeOut(chk1), FadeOut(chk2), FadeIn(rails, shift=LEFT * 0.2)], t=1.2,
               cue="One more check")
        b.step([Indicate(rails, color=FOCUS)], t=1.0, cue="between zero and one")
        b.step([FadeIn(ass[0], shift=LEFT * 0.2)], t=1.0, cue="That needs g below w")
        b.step([Indicate(row_pay[0], color=FOCUS, scale_factor=1.3)], t=0.9,
               cue="so that the wage covers the cost of effort")
        b.step([FadeIn(ass[1], shift=LEFT * 0.2)], t=1.0, cue="and h below w")
        b.step([Indicate(pairs[(1, 0)][1], color=FOCUS, scale_factor=1.4),
                Indicate(pairs[(0, 0)][1], color=FOCUS, scale_factor=1.4)], t=1.0,
               cue="so that catching a shirker is worth the cost of looking")
        b.step([FadeOut(ass), FadeOut(rails), Indicate(game.col, color=COL)], t=1.2,
               cue="Why would a manager ever monitor")
        b.step([Indicate(col_pay[0], color=BROKEN, scale_factor=1.3)], t=0.9, cue="if monitoring costs money")
        b.step([FadeIn(never, shift=LEFT * 0.2)], t=1.2,
               cue="Because a manager known never to monitor")
        b.step([Indicate(row_pay[1], color=BROKEN, scale_factor=1.3)], t=0.9, cue="always shirks")
        b.step([Indicate(lm, color=FOCUS), Indicate(er4, color=FOCUS)], t=1.2,
               cue="The monitoring rate is not chosen for the manager's sake")
        b.step([FadeToColor(game.row, FOCUS), Indicate(row_pay[0], color=KEEP, scale_factor=1.3)], t=1.3,
               cue="It is what keeps the employee willing to work")
        b.run()


S_MAX = 0.25


def g3_monitor_square(width=5.0, height=4.4):
    """The bank's square: s (employee shirks, 0 to 0.25 shown) across, m (manager monitors) up.

    Returns (ax, group, emp_br, mgr_br) with mgr_br(s) the manager's staircase for a given
    step position and emp_br the employee's (a step across at m = 0.2).
    """
    ax, grid = axes_panel([0, S_MAX, 0.05], [0, 1, 0.2], width=width, height=height)
    ticks = VGroup(g3_tick(ax, 0, 0, "0"), g3_tick(ax, 0.05, 0, "0.05"), g3_tick(ax, 0.1, 0, "0.1"),
                   g3_tick(ax, 0, 0.2, "0.2", LEFT), g3_tick(ax, 0, 1, "1", LEFT))
    xl = text("s: the employee shirks (0 to 0.25 shown)", LABEL, ROW).next_to(ax.x_axis, DOWN, buff=0.65)
    yl = text("m: the manager monitors", LABEL, COL).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.75)
    emp_br = g3_path(ax, ((S_MAX, 0.2), (0, 0.2), (0, 1)), ROW, 8)

    def mgr_br(s):
        return g3_path(ax, ((0, 0), (s, 0), (s, 1), (S_MAX, 1)), COL, 8)
    return ax, VGroup(grid, ticks, xl, yl), emp_br, mgr_br


class BeatPolicy(Scene):
    """Cheaper monitoring read through the formulas, the payoffs, the square, a raise, the
    limit h > w, and the assumptions to question. Six pictures, 143 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPolicy")

        # ---- 1. h falls: what moves and what does not
        soft = actor("device-laptop", "cheaper software", 1.9, MUTED)
        hq = MathTex(r"h:\ 1\to\tfrac{1}{2}", font_size=52, color=COL)
        left = VGroup(soft, hq).arrange(DOWN, buff=0.4)
        chart = bars([0.1, 0.05, 0.2, 0.2],
                     ["shirk\nbefore", "shirk\nafter", "monitor\nbefore", "monitor\nafter"],
                     [ROW, ROW, COL, COL], height=3.2, width=1.0, gap=0.65, size=34,
                     shown=["0.1", "0.05", "0.2", "0.2"])
        f_s = MathTex(r"s^*=\tfrac{h}{w}", font_size=60, color=ROW)
        f_m = MathTex(r"m^*=\tfrac{g}{w}", font_size=60, color=COL)
        forms = VGroup(f_s, f_m).arrange(DOWN, buff=1.0)
        first = st.place("full", Group(left, chart, forms).arrange(RIGHT, buff=0.9))

        b.step(first + [Create(soft.pic), FadeIn(soft.cap), FadeIn(chart.base),
                        *[FadeIn(l) for l in chart.label]], t=1.3)
        b.step([FadeToColor(soft, FOCUS)], t=0.8, cue="The firm buys cheaper software")
        b.step([FadeIn(hq, shift=UP * 0.2)], t=1.0, cue="h falls from one to one half")
        b.step([FadeIn(f_s, shift=LEFT * 0.2), GrowFromEdge(chart.bar[0], DOWN), FadeIn(chart.value[0])],
               t=1.0, cue="Shirking is h over w")
        b.step([GrowFromEdge(chart.bar[1], DOWN), FadeIn(chart.value[1])], t=1.0,
               cue="It falls from zero point one to zero point zero five")
        b.step([Indicate(chart.bar[1], color=FOCUS)], t=0.8, cue="Half as much shirking")
        b.step([FadeIn(f_m, shift=LEFT * 0.2), GrowFromEdge(chart.bar[2], DOWN), FadeIn(chart.value[2])],
               t=1.0, cue="Monitoring is g over w")
        b.step([Circumscribe(f_m, color=FOCUS)], t=1.0, cue="There is no h in it")
        b.step([GrowFromEdge(chart.bar[3], DOWN), FadeIn(chart.value[3])], t=1.0,
               cue="It stays at zero point two")

        # ---- 2. who absorbs it, and the payoffs
        mg = actor("man", "the manager", 1.7, MUTED)
        em = actor("woman", "the employee", 1.7, MUTED)
        mc = g3_cols([8, 9], 0.27, [COL, COL], ORIGIN, width=0.9, gap=0.4)
        ec = g3_cols([8, 8], 0.27, [ROW, ROW], ORIGIN, width=0.9, gap=0.4)

        def tag(cols, names, vals, colour):
            return VGroup(*[eq(vals[i], 38, colour).next_to(cols[i], UP, buff=0.1) for i in range(2)]), \
                VGroup(*[text(names[i], 22, GREY_A).next_to(cols[i], DOWN, buff=0.12) for i in range(2)])
        mv, mn = tag(mc, ["before", "after"], ["8", "9"], COL)
        ev, en = tag(ec, ["before", "after"], ["8", "8"], ROW)
        mcol = VGroup(mg, VGroup(mc, mv, mn)).arrange(DOWN, buff=0.4)
        ecol = VGroup(em, VGroup(ec, ev, en)).arrange(DOWN, buff=0.4)
        c1 = text("more willing to monitor", 28, COL)
        c2 = text("but he must stay\nindifferent", 28, WHITE, line_spacing=0.8)
        c3 = text("so she shirks less", 28, ROW)
        c4 = text("until monitoring is again\njust worth it", 28, GREY_A, line_spacing=0.8)
        mid = VGroup(c1, c2, c3, c4).arrange(DOWN, buff=0.45)
        gain = text("the whole gain\ngoes to the firm", 30, KEEP, line_spacing=0.8)
        wc = eq(r"w-g=8", 40, ROW)
        VGroup(mcol, mid, ecol).arrange(RIGHT, buff=0.9)
        wc.next_to(ecol, DOWN, buff=0.2)
        gain.next_to(mid, DOWN, buff=0.5)
        second = st.place("full", VGroup(mcol, mid, ecol, wc, gain))
        wc.next_to(ecol, DOWN, buff=0.2)
        gain.next_to(mid, DOWN, buff=0.5)

        b.step(st.show("title", title("Who absorbs cheaper monitoring?")) + second
               + [Create(mg.pic), FadeIn(mg.cap), Create(em.pic), FadeIn(em.cap)], t=1.3,
               cue="Here is the intuition")
        b.step([FadeToColor(mg, COL), FadeIn(c1, shift=UP * 0.2)], t=1.1,
               cue="Cheaper monitoring makes the manager more willing")
        b.step([FadeIn(c2, shift=UP * 0.2)], t=1.1, cue="In equilibrium the manager must stay indifferent")
        b.step([FadeToColor(em, ROW), FadeIn(c3, shift=UP * 0.2)], t=1.1, cue="The employee shirks less")
        b.step([FadeIn(c4, shift=UP * 0.2)], t=1.1, cue="until monitoring is again only")
        b.step([Circumscribe(VGroup(em, c3), color=FOCUS)], t=1.4, cue="is absorbed by the employee's behaviour")
        b.step([FadeIn(mc[0]), FadeIn(mv[0]), FadeIn(mn[0]), FadeIn(ec[0]), FadeIn(ev[0]), FadeIn(en[0])],
               t=1.0, cue="And the firm does gain")
        b.step([FadeIn(mc[1]), FadeIn(mv[1]), FadeIn(mn[1])], t=1.0, cue="from eight to nine")
        b.step([FadeIn(ec[1]), FadeIn(ev[1]), FadeIn(en[1]), Indicate(ecol, color=FOCUS)], t=1.0,
               cue="The employee's expected payoff does not move")
        b.step([FadeIn(wc, shift=UP * 0.2)], t=1.0, cue="It is w minus g")
        b.step([Indicate(ec, color=ROW)], t=1.1, cue="Whatever she does in a mix")
        b.step([FadeIn(gain, shift=UP * 0.2), Indicate(mc[1], color=KEEP)], t=1.2,
               cue="The whole gain from cheaper software")

        # ---- 3. the square
        ax, grp, emp_br, mgr_br = g3_monitor_square(5.0, 4.4)
        old, new = mgr_br(0.1), mgr_br(0.05)
        ghost = DashedVMobject(mgr_br(0.1).set_color(GREY_B), num_dashes=30)
        dot = Dot(ax.c2p(0.1, 0.2), radius=0.14, color=KEEP)
        dot_new = Dot(ax.c2p(0.05, 0.2), radius=0.14, color=KEEP)
        n_e = eq(r"m^*=\tfrac{g}{w}=0.2", 44, ROW)
        n_m = eq(r"s^*=\tfrac{h}{w}=0.1", 44, COL)
        n_m2 = eq(r"s^*=\tfrac{h}{w}=0.05", 44, COL)
        n_m2.move_to(n_m)
        notes = VGroup(n_e, n_m).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        n_m2.move_to(n_m, LEFT)
        VGroup(grp, notes).arrange(RIGHT, buff=1.0)
        third = st.place("full", VGroup(grp, notes, n_m2, emp_br, old, new, ghost, dot, dot_new))
        # re-aim after the move
        old_e, old_m = emp_br, old
        for m_ in (emp_br, old, ghost, dot, dot_new):
            pass
        n_m2.move_to(n_m, LEFT)

        b.step(st.show("title", title("The same game in the square")) + third + [Create(ax), FadeIn(grp[1]),
                                                                              FadeIn(grp[2]), FadeIn(grp[3])],
               t=1.3, cue="Draw it in the square")
        b.step([Indicate(grp[2], color=FOCUS), Indicate(grp[3], color=FOCUS)], t=1.0,
               cue="Shirking across")
        b.step([Create(old_e, rate_func=linear), FadeIn(n_e, shift=LEFT * 0.2)], t=1.4,
               cue="steps across at monitoring zero point two")
        b.step([Create(old_m, rate_func=linear), FadeIn(n_m, shift=LEFT * 0.2)], t=1.4,
               cue="steps up at shirking zero point one")
        b.step([FadeIn(dot, scale=2.5), Flash(dot, color=FOCUS)], t=1.0, cue="They cross once")
        b.step([FadeIn(ghost), Transform(old_m, new), Transform(n_m, n_m2)], t=1.6, cue="When h falls")
        b.step([Indicate(old_m, color=FOCUS)], t=0.8, cue="slides left")
        b.step([Indicate(old_e, color=FOCUS)], t=1.0, cue="does not move")
        b.step([Transform(dot, dot_new)], t=1.2, cue="The crossing slides left with it")

        # ---- 4. a raise
        raise_bars = bars([0.1, 0.05, 0.2, 0.1],
                          ["shirk\nw = 10", "shirk\nw = 20", "monitor\nw = 10", "monitor\nw = 20"],
                          [ROW, ROW, COL, COL], height=3.0, width=1.0, gap=0.65, size=34,
                          shown=["0.1", "0.05", "0.2", "0.1"])
        wage = VGroup(icon("cash", 1.3, FOCUS), MathTex(r"w:\ 10\to 20", font_size=52, color=FOCUS)).arrange(DOWN, buff=0.3)
        r1 = MathTex(r"s^*=\tfrac{1}{20}=0.05", font_size=50, color=ROW)
        r2 = MathTex(r"m^*=\tfrac{2}{20}=0.1", font_size=50, color=COL)
        why = text("caught now costs more", 28, GREY_A)
        rr = VGroup(r1, r2, why).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fourth = st.place("full", Group(wage, raise_bars, rr).arrange(RIGHT, buff=0.9))

        b.step(st.show("title", title("A raise")) + fourth + [FadeIn(raise_bars.base),
                                                              *[FadeIn(l) for l in raise_bars.label]], t=1.2,
               cue="Now a raise")
        b.step([Create(wage[0]), FadeIn(wage[1])], t=1.0, cue="The wage goes from ten to twenty")
        b.step([FadeIn(r1, shift=LEFT * 0.2), GrowFromEdge(raise_bars.bar[0], DOWN), FadeIn(raise_bars.value[0]),
                GrowFromEdge(raise_bars.bar[1], DOWN), FadeIn(raise_bars.value[1])], t=1.2,
               cue="Shirking becomes one over twenty")
        b.step([FadeIn(r2, shift=LEFT * 0.2), GrowFromEdge(raise_bars.bar[2], DOWN), FadeIn(raise_bars.value[2]),
                GrowFromEdge(raise_bars.bar[3], DOWN), FadeIn(raise_bars.value[3])], t=1.2,
               cue="Monitoring becomes two over twenty")
        b.step([FadeIn(why, shift=UP * 0.2), Indicate(raise_bars.bar[1], color=FOCUS),
                Indicate(raise_bars.bar[3], color=FOCUS)], t=1.2, cue="A higher wage cuts both")

        # ---- 5. when h exceeds w
        hw = bars([10, 14], ["wage w", "check h"], [GREY_A, COL], height=3.0, width=1.3, gap=0.9,
                  shown=[eq("w", 48, GREY_A), eq("h", 48, COL)])
        m2, e2 = actor("man", "the manager", 1.7, COL), actor("woman", "the employee", 1.7, ROW)
        ch_m = text("never monitors", 28, BROKEN)
        ch_e = text("always shirks", 28, BROKEN)
        hv = MathTex(r"\tfrac{h}{w}>1", font_size=64, color=BROKEN)
        gone = VGroup(icon("circle-x", 0.9, BROKEN), text("no mixed equilibrium", 28, BROKEN)) \
            .arrange(RIGHT, buff=0.25)
        people = VGroup(VGroup(m2, ch_m).arrange(DOWN, buff=0.3), VGroup(e2, ch_e).arrange(DOWN, buff=0.3)) \
            .arrange(RIGHT, buff=1.2)
        right5 = VGroup(people, VGroup(hv, gone).arrange(DOWN, buff=0.4)).arrange(DOWN, buff=0.7)
        fifth = st.place("full", Group(hw, right5).arrange(RIGHT, buff=1.0))

        b.step(st.show("title", title("What if checking costs more than the wage?", BROKEN)) + fifth
               + [FadeIn(hw.base), *[FadeIn(l) for l in hw.label], Create(m2.pic), FadeIn(m2.cap),
                  Create(e2.pic), FadeIn(e2.cap)], t=1.3, cue="what if monitoring cost more than the wage")
        b.step([GrowFromEdge(hw.bar[0], DOWN), FadeIn(hw.value[0]), GrowFromEdge(hw.bar[1], DOWN),
                FadeIn(hw.value[1])], t=1.1, cue="Then catching a shirker would never pay")
        b.step([FadeToColor(m2, BROKEN), FadeIn(ch_m, shift=UP * 0.2)], t=1.0,
               cue="The manager would never monitor")
        b.step([FadeToColor(e2, BROKEN), FadeIn(ch_e, shift=UP * 0.2)], t=1.0,
               cue="and the employee would always shirk")
        b.step([FadeIn(hv, scale=1.3)], t=1.0, cue="The formula h over w would exceed one")
        b.step([FadeIn(gone, shift=UP * 0.2)], t=1.1, cue="the mixed equilibrium is gone")

        # ---- 6. which policy, which assumptions
        once = actor("hourglass", "played once,\nchosen at the same time", 2.0, MUTED)
        wage1 = actor("cash", "caught costs one wage:\nno reputation, no career", 2.0, MUTED)
        one = actor("user", "one worker,\nnot a thousand", 2.0, MUTED)
        trio = VGroup(once, wage1, one).arrange(RIGHT, buff=1.2)
        qs = [icon("question-mark", 0.8, FOCUS).next_to(a.pic, UR, buff=-0.1) for a in (once, wage1, one)]
        job = text("not to settle the policy, but to tell you\nwhich number moves which behaviour, and why",
                   BODY, KEEP, line_spacing=0.85)
        sixth = st.place("full", VGroup(trio, job).arrange(DOWN, buff=0.9))
        qs = [icon("question-mark", 0.8, FOCUS).next_to(a.pic, UR, buff=-0.15) for a in (once, wage1, one)]

        b.step(st.show("title", title("Which policy would you recommend?", FOCUS)) + sixth
               + [Create(a.pic) for a in (once, wage1, one)] + [FadeIn(a.cap) for a in (once, wage1, one)],
               t=1.3, cue="Which policy would you recommend")
        b.step([FadeToColor(once, WHITE), FadeIn(qs[0], scale=1.4)], t=1.0, cue="The game is played once")
        b.step([Indicate(once, color=FOCUS)], t=1.0, cue="both choose at the same time")
        b.step([FadeToColor(wage1, WHITE), FadeIn(qs[1], scale=1.4)], t=1.2,
               cue="Getting caught costs only one wage")
        b.step([Indicate(wage1, color=FOCUS)], t=1.0, cue="no reputation and no career")
        b.step([FadeToColor(one, WHITE), FadeIn(qs[2], scale=1.4)], t=1.2,
               cue="the manager monitors one worker")
        b.step([Indicate(VGroup(once, wage1, one), color=FOCUS)], t=1.2,
               cue="Each of those is a place where the real case")
        b.step([FadeIn(job, shift=UP * 0.2)], t=1.4, cue="That is the job of a model like this one")
        b.step([Indicate(job, color=FOCUS)], t=1.2, cue="tell you which number moves which behaviour")
        b.run()


class BeatClose(Scene):
    """The six answers, the crossings met on the way, the square to keep with its thesis,
    simultaneous against sequential, and the assignments. Six pictures, 133 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatClose")

        # ---- 1. six acts, six answers
        spec = [("brain", "Rationality", "predicts only if the game\nis dominance solvable"),
                ("target", "Nash", "correct beliefs; need not\nbe efficient"),
                ("building-factory-2", "Cournot", "30 each: between monopoly\nand competition"),
                ("tag", "Bertrand", "price = marginal cost"),
                ("dice", "Mixing", "an equilibrium\nalways exists"),
                ("building-bank", "The bank", "cheaper monitoring\ncuts shirking")]
        cards = []
        for name, head, ans in spec:
            a = actor(name, head, 1.4, MUTED)
            t = text(ans, 24, GREY_A, line_spacing=0.8)
            c = VGroup(a, t).arrange(DOWN, buff=0.25)
            c.a, c.t = a, t
            cards.append(c)
        grid1 = VGroup(*cards).arrange_in_grid(rows=2, cols=3, buff=(1.0, 0.6))
        first = st.place("full", grid1)

        b.step(st.show("title", title("What we built today")) + first
               + [Create(c.a.pic) for c in cards] + [FadeIn(c.a.cap) for c in cards], t=1.4)
        b.step([Indicate(grid1, color=FOCUS, scale_factor=1.04)], t=1.1, cue="Six acts six answers")
        b.step([FadeToColor(cards[0].a, FOCUS), FadeIn(cards[0].t)], t=1.1,
               cue="Rationality alone predicts only")
        b.step([FadeToColor(cards[0].a, WHITE), FadeToColor(cards[1].a, FOCUS), FadeIn(cards[1].t)],
               t=1.1, cue="Nash equilibrium adds correct beliefs")
        b.step([FadeToColor(cards[1].a, WHITE), FadeToColor(cards[2].a, FOCUS), FadeIn(cards[2].t)],
               t=1.1, cue="With quantities")
        b.step([FadeToColor(cards[2].a, WHITE), FadeToColor(cards[3].a, FOCUS), FadeIn(cards[3].t)],
               t=1.1, cue="With prices")
        b.step([FadeToColor(cards[3].a, WHITE), FadeToColor(cards[4].a, FOCUS), FadeIn(cards[4].t)],
               t=1.1, cue="With mixing")
        b.step([FadeToColor(cards[4].a, WHITE), FadeToColor(cards[5].a, FOCUS), FadeIn(cards[5].t)],
               t=1.1, cue="And at the bank")
        b.step(st.show("title", title("Best response: best action given a belief", FOCUS))
               + [FadeToColor(cards[5].a, WHITE), Circumscribe(cards[0], color=FOCUS)], t=1.2,
               cue="A best response is the best action")
        b.step(st.show("title", title("Nash: best responses to correct beliefs", KEEP))
               + [Circumscribe(cards[1], color=KEEP)], t=1.2,
               cue="A Nash equilibrium is a profile of best responses")

        # ---- 2. the crossings met on the way
        cour = photo("cournot", 2.4)
        bert = photo("bertrand", 2.4)
        sq, gb, (a_br, c_br, spots) = g3_bos_square(2.6)
        bos_tile = VGroup(gb[0], a_br, c_br, *spots)
        ax2, gm, emp2, mgr2 = g3_monitor_square(2.6, 2.6)
        dot2 = Dot(ax2.c2p(0.1, 0.2), radius=0.1, color=KEEP)
        m2 = mgr2(0.1)
        bank_tile = VGroup(gm[0], emp2, m2, dot2)
        caps = [text("30 each", BODY, KEEP), text("price = marginal cost", 28, KEEP),
                text("two pure, one mixed", 28, KEEP), text("monitoring 0.2\nshirking 0.1", 28, KEEP,
                                                            line_spacing=0.8)]
        heads = [text("Cournot", LABEL, GREY_A), text("Bertrand", LABEL, GREY_A),
                 text("Battle of the Sexes", LABEL, GREY_A), text("the bank", LABEL, GREY_A)]
        pics = [cour, bert, bos_tile, bank_tile]
        tiles = [Group(heads[i], pics[i], caps[i]).arrange(DOWN, buff=0.3) for i in range(4)]
        second = st.place("full", Group(*tiles).arrange(RIGHT, buff=0.7))

        b.step(st.show("title", title("Where best responses crossed")) + second
               + [FadeIn(h) for h in heads], t=0.7, cue="In Cournot")
        b.step([FadeIn(cour), FadeIn(caps[0], shift=UP * 0.2)], t=1.1, cue="the crossing was thirty each")
        b.step([FadeIn(bert), FadeIn(caps[1], shift=UP * 0.2)], t=1.1, cue="In Bertrand it was marginal cost")
        b.step([Create(gb[0]), Create(a_br), Create(c_br), FadeIn(caps[2], shift=UP * 0.2)], t=1.3,
               cue="In the Battle of the Sexes")
        b.step([FadeIn(s, scale=2.5) for s in spots], t=1.0, cue="two pure crossings and a mixed one")
        b.step([Create(gm[0]), Create(emp2), Create(m2), FadeIn(caps[3], shift=UP * 0.2),
                FadeIn(dot2, scale=2)], t=1.3, cue="And at the bank")

        # ---- 3. the picture to keep, and the thesis
        axk, gk, emp_k, mgr_k = g3_monitor_square(5.0, 4.4)
        new_k = mgr_k(0.05)
        dk, dk2 = Dot(axk.c2p(0.1, 0.2), radius=0.14, color=KEEP), Dot(axk.c2p(0.05, 0.2), radius=0.14, color=KEEP)
        ghost = DashedVMobject(mgr_k(0.1).set_color(GREY_B), num_dashes=30)
        who_e = actor("woman", "the employee", 1.5, ROW)
        who_m = actor("man", "the manager", 1.5, COL)
        n_e = eq(r"\text{step across at } m=0.2", 38, ROW)
        n_m = eq(r"\text{step up at } s=0.1", 38, COL)
        n_m2 = eq(r"\text{step up at } s=0.05", 38, COL)
        ge = VGroup(who_e, n_e).arrange(DOWN, buff=0.3)
        gm_ = VGroup(who_m, n_m).arrange(DOWN, buff=0.3)
        right3 = VGroup(ge, gm_).arrange(DOWN, buff=0.7)
        thesis_a = text("equilibrium is where best responses cross", BODY, KEEP)
        thesis_b = text("each player's mix is set by the other's payoffs", BODY, FOCUS)
        mk = mgr_k(0.1)
        VGroup(gk, right3).arrange(RIGHT, buff=1.2)
        chips = [actor("traffic-lights", "conventions", 1.2, GREY_A), actor("users", "cartels that collapse", 1.2, GREY_A),
                 actor("swords", "price wars", 1.2, GREY_A), actor("building-bank", "the bank", 1.2, GREY_A)]
        chips_g = VGroup(*chips).arrange_in_grid(rows=2, cols=2, buff=(0.8, 0.5)).move_to(right3)
        third = st.place("full", VGroup(gk, right3, chips_g, emp_k, mk, new_k, ghost, dk, dk2, n_m2))
        n_m2.move_to(n_m)

        b.step(st.show("title", title("The picture to keep")) + third
               + [Create(axk), FadeIn(gk[1]), FadeIn(gk[2]), FadeIn(gk[3]), Create(who_e.pic),
                  FadeIn(who_e.cap), Create(who_m.pic), FadeIn(who_m.cap)], t=1.3,
               cue="Here is the picture to keep")
        b.step([Create(emp_k, rate_func=linear), FadeIn(n_e, shift=LEFT * 0.2)], t=1.2,
               cue="The employee's step across at zero point two")
        b.step([Create(mk, rate_func=linear), FadeIn(n_m, shift=LEFT * 0.2)], t=1.2,
               cue="The manager's step up at zero point one")
        b.step([FadeIn(dk, scale=2.5), Flash(dk, color=KEEP)], t=1.0, cue="One green crossing")
        b.step([FadeIn(ghost), Transform(mk, new_k), Transform(n_m, n_m2)], t=1.5,
               cue="the manager's step slides")
        b.step([Transform(dk, dk2)], t=1.0, cue="the crossing slides with it")
        b.step([Indicate(emp_k, color=FOCUS)], t=1.0, cue="monitoring stays where it was")
        b.step(st.show("title", title("Equilibrium is where best responses cross", KEEP))
               + [Flash(dk, color=KEEP, flash_radius=0.5)], t=1.2,
               cue="Equilibrium is where best responses cross")
        b.step(st.show("title", title("Each player's mix is set by the other's payoffs", FOCUS))
               + [Indicate(emp_k, color=ROW), Indicate(mk, color=COL)], t=1.3,
               cue="each player's mix is set by the other player's payoffs")
        b.step([FadeOut(right3), FadeIn(chips_g)], t=1.2, cue="It explains the conventions")
        b.step([Indicate(chips[1], color=FOCUS)], t=0.8, cue="the cartels that collapse")
        b.step([Indicate(chips[2], color=FOCUS)], t=0.8, cue="the price wars")
        b.step([Indicate(chips[3], color=FOCUS)], t=0.8, cue="and the bank")

        # ---- 4. simultaneous against in turns
        alex, chris = actor("woman", "Alex", 2.4, ROW), actor("man", "Chris", 2.4, COL)
        pair = VGroup(alex, chris).arrange(RIGHT, buff=4.0)
        both_say = text("simultaneous: nobody sees\nthe other's move", 28, GREY_A, line_spacing=0.8)
        threat = text("a threat nobody\nwould carry out", 28, BROKEN, line_spacing=0.8)
        pic4 = VGroup(both_say, pair, threat).arrange(DOWN, buff=0.6)
        go_a_ = None
        fourth = st.place("full", pic4)
        go_a = Arrow(alex.pic.get_right() + RIGHT * 0.3, chris.pic.get_left() + LEFT * 0.3, buff=0.0,
                     color=ROW, stroke_width=6)
        go_c = Arrow(chris.pic.get_left() + LEFT * 0.3 + DOWN * 0.7, alex.pic.get_right() + RIGHT * 0.3 + DOWN * 0.7,
                     buff=0.0, color=COL, stroke_width=6)

        b.step(st.show("title", title("Everything today was simultaneous")) + fourth
               + [Create(alex.pic), Create(chris.pic), FadeIn(alex.cap), FadeIn(chris.cap)], t=1.3,
               cue="Everything today was simultaneous")
        b.step([FadeIn(both_say, shift=UP * 0.2), FadeToColor(alex, ROW), FadeToColor(chris, COL)], t=1.0,
               cue="Nobody saw the other's move before choosing")
        b.step([GrowArrow(go_a)], t=1.1, cue="Once players move in turns")
        b.step([GrowArrow(go_c), FadeIn(threat, shift=UP * 0.2)], t=1.0,
               cue="some Nash equilibria rest on threats")
        b.step([Indicate(threat, color=BROKEN)], t=1.1, cue="nobody would carry out")
        b.step([Circumscribe(pair, color=FOCUS)], t=1.2, cue="we will need a sharper test")

        # ---- 5. the assignments
        def card(name, head, body_):
            a = actor(name, head, 1.4, MUTED)
            return VGroup(a, text(body_, 24, GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.25)
        cr_t = card("book", "read: Tadelis", "4.3 and chapters 5-6\npp. 69-126")
        cr_g = card("book", "read: Gibbons", "sections 1.1 to 1.3")
        ce_t = card("pencil", "try: Tadelis", "5.2, 5.3 (p. 95)\n6.1, 6.4 monitoring\n(pp. 123-124)")
        ce_g = card("pencil", "try: Gibbons", "problems 1.3, 1.5, 1.7")
        grid5 = VGroup(cr_t, cr_g, ce_t, ce_g).arrange_in_grid(rows=2, cols=2, buff=(1.6, 0.6))
        nxt = text("next time: dynamic games, and which threats are credible", BODY, FOCUS)
        fifth = st.place("full", VGroup(grid5, nxt).arrange(DOWN, buff=0.7))

        b.step(st.show("title", title("Before next class")) + fifth
               + [Create(c[0].pic) for c in (cr_t, cr_g, ce_t, ce_g)]
               + [FadeIn(c[0].cap) for c in (cr_t, cr_g, ce_t, ce_g)] + [FadeOut(go_a), FadeOut(go_c)], t=1.0,
               cue="Before next class")
        b.step([FadeToColor(cr_t[0], FOCUS), FadeIn(cr_t[1], shift=UP * 0.2)], t=1.3,
               cue="read Tadelis section four point three")
        b.step([Indicate(cr_t[1], color=FOCUS)], t=1.0, cue="and chapters five and six")
        b.step([Circumscribe(cr_t[1], color=FOCUS)], t=1.0, cue="pages sixty-nine")
        b.step([FadeToColor(cr_t[0], WHITE), FadeToColor(cr_g[0], FOCUS), FadeIn(cr_g[1], shift=UP * 0.2)],
               t=1.2, cue="Then Gibbons sections one point one")
        b.step([FadeToColor(cr_g[0], WHITE), FadeToColor(ce_t[0], FOCUS), FadeIn(ce_t[1], shift=UP * 0.2)],
               t=1.6, cue="Try Tadelis exercises")
        b.step([Indicate(ce_t[1], color=FOCUS)], t=1.0, cue="on page ninety-five")
        b.step([Circumscribe(ce_t[1], color=FOCUS)], t=1.0, cue="six point four on monitoring")
        b.step([Indicate(ce_t[0], color=FOCUS)], t=1.0, cue="on pages one hundred and twenty-three")
        b.step([FadeToColor(ce_t[0], WHITE), FadeToColor(ce_g[0], FOCUS), FadeIn(ce_g[1], shift=UP * 0.2)],
               t=1.3, cue="And Gibbons problems one point three")
        b.step(st.show("title", title("Next: dynamic games", FOCUS)) + [FadeIn(nxt, shift=UP * 0.2)], t=1.3,
               cue="Next time dynamic games")
        b.step([Indicate(nxt, color=KEEP)], t=1.2, cue="which threats are credible")
        b.run()
