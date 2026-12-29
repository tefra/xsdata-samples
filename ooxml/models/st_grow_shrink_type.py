from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StGrowShrinkType(StrEnum):
    INSERT_DELETE = "insertDelete"
    INSERT_CLEAR = "insertClear"
    OVERWRITE_CLEAR = "overwriteClear"
