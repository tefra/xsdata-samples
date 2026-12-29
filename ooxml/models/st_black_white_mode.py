from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StBlackWhiteMode(StrEnum):
    CLR = "clr"
    AUTO = "auto"
    GRAY = "gray"
    LT_GRAY = "ltGray"
    INV_GRAY = "invGray"
    GRAY_WHITE = "grayWhite"
    BLACK_GRAY = "blackGray"
    BLACK_WHITE = "blackWhite"
    BLACK = "black"
    WHITE = "white"
    HIDDEN = "hidden"
