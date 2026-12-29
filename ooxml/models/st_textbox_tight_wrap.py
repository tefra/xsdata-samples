from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTextboxTightWrap(StrEnum):
    NONE = "none"
    ALL_LINES = "allLines"
    FIRST_AND_LAST_LINE = "firstAndLastLine"
    FIRST_LINE_ONLY = "firstLineOnly"
    LAST_LINE_ONLY = "lastLineOnly"
