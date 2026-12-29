from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCalcMode(StrEnum):
    MANUAL = "manual"
    AUTO = "auto"
    AUTO_NO_TABLE = "autoNoTable"
