from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPhoneticType(StrEnum):
    HALFWIDTH_KATAKANA = "halfwidthKatakana"
    FULLWIDTH_KATAKANA = "fullwidthKatakana"
    HIRAGANA = "Hiragana"
    NO_CONVERSION = "noConversion"
