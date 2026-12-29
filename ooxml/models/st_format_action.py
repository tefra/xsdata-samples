from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StFormatAction(StrEnum):
    BLANK = "blank"
    FORMATTING = "formatting"
    DRILL = "drill"
    FORMULA = "formula"
