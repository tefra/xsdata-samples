from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StFunctionType(StrEnum):
    CNT = "cnt"
    POS = "pos"
    REV_POS = "revPos"
    POS_EVEN = "posEven"
    POS_ODD = "posOdd"
    VAR = "var"
    DEPTH = "depth"
    MAX_DEPTH = "maxDepth"
