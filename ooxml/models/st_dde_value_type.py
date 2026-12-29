from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StDdeValueType(StrEnum):
    NIL = "nil"
    B = "b"
    N = "n"
    E = "e"
    STR = "str"
