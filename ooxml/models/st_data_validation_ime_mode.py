from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StDataValidationImeMode(StrEnum):
    NO_CONTROL = "noControl"
    OFF = "off"
    ON = "on"
    DISABLED = "disabled"
    HIRAGANA = "hiragana"
    FULL_KATAKANA = "fullKatakana"
    HALF_KATAKANA = "halfKatakana"
    FULL_ALPHA = "fullAlpha"
    HALF_ALPHA = "halfAlpha"
    FULL_HANGUL = "fullHangul"
    HALF_HANGUL = "halfHangul"
