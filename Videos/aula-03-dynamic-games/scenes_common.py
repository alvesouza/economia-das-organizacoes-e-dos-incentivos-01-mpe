"""Shared header for the aula-03-dynamic-games scenes (picture-first, kit 0.4).

Scenes are written in groups (scenes_g1.py, scenes_g2.py, ...) that import this file, and
are concatenated into scenes.py by build_scenes.py for the single-module render the compiler
needs. The narration is fixed: script.md, beats.json and audio/ are never edited here, and
every `cue=` is a phrase that the beat's narration really says.

Colour roles, fixed for the whole video and declared in plan.md:
    BLUE   the first mover's object (Alex, firm 1, the United States)
    ORANGE the second mover's object (Chris, firm 2, the Soviet Union)
    YELLOW the live object of attention       GREEN  the path taken, the equilibrium; what survives
    RED    what breaks: a bluff, a profitable deviation, an illegal cut
    GREY   muted: background, branches nobody takes
"""
from manim import *
from video_explainer import (BODY, HEAD, LABEL, NUMBER, Beat, Halt, PayoffMatrix, Run, Stage,
                             actor, axes_panel, bars, drift, eq, flow, icon, level, model, note, photo,
                             stream, table, text, title)
from video_explainer.manim_kit import Later

ROW, COL, FOCUS, KEEP, BROKEN, MUTED = BLUE, ORANGE, YELLOW, GREEN, RED, GREY_B


def badge(mob, name="check", colour=KEEP, size=0.8):
    """A small mark on a drawing's upper-right corner: a tick, a cross."""
    return icon(name, size, colour).move_to(mob.get_corner(UR))


def pair(a, b, size=40):
    """Payoffs written "a, b", each number in its owner's colour, as PayoffMatrix writes them."""
    a, b = (str(v).replace("-", "\u2212") for v in (a, b))
    out = text(f"{a}, {b}", size, GREY_B)
    out[:len(a)].set_color(ROW)
    out[len(out) - len(b):].set_color(COL)
    return out


# The games of the video, as GameTree specs -----------------------------------------------------
STAGE = {"O": (1, {"o": (2, 1), "f": (0, 0)}), "F": (1, {"o": (0, 0), "f": (1, 2)})}
PHONE = (0, STAGE)                                              # Alex moves, Chris follows
# Names for CUBA: ("US", "USSR"). Words for the branches: BOS_WORDS, CUBA_WORDS.
VOLUNTARY = (0, {"N": (1.5, 1.5), "Y": (0, STAGE)})             # use sets=[("YO", "YF")]
CUBA = (0, {"I": (0, 0), "E": (1, {"B": (10, -10), "N": (0, {   # use sets=[("ENR", "END")]
    "R": (1, {"r": (-5, -5), "d": (-100, -100)}),
    "D": (1, {"r": (-100, -100), "d": (-100, -100)})})})})


BOS_WORDS = {"O": "opera", "F": "football", "o": "opera", "f": "football", "Y": "yes", "N": "no"}
CUBA_WORDS = {"I": "ignore", "E": "escalate", "B": "back down", "N": "go on", "R": "retreat", "r": "retreat",
              "D": "doomsday", "d": "doomsday"}


class GameTree(VGroup):
    """A game tree: dots where somebody chooses, lines for the actions, payoffs at the endings.

    spec: a decision node is (player, {action: child, ...}), player 0 or 1; an ending is its
    pair of payoffs. Actions are single characters, and every part is addressed by its HISTORY,
    the actions so far: "" is the root, "O" the node after O, "Oo" the ending after O then o.

        t = GameTree(PHONE, sets=[("O", "F")])            # sets: nodes the mover cannot tell apart
        first = st.place("full", t)                       # position it, then reveal parts
        b.step(first + t.reveal(""), t=0.6)
        b.step(t.reveal("O", "F"), cue="Opera. Football")     # lines, labels, dots (or payoffs)
        b.step([Create(t.oval[0])], cue="draw an oval")
        b.step(t.walk("Oo"), cue="Chris follows")             # colour the road from the root
        b.step(t.fade("F"), cue="erase the branches")         # dim a branch and all that follows

    .node[h] the dot   .who[h] the mover's name (one per information set)   .edge[h] the line INTO h
    .act[h] the action's label on that line   .pay[h] an ending's payoffs   .oval[i] information set i
    pays=False leaves the endings bare (a dot). grow=RIGHT suits deep trees, DOWN shallow ones.
    words={"O": "opera", ...} writes the action in full on its branches instead of its letter.
    Call frame() and road() AFTER st.place: they are built where the tree is at that moment.
    """

    def __init__(self, spec, names=("Alex", "Chris"), width=11.0, height=4.4, grow=DOWN, sets=(),
                 size=34, pay_size=42, name_size=30, pays=True, dot=0.13, words=None):
        super().__init__()
        self.node, self.who, self.edge, self.act, self.pay, self.oval = {}, {}, {}, {}, {}, []
        self.sets, down = [tuple(s) for s in sets], bool(grow[1])
        order, cross, specs = [], {}, {}

        def scan(h, s):
            specs[h] = s
            if isinstance(s[1], dict):
                for a, child in s[1].items():
                    scan(h + a, child)
                ends = [cross[h + a] for a in s[1]]
                cross[h] = (ends[0] + ends[-1]) / 2
            else:
                cross[h] = len(order)
                order.append(h)

        scan("", spec)
        deep = max(map(len, cross))

        def at(h):
            along, across = len(h) / deep - 0.5, cross[h] / (len(order) - 1) - 0.5
            return np.array([across * width, -along * height, 0] if down
                            else [along * width, -across * height, 0])

        middle = (len(order) - 1) / 2
        for h in sorted(cross, key=len):
            here, inside = at(h), next((s for s in self.sets if h in s), None)
            choosing = isinstance(specs[h][1], dict)
            if h:                                            # the line into h and its action
                a, b = at(h[:-1]), here
                self.edge[h] = Line(a, b, color=GREY_A, stroke_width=4.5)
                side = np.sign(cross[h] - cross[h[:-1]]) or 1
                out = (RIGHT * side + UP * 0.4) if down else (DOWN * side + LEFT * 0.1)
                n = rotate_vector(normalize(b - a), PI / 2)
                n = n if np.dot(n, out) > 0 else -n
                self.act[h] = text((words or {}).get(h[-1], h[-1]), size, WHITE)
                reach = (self.act[h].width * abs(n[0]) + self.act[h].height * abs(n[1])) / 2
                along = 0.64 if any(h[:-1] in s for s in self.sets) else 0.52      # clear of the oval
                self.act[h].move_to(a + (b - a) * along + n * (0.17 + reach))
            if choosing:
                colour = (ROW, COL)[specs[h][0]]
                self.node[h] = Dot(here, radius=dot, color=colour).set_z_index(2)
                if inside and h != inside[0]:
                    continue                                 # one name per information set
                name = text(names[specs[h][0]], name_size, colour)
                if inside and down:
                    name.move_to((at(inside[0]) + at(inside[-1])) / 2)
                elif inside:
                    name.next_to(at(inside[-1]), DOWN, buff=0.62).align_to(at(inside[-1]) + RIGHT * 0.4, RIGHT)
                elif down:
                    name.next_to(here, UP if not h else (LEFT if cross[h] < middle else RIGHT), buff=0.3)
                else:
                    name.next_to(here, UP if not h or cross[h] < cross[h[:-1]] else DOWN, buff=0.26)
                    name.align_to(here + RIGHT * 0.22, RIGHT)            # clear of the outgoing lines
                self.who[h] = name
            elif pays:
                self.pay[h] = pair(*specs[h], size=pay_size).next_to(here, DOWN if down else RIGHT, buff=0.24)
            else:
                self.node[h] = Dot(here, radius=dot * 0.8, color=GREY_B)
        for h, s in specs.items() if down else ():
            if isinstance(s[1], dict):                       # the labels of one choice stand side by side
                level(*[self.act[h + a] for a in s[1]], to=max)
        for s in self.sets:
            a, b = at(s[0]), at(s[-1])
            gap = np.linalg.norm(b - a) + 1.0
            self.oval.append(DashedVMobject(Ellipse(gap if down else 0.8, 0.8 if down else gap, color=FOCUS,
                                                    stroke_width=5).move_to((a + b) / 2), num_dashes=46))
        self.add(*self.edge.values(), *self.act.values(), *self.node.values(), *self.who.values(),
                 *self.pay.values(), *self.oval)
        self.center()

    def reveal(self, *histories):
        """Animations that draw these histories (all of them if none is given), ovals excluded."""
        keys = histories if histories else sorted({*self.edge, ""}, key=len)
        lines = [d[h] for h in keys for d in (self.edge, self.node) if h in d]
        words = [d[h] for h in keys for d in (self.act, self.who, self.pay) if h in d]
        return [Create(m) for m in lines] + [FadeIn(m) for m in words]

    def after(self, h):
        """Everything that hangs from node h, h included, with the ovals that lie wholly inside."""
        keep = [m for d in (self.edge, self.act) for k, m in d.items() if k.startswith(h) and k != h]
        keep += [m for d in (self.node, self.who, self.pay) for k, m in d.items() if k.startswith(h)]
        keep += [o for o, s in zip(self.oval, self.sets) if all(k.startswith(h) for k in s)]
        return VGroup(*keep)

    def walk(self, h, colour=KEEP, width=10):
        """Animations that colour the road from the root to history h, or the single line into h if h
        is given as a list: walk("Oo") the path O then o; walk(["Oo", "Ff"]) two separate choices."""
        keys = h if isinstance(h, (list, tuple)) else [h[:i] for i in range(1, len(h) + 1)]
        return [self.edge[k].animate.set_stroke(colour, width) for k in keys]

    def fade(self, *histories, to=0.16, but=()):
        """Animations that dim the line into each history and everything that hangs from it, `but` the
        parts that have already left the screen: dimming those would bring them back."""
        return [m.animate.set_opacity(to) for h in histories
                for m in (self.edge[h], self.act[h], *self.after(h)) if m not in but]

    def frame(self, h, colour=FOCUS, buff=0.28):
        """A dashed frame around the subgame that starts at h. Call it after st.place."""
        box = SurroundingRectangle(self.after(h), buff=buff, corner_radius=0.2, color=colour, stroke_width=4)
        return DashedVMobject(box, num_dashes=70)

    def road(self, h):
        """The road from the root to h, for MoveAlongPath or stream. Call it after st.place."""
        stops = [self.node[h[:i]].get_center() for i in range(len(h))] + [self.edge[h].get_end()]
        return VMobject(stroke_opacity=0).set_points_as_corners(stops)


def _on_line(words, size, colour, y):
    """A label whose BASELINE sits at a fixed height, whatever tall or hanging letters it has."""
    ruler = text("Éy" + words, size)
    return text(words, size, colour).set_y(y + ruler[2:].get_center()[1] - ruler.get_center()[1])


class Letter(VGroup):
    """A strategy drawn as a sheet of paper: one line for every place its owner may have to choose.

        plan = Letter("Chris", [("opera calls", "opera"), ("stadium calls", "football")], COL)

    .paper the sheet   .head the owner   .ask[i] the place   .say[i] the action written there
    Reveal the paper and head first, then ask[i] and say[i] as the voice reads each line.
    """

    def __init__(self, owner, lines, colour=COL, width=5.0, size=LABEL + 2, row=0.72):
        super().__init__()
        self.paper = Rectangle(width=width, height=0.95 + row * len(lines), color=GREY_A, stroke_width=3,
                               fill_color=GREY_E, fill_opacity=0.55)
        self.head = text(owner, size + 2, colour).move_to(self.paper.get_top() + DOWN * 0.415)      # half-way to the first rule
        self.rule, self.ask, self.say = VGroup(), [], []
        for i, (place, action) in enumerate(lines):
            y = self.paper.get_top()[1] - 0.95 - row * (i + 0.5) + 0.12
            self.rule.add(Line(LEFT, RIGHT, color=GREY_D, stroke_width=2).set_width(width - 0.4)
                          .move_to([0, y + row / 2, 0]))
            self.ask.append(_on_line(place, size, GREY_A, y).align_to(self.paper, LEFT).shift(RIGHT * 0.25))
            self.say.append(_on_line(action, size, colour, y).align_to(self.paper, RIGHT).shift(LEFT * 0.25))
        self.add(self.paper, self.rule, self.head, *self.ask, *self.say)
        self.center()
