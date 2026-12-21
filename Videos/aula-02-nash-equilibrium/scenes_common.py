"""Shared header for the aula-02-nash-equilibrium scenes (picture-first, kit 0.4).

Scenes are written in groups (scenes_g1.py, scenes_g2.py, ...) that import this file, and
are concatenated into scenes.py by build_scenes.py for the single-module render the compiler
needs. The narration is fixed: script.md, beats.json and audio/ are never edited here, and
every `cue=` is a phrase that the beat's narration really says.

Colour roles, fixed for the whole video and declared in plan.md:
    BLUE   the row player's object (Alex, firm 1, the employee)
    ORANGE the column player's object (Chris, firm 2, the manager)
    YELLOW the live object of attention       GREEN  the equilibrium; what survives
    RED    what breaks: a wrong first attempt, a profitable deviation
    GREY   muted: background, what is past
"""
from manim import *
from video_explainer import (BODY, HEAD, LABEL, NUMBER, Beat, Halt, PayoffMatrix, Run, Stage,
                             actor, axes_panel, bars, drift, eq, flow, icon, model, note, photo,
                             stream, table, text, title)
from video_explainer.manim_kit import Later

ROW, COL, FOCUS, KEEP, BROKEN, MUTED = BLUE, ORANGE, YELLOW, GREEN, RED, GREY_B


def badge(mob, name="check", colour=KEEP, size=0.8):
    """A small mark on a drawing's upper-right corner: a tick, a cross."""
    return icon(name, size, colour).move_to(mob.get_corner(UR))
