from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPivotAreaType(StrEnum):
    NONE = "none"
    NORMAL = "normal"
    DATA = "data"
    ALL = "all"
    ORIGIN = "origin"
    BUTTON = "button"
    TOP_END = "topEnd"
    TOP_RIGHT = "topRight"
