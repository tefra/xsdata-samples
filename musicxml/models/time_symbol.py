from __future__ import annotations

from enum import StrEnum


class TimeSymbol(StrEnum):
    COMMON = "common"
    CUT = "cut"
    SINGLE_NUMBER = "single-number"
    NOTE = "note"
    DOTTED_NOTE = "dotted-note"
    NORMAL = "normal"
