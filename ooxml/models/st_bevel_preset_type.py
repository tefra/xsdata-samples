from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StBevelPresetType(StrEnum):
    RELAXED_INSET = "relaxedInset"
    CIRCLE = "circle"
    SLOPE = "slope"
    CROSS = "cross"
    ANGLE = "angle"
    SOFT_ROUND = "softRound"
    CONVEX = "convex"
    COOL_SLANT = "coolSlant"
    DIVOT = "divot"
    RIBLET = "riblet"
    HARD_EDGE = "hardEdge"
    ART_DECO = "artDeco"
