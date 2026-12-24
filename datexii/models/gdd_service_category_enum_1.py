from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class GddServiceCategoryEnum1(StrEnum):
    AMBIENT_CONDITIONS = "ambientConditions"
    DANGER_WARNING = "dangerWarning"
    INFORMATIVE = "informative"
    PUBLIC_FACILITIES = "publicFacilities"
    REGULATORY = "regulatory"
    ROAD_CONDITIONS = "roadConditions"
    EXTENDED = "_extended"
