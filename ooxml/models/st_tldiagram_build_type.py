from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTldiagramBuildType(StrEnum):
    WHOLE = "whole"
    DEPTH_BY_NODE = "depthByNode"
    DEPTH_BY_BRANCH = "depthByBranch"
    BREADTH_BY_NODE = "breadthByNode"
    BREADTH_BY_LVL = "breadthByLvl"
    CW = "cw"
    CW_IN = "cwIn"
    CW_OUT = "cwOut"
    CCW = "ccw"
    CCW_IN = "ccwIn"
    CCW_OUT = "ccwOut"
    IN_BY_RING = "inByRing"
    OUT_BY_RING = "outByRing"
    UP = "up"
    DOWN = "down"
    ALL_AT_ONCE = "allAtOnce"
    CUST = "cust"
