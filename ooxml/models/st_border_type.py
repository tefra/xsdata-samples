from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


class StBorderType(StrEnum):
    NONE = "none"
    SINGLE = "single"
    THICK = "thick"
    DOUBLE = "double"
    HAIRLINE = "hairline"
    DOT = "dot"
    DASH = "dash"
    DOT_DASH = "dotDash"
    DASH_DOT_DOT = "dashDotDot"
    TRIPLE = "triple"
    THIN_THICK_SMALL = "thinThickSmall"
    THICK_THIN_SMALL = "thickThinSmall"
    THICK_BETWEEN_THIN_SMALL = "thickBetweenThinSmall"
    THIN_THICK = "thinThick"
    THICK_THIN = "thickThin"
    THICK_BETWEEN_THIN = "thickBetweenThin"
    THIN_THICK_LARGE = "thinThickLarge"
    THICK_THIN_LARGE = "thickThinLarge"
    THICK_BETWEEN_THIN_LARGE = "thickBetweenThinLarge"
    WAVE = "wave"
    DOUBLE_WAVE = "doubleWave"
    DASHED_SMALL = "dashedSmall"
    DASH_DOT_STROKED = "dashDotStroked"
    THREE_DEMBOSS = "threeDEmboss"
    THREE_DENGRAVE = "threeDEngrave"
    HTMLOUTSET = "HTMLOutset"
    HTMLINSET = "HTMLInset"
