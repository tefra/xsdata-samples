from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StWebColorType(StrEnum):
    NONE = "none"
    BROWSER = "browser"
    PRESENTATION_TEXT = "presentationText"
    PRESENTATION_ACCENT = "presentationAccent"
    WHITE_TEXT_ON_BLACK = "whiteTextOnBlack"
    BLACK_TEXT_ON_WHITE = "blackTextOnWhite"
