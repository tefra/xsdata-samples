from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StType(StrEnum):
    NONE = "none"
    ALL = "all"
    ROW = "row"
    COLUMN = "column"
