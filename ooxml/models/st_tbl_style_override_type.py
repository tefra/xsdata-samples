from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTblStyleOverrideType(StrEnum):
    WHOLE_TABLE = "wholeTable"
    FIRST_ROW = "firstRow"
    LAST_ROW = "lastRow"
    FIRST_COL = "firstCol"
    LAST_COL = "lastCol"
    BAND1_VERT = "band1Vert"
    BAND2_VERT = "band2Vert"
    BAND1_HORZ = "band1Horz"
    BAND2_HORZ = "band2Horz"
    NE_CELL = "neCell"
    NW_CELL = "nwCell"
    SE_CELL = "seCell"
    SW_CELL = "swCell"
