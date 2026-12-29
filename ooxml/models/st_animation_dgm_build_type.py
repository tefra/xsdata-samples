from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StAnimationDgmBuildType(StrEnum):
    ALL_AT_ONCE = "allAtOnce"
    ONE = "one"
    LVL_ONE = "lvlOne"
    LVL_AT_ONCE = "lvlAtOnce"
