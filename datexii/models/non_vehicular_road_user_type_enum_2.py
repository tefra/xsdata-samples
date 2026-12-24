from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


class NonVehicularRoadUserTypeEnum2(StrEnum):
    PEDESTRIAN = "pedestrian"
    SKATER = "skater"
    ANIMAL_UNDER_GUIDANCE = "animalUnderGuidance"
    OTHER = "other"
    EXTENDED = "_extended"
