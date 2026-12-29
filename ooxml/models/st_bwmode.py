from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StBwmode(StrEnum):
    COLOR = "color"
    AUTO = "auto"
    GRAY_SCALE = "grayScale"
    LIGHT_GRAYSCALE = "lightGrayscale"
    INVERSE_GRAY = "inverseGray"
    GRAY_OUTLINE = "grayOutline"
    HIGH_CONTRAST = "highContrast"
    BLACK = "black"
    WHITE = "white"
    HIDE = "hide"
    UNDRAWN = "undrawn"
    BLACK_TEXT_AND_LINES = "blackTextAndLines"
