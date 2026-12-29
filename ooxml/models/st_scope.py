from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StScope(StrEnum):
    SELECTION = "selection"
    DATA = "data"
    FIELD = "field"
