from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StFunctionArgument(StrEnum):
    NONE = "none"
    ORG_CHART = "orgChart"
    CH_MAX = "chMax"
    CH_PREF = "chPref"
    BUL_ENABLED = "bulEnabled"
    DIR = "dir"
    HIER_BRANCH = "hierBranch"
    ANIM_ONE = "animOne"
    ANIM_LVL = "animLvl"
    RESIZE_HANDLES = "resizeHandles"
