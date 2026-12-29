from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StCellFormulaType(StrEnum):
    NORMAL = "normal"
    ARRAY = "array"
    DATA_TABLE = "dataTable"
    SHARED = "shared"
