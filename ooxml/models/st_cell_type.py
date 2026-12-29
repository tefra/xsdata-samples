from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCellType(StrEnum):
    B = "b"
    N = "n"
    E = "e"
    S = "s"
    STR = "str"
    INLINE_STR = "inlineStr"
