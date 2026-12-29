from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StAxis(StrEnum):
    AXIS_ROW = "axisRow"
    AXIS_COL = "axisCol"
    AXIS_PAGE = "axisPage"
    AXIS_VALUES = "axisValues"
