from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class GddServiceCategoryEnum2(StrEnum):
    DANGER_WARNING = "dangerWarning"
    REGULATORY = "regulatory"
    INFORMATIVE = "informative"
    PUBLIC_FACILITIES = "publicFacilities"
    AMBIENT_CONDITIONS = "ambientConditions"
    ROAD_CONDITIONS = "roadConditions"
    EXTENDED = "_extended"
