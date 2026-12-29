from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StRwColActionType(StrEnum):
    INSERT_ROW = "insertRow"
    DELETE_ROW = "deleteRow"
    INSERT_COL = "insertCol"
    DELETE_COL = "deleteCol"
