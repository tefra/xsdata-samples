from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


class StreetWorksTypeEnum1(StrEnum):
    BUILDING_WORK = "buildingWork"
    TRENCHING_WORK = "trenchingWork"
    UTILITY_WORK = "utilityWork"
    EXTENDED = "_extended"
