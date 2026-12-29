from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StPageOrder(StrEnum):
    DOWN_THEN_OVER = "downThenOver"
    OVER_THEN_DOWN = "overThenDown"
