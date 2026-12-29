from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StSlideSizeType(StrEnum):
    SCREEN4X3 = "screen4x3"
    LETTER = "letter"
    A4 = "A4"
    VALUE_35MM = "35mm"
    OVERHEAD = "overhead"
    BANNER = "banner"
    CUSTOM = "custom"
    LEDGER = "ledger"
    A3 = "A3"
    B4_ISO = "B4ISO"
    B5_ISO = "B5ISO"
    B4_JIS = "B4JIS"
    B5_JIS = "B5JIS"
    HAGAKI_CARD = "hagakiCard"
    SCREEN16X9 = "screen16x9"
    SCREEN16X10 = "screen16x10"
