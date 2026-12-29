from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextUnderlineType(StrEnum):
    NONE = "none"
    WORDS = "words"
    SNG = "sng"
    DBL = "dbl"
    HEAVY = "heavy"
    DOTTED = "dotted"
    DOTTED_HEAVY = "dottedHeavy"
    DASH = "dash"
    DASH_HEAVY = "dashHeavy"
    DASH_LONG = "dashLong"
    DASH_LONG_HEAVY = "dashLongHeavy"
    DOT_DASH = "dotDash"
    DOT_DASH_HEAVY = "dotDashHeavy"
    DOT_DOT_DASH = "dotDotDash"
    DOT_DOT_DASH_HEAVY = "dotDotDashHeavy"
    WAVY = "wavy"
    WAVY_HEAVY = "wavyHeavy"
    WAVY_DBL = "wavyDbl"
