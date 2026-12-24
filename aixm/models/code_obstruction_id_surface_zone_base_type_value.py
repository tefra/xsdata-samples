from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeObstructionIdSurfaceZoneBaseTypeValue(StrEnum):
    APPROACH = "APPROACH"
    CONICAL = "CONICAL"
    HORIZONTAL = "HORIZONTAL"
    PRIMARY = "PRIMARY"
    TRANSITION = "TRANSITION"
