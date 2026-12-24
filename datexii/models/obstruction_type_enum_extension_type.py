from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class ObstructionTypeEnumExtensionType(StrEnum):
    BUILDING_WORK = "buildingWork"
    FIREFIGHTERS_IN_OPERATION = "firefightersInOperation"
    POLICE_IN_OPERATION = "policeInOperation"
