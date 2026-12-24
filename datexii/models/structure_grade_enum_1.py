from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class StructureGradeEnum1(StrEnum):
    UNDERGROUND = "underground"
    GROUND_LEVEL = "groundLevel"
    ABOVE_GROUND = "aboveGround"
    EXTENDED = "_extended"
