"""Shared header for the aula-01-does-organization-matter scenes (picture-first, kit 0.4).

Scenes are written in groups (scenes_g1.py, scenes_g2.py, ...) that import this file, and
are concatenated into scenes.py by build_scenes.py for the single-module render the compiler
needs. The narration is fixed: script.md, beats.json and audio/ are never edited here, and
every `cue=` is a phrase that the beat's narration really says.

Colour roles, fixed for the whole video and declared in plan.md:
    BLUE   the object being studied           GREY   muted: background, what is past
    YELLOW the live object of attention       RED    what breaks
    GREEN  what survives; the coherent result
"""
from manim import *
from video_explainer import (BODY, HEAD, LABEL, NUMBER, Beat, Halt, PayoffMatrix, Run, Stage,
                             actor, axes_panel, bars, drift, eq, flow, icon, model, note, photo,
                             stream, table, text, title)
from video_explainer.manim_kit import Later

FOCUS, MUTED, BROKEN, KEEP, OBJ = YELLOW, GREY_B, RED, GREEN, BLUE


def badge(mob, name="check", colour=KEEP, size=0.8):
    """A small mark on a drawing's upper-right corner: a tick, a cross."""
    return icon(name, size, colour).move_to(mob.get_corner(UR))
